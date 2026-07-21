#!/usr/bin/env python3
"""Complete enumeration of positive pairwise-coprime one-slot spoof classes.

Class S_r (this repository's definition; all conditions checked exactly):
tuples (x_1 < ... < x_r; k) of integers with every x_i odd and >= 3, the x_i
pairwise coprime, k odd and >= 3 and coprime to every x_i, satisfying the
spoof identity in the BYU sigma-tilde formalism with exponent 2 on every base
and exponent 1 on the slot:

    prod_i (1 + x_i + x_i^2) * (k + 1)  =  2 * (prod_i x_i)^2 * k.

Descartes's factorization (3,7,11,13; 22021) lies in S_4.  Base 1 is
excluded: sigma-tilde_{-1}(1^2) = 3 alone exceeds the target 2 in a positive
factorization, and k = 1 is the trivial 1^1 spoof.

Completeness argument (implemented below, exact rational arithmetic only).
At a search node with chosen prefix x_1 < ... < x_j, abundance product Q,
and t = r - j bases remaining, the residual requirement is

    prod_{i>j} A(x_i) * (1 + 1/k) = c := 2/Q,    A(x) := (x^2+x+1)/x^2.

All t+1 residual factors exceed 1, and they are at most A(x_{j+1}) and 4/3
respectively, so any solution satisfies max-factor >= c^(1/(t+1)).  The two
exhaustive branches are:
  (alpha) A(x_{j+1})^(t+1) >= c: finitely many next bases (A decreasing);
  (beta)  (1+1/k)^(t+1) >= c: finitely many slot values; k becomes fixed and
          the residual pure-base equation prod A(x_i) = c' := c*k/(k+1) > 1
          bounds each successive smallest base by A(x)^t >= c', with the
          final base solved exactly from the quadratic
          (u-v)x^2 - vx - v = 0 for c'' = u/v in lowest terms.
Both branches are searched; duplicates are removed.  Every emitted tuple is
re-verified against the definition, and every integral slot value that fails
a class condition is logged with its exact rejection reason.

Cross-checks in --selftest:
  - S_1 is empty: k = (x^2+x+1)/(x^2-x-1) >= 3 forces x <= 2 (hand proof in
    ROUNDS.md), and a direct scan agrees;
  - S_2 restricted to x_2 <= 400 by direct double-loop agrees with the
    algorithm (both empty);
  - a synthetic target with a planted solution is recovered exactly;
  - Descartes is recovered at r = 4 and every hit re-verifies.

Published context (SOURCED in CONSTRAINTS.md): Dittmer (2014) proved the
only positive odd spoofs with fewer than seven quasi-prime factors are 1^1
and Descartes; BYU (2022) Prop 4.2 bounds positive odd spoof factorizations
at any fixed number of bases.  For r <= 5 (at most six factors) this class
enumeration must therefore find only Descartes; r = 6 (seven factors) is
outside Dittmer's completed range.

Usage:
  python3 checks/enumerate_oneslot_spoofs.py --selftest
  python3 checks/enumerate_oneslot_spoofs.py R [output.json]
"""

from __future__ import annotations

import json
import sys
import time
from fractions import Fraction
from math import gcd, isqrt


TARGET = Fraction(2)


def abundance(x: int) -> Fraction:
    return Fraction(x * x + x + 1, x * x)


def verify_member(bases: tuple[int, ...], k: int, target: Fraction = TARGET) -> bool:
    """Exact check of every class condition, independent of the search."""
    if any(x < 3 or x % 2 == 0 for x in bases) or k < 3 or k % 2 == 0:
        return False
    if list(bases) != sorted(set(bases)):
        return False
    for i, x in enumerate(bases):
        for y in bases[i + 1 :]:
            if gcd(x, y) != 1:
                return False
        if gcd(x, k) != 1:
            return False
    sigma_product = 1
    for x in bases:
        sigma_product *= 1 + x + x * x
    n = 1
    for x in bases:
        n *= x * x
    return Fraction(sigma_product * (k + 1), n * k) == target


def slot_from_residual(c: Fraction) -> Fraction | None:
    """Solve (1+1/k) = c; return exact k or None."""
    if c <= 1:
        return None
    return 1 / (c - 1)


def solve_last_base(c: Fraction) -> int | None:
    """Solve A(x) = c exactly for a positive integer x, else None."""
    if c <= 1:
        return None
    u, v = c.numerator, c.denominator
    lead = u - v
    disc = v * v + 4 * v * lead
    root = isqrt(disc)
    if root * root != disc:
        return None
    if (v + root) % (2 * lead) != 0:
        return None
    x = (v + root) // (2 * lead)
    return x if x > 0 and abundance(x) == c else None


def enumerate_oneslot(
    r: int, target: Fraction = TARGET
) -> tuple[set[tuple[tuple[int, ...], int]], dict]:
    hits: set[tuple[tuple[int, ...], int]] = set()
    rejections: list[dict] = []
    stats = {"nodes": 0, "alpha_edges": 0, "beta_k_values": 0, "quadratic_solves": 0}

    def admissible(x: int, prefix: tuple[int, ...], k: int | None) -> bool:
        if any(gcd(x, p) != 1 for p in prefix):
            return False
        return k is None or gcd(x, k) == 1

    def consider_slot(prefix: tuple[int, ...], c: Fraction) -> None:
        k = slot_from_residual(c)
        if k is None or k.denominator != 1:
            return
        k_int = int(k)
        reason = None
        if k_int < 3:
            reason = "k below 3 (trivial slot)"
        elif k_int % 2 == 0:
            reason = "k even"
        elif any(gcd(k_int, p) != 1 for p in prefix):
            reason = "k shares a factor with a base"
        if reason:
            rejections.append({"bases": list(prefix), "k": k_int, "reason": reason})
            return
        assert verify_member(prefix, k_int, target), (prefix, k_int)
        hits.add((prefix, k_int))

    def bases_only(prefix: tuple[int, ...], c: Fraction, t: int, k: int) -> None:
        """k already fixed; place t more bases with residual product c."""
        stats["nodes"] += 1
        if c <= 1:
            return
        low = prefix[-1] + 2 if prefix else 3
        if t == 1:
            stats["quadratic_solves"] += 1
            x = solve_last_base(c)
            if x is not None and x >= low and x % 2 == 1 and admissible(x, prefix, k):
                full = prefix + (x,)
                reason = None
                if k < 3:
                    reason = "k below 3 (trivial slot)"
                elif k % 2 == 0:
                    reason = "k even"
                if reason:
                    rejections.append({"bases": list(full), "k": k, "reason": reason})
                    return
                assert verify_member(full, k, target), (full, k)
                hits.add((full, k))
            return
        x = low
        while abundance(x) ** t >= c:
            if admissible(x, prefix, k):
                bases_only(prefix + (x,), c / abundance(x), t - 1, k)
            x += 2

    def search(prefix: tuple[int, ...], q: Fraction, t: int) -> None:
        """k not yet fixed; t bases remaining."""
        stats["nodes"] += 1
        c = target / q
        if c <= 1:
            return
        if t == 0:
            consider_slot(prefix, c)
            return
        # (alpha) the next base carries the maximal residual factor.
        x = prefix[-1] + 2 if prefix else 3
        while abundance(x) ** (t + 1) >= c:
            if admissible(x, prefix, None):
                stats["alpha_edges"] += 1
                search(prefix + (x,), q * abundance(x), t - 1)
            x += 2
        # (beta) the slot carries the maximal residual factor.
        k = 3
        while Fraction(k + 1, k) ** (t + 1) >= c:
            slot_factor = Fraction(k + 1, k)
            if slot_factor < c and all(gcd(k, p) == 1 for p in prefix):
                stats["beta_k_values"] += 1
                bases_only(prefix, c / slot_factor, t, k)
            k += 2

    search((), Fraction(1), r)
    stats["rejections"] = rejections
    return hits, stats


def brute_force_s2(limit: int) -> set[tuple[tuple[int, ...], int]]:
    """Independent direct scan of S_2 with x_2 <= limit."""
    found = set()
    for x1 in range(3, limit + 1, 2):
        for x2 in range(x1 + 2, limit + 1, 2):
            if gcd(x1, x2) != 1:
                continue
            q = abundance(x1) * abundance(x2)
            k = slot_from_residual(TARGET / q)
            if k is None or k.denominator != 1:
                continue
            k_int = int(k)
            if verify_member((x1, x2), k_int):
                found.add(((x1, x2), k_int))
    return found


def selftest() -> None:
    # S_1 empty: hand derivation k = (x^2+x+1)/(x^2-x-1), k >= 3 forces
    # 2x^2 - 4x - 4 <= 0, impossible for odd x >= 3; direct scan agrees.
    for x in range(3, 20_000, 2):
        num, den = x * x + x + 1, x * x - x - 1
        assert den <= 0 or num < 3 * den, x
    hits, _ = enumerate_oneslot(1)
    assert hits == set(), hits
    # S_2 cross-check against the independent double-loop (both empty).
    hits, _ = enumerate_oneslot(2)
    boxed = {h for h in hits if h[0][-1] <= 400}
    assert boxed == brute_force_s2(400), (boxed,)
    assert hits == set(), hits
    # Planted synthetic target: A(3) * (1 + 1/5) = 26/15 has the unique S_1
    # solution (3,), k=5 for that target.
    planted, _ = enumerate_oneslot(1, target=abundance(3) * Fraction(6, 5))
    assert planted == {((3,), 5)}, planted
    # A perturbed target must not return the planted solution.
    perturbed, _ = enumerate_oneslot(1, target=abundance(3) * Fraction(6, 5) + Fraction(1, 10**6))
    assert ((3,), 5) not in perturbed
    # Descartes is recovered at r=4 and verifies.
    hits, _ = enumerate_oneslot(4)
    assert ((3, 7, 11, 13), 22021) in hits, hits
    for bases, k in hits:
        assert verify_member(bases, k), (bases, k)
    # The membership checker rejects tampered forms of Descartes.
    assert not verify_member((3, 7, 11, 13), 22023)
    assert not verify_member((3, 7, 11, 15), 22021)
    assert not verify_member((3, 7, 11), 22021)
    assert not verify_member((3, 7, 11, 13, 22021), 1)
    print("SELFTEST OK: S_1 hand proof, S_2 cross-check, planted target,")
    print("             Descartes recovery, and negative tests passed")


def main(argv: list[str]) -> int:
    if len(argv) >= 2 and argv[1] == "--selftest":
        selftest()
        return 0
    if len(argv) < 2:
        print(__doc__)
        return 2
    r_max = int(argv[1])
    out_path = argv[2] if len(argv) > 2 else None
    selftest()
    report = {}
    for r in range(1, r_max + 1):
        start = time.time()
        hits, stats = enumerate_oneslot(r)
        elapsed = round(time.time() - start, 2)
        for bases, k in hits:
            assert verify_member(bases, k), (bases, k)
        report[str(r)] = {
            "hits": sorted([list(b), k] for b, k in hits),
            "nodes": stats["nodes"],
            "alpha_edges": stats["alpha_edges"],
            "beta_k_values": stats["beta_k_values"],
            "quadratic_solves": stats["quadratic_solves"],
            "integral_slot_rejections": stats["rejections"],
            "seconds": elapsed,
        }
        print(
            f"r={r}: {len(hits)} member(s), {stats['nodes']} nodes, "
            f"{len(stats['rejections'])} integral-slot rejections, {elapsed}s"
        )
        for bases, k in sorted(hits):
            print(f"  S_{r} member: bases={bases} k={k}")
        for rej in stats["rejections"]:
            print(f"  rejected integral slot: {rej}")
    if out_path:
        Path = __import__("pathlib").Path
        Path(out_path).write_text(json.dumps(report, indent=1) + "\n")
        print(f"wrote {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
