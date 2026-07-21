#!/usr/bin/env python3
"""Sign obstruction for positive growth moves on spoof perfect factorizations.

Setting (BYU 2022 formalism, Definition 1.1).  A factorization is a formal
product n = prod x_i^{a_i} with integer bases; sigma-tilde multiplies the
formal geometric sums sigma_a(x) := 1 + x + ... + x^a, and the factorization
is spoof perfect when sigma-tilde(n) = 2n.  Write st1(x, b) for the abundance
factor sigma_b(x) / x^b of one pair.

DERIVED (verified exactly below).  Let F = A * x^a be spoof perfect with
sigma-tilde(A) != 0 and x a positive integer, x >= 2.  Consider the local
growth move that raises the exponent of x by s >= 0 and adjoins finitely many
new pairs (y_j, b_j).  Substituting sigma-tilde(A) = 2 A x^a / sigma_a(x)
into the identity for the new factorization leaves the exact requirement

    prod_j st1(y_j, b_j) = x^s sigma_a(x) / sigma_{a+s}(x).

The polynomial identity

    x^s sigma_a(x) - sigma_{a+s}(x) = -sigma_{s-1}(x)        (s >= 1)

shows the right side equals 1 - sigma_{s-1}(x)/sigma_{a+s}(x), which is < 1
for s >= 1 and = 1 for s = 0.  Every adjoined pair with positive base y >= 1
has st1(y, b) > 1.  Hence:

  (O1) no identity-preserving move that raises (s >= 1) or keeps (s = 0) the
       exponent of a positive base can adjoin only positive bases — the
       required adjoined abundance is <= 1 but any nonempty positive adjoin
       gives > 1, and the empty adjoin needs exactly 1, forcing s = 0 (the
       identity move);
  (O2) the unique single-adjoin exponent-one solution is
       y = -sigma_{a+s}(x) / sigma_{s-1}(x), negative for every positive x;
       for s = 1 this is y = -sigma_{a+1}(x), exactly the base-expansion
       identity (6.1) of the BYU paper (J. Number Theory 234 (2022), 31-47),
       whose published examples this script reproduces.

Consequence for the Euler exponent-one quotient branch (ANGLES.md section 1):
no local exponent-raising move can generate an infinite positive family from
Descartes's factorization; every such move exits the positive class through a
forced negative base.  Moves that LOWER an exponent require adjoined
abundance sigma_a(x) / (x^s sigma_{a-s}(x)) > 1 and are not sign-obstructed;
that residual class is recorded as UNVERIFIED in ROUNDS.md, not here.

Scope.  The obstruction is about one raised-or-kept base and arbitrarily many
adjoins.  It does not treat moves that simultaneously change several existing
exponents, nor base replacements; those are open.

Usage:
  python3 checks/verify_growth_obstruction.py
"""

from __future__ import annotations

import sys
from fractions import Fraction


def sigma_geo(x: int, a: int) -> int:
    """sigma_a(x) = 1 + x + ... + x^a, exactly; sigma_{-1} = 0."""
    return sum(x ** j for j in range(a + 1))


def st1(x: int, b: int) -> Fraction:
    """Abundance factor sigma-tilde_{-1}(x^b) = sigma_b(x) / x^b."""
    return Fraction(sigma_geo(x, b), x ** b)


def sigma_tilde(pairs: list[tuple[int, int]]) -> int:
    out = 1
    for x, b in pairs:
        out *= sigma_geo(x, b)
    return out


def value(pairs: list[tuple[int, int]]) -> int:
    out = 1
    for x, b in pairs:
        out *= x ** b
    return out


def is_spoof_perfect(pairs: list[tuple[int, int]]) -> bool:
    return sigma_tilde(pairs) == 2 * value(pairs)


def raise_and_adjoin(
    pairs: list[tuple[int, int]], slot: int, s: int
) -> tuple[list[tuple[int, int]], Fraction]:
    """Raise pairs[slot] exponent by s; return new pairs (without adjoin) and
    the exact abundance the adjoined pairs must supply."""
    x, a = pairs[slot]
    required = Fraction(x ** s * sigma_geo(x, a), sigma_geo(x, a + s))
    new_pairs = pairs[:slot] + [(x, a + s)] + pairs[slot + 1 :]
    return new_pairs, required


DESCARTES = [(3, 2), (7, 2), (11, 2), (13, 2), (22021, 1)]


def main() -> int:
    failures: list[str] = []

    def check(cond: bool, label: str) -> None:
        if not cond:
            failures.append(label)

    # 1. Polynomial identity x^s sigma_a(x) - sigma_{a+s}(x) = -sigma_{s-1}(x).
    #    For fixed (a, s) both sides are polynomials in x of degree <= a+s;
    #    agreement at a+s+1 distinct points proves the identity for that (a, s).
    for a in range(0, 13):
        for s in range(1, 13):
            points = range(2, 2 + a + s + 1)
            check(
                all(
                    x ** s * sigma_geo(x, a) - sigma_geo(x, a + s) == -sigma_geo(x, s - 1)
                    for x in points
                ),
                f"polynomial identity a={a} s={s}",
            )

    # 2. Obstruction O1: required adjoined abundance is < 1 for s >= 1 and
    #    = 1 for s = 0, while every positive pair has st1 > 1.
    for x in range(2, 201):
        for a in range(1, 8):
            for s in range(0, 7):
                required = Fraction(x ** s * sigma_geo(x, a), sigma_geo(x, a + s))
                if s == 0:
                    check(required == 1, f"s=0 required abundance x={x} a={a}")
                else:
                    check(required < 1, f"required abundance < 1 x={x} a={a} s={s}")
    for y in range(1, 60):
        for b in range(1, 6):
            check(st1(y, b) > 1, f"positive adjoin factor > 1 y={y} b={b}")

    # 3. Obstruction O2: the unique single-adjoin exponent-one base is
    #    y = -sigma_{a+s}(x)/sigma_{s-1}(x) < 0.  Verify the closed form
    #    against direct solution of st1(y,1) = required, and its sign.
    for x in range(2, 101):
        for a in range(1, 6):
            for s in range(1, 5):
                required = Fraction(x ** s * sigma_geo(x, a), sigma_geo(x, a + s))
                # st1(y,1) = (1+y)/y = required  =>  y = 1/(required - 1).
                y = 1 / (required - 1)
                check(
                    y == Fraction(-sigma_geo(x, a + s), sigma_geo(x, s - 1)),
                    f"closed form y x={x} a={a} s={s}",
                )
                check(y < 0, f"forced adjoin negative x={x} a={a} s={s}")

    # 4. BYU equation (6.1) reproduction on published examples.
    #    (a) Descartes 3^2 7^2 11^2 13^2 22021^1 is spoof perfect; the move
    #        s=1 on the Eulerian factor adjoins y = -sigma_2(22021) =
    #        -484946463 (the printed modified example) and stays spoof perfect.
    check(is_spoof_perfect(DESCARTES), "Descartes regression")
    moved, required = raise_and_adjoin(DESCARTES, 4, 1)
    y = 1 / (required - 1)
    check(y == -sigma_geo(22021, 2) == -484946463, "Descartes 6.1 adjoined base")
    check(y.denominator == 1, "Descartes 6.1 base integral")
    check(is_spoof_perfect(moved + [(int(y), 1)]), "Descartes 6.1 result spoof perfect")

    # (b) the paper's seed family 1^1 -> 1^2 (-3)^1 -> 1^2 (-3)^2 (-7)^1
    #     -> 1^2 (-3)^2 (-7)^2 (-43)^1 -> ... (-1807)^1.
    family = [(1, 1)]
    for expected in (-3, -7, -43, -1807):
        check(is_spoof_perfect(family), f"family member before {expected}")
        moved, required = raise_and_adjoin(family, len(family) - 1, 1)
        y = 1 / (required - 1)
        check(y == expected, f"family adjoined base {expected}")
        family = moved + [(int(y), 1)]
    check(is_spoof_perfect(family), "family member after -1807")

    # (c) s=2 move on Descartes: exponent 1 -> 3 forces y = -(1 + 22021^2),
    #     integral because sigma_1(x) | sigma_3(x), and stays spoof perfect.
    moved, required = raise_and_adjoin(DESCARTES, 4, 2)
    y = 1 / (required - 1)
    check(y == -(1 + 22021 ** 2), "s=2 adjoined base")
    check(is_spoof_perfect(moved + [(int(y), 1)]), "s=2 result spoof perfect")

    # 5. Negative tests: wrong-sign and off-by-two adjoins must break the
    #    identity; a two-pair positive adjoin cannot meet the requirement.
    moved, required = raise_and_adjoin(DESCARTES, 4, 1)
    check(
        not is_spoof_perfect(moved + [(484946463, 1)]),
        "positive-sign adjoin rejected",
    )
    check(
        not is_spoof_perfect(moved + [(-484946461, 1)]),
        "off-by-two adjoin rejected",
    )
    check(
        all(
            st1(y1, 2) * st1(y2, 2) != required
            for y1 in range(3, 40, 2)
            for y2 in range(3, 40, 2)
        ),
        "no small positive two-adjoin meets the requirement",
    )

    if failures:
        for label in failures:
            print(f"FAIL: {label}")
        return 1
    print("CHECKED: polynomial identity x^s*sigma_a - sigma_{a+s} = -sigma_{s-1}")
    print("CHECKED: raise-or-keep moves need adjoined abundance <= 1; positive")
    print("         adjoins give > 1 (obstruction O1, tested ranges)")
    print("CHECKED: unique one-adjoin exponent-one base equals")
    print("         -sigma_{a+s}(x)/sigma_{s-1}(x) and is negative (O2)")
    print("CHECKED: BYU (6.1) reproduced: Descartes -> ...22021^2*(-484946463)^1")
    print("         and the 1^1 seed family through (-1807)^1, all exact")
    print("DERIVED: no local exponent-raising move preserves the positive")
    print("         one-slot class; exit is always through a negative base")
    print("UNVERIFIED: exponent-lowering/base-replacement moves (not obstructed")
    print("            by sign; recorded as an open lead in ROUNDS.md)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
