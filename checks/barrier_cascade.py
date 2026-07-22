#!/usr/bin/env python3
"""Executable prototype of the C3 seed-to-seed construction.

Runs the round structure of reports/BARRIER_L.md section 4 (Lemma C3
skeleton) on an actual seed state, with exact integer/rational books:

  round = absorb owed primes -> feed due deficits -> tune gap into
          (g/3, g/2) by steered absorber slots -> re-verify the seed

The seed invariant (checks/barrier_witness.py: exact ledger, v_2 row,
certified headroom > budget) is checked after every round. The gap
G = 2/h(state) is an exact rational throughout; the log-gap should
decay geometrically while all books stay balanced or scheduled.

Prototype honesty: scales and exponents are capped so factorizations
stay cheap; deficits whose feeder channel needs a huge exponent (unit
channel for a large target) stay SCHEDULED with a budget rather than
executed, exactly as the seed format allows; stalls (no admissible
choice under the caps) are logged, not hidden. This is computational
evidence for the skeleton and a test bed for its bookkeeping — not a
proof. All arithmetic exact via sympy.
"""

import argparse
import math
import sys
import os
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from barrier_witness import verify_seed, sigma_pe, C_BUDGET  # noqa: E402

from sympy import factorint, isprime, n_order, nextprime  # noqa: E402


def h(p, e):
    return Fraction(sigma_pe(p, e), p ** e)


class State:
    def __init__(self, S, slots, feeder_scales):
        self.S = list(S)
        self.slots = dict(slots)          # p -> e
        self.scales = dict(feeder_scales)  # p -> promised feeder scale
        self.log = []

    def inflow(self):
        inf = {}
        for p, e in self.slots.items():
            for q, k in factorint(sigma_pe(p, e)).items():
                inf[q] = inf.get(q, 0) + k
        return inf

    def gap(self):
        prod = Fraction(1)
        for p, e in self.slots.items():
            prod *= h(p, e)
        return Fraction(2) / prod          # exact rational > 1

    def owed(self, inf=None):
        inf = inf or self.inflow()
        return {q: k for q, k in inf.items()
                if q != 2 and q not in self.slots}

    def deficits(self, inf=None):
        inf = inf or self.inflow()
        return {p: e - inf.get(p, 0) for p, e in self.slots.items()
                if e - inf.get(p, 0) > 0}

    def protected(self):
        return set(self.slots) | set(self.S)

    def verify(self):
        ok, lines = verify_seed(self.S, sorted(self.slots.items()),
                                self.scales, verbose=False)
        return ok, lines


def sigma_budget_cost(fresh_factors):
    return sum(Fraction(C_BUDGET, q) for q in fresh_factors)


def pick_absorb_exponent(state, w, alloc, emax=12):
    """Choose an even exponent for owed prime w such that sigma(w^e)
    avoids all protected primes and its fresh factors cost < alloc
    (the budget released by absorbing w).  Absorption is only
    profitable when such an exponent exists; otherwise the caller
    DEFERS, keeping w owed at its reserved budget — the honest option,
    since the seed budget already prices w's future absorption.
    Returns (e, factors) or None."""
    prot = state.protected()
    best = None
    inflow_w = state.inflow().get(w, 0)
    for e in range(2, emax + 1, 2):
        if e < inflow_w:
            continue
        if (e + 1) * math.log10(w) > 18:
            break  # keep factorint inputs below 1e18; defer instead
        f = factorint(sigma_pe(w, e))
        if any(q in prot for q in f):
            continue
        cost = sigma_budget_cost(f)
        if cost < alloc and (best is None or cost < best[2]):
            best = (e, f, cost)
    if best is None:
        return None
    return best[0], best[1]


def pick_feeder(state, target, xmin, alloc, dmax=9, tries=4000):
    """Find a feeder slot (r, d-1) with v_target(sigma(r^{d-1})) = 1,
    r > xmin, sigma avoiding protected primes, fresh cost < alloc.
    Uses the smallest odd order channel d | target-1, d <= dmax.
    Returns (r, e, factors) or None."""
    ds = [d for d in range(3, dmax + 1, 2) if (target - 1) % d == 0]
    if not ds:
        return None                        # unit channel: schedule only
    d = ds[0]
    prot = state.protected()
    r = int(xmin)
    for _ in range(tries):
        r = int(nextprime(r))
        if r in prot:
            continue
        if n_order(r, target) != d:
            continue
        f = factorint(sigma_pe(r, d - 1))
        if f.get(target, 0) != 1:
            continue                       # rare v >= 2: retry
        rest = {q: k for q, k in f.items() if q != target}
        if any(q in prot for q in rest):
            continue
        if sigma_budget_cost(rest) >= alloc:
            continue
        return r, d - 1, f
    return None


def pick_tuner(state, wlo, whi, alloc, tries=6000):
    """Absorber slot (r, 2) with weight log h(r^2) in (wlo, whi),
    sigma(r^2) avoiding protected primes, fresh cost < alloc."""
    prot = state.protected()
    # log h(r^2) ~ 1/r: search primes near 1/w from above
    r = int(1 / whi)
    for _ in range(tries):
        r = int(nextprime(r))
        if r in prot or r == 2:
            continue
        w = math.log(float(h(r, 2)))
        if w >= whi:
            continue
        if w <= wlo:
            return None                    # passed below the window
        f = factorint(sigma_pe(r, 2))
        if any(q in prot for q in f):
            continue
        if sigma_budget_cost(f) >= alloc:
            continue
        return r, 2, f
    return None


def refresh_scales(st, rd):
    floor = 100 * max(st.slots)
    for p in st.deficits():
        st.scales[p] = max(st.scales.get(p, 0), floor, 10 ** 6 * rd)


def commit_ok(st, rd):
    """Atomic trial: verify with refreshed scales; on failure restore
    the EXACT pre-trial scale state (review 2026-07-22 third pass:
    the previous version left raised/stale scales behind on rollback,
    so failed trials silently improved the budget)."""
    saved = dict(st.scales)
    refresh_scales(st, rd)
    ok, _ = st.verify()
    if not ok:
        st.scales = saved
    return ok


def run(S, slots, feeder_scales, rounds=8, verbose=True):
    st = State(S, slots, feeder_scales)
    ok, lines = st.verify()
    assert ok, lines
    history = [float(math.log(float(st.gap())))]
    deferred, stalls = [], []
    for rd in range(1, rounds + 1):
        # (i) absorb owed primes when profitable (cost < released
        # budget 4/w); defer otherwise — deferral is priced already
        for w in sorted(st.owed()):
            got = pick_absorb_exponent(st, w, alloc=Fraction(C_BUDGET, w))
            if got is None:
                deferred.append((rd, w))
                continue
            e, _ = got
            st.slots[w] = e
            if not commit_ok(st, rd):
                del st.slots[w]        # rollback; keep w owed
                deferred.append((rd, w))
        # (ii) execute up to 3 feeder units for demonstration of
        # liveness; others remain scheduled at their promised scales
        fed = 0
        for p in sorted(st.deficits()):
            if fed >= 3:
                break
            got = pick_feeder(st, p, xmin=max(3000 * rd, 500),
                              alloc=Fraction(1, 200))
            if got is None:
                continue
            r, e, _ = got
            st.slots[r] = e
            if commit_ok(st, rd):
                fed += 1
            else:
                del st.slots[r]
        # (iii) tune: greedily spend gap into (g/3, g/2), trial-commit
        g = math.log(float(st.gap()))
        spent, tries = 0.0, 0
        while spent < g / 3 and tries < 8:
            tries += 1
            got = pick_tuner(st, wlo=g / 400,
                             whi=min(g / 2 - spent, g / 8),
                             alloc=Fraction(1, 200))
            if got is None:
                stalls.append((rd, "tune"))
                break
            r, e, _ = got
            st.slots[r] = e
            if commit_ok(st, rd):
                spent += math.log(float(h(r, e)))
            else:
                del st.slots[r]
                stalls.append((rd, "tune-rejected"))
        ok, lines = st.verify()
        if not ok:
            return {"ok": False, "round": rd, "why": lines,
                    "history": history, "stalls": stalls,
                    "deferred": deferred}
        history.append(math.log(float(st.gap())))
        if verbose:
            print(f"round {rd}: gap {history[-1]:.6f} "
                  f"slots {len(st.slots)} owed {len(st.owed())} "
                  f"deficit-slots {len(st.deficits())}")
    return {"ok": True, "history": history, "stalls": stalls,
            "deferred": deferred, "slots": len(st.slots)}


SEED_35 = ([3, 5], [(5, 1), (3, 2), (13, 2), (61, 4)],
           {13: 10 ** 6, 61: 10 ** 6})


def selftest():
    # 4 rounds is the clean geometric-decay regime; beyond it the
    # prototype's deferred small owed primes plateau the gap (the
    # regime where the real construction needs the l ~ w^K absorption
    # outside this prototype's factoring cap; see BARRIER_L.md)
    res = run(*SEED_35, rounds=4, verbose=False)
    failures = []
    if not res["ok"]:
        failures.append(f"invariant broke: {res}")
    else:
        hist = res["history"]
        if not all(b < a for a, b in zip(hist, hist[1:])):
            failures.append(f"gap not monotone: {hist}")
        if hist[-1] > hist[0] * 0.5:
            failures.append(f"gap did not halve over 4 rounds: {hist}")
    if failures:
        print("SELFTEST FAILURES:", failures)
        return 1
    print(f"SELFTEST OK: 4 rounds on the {{3,5}} seed, seed invariant "
          f"held every round, gap {res['history'][0]:.5f} -> "
          f"{res['history'][-1]:.5f}, {res['slots']} slots, "
          f"{len(res['stalls'])} tuner stalls, "
          f"{len(res['deferred'])} deferrals")
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--rounds", type=int, default=8)
    args = ap.parse_args()
    if args.selftest:
        sys.exit(selftest())
    res = run(*SEED_35, rounds=args.rounds)
    print(f"ok={res['ok']} stalls={res['stalls']}")
    print("log-gap history:", [f"{x:.6f}" for x in res["history"]])


if __name__ == "__main__":
    main()
