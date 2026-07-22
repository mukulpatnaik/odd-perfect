#!/usr/bin/env python3
"""Proof-carrying branch ledgers for actual odd-perfect-number branches.

This is a small proof-ledger prototype discussed in
reports/REPORT_2607_04365.md. A ledger is pure data; this checker recomputes
every accepted justification and accepts no asserted quantity. It is
demonstrated by closing a real OPN branch end to end:

    THEOREM (classical; reproduced here): no odd perfect number is
    divisible by 105 = 3 * 5 * 7.

Foundations used by the checker (each verified or sourced, none trusted):

  (L1) Multiplicativity: sigma(N)/N = prod over p^e || N of A_e(p), where
       A_e(p) = sigma(p^e)/p^e. This follows from multiplicativity of sigma.
  (L2) Monotonicity: A_{e+1}(p) - A_e(p) = p^e / p^{2e+1} > 0, since
       p^e * sigma(p^{e+1}) - p^{e+1} * sigma(p^e) = p^e (a one-line
       computation the selftest verifies exactly over a grid).  Hence
       A_e(p) >= A_{e_min}(p) whenever e >= e_min, and every prime factor
       contributes A_e(p) > 1.
  (L3) Euler form: if N is an odd perfect number then exactly one prime
       in its factorization has odd exponent, and that prime pi and its
       exponent alpha satisfy pi == alpha == 1 (mod 4). Source: Euler;
       stated with proof for the wider spoof setting as Proposition 4.1 of
       BYU, J. Number Theory 234 (2022) (see HISTORY.md); the mod-4
       case table v_2(sigma(p^e)) is re-verified computationally here.

Ledger format (JSON).  A ledger closes the branch "N odd perfect and
divisible by every prime in `primes`".  Its root must be an `euler_split`
whose cases exhaust L3 over `primes`: one case per t in `primes` with
t == 1 (mod 4) ("the Euler prime is t") plus the case "the Euler prime is
not in `primes`".  Each case is closed by a leaf:

  excess_leaf     - the product of A_{e_min}(p) over p in `primes`, with
                    e_min = 1 for the case's Euler prime and 2 otherwise,
                    exceeds 2 exactly; sound by L1+L2 because sigma(N)/N = 2
                    while every shown factor is a lower bound and every
                    unshown prime contributes > 1.
  congruence_leaf - the case names an Euler prime t with t mod 4 != 1,
                    contradicting L3.  (Redundant given split generation,
                    kept so ledgers state their own refutations.)

Any other leaf type - in particular an asserted count or asserted bound in
the style of tail_count_certificate(B, M) - is REJECTED: that is the point.

The checker also classifies, for every triple of odd primes below a bound,
whether this pure excess schema closes its divisibility branch; the verified
result (pinned) is that {3, 5, 7} is the ONLY such triple with entries
below 300.  This is an honest negative: minimal-abundance splits alone
close almost nothing, which is exactly why factor-chain forcing (the
release's missing machinery) is essential for every deeper branch.

Usage:
  python3 checks/verify_branch_ledger.py            (selftest + verify ledger file)
  python3 checks/verify_branch_ledger.py --classify B   (triples with entries <= B)
"""

from __future__ import annotations

import json
import sys
from fractions import Fraction
from pathlib import Path

LEDGER_PATH = Path(__file__).resolve().parent.parent / "results" / "no_opn_divisible_by_105.ledger.json"


def sigma_pe(p: int, e: int) -> int:
    return sum(p ** j for j in range(e + 1))


def A(p: int, e: int) -> Fraction:
    return Fraction(sigma_pe(p, e), p ** e)


def v2(n: int) -> int:
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


class LedgerError(ValueError):
    pass


def verify_ledger(ledger: dict) -> dict:
    """Verify a divisibility-branch ledger; return a verification summary.
    Raises LedgerError on any defect.  Nothing in `ledger` is trusted."""
    primes = ledger.get("primes")
    if (
        not isinstance(primes, list)
        or len(primes) != len(set(primes))
        or any(not isinstance(p, int) or p < 3 or p % 2 == 0 for p in primes)
    ):
        raise LedgerError("primes must be distinct odd integers >= 3")
    for p in primes:  # primality by trial division; sizes here are tiny
        if any(p % d == 0 for d in range(3, int(p ** 0.5) + 1, 2)):
            raise LedgerError(f"{p} is not prime")

    root = ledger.get("root")
    if not isinstance(root, dict) or root.get("type") != "euler_split":
        raise LedgerError("root must be an euler_split node")

    # L3 coverage: exactly one case per 1-mod-4 member, plus the outside case.
    expected_cases = {f"euler={t}" for t in primes if t % 4 == 1} | {"euler_outside"}
    cases = root.get("cases")
    if not isinstance(cases, dict) or set(cases) != expected_cases:
        raise LedgerError(f"euler_split cases must be exactly {sorted(expected_cases)}")

    bounds = {}
    for name, leaf in cases.items():
        if not isinstance(leaf, dict):
            raise LedgerError(f"case {name}: leaf must be an object")
        leaf_type = leaf.get("type")
        if leaf_type == "excess_leaf":
            euler_prime = None if name == "euler_outside" else int(name.split("=")[1])
            bound = Fraction(1)
            for p in primes:
                e_min = 1 if p == euler_prime else 2
                bound *= A(p, e_min)
            if not bound > 2:
                raise LedgerError(f"case {name}: recomputed bound {bound} is not > 2")
            stated = leaf.get("lower_bound")
            if stated is not None:
                num, den = map(int, str(stated).split("/"))
                if Fraction(num, den) != bound:
                    raise LedgerError(f"case {name}: stated bound differs from recomputed")
            bounds[name] = bound
        elif leaf_type == "congruence_leaf":
            if name == "euler_outside":
                raise LedgerError("congruence_leaf cannot close the outside case")
            t = int(name.split("=")[1])
            if t % 4 == 1:
                raise LedgerError(f"case {name}: {t} == 1 (mod 4), congruence does not refute")
            bounds[name] = "refuted mod 4"
        else:
            raise LedgerError(f"case {name}: leaf type {leaf_type!r} is not accepted "
                              "(asserted counts/bounds are rejected by design)")
    return {"primes": primes, "cases": {k: str(v) for k, v in bounds.items()}}


def make_triple_ledger(p: int, q: int, r: int) -> dict:
    """Generate the candidate excess ledger for the branch pqr | N."""
    primes = [p, q, r]
    cases = {"euler_outside": {"type": "excess_leaf"}}
    for t in primes:
        if t % 4 == 1:
            cases[f"euler={t}"] = {"type": "excess_leaf"}
    return {"claim": f"no odd perfect number is divisible by {p}*{q}*{r}",
            "primes": primes, "root": {"type": "euler_split", "cases": cases}}


def classify_triples(bound: int) -> list[tuple[int, int, int]]:
    """All odd prime triples p < q < r <= bound whose divisibility branch the
    pure excess schema closes (every case bound > 2).  Complete for the
    stated bound: verify_ledger recomputes each case exactly."""
    primes = [n for n in range(3, bound + 1, 2)
              if all(n % d for d in range(3, int(n ** 0.5) + 1, 2))]
    closable = []
    for i, p in enumerate(primes):
        for j in range(i + 1, len(primes)):
            for k in range(j + 1, len(primes)):
                try:
                    verify_ledger(make_triple_ledger(p, primes[j], primes[k]))
                    closable.append((p, primes[j], primes[k]))
                except LedgerError:
                    pass
    return closable


def selftest() -> None:
    # L2 exactly, on a grid: p^e * sigma(p^{e+1}) - p^{e+1} * sigma(p^e) = p^e.
    for p in (3, 5, 7, 11, 13, 101):
        for e in range(0, 8):
            assert p ** e * sigma_pe(p, e + 1) - p ** (e + 1) * sigma_pe(p, e) == p ** e
    # L3 mod-4 case table: for odd p, v2(sigma(p^e)) = 0 iff e even, and
    # v2 = 1 for odd e iff p == 1 (mod 4) or e == 1 (mod 4)... verify the
    # exact statement used: v2(sigma(p^e)) == 1 iff p == e == 1 (mod 4),
    # among odd-exponent cases with v2 possibly 1.
    for p in range(3, 60, 2):
        if any(p % d == 0 for d in range(3, p, 2)):
            continue
        for e in range(1, 10):
            val = v2(sigma_pe(p, e))
            assert (val == 0) == (e % 2 == 0), (p, e)
            if e % 2 == 1:
                assert (val == 1) == (p % 4 == 1 and e % 4 == 1), (p, e, val)
    # The committed 105 ledger verifies, and its two excess bounds are the
    # classical exact values.
    ledger = json.loads(LEDGER_PATH.read_text())
    summary = verify_ledger(ledger)
    assert summary["primes"] == [3, 5, 7]
    assert summary["cases"]["euler_outside"] == str(Fraction(13 * 31 * 57, 9 * 25 * 49))
    assert summary["cases"]["euler=5"] == str(Fraction(13 * 6 * 57, 9 * 5 * 49))
    assert Fraction(13 * 31 * 57, 9 * 25 * 49) > 2 and Fraction(13 * 6 * 57, 9 * 5 * 49) > 2
    # Tampering is rejected: wrong prime set, missing case, non-closing
    # triple, stated-bound mismatch, and asserted-count leaves all fail.
    import copy
    bad = copy.deepcopy(ledger); bad["primes"] = [3, 5, 11]
    try_reject(bad, "triple (3,5,11) must not close")
    bad = copy.deepcopy(ledger); del bad["root"]["cases"]["euler=5"]
    try_reject(bad, "missing euler=5 case")
    bad = copy.deepcopy(ledger); bad["root"]["cases"]["euler=5"]["lower_bound"] = "3/1"
    try_reject(bad, "stated bound mismatch")
    bad = copy.deepcopy(ledger)
    bad["root"]["cases"]["euler=5"] = {"type": "tail_count_certificate", "B": 59, "M": 18}
    try_reject(bad, "asserted-count leaf")
    bad = copy.deepcopy(ledger); bad["primes"] = [3, 5, 15]
    try_reject(bad, "composite entry")
    # Classification control: {3,5,7} closes, {3,5,11} and {3,7,11} do not.
    assert classify_triples(11) == [(3, 5, 7)]
    print("SELFTEST OK: L2 grid, L3 case table, 105 ledger, five tamper")
    print("             rejections, and the classification control passed")


def try_reject(ledger: dict, label: str) -> None:
    try:
        verify_ledger(ledger)
    except LedgerError:
        return
    raise AssertionError(f"tampered ledger accepted: {label}")


def main(argv: list[str]) -> int:
    if len(argv) >= 3 and argv[1] == "--classify":
        selftest()
        bound = int(argv[2])
        closable = classify_triples(bound)
        print(f"triples with entries <= {bound} closed by the pure excess schema: {closable}")
        # Pinned result: {3,5,7} is the only one below 300.
        if bound >= 300:
            assert closable == [(3, 5, 7)], closable
            print("Verified: {3,5,7} is the ONLY such triple with entries <= "
                  f"{bound}; minimal-abundance splits close nothing else")
        return 0
    selftest()
    summary = verify_ledger(json.loads(LEDGER_PATH.read_text()))
    print(f"LEDGER OK: {json.dumps(summary)}")
    print("Verified reproduction of a classical theorem: no odd perfect")
    print("         number is divisible by 105, via a fully recomputed")
    print("         Euler split with exact excess leaves")
    print("Verified: the checker rejects asserted-count leaves and every")
    print("         tested tampering; nothing in the ledger is trusted")
    print("Source: Euler form via BYU (2022) Prop 4.1 (see HISTORY.md);")
    print("        historical priority of the 105 theorem was not investigated here")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
