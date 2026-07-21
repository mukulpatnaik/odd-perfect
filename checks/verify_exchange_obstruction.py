#!/usr/bin/env python3
"""Emptiness of the 1->2 abundance-exchange surface, with bounded 1->3, 2->2 scans.

Motivation.  After R4, the only local move class not sign-obstructed for
growing a positive spoof skeleton is abundance-preserving exchange: replace
one squared base x^2 by new squared bases whose abundance factors
A(t) := (t^2+t+1)/t^2 = sigma-tilde_{-1}(t^2) multiply to A(x).  The 1->2
case is the surface A(x) = A(y)A(z).

THEOREM (1->2 exchange is empty; DERIVED, every step verified below).
There are no integers x, y, z >= 3 with x < y, x < z (equivalently: y, z
distinct from x is forced) and A(x) = A(y)A(z).

Derivation, in checkable steps:

  (S1) A is strictly decreasing on positive integers, and A(t) > 1.  In any
       solution A(y), A(z) < A(x), hence y, z > x; also y*z >= (x+1)^2, so
       w := yz/x (integer by S2) satisfies w >= x + 3.
  (S2) Clearing denominators, (x^2+x+1) y^2 z^2 = x^2 (y^2+y+1)(z^2+z+1).
       Since gcd(x, x^2+x+1) = 1, x^2 divides (yz)^2, so x | yz.
       Write yz = x w.
  (S3) Eisenstein-norm product identity (a polynomial identity in y, z):
       (y^2+y+1)(z^2+z+1) = (yz-1)^2 + (yz-1)(y+z+1) + (y+z+1)^2.
  (S4) Dividing S2 by x^2 and substituting S3 with A := xw - 1,
       s := y + z + 1 gives  s^2 + (xw-1) s - [w^2(x+1) + 2xw - 1] = 0,
       so s is an integer root and the discriminant
       D(x, w) := (xw-1)^2 + 4[w^2(x+1) + 2xw - 1] = w^2 (x+2)^2 + 6xw - 3
       must be a perfect square.
  (S5) Squeeze.  With T := w(x+2) and j a nonnegative integer,
       D - (T+j)^2 = 2w[3x - j(x+2)] - (3 + j^2).  For x = 3, 4 this is
       positive at j = 1 (8w-4, resp. 12w-4) and negative at j = 2
       (-2w-7, resp. -7); for x >= 5 it is positive at j = 2
       (2w(x-4) - 7 >= 2(x+3)(x-4) - 7 > 0 using w >= x+3) and negative at
       j = 3 (-12w - 12).  In every case D lies strictly between two
       consecutive squares, so D is not a perfect square.  Contradiction.

Scope.  The theorem is unconditional over integers >= 3 (oddness and
coprimality are not needed), so no spoof skeleton of any kind can split one
squared base into two while preserving its abundance factor.  Combined with
the R4 raise-or-keep obstruction, every local move on a single squared base
that adjoins at most two squared bases is now closed.  The 1->3 and
nontrivial 2->2 surfaces are only scanned to the stated bounds here and
remain UNVERIFIED beyond them.

The checker verifies each derivation step exactly (polynomial identities on
grids exceeding their degrees, inequalities over ranges plus their linear-in-w
form), runs an independent brute-force scan, and validates the scanning
machinery on a control surface with known solutions.

Usage:
  python3 checks/verify_exchange_obstruction.py [--deep]
"""

from __future__ import annotations

import sys
from fractions import Fraction
from math import gcd, isqrt


def A(t: int) -> Fraction:
    return Fraction(t * t + t + 1, t * t)


def n3(t: int) -> int:
    return t * t + t + 1


def solve_last(c: Fraction) -> int | None:
    """Positive integer t with A(t) = c, else None."""
    if c <= 1:
        return None
    u, v = c.numerator, c.denominator
    lead = u - v
    disc = v * v + 4 * v * lead
    root = isqrt(disc)
    if root * root != disc or (v + root) % (2 * lead) != 0:
        return None
    t = (v + root) // (2 * lead)
    return t if t > 0 and A(t) == c else None


def scan_1to2(x_max: int) -> list[tuple[int, int, int]]:
    """All (x, y, z), 3 <= x < y <= z, A(x) = A(y)A(z), via exact last-slot solve."""
    hits = []
    for x in range(3, x_max + 1):
        y = x + 1
        # y <= z forces A(y)^2 >= A(x).
        while A(y) ** 2 >= A(x):
            z = solve_last(A(x) / A(y))
            if z is not None and z >= y:
                hits.append((x, y, z))
            y += 1
    return hits


def brute_1to2(bound: int) -> list[tuple[int, int, int]]:
    """Independent triple-loop scan with pure integer arithmetic."""
    hits = []
    for x in range(3, bound + 1):
        for y in range(x + 1, bound + 1):
            for z in range(y, bound + 1):
                if n3(x) * y * y * z * z == x * x * n3(y) * n3(z):
                    hits.append((x, y, z))
    return hits


def scan_control_surface(bound: int) -> list[tuple[int, int, int]]:
    """Control: A'(t) = (t+1)/t, where A'(x) = A'(y)A'(z) HAS solutions
    (e.g. (2,3,8) and (2,4,5)); proves the scan shape can find hits."""
    hits = []
    for x in range(2, bound + 1):
        for y in range(x + 1, 4 * x + 3):
            # (1+1/z) = c  =>  z = 1/(c-1)
            c = Fraction((x + 1) * y, x * (y + 1))
            if c <= 1:
                continue
            z = 1 / (c - 1)
            if z.denominator == 1 and z >= y:
                hits.append((x, y, int(z)))
    return hits


def scan_1to3(x_max: int) -> list[tuple[int, int, int, int]]:
    """All (x, y, z, u), 3 <= x < y <= z <= u, A(x) = A(y)A(z)A(u)."""
    hits = []
    for x in range(3, x_max + 1):
        y = x + 1
        while A(y) ** 3 >= A(x):
            cy = A(x) / A(y)
            z = y
            while A(z) ** 2 >= cy:
                u = solve_last(cy / A(z))
                if u is not None and u >= z:
                    hits.append((x, y, z, u))
                z += 1
            y += 1
    return hits


def scan_2to2(x1_max: int, x2_max: int) -> list[tuple[int, int, int, int]]:
    """Nontrivial (x1, x2, y, z): A(x1)A(x2) = A(y)A(z), with x1 = min of all
    four, x1 < x2 <= x2_max, x1 < y <= z, {x1,x2} != {y,z}.  For fixed
    (x1, x2), y is complete (A(y)^2 >= target bounds it) and z is solved
    exactly, so the only box truncation is (x1_max, x2_max): no finite x2
    bound exists for fixed x1, and any claim must state the box."""
    hits = []
    for x1 in range(3, x1_max + 1):
        for x2 in range(x1 + 1, x2_max + 1):
            target = A(x1) * A(x2)
            y = x1 + 1
            while A(y) ** 2 >= target:
                if A(y) < target:
                    z = solve_last(target / A(y))
                    if z is not None and z >= y and {x1, x2} != {y, z}:
                        hits.append((x1, x2, y, z))
                y += 1
    return hits


def main(argv: list[str]) -> int:
    deep = "--deep" in argv
    failures: list[str] = []

    def check(cond: bool, label: str) -> None:
        if not cond:
            failures.append(label)

    # S1: A strictly decreasing, > 1; and w >= x+3 given y,z >= x+1, x | yz.
    check(all(A(t) > A(t + 1) > 1 for t in range(1, 2000)), "S1 monotone")
    for x in range(3, 60):
        check((x + 1) ** 2 > x * (x + 2), "S1 yz lower bound")  # (x+1)^2/x > x+2
    # S2: gcd(x, x^2+x+1) = 1 (since x^2+x+1 = x(x+1) + 1).
    check(all(gcd(x, n3(x)) == 1 for x in range(1, 5000)), "S2 gcd")
    check(all(n3(x) - x * (x + 1) == 1 for x in range(1, 5000)), "S2 identity")
    # S3: norm-product identity; bidegree (2,2), verified on an 8x8 grid.
    for y in range(2, 10):
        for z in range(2, 10):
            lhs = n3(y) * n3(z)
            a, s = y * z - 1, y + z + 1
            check(lhs == a * a + a * s + s * s, f"S3 grid {y},{z}")
    # S4: discriminant formula, degree <= 2 in each of (x, w), 6x6 grid;
    # and the s-quadratic reproduces the surface on actual (x,y,z) triples.
    for x in range(2, 8):
        for w in range(2, 8):
            d = (x * w - 1) ** 2 + 4 * (w * w * (x + 1) + 2 * x * w - 1)
            check(d == w * w * (x + 2) ** 2 + 6 * x * w - 3, f"S4 grid {x},{w}")
    for x in range(3, 40):
        for y in range(x + 1, 3 * x + 3):
            for z in range(y, 3 * x + 3):
                if (y * z) % x != 0:
                    continue
                w = y * z // x
                s = y + z + 1
                on_surface = n3(x) * y * y * z * z == x * x * n3(y) * n3(z)
                s_quadratic_zero = (
                    s * s + (x * w - 1) * s - (w * w * (x + 1) + 2 * x * w - 1) == 0
                )
                check(on_surface == s_quadratic_zero, f"S4 equiv {x},{y},{z}")
    # S5: the j-expansion identity and the squeeze, over ranges plus the
    # linear-in-w sign structure.
    for x in range(3, 80):
        for w in range(x + 3, x + 200):
            t_val = w * (x + 2)
            d = w * w * (x + 2) ** 2 + 6 * x * w - 3
            for j in range(0, 5):
                check(
                    d - (t_val + j) ** 2 == 2 * w * (3 * x - j * (x + 2)) - (3 + j * j),
                    f"S5 j-identity x={x} w={w} j={j}",
                )
            if x in (3, 4):
                lo, hi = 1, 2
            else:
                lo, hi = 2, 3
            check(
                (t_val + lo) ** 2 < d < (t_val + hi) ** 2,
                f"S5 squeeze x={x} w={w}",
            )
            check(isqrt(d) ** 2 != d, f"S5 nonsquare x={x} w={w}")
    # Linear coefficients: positivity/negativity for all w >= x+3 follows from
    # linearity in w; check the coefficient signs symbolically.
    for x in range(3, 10_000):
        if x in (3, 4):
            check(2 * (3 * x - (x + 2)) > 0, f"S5 lo-coefficient x={x}")
            # j=2 expression 2w(x-4) - 7: w-coefficient <= 0 and constant < 0.
            check(x - 4 <= 0, f"S5 hi-sign x={x}")
        else:
            # j=2 expression 2w(x-4)-7 at the minimal w = x+3 (increasing in w).
            check(2 * (x + 3) * (x - 4) - 7 > 0, f"S5 lo x={x}")
            check(3 * x - 3 * (x + 2) < 0, f"S5 hi x={x}")

    # Theorem cross-checks: the exact scanner and the independent brute force
    # both find nothing; the control surface scanner finds known solutions.
    x_max = 3000 if deep else 600
    check(scan_1to2(x_max) == [], "1->2 scan empty")
    check(brute_1to2(120 if not deep else 250) == [], "1->2 brute force empty")
    control = scan_control_surface(30)
    check((2, 3, 8) in control and (2, 4, 5) in control, "control surface hits found")

    # Bounded scans of the wider surfaces (claims are bounded only).
    x1to3 = 120 if not deep else 300
    b1, b2 = (60, 800) if not deep else (150, 2000)
    hits_1to3 = scan_1to3(x1to3)
    hits_2to2 = scan_2to2(b1, b2)
    check(hits_1to3 == [], f"1->3 bounded scan: {hits_1to3[:5]}")
    check(hits_2to2 == [], f"2->2 bounded scan: {hits_2to2[:5]}")
    # Control for the 2->2 machinery: the trivial identity {x1,x2} = {y,z}
    # must be reachable by the same solve path (and is excluded from hits).
    check(
        solve_last(A(3) * A(7) / A(7)) == 3 and solve_last(A(5) * A(9) / A(9)) == 5,
        "2->2 trivial-identity control",
    )

    if failures:
        for label in failures[:20]:
            print(f"FAIL: {label}")
        return 1
    print("CHECKED: every derivation step S1-S5 verified exactly")
    print("CHECKED: 1->2 exact scan and independent brute force both empty;")
    print("         control surface with known solutions is found by the scanner")
    print("DERIVED: THEOREM - A(x) = A(y)A(z) has no integer solutions with")
    print("         3 <= x < y <= z; the 1->2 abundance exchange is empty")
    print(f"CHECKED: 1->3 surface empty for x <= {x1to3} (y,z,u unbounded);")
    print(f"         nontrivial 2->2 surface empty on the box x1 <= {b1}, x2 <= {b2}")
    print("UNVERIFIED: 1->3 beyond x bound; 2->2 beyond its box (note: no finite")
    print("            x2 bound exists for fixed x1, so 2->2 needs its own theorem)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
