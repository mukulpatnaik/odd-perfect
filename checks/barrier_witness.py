#!/usr/bin/env python3
"""Seed-state verifier for the certificate barrier (reports/BARRIER_L.md).

A seed state is the finite core of a conjectural limit model: a slot
set whose ledger balances 2-adically, whose deficits and owed primes
are schedulable at future scales, and whose abundance headroom exceeds
the cascade budget. This checker verifies seed states EXACTLY (integer
arithmetic; abundance compared via exact Fractions), and verifies the
negative direction for excess-closed classes.

What a passing seed state means MATHEMATICALLY: conditional on Lemmas
C1-C3 of reports/BARRIER_L.md (steered extension, weight control with
constant c, exact hit), the class "S divides N" admits a limit model
and hence cannot be closed by any certificate in the language L. The
lemmas are NOT yet proved at referee grade; this checker's verdicts
are exact about the finite state and conditional about the barrier.
"""

import argparse
import sys
from fractions import Fraction

from sympy import factorint, isprime

C_BUDGET = 4  # cascade constant claimed by Lemma C2; used as a budget


def sigma_pe(p: int, e: int) -> int:
    return (p ** (e + 1) - 1) // (p - 1)


def verify_seed(S, slots, feeder_scales, verbose=True):
    """Verify a seed state exactly.

    S: list of primes the class requires.
    slots: list of (p, e).
    feeder_scales: dict p -> promised minimum scale X_p for the future
      feeders of each deficit-bearing slot prime.
    Returns (ok, report_lines).
    """
    lines = []

    def fail(msg):
        lines.append("FAIL: " + msg)
        return False, lines

    ps = [p for p, _ in slots]
    if len(set(ps)) != len(ps):
        return fail("repeated slot prime")
    for p, e in slots:
        if p % 2 == 0 or not isprime(p) or e < 1:
            return fail(f"bad slot ({p},{e})")
    odd_slots = [(p, e) for p, e in slots if e % 2 == 1]
    if len(odd_slots) != 1:
        return fail(f"need exactly one Euler slot, got {odd_slots}")
    p0, a0 = odd_slots[0]
    if p0 % 4 != 1 or a0 % 4 != 1:
        return fail(f"Euler slot ({p0},{a0}) not 1 mod 4")
    if not set(S) <= set(ps):
        return fail("S not contained in slot primes")

    # exact ledger
    inflow = {}
    for p, e in slots:
        for q, k in factorint(sigma_pe(p, e)).items():
            inflow[q] = inflow.get(q, 0) + k
    if inflow.get(2, 0) != 1:
        return fail(f"v_2 inflow is {inflow.get(2, 0)}, need exactly 1")

    slotset = set(ps)
    deficits, owed = {}, {}
    for p, e in slots:
        got = inflow.get(p, 0)
        if e < got:
            return fail(f"slot {p}: exponent {e} < inflow {got} "
                        f"(overfed; not repairable by future slots)")
        if e > got:
            deficits[p] = e - got
    for q, k in inflow.items():
        if q != 2 and q not in slotset:
            owed[q] = k

    # abundance and headroom, exact rationals throughout
    prod = Fraction(1)
    for p, e in slots:
        prod *= Fraction(sigma_pe(p, e), p ** e)
    if prod >= 2:
        return fail(f"no headroom: seed abundance {prod} >= 2")

    # cascade budget: owed primes cost c/w; each deficit unit costs
    # c/X_p at its promised feeder scale (exact rational sum)
    budget = sum(Fraction(C_BUDGET, w) for w in owed)
    for p, d in deficits.items():
        X = feeder_scales.get(p)
        if X is None:
            return fail(f"deficit at {p} has no promised feeder scale")
        if not isinstance(X, int) or X < 2:
            # review 2026-07-22 (third pass): negative/absurd promises
            # previously passed and made the budget negative
            return fail(f"feeder scale {X} for {p} is not an integer >= 2")
        # No "beyond the state" requirement: feeder freshness is the
        # steering lemma's job (C1), and the budget charges c/X either
        # way — a small promise only makes the inequality harder.
        # NOTE the checker verifies AFFORDABILITY of promises, not
        # their eventual fulfillment; liveness is external (the
        # budgeted-extension lemma), and a passing seed alone does not
        # certify that the union of a seed sequence is balanced.
        budget += d * Fraction(C_BUDGET, X)

    # certified comparison, no floats: headroom = log(2/prod) and for
    # r > 1, log r > 2(r-1)/(r+1); so headroom > budget is certified
    # by the exact rational inequality 2(r-1)/(r+1) >= budget.
    # (Adversarial review 2026-07-22: the earlier version compared
    # binary floats despite claiming exactness.)
    r = Fraction(2) / prod
    headroom_lb = 2 * (r - 1) / (r + 1)
    if headroom_lb <= budget:
        return fail(f"exact certificate fails: headroom lower bound "
                    f"{float(headroom_lb):.6f} <= budget "
                    f"{float(budget):.6f} (log-bound too coarse or "
                    f"seed genuinely short)")
    import math
    headroom = math.log(2) - math.log(prod)

    lines.append(f"seed OK: slots {slots}")
    lines.append(f"  finalized: "
                 f"{sorted(p for p in slotset if p not in deficits)}")
    lines.append(f"  deficits: {deficits}  owed: {owed}")
    lines.append(f"  abundance {prod} ~ {float(prod):.6f}")
    lines.append(f"  headroom {headroom:.5f} (certified lower bound "
                 f"{float(headroom_lb):.5f}) > budget {float(budget):.5f} "
                 f"(c={C_BUDGET}, exact rational comparison)")
    if verbose:
        for ln in lines:
            print(ln)
    return True, lines


def excess_blocks_all_seeds(S):
    """True iff every Euler-branch h-floor of the bare S-slots already
    reaches 2, in which case NO seed state containing S exists (adding
    slots only raises the product; exact Fractions)."""
    branches = []
    for s in S:
        if s % 4 == 1:
            branches.append(s)
    branches.append(None)  # external Euler
    for eul in branches:
        prod = Fraction(1)
        for p in S:
            if p == eul:
                prod *= Fraction(p + 1, p)
            else:
                prod *= Fraction(sigma_pe(p, 2), p * p)
        if prod < 2:
            return False  # this branch leaves room for a seed
    return True


# --------------------------------------------------------------- selftest


def selftest():
    failures = []

    def check(name, cond):
        if not cond:
            failures.append(name)

    # exact arithmetic pins of the {3,5} witness chain
    check("sigma(5)", sigma_pe(5, 1) == 6)
    check("sigma(3^2)", sigma_pe(3, 2) == 13)
    check("sigma(13^2)", sigma_pe(13, 2) == 183
          and factorint(183) == {3: 1, 61: 1})
    check("sigma(61^4)", sigma_pe(61, 4) == 14076605
          and factorint(14076605) == {5: 1, 131: 1, 21491: 1})

    # the {3,5} seed state verifies; its slot set contains 13, so the
    # same seed witnesses {3,5,13} (and any S inside {3,5,13,61})
    slots = [(5, 1), (3, 2), (13, 2), (61, 4)]
    ok, _ = verify_seed([3, 5], slots,
                        feeder_scales={13: 10 ** 6, 61: 10 ** 6},
                        verbose=False)
    check("{3,5} witness", ok)
    ok, _ = verify_seed([3, 5, 13], slots,
                        feeder_scales={13: 10 ** 6, 61: 10 ** 6},
                        verbose=False)
    check("{3,5,13} witness", ok)

    # {3,5,11}: the move is sigma(3^4) = 121 = 11^2 (Phi_5(3)), which
    # feeds 11 twice and produces no 13 at all; sigma(11^4) = 5 * 3221
    # feeds the Euler prime exactly once
    check("sigma(3^4)", factorint(sigma_pe(3, 4)) == {11: 2})
    check("sigma(11^4)", factorint(sigma_pe(11, 4)) == {5: 1, 3221: 1})
    ok, _ = verify_seed([3, 5, 11], [(5, 1), (3, 4), (11, 4)],
                        feeder_scales={3: 10 ** 6, 11: 10 ** 6},
                        verbose=False)
    check("{3,5,11} witness", ok)

    # {3,5,17}: sigma(3^6) = 1093 (prime) dodges both 13 and 11;
    # sigma(17^2) = 307 (prime); 17 is fed later via its unit channel
    check("sigma(3^6)", factorint(sigma_pe(3, 6)) == {1093: 1})
    check("sigma(17^2)", factorint(sigma_pe(17, 2)) == {307: 1})
    ok, _ = verify_seed([3, 5, 17], [(5, 1), (3, 6), (17, 2)],
                        feeder_scales={3: 10 ** 6, 17: 10 ** 6, 5: 10 ** 6},
                        verbose=False)
    check("{3,5,17} witness", ok)

    # tampering: overfeed a finalized prime -> reject
    ok, _ = verify_seed([3, 5], slots + [(7, 2)],
                        feeder_scales={13: 10 ** 6, 61: 10 ** 6, 7: 10 ** 6},
                        verbose=False)
    check("tamper 7^2 rejected", not ok)  # sigma(7^2)=57=3*19 overfeeds 3

    # two Euler slots -> reject
    ok, _ = verify_seed([3, 5], [(5, 1), (13, 1), (3, 2)],
                        feeder_scales={}, verbose=False)
    check("double euler rejected", not ok)

    # v_2 violation -> reject (Euler 13^1: v_2(14)=1 fine; use 5^5:
    # sigma(5^5)=3906=2*3^2*7*31, v_2=1, but 5^5 with 13^1 doubles v_2)
    ok, _ = verify_seed([3, 5], [(5, 5), (3, 2), (13, 2)],
                        feeder_scales={13: 10 ** 6}, verbose=False)
    check("v2/overfeed rejected", not ok)

    # excess-closed classes admit no seed: {3,5,7} (the 105 class)
    check("{3,5,7} blocked", excess_blocks_all_seeds([3, 5, 7]))
    # and non-excess-closed classes are not blocked at the floor level
    check("{3,5} not blocked", not excess_blocks_all_seeds([3, 5]))
    check("{3,5,11} not blocked", not excess_blocks_all_seeds([3, 5, 11]))

    if failures:
        print("SELFTEST FAILURES:", failures)
        return 1
    print("SELFTEST OK: witness chain arithmetic; seeds verified for "
          "{3,5}, {3,5,11}, {3,5,13}, {3,5,17}; tamper/euler/v2 "
          "rejections; {3,5,7} blocked; {3,5} floors open")
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--witness-35", action="store_true",
                    help="verify and print the {3,5} seed state")
    args = ap.parse_args()
    if args.selftest:
        sys.exit(selftest())
    if args.witness_35:
        ok, _ = verify_seed([3, 5], [(5, 1), (3, 2), (13, 2), (61, 4)],
                            feeder_scales={13: 10 ** 6, 61: 10 ** 6})
        sys.exit(0 if ok else 1)
    ap.print_help()


if __name__ == "__main__":
    main()
