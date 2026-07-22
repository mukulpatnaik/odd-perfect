#!/usr/bin/env python3
"""F3 certificate engine, second rung: bounded-omega closure.

Attempts to prove, by exact branch-and-close, that no odd perfect number
has exactly k distinct prime factors.  The branch tree enumerates the
support in increasing order; every node is handled by one of four exact
rules, and any branch none of them can handle is reported as STUCK
rather than silently dropped.  A completed run with zero stuck branches
and zero survivors is a machine theorem "omega(N) != k".

Rules (all comparisons in exact rational arithmetic, Fractions):

- EXCESS: with known primes K, every non-Euler slot contributes at least
  h(p^2) = sigma(p^2)/p^2 and the (at most one) Euler slot at least
  h(p) = (p+1)/p; unknown primes contribute > 1.  The sound floor takes
  min over Euler scenarios (some p = 1 mod 4 in K, or an unknown Euler
  when slots remain).  Floor > 2 kills the branch, since h(N) = 2.
- DEFICIENCY: every slot contributes h(p^e) < p/(p-1).  With m unknown
  primes, all larger than max(K), the cap uses the m smallest such
  primes.  Cap < 2 kills the branch, and monotonicity of the cap in the
  next prime bounds its candidate range, keeping the tree finitely
  branching whenever cap(K) < 2.  (Note cap(K) = 2 exactly is
  impossible: 2*prod(p-1) = prod(p) has odd right side.)
- LEAF: m = 0 hands the fully determined support to the exact
  complete-support decision procedure (f3_support_closure.close_support,
  which is finite by Bang/Birkhoff-Vandiver).
- STUCK: cap(K) > 2 with m >= 1 remaining slots.  Deficiency then bounds
  no further prime, excess did not fire, and closing the branch requires
  factor-chain/valuation machinery beyond this rung.  The branch is
  recorded with its exact state.

The stuck inventory is the point: it identifies, exactly and
reproducibly, where abundance-interval reasoning stops and cyclotomic
factor chains become necessary.  Historically omega <= 4 was closed by
Dickson-era case analysis; the expectation is that this engine closes
omega in {2, 3} outright and gets stuck on a short list of families at
omega = 4 (e.g. {3,5,11,p}, {3,5,13,p}).
"""

import argparse
import json
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from f3_support_closure import close_support, sigma_pe  # noqa: E402

from sympy import nextprime  # noqa: E402


def h_cap(p: int) -> Fraction:
    return Fraction(p, p - 1)


def h_floor_slot(p: int, euler: bool) -> Fraction:
    if euler:
        return Fraction(p + 1, p)
    return Fraction(sigma_pe(p, 2), p * p)


def excess_floor(K, m: int) -> Fraction:
    """Sound lower bound for h(N) on this branch (see module docstring)."""
    base = Fraction(1)
    for p in K:
        base *= h_floor_slot(p, euler=False)
    scenarios = []
    if m >= 1:
        scenarios.append(base)  # Euler among the unknown primes
    for s in K:
        if s % 4 == 1:
            scenarios.append(base / h_floor_slot(s, False) * h_floor_slot(s, True))
    if not scenarios:
        return base  # m = 0, no Euler candidate: leaf rule will kill anyway
    return min(scenarios)


def cap_product(K) -> Fraction:
    c = Fraction(1)
    for p in K:
        c *= h_cap(p)
    return c


def smallest_caps_above(p_from: int, count: int) -> Fraction:
    c = Fraction(1)
    p = p_from
    for _ in range(count):
        p = nextprime(p)
        c *= h_cap(p)
    return c


STUCK_CAP = 10000


def close_omega(k: int, node_budget: int = 10 ** 6):
    """Attempt to close omega(N) = k.  Returns a summary dict.
    stats["stuck"] holds at most STUCK_CAP explicit states;
    stats["stuck-count"] is always the true total."""
    stats = {"excess": 0, "deficiency": 0, "leaf-closed": 0,
             "stuck": [], "stuck-count": 0, "survivors": [], "nodes": 0}

    def recurse(K, m):
        stats["nodes"] += 1
        if stats["nodes"] > node_budget:
            raise RuntimeError("node budget exceeded")
        if excess_floor(K, m) > 2:
            stats["excess"] += 1
            return
        if m == 0:
            r = close_support(K)
            if r["closed"]:
                stats["leaf-closed"] += 1
            else:
                stats["survivors"].append(r)
            return
        capK = cap_product(K)
        if capK > 2:
            # store at most STUCK_CAP full states; always count (an
            # omega=6 attempt accumulated gigabytes of stuck states
            # before this cap existed)
            stats["stuck-count"] += 1
            if len(stats["stuck"]) < STUCK_CAP:
                stats["stuck"].append({"K": list(K), "remaining": m,
                                       "cap": str(capK)})
            return
        last = K[-1] if K else 2
        p = last
        found = False
        while True:
            p = nextprime(p)
            if capK * h_cap(p) * smallest_caps_above(p, m - 1) <= 2:
                break
            found = True
            recurse(K + (p,), m - 1)
        if not found:
            stats["deficiency"] += 1

    recurse(tuple(), k)
    stats["closed"] = stats["stuck-count"] == 0 and not stats["survivors"]
    return stats


# --------------------------------------------------------------- selftest


def selftest():
    failures = []

    def check(name, cond):
        if not cond:
            failures.append(name)

    # floors and caps, exact values
    check("cap 3", h_cap(3) == Fraction(3, 2))
    check("floor 3^2", h_floor_slot(3, False) == Fraction(13, 9))
    check("floor 5 euler", h_floor_slot(5, True) == Fraction(6, 5))
    # the classical 105 kill is exactly our excess floor at {3,5,7}
    check("105 excess floor",
          excess_floor((3, 5, 7), 1) == Fraction(4446, 2205)
          and excess_floor((3, 5, 7), 1) > 2)

    # omega = 2: closed with no leaves (pure deficiency)
    r2 = close_omega(2)
    check("omega2 closed", r2["closed"] and r2["leaf-closed"] == 0)

    # omega = 3: candidates {3,5,7},{3,5,11},{3,5,13}; the first dies by
    # the excess floor (the classical 105 argument), the others at leaves
    r3 = close_omega(3)
    check("omega3 closed",
          r3["closed"] and r3["leaf-closed"] == 2 and r3["excess"] == 1)

    # omega = 4: stuck exactly on {3,5,11}+1 and {3,5,13}+1
    r4 = close_omega(4)
    stuck = sorted(tuple(s["K"]) for s in r4["stuck"])
    check("omega4 stuck set", stuck == [(3, 5, 11), (3, 5, 13)])
    check("omega4 no survivors", not r4["survivors"])

    if failures:
        print("SELFTEST FAILURES:", failures)
        return 1
    print("SELFTEST OK: floors/caps, 105-as-excess-floor, omega 2-3 "
          "machine-closed, omega 4 stuck inventory as predicted")
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--omega", type=int)
    ap.add_argument("--budget", type=int, default=10 ** 6)
    ap.add_argument("--out", type=str, default=None)
    args = ap.parse_args()
    if args.selftest:
        sys.exit(selftest())
    if args.omega:
        r = close_omega(args.omega, node_budget=args.budget)
        stuckn = r["stuck-count"]
        print(f"omega={args.omega}: closed={r['closed']} nodes={r['nodes']} "
              f"excess={r['excess']} deficiency={r['deficiency']} "
              f"leaves={r['leaf-closed']} stuck={stuckn} "
              f"survivors={len(r['survivors'])}")
        if 0 < stuckn <= 20:
            for s in r["stuck"]:
                print("  stuck:", s["K"], "+", s["remaining"], "cap", s["cap"])
        if args.out:
            with open(args.out, "w") as f:
                json.dump(r, f, indent=1, default=str)
            print("written:", args.out)
    else:
        ap.print_help()


if __name__ == "__main__":
    main()
