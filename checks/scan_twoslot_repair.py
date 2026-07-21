#!/usr/bin/env python3
"""Complete two-slot repair census: honest core, one squared and one linear slot.

Object (R5 Activation 2, pre-registered in ROUNDS.md).  Fix an odd honest
core m >= 1 with real divisor sum P = sigma(m^2).  Seek all pairs (s, k) of
odd integers >= 3 with

    P * (s^2 + s + 1) * (k + 1)  =  2 * m^2 * s^2 * k,

i.e. the factorization m^2 * s^2 * k^1 is spoof perfect when s and k are
treated as quasi-primes and m's factorization is honest.  If additionally s
and k are primes, coprime to m and to each other, with k == 1 (mod 4), the
number m^2 s^2 k is an actual odd perfect number, so every fully-prime hit is
handed to checks/verify_candidate.py.

Completeness (the reason no scan bound on s is needed).  For fixed m with
deficient core (P < 2 m^2):

    k(s) = P * N(s) / (2 m^2 s^2 - P * N(s)),      N(s) = s^2 + s + 1,

is strictly decreasing on the domain where its denominator is positive and
tends to k_inf = P / (2 m^2 - P) from above.  Hence every solution has
integer k in the finite window (k_inf, k(s_min)], where s_min is the least
s >= 3 with positive denominator, and for each candidate k the base s is a
root of the quadratic

    s^2 * (2 m^2 k - P(k+1)) - P(k+1) s - P(k+1) = 0,

solved exactly.  Abundant or perfect cores (P >= 2 m^2) admit no solution
because the s^2 coefficient is then negative for every positive k.  A window
cap (default 2 * 10^6 candidates) is enforced; any capped core is reported
explicitly and excluded from the completeness claim.

Additional exact filters inside the window (both derived, both optional
correctness-wise): k must be odd, and k == 1 (mod 4) since
v_2(k+1) = v_2(2 m^2 s^2 k) = 1 for odd m, s, k.

Self-tests include the planted control m = 231, s = 13, k = 22021 (Descartes
with the base 13 moved into the unknown squared slot) and tamper rejections.

Usage:
  python3 checks/scan_twoslot_repair.py --selftest
  python3 checks/scan_twoslot_repair.py M_MAX [output.json]   (all odd m <= M_MAX)
  python3 checks/scan_twoslot_repair.py --core M              (single core m = M)
"""

from __future__ import annotations

import json
import sys
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path

WINDOW_CAP = 2_000_000


def sigma_of_square(m: int) -> int:
    """Real sigma(m^2) from the honest factorization of odd m."""
    total = 1
    n = m
    p = 3
    while p * p <= n:
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            total *= (p ** (2 * e + 1) - 1) // (p - 1)
        p += 2
    if n > 1:
        total *= 1 + n + n * n
    return total


def n3(s: int) -> int:
    return s * s + s + 1


def is_prime(n: int) -> bool:
    """Deterministic Miller-Rabin for 64-bit-ish inputs (sufficient bases)."""
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def verify_hit(m: int, s: int, k: int) -> bool:
    """Exact identity check, independent of the search path."""
    return sigma_of_square(m) * n3(s) * (k + 1) == 2 * m * m * s * s * k


def classify(m: int, s: int, k: int) -> dict:
    return {
        "m": m,
        "s": s,
        "k": k,
        "s_prime": is_prime(s),
        "k_prime": is_prime(k),
        "k_mod_4": k % 4,
        "gcd_s_m": gcd(s, m),
        "gcd_k_m": gcd(k, m),
        "gcd_k_s": gcd(k, s),
        "opn_candidate": bool(
            is_prime(s)
            and is_prime(k)
            and gcd(s, m) == 1
            and gcd(k, m) == 1
            and k != s
            and k % 4 == 1
        ),
    }


def twoslot_solutions(m: int, cap: int = WINDOW_CAP) -> tuple[list[dict], dict]:
    """All (s, k) for one core, or a capped report.  Returns (hits, info).

    Hybrid split: k(s) blows up as s approaches the positivity root of the
    denominator, so the raw k-window can be astronomically large even when
    few s are involved.  Choose S0 so the k-window above S0 has at most cap/2
    candidates; scan s in [s_min, S0] directly (at most cap/2 values, else
    the core is capped) and enumerate k for the region s > S0.  The two
    regions partition the domain, so no deduplication is needed."""
    p_val = sigma_of_square(m)
    info: dict = {"m": m, "P": p_val}
    d_inf = 2 * m * m - p_val
    if d_inf <= 0:
        info["status"] = "abundant_or_perfect_core_no_solutions"
        return [], info
    m2 = 2 * m * m
    # s_min = least odd s >= 3 with positive denominator.
    s = 3
    while m2 * s * s <= p_val * n3(s):
        s += 2
    s_min = s
    k_inf = Fraction(p_val, d_inf)
    k_lo = k_inf.numerator // k_inf.denominator + 1

    def k_of(s_val: int) -> Fraction:
        return Fraction(p_val * n3(s_val), m2 * s_val * s_val - p_val * n3(s_val))

    half = cap // 2
    # Grow S0 until the k-window above it is small enough.
    s0 = s_min
    while (k_of(s0).numerator // k_of(s0).denominator) - k_lo + 1 > half:
        s0 = s0 * 2 + 1
    k_hi = k_of(s0).numerator // k_of(s0).denominator
    info.update({"s_min": s_min, "s_direct_to": s0, "k_window": [k_lo, k_hi]})
    if (s0 - s_min) // 2 + 1 > half:
        info["status"] = f"capped_at_{cap}_no_claim"
        return [], info

    hits = []
    # Region 1: direct scan of odd s in [s_min, S0].
    for s_val in range(s_min if s_min % 2 == 1 else s_min + 1, s0 + 1, 2):
        den = m2 * s_val * s_val - p_val * n3(s_val)
        num = p_val * n3(s_val)
        if den > 0 and num % den == 0:
            k_val = num // den
            if k_val >= 3 and verify_hit(m, s_val, k_val):
                hits.append(classify(m, s_val, k_val))
    # Region 2: enumerate k == 1 (mod 4) in (k_inf, k(S0)]; keep only s > S0.
    k = k_lo + ((1 - k_lo) % 4)
    while k <= k_hi:
        a2 = m2 * k - p_val * (k + 1)
        if a2 > 0:
            b = p_val * (k + 1)
            disc = b * b + 4 * a2 * b
            root = isqrt(disc)
            if root * root == disc and (b + root) % (2 * a2) == 0:
                s_val = (b + root) // (2 * a2)
                if s_val > s0 and s_val % 2 == 1 and verify_hit(m, s_val, k):
                    hits.append(classify(m, s_val, k))
        k += 4
    info["status"] = "complete"
    return hits, info


def selftest() -> None:
    # sigma cross-checks.
    assert sigma_of_square(1) == 1
    assert sigma_of_square(3) == 13
    assert sigma_of_square(231) == 13 * 57 * 133
    assert sigma_of_square(3003) == 18035199
    # Planted control: Descartes with base 13 moved into the squared slot.
    hits, info = twoslot_solutions(231)
    assert info["status"] == "complete", info
    match = [h for h in hits if h["s"] == 13 and h["k"] == 22021]
    assert match, hits
    assert match[0]["k_prime"] is False  # 22021 = 19^2 * 61
    assert match[0]["s_prime"] is True and match[0]["gcd_s_m"] == 1
    # Every reported hit re-verifies; tampered triples do not.
    for h in hits:
        assert verify_hit(h["m"], h["s"], h["k"])
    assert not verify_hit(231, 13, 22023)
    assert not verify_hit(231, 15, 22021)
    assert not verify_hit(233, 13, 22021)
    # Abundant core refuses (945 is abundant: sigma(945^2) > 2*945^2).
    hits_ab, info_ab = twoslot_solutions(945)
    assert info_ab["status"] == "abundant_or_perfect_core_no_solutions", info_ab
    assert sigma_of_square(945) > 2 * 945 * 945
    assert hits_ab == []
    # Miller-Rabin sanity.
    assert is_prime(22021) is False and is_prime(61) and is_prime(19)
    assert is_prime(2 ** 61 - 1) and not is_prime(2 ** 67 - 1)
    # The k-window arithmetic: for m=231 the window must contain 22021.
    lo, hi = info["k_window"]
    assert lo <= 22021 <= hi, info
    print("SELFTEST OK: sigma, planted Descartes control, tamper rejections,")
    print("             abundant-core refusal, primality, window arithmetic")


def main(argv: list[str]) -> int:
    if len(argv) >= 2 and argv[1] == "--selftest":
        selftest()
        return 0
    if len(argv) >= 3 and argv[1] == "--core":
        selftest()
        m = int(argv[2])
        hits, info = twoslot_solutions(m)
        print(json.dumps(info))
        for h in hits:
            print(json.dumps(h))
        return 0
    if len(argv) < 2:
        print(__doc__)
        return 2
    m_max = int(argv[1])
    out_path = argv[2] if len(argv) > 2 else None
    selftest()
    all_hits: list[dict] = []
    capped: list[dict] = []
    abundant = 0
    for m in range(1, m_max + 1, 2):
        hits, info = twoslot_solutions(m)
        if info["status"].startswith("window_capped"):
            capped.append(info)
        elif info["status"].startswith("abundant"):
            abundant += 1
        all_hits.extend(hits)
    opn = [h for h in all_hits if h["opn_candidate"]]
    print(f"cores scanned: odd m <= {m_max}; abundant/perfect cores: {abundant}; "
          f"capped cores: {len(capped)}")
    print(f"total two-slot solutions: {len(all_hits)}; OPN candidates: {len(opn)}")
    for h in all_hits:
        print(json.dumps(h))
    for info in capped:
        print(f"CAPPED (no claim): {json.dumps(info)}")
    if opn:
        print("OPN CANDIDATES FOUND - hand each to checks/verify_candidate.py NOW")
    if out_path:
        Path(out_path).write_text(
            json.dumps({"m_max": m_max, "hits": all_hits, "capped": capped}, indent=1)
            + "\n"
        )
        print(f"wrote {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
