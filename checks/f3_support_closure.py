#!/usr/bin/env python3
"""F3 certificate engine: complete-support closure.

Decides, by finite exact search, whether an odd perfect number can have
support EXACTLY a given finite set S of odd primes, and produces the
closure certificate (the exhausted finite case list) when it cannot.

Why this is decidable (the mathematical spine, all classical):

1. If N = prod_{t in S} t^{e_t} is perfect, then for every t and every
   divisor d > 1 of e_t + 1, Phi_d(t) divides sigma(N) = 2N, so every
   prime factor of Phi_d(t) lies in S ∪ {2}.
2. (Bang / Birkhoff–Vandiver) For odd t >= 3 and d >= 3, t^d - 1 has a
   primitive prime divisor r, i.e. ord_r(t) = d; hence r | Phi_d(t),
   r is odd, and d | r - 1.  The Zsygmondy exceptions ((2,1), (2,6),
   and d = 2 with t + 1 a power of two) do not arise for odd t and
   d >= 3.
3. Non-Euler exponents e are even, so e + 1 is odd.  Taking d = e + 1
   in (1)+(2): there must exist r in S with (e+1) | r - 1.  So
   e + 1 lies in M(S) = { odd m >= 1 : exists r in S with m | r - 1 },
   a FINITE set.  For the Euler slot, alpha + 1 = 2m' with m' odd
   (Euler's theorem), and taking d = 2m' (>= 6 when m' > 1, safe from
   exceptions) gives 2m' | r - 1 for some r in S; since r - 1 is even
   and m' odd, this is equivalent to m' in M(S).
4. Hence only finitely many exponent assignments are possible; each is
   checked exactly: every sigma(t^{e_t}) must be supported on S ∪ {2}
   (trial division; a nontrivial cofactor coprime to all cached primes
   certifies a prime factor outside S), and the valuation balance
   sum_slots v_q(sigma(t^{e_t})) = e_q + [q = 2] must hold for every q.

The special case M(S) = {1} (every r in S is a Fermat prime) kills S
with no search at all: no non-Euler exponent exists.  This is the purest
form of the Pomerance/Fermat-prime row.

Scope and honesty: for the sweep sizes used here (|S| <= 4, primes
<= 31) the nonexistence conclusions are massively subsumed by Nielsen's
omega(N) >= 10.  The value is the ENGINE — an exact, self-contained
decision procedure whose certificates need no external theorems beyond
Bang/Euler — and the kill-pattern statistics it produces.  All
arithmetic is exact; trial division and integer comparison only (no
primality testing of large cofactors is ever needed).
"""

import argparse
import json
import sys
from sympy import isprime, primerange

TRIAL_PRIMES = list(primerange(2, 32))  # sweep primes are <= 31


def sigma_pe(p: int, e: int) -> int:
    return (p ** (e + 1) - 1) // (p - 1)


def m_set(S) -> set:
    """M(S) = odd m >= 1 with m | r - 1 for some r in S (finite)."""
    out = {1}
    for r in S:
        n = r - 1
        for m in range(3, n + 1, 2):
            if n % m == 0:
                out.add(m)
    return out


from functools import lru_cache


@lru_cache(maxsize=None)
def sigma_vector_cached(t: int, e: int, extra: frozenset):
    return sigma_vector(t, e, extra)


def sigma_vector(t: int, e: int, extra=()):
    """(valuations over TRIAL_PRIMES ∪ extra, cofactor) of sigma(t^e),
    exact trial division; the cofactor is coprime to every divisor
    tried, so cofactor != 1 certifies a prime factor outside that set."""
    n = sigma_pe(t, e)
    vec = {}
    for q in sorted(set(TRIAL_PRIMES) | set(extra)):
        k = 0
        while n % q == 0:
            n //= q
            k += 1
        if k:
            vec[q] = k
    return vec, n


def check_assignment(slots):
    """slots: list of (t, e).  Returns (ok, reason).

    ok is True iff every sigma(t^e) is supported on S ∪ {2} and the
    valuation balance holds exactly (this is sigma(N) = 2N for the
    represented N).  Generic in the slot set: also correct for even
    perfect controls.
    """
    S = {t for t, _ in slots}
    inflow = {}
    for t, e in slots:
        vec, cof = sigma_vector_cached(t, e, frozenset(S - set(TRIAL_PRIMES)))
        if cof != 1:
            desc = str(cof) if cof < 10 ** 40 else f"~2^{cof.bit_length()}"
            return False, (f"sigma({t}^{e}) has prime factor outside "
                           f"trial set (cofactor {desc})")
        for q, k in vec.items():
            if q != 2 and q not in S:
                return False, f"sigma({t}^{e}) divisible by {q} not in S"
            inflow[q] = inflow.get(q, 0) + k
    demand = {2: 1}
    for t, e in slots:
        demand[t] = demand.get(t, 0) + e
    if inflow == demand:
        return True, "balanced"
    return False, f"imbalance inflow={inflow} demand={demand}"


def slot_admissible(t: int, e: int, S) -> bool:
    """True iff sigma(t^e) is supported on S ∪ {2} (exact trial
    division; cached per (t, e) over the base trial set)."""
    vec, cof = sigma_vector_cached(t, e, frozenset())
    for q in S:
        while cof % q == 0:
            cof //= q
    if cof != 1:
        return False
    return all(q == 2 or q in set(S) for q in vec)


def close_support(S, verbose=False):
    """Decide whether an OPN can have support exactly S (odd primes).

    Returns a dict: {"S": ..., "closed": bool, "reason": ...,
    "cases": n, "survivors": [...]}.  closed=True with empty survivors
    is a complete nonexistence certificate for this support.

    Exponent combinations are only enumerated over per-slot ADMISSIBLE
    exponents (sigma(t^e) supported on S ∪ {2} slot by slot); a slot
    with no admissible exponent closes the branch with no enumeration.
    This is sound because slot smoothness is a necessary condition
    independent of the other slots.
    """
    S = sorted(set(S))
    for t in S:
        assert t % 2 == 1 and isprime(t), f"S must be odd primes, got {t}"
    eulers = [s for s in S if s % 4 == 1]
    if not eulers:
        return {"S": S, "closed": True, "cases": 0, "survivors": [],
                "reason": "no-euler-candidate (Euler's theorem)"}
    M = m_set(S)
    non_euler_exps = sorted(m - 1 for m in M if m >= 3)
    if len(S) >= 2 and not non_euler_exps:
        return {"S": S, "closed": True, "cases": 0, "survivors": [],
                "reason": "empty-exponent-set (all of S Fermat primes; "
                          "Pomerance/Bang row)"}
    euler_exps = sorted(2 * m - 1 for m in M)
    adm_non = {t: [e for e in non_euler_exps if slot_admissible(t, e, S)]
               for t in S}
    adm_eu = {s: [a for a in euler_exps if slot_admissible(s, a, S)]
              for s in eulers}
    survivors, cases, sample = [], 0, None
    for s in eulers:
        others = [t for t in S if t != s]
        dead = next((t for t in others if not adm_non[t]), None)
        if dead is not None or not adm_eu[s]:
            if verbose and sample is None:
                what = f"slot {dead}" if dead is not None else f"euler {s}"
                sample = f"euler={s}: no admissible exponent for {what}"
            continue
        # odometer over per-slot admissible exponent choices
        idx = [0] * len(others)
        while True:
            for alpha in adm_eu[s]:
                slots = [(s, alpha)] + [
                    (t, adm_non[t][idx[i]]) for i, t in enumerate(others)]
                cases += 1
                ok, reason = check_assignment(slots)
                if ok:
                    survivors.append(slots)
                if verbose and sample is None:
                    sample = f"e.g. euler={s}^{alpha}: {reason}"
            i = 0
            while i < len(idx):
                idx[i] += 1
                if idx[i] < len(adm_non[others[i]]):
                    break
                idx[i] = 0
                i += 1
            else:
                break
            if not others:
                break
    return {"S": S, "closed": not survivors, "cases": cases,
            "survivors": survivors,
            "reason": "exhausted-finite-exponent-search"
                      + (f"; {sample}" if sample else "")}


def sweep(pmax: int, kmax: int, out_path=None):
    from itertools import combinations
    primes = [p for p in primerange(3, pmax + 1)]
    stats = {"no-euler-candidate": 0, "empty-exponent-set": 0,
             "exhausted": 0, "SURVIVOR": 0}
    results = []
    for k in range(2, kmax + 1):
        for S in combinations(primes, k):
            r = close_support(S)
            results.append(r)
            if r["survivors"]:
                stats["SURVIVOR"] += 1
                print("SURVIVOR (would be an OPN — check for bugs!):", r)
            elif r["reason"].startswith("no-euler"):
                stats["no-euler-candidate"] += 1
            elif r["reason"].startswith("empty-exponent"):
                stats["empty-exponent-set"] += 1
            else:
                stats["exhausted"] += 1
    total = sum(stats.values())
    print(f"sweep: primes <= {pmax}, 2 <= |S| <= {kmax}: {total} supports")
    for k, v in stats.items():
        print(f"  {k}: {v}")
    if out_path:
        with open(out_path, "w") as f:
            json.dump({"pmax": pmax, "kmax": kmax, "stats": stats,
                       "results": results}, f, indent=1, default=str)
        print(f"  written: {out_path}")
    return stats


# --------------------------------------------------------------- selftest


def selftest():
    failures = []

    def check(name, cond):
        if not cond:
            failures.append(name)

    # M(S) exact values
    check("M {3,5,13}", m_set([3, 5, 13]) == {1, 3})
    check("M {3,5,7}", m_set([3, 5, 7]) == {1, 3})
    check("M {5,17}", m_set([5, 17]) == {1})
    check("M {7,11}", m_set([7, 11]) == {1, 3, 5})

    # positive control: the generic balance checker accepts even perfects
    for k in (2, 3, 5, 7):
        ok, _ = check_assignment([(2, k - 1), (2 ** k - 1, 1)])
        check(f"even perfect k={k}", ok)
    # ...and rejects a tampered one
    ok, _ = check_assignment([(2, 3), (7, 1)])
    check("tampered even perfect rejected", not ok)

    # hand-verified closure of {3,5,13}: Euler=5, alpha=1 dies at
    # sigma(13^2) = 183 = 3*61 (61 outside); alpha=5 dies at
    # sigma(5^5) = 3906 = 2*3^2*7*31 (7,31 outside S)
    ok, reason = check_assignment([(5, 1), (3, 2), (13, 2)])
    check("135 a1 killed by 61", not ok and "61" in reason)
    ok, reason = check_assignment([(5, 5), (3, 2), (13, 2)])
    check("135 a5 killed by 7|31", not ok and ("7" in reason or "31" in reason))
    r = close_support([3, 5, 13])
    check("{3,5,13} closed", r["closed"] and not r["survivors"])

    # structure kills
    r = close_support([3, 7, 11, 19])
    check("no euler kill", r["closed"] and "no-euler" in r["reason"])
    r = close_support([5, 17])
    check("fermat kill", r["closed"] and "empty-exponent" in r["reason"])

    # known ground truth: no small support survives (any survivor would
    # contradict Nielsen's omega >= 10 — and be an odd perfect number)
    stats = None
    from itertools import combinations
    for k in (2, 3):
        for S in combinations([3, 5, 7, 11, 13], k):
            r = close_support(S)
            check(f"closed {S}", r["closed"])

    if failures:
        print("SELFTEST FAILURES:", failures)
        return 1
    print("SELFTEST OK: M-sets, even-perfect positive control, tamper, "
          "hand-verified {3,5,13} kill, structure kills, small ground truth")
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--support", type=str,
                    help="comma-separated odd primes, e.g. 3,5,13")
    ap.add_argument("--sweep", action="store_true")
    ap.add_argument("--pmax", type=int, default=31)
    ap.add_argument("--kmax", type=int, default=4)
    ap.add_argument("--out", type=str, default=None)
    args = ap.parse_args()
    if args.selftest:
        sys.exit(selftest())
    if args.support:
        S = [int(x) for x in args.support.split(",")]
        print(json.dumps(close_support(S, verbose=True), indent=2))
    elif args.sweep:
        sweep(args.pmax, args.kmax, args.out)
    else:
        ap.print_help()


if __name__ == "__main__":
    main()
