#!/usr/bin/env python3
"""Audit the tail-budget consistency of the pinned 2607.04365 release.

This script establishes three artifact-level facts about the q=11, q=13, and
q=17 closures in release C-small-2026-07, from the frozen artifacts alone and
in exact integer/rational arithmetic:

1. RELEASE ARITHMETIC. Every tail record in the three bundles carries an envelope
   kernel of size 2, B=59, and M=18, and the inequality the released wrappers
   accept, H(K) * (59/58)^18 < 2, is exactly true for every kernel.  Where a
   record stores its endpoint value (`endpoint_fraction`, `endpoint_decimal`),
   the stored value equals the recomputed one.

2. VACUITY.  The pinned paper's own Corollary (cor:support-floors) records the
   active published lower bound omega(N) >= 27 for the q=11,13,17 branches.
   Every tail record's total support budget is |K| + M = 2 + 18 = 20 < 27.
   By the paper's own floor, every odd perfect number those branches could
   contain has at least 27 - 2 = 25 unresolved support-prime slots, so
   hypothesis (ii) of the paper's tail_count_certificate definition ("at most
   M such further support-prime slots remain") fails on every candidate the
   branch could contain.  The tail-envelope lemma therefore closes only the
   sub-branch omega(N) <= 20, which the floor already proves empty, and no
   record in any of the three bundles addresses omega(N) >= 27.

3. REPAIR LIMITS. For each of the eleven distinct envelope kernels K
   the script computes exactly:
     - M_max(K): the largest M with H(K) * (59/58)^M < 2, i.e. the largest
       budget the released inequality could ever accept; and
     - m_w(K): the least number m of distinct primes >= 59 outside K whose
       envelope makes H(K union P_m) >= 2, with the witness prime list
       verified minimal.
   Consequences (recorded in HISTORY.md): a repaired record would need both M
   in [25, M_max(K)] and a genuine proof of that count bound. The static local
   data recorded at the leaves—lower-prime avoidance and a threshold of 59—do
   not supply such a proof: they admit support sets of every cardinality, and
   at m_w(K) distinct tail primes the envelope itself reaches 2. This does not
   rule out a count theorem derived from richer factor-chain structure.

This audit does not disprove the paper's branch-closure propositions. It shows
that the frozen release does not certify them: the terminal records assert the
decisive count without a proof of it. A richer record or external theorem could
in principle supply the missing argument.

Usage:
  python3 checks/audit_tail_budget_vacuity.py /path/to/release-checkout
  python3 checks/audit_tail_budget_vacuity.py --selftest
"""

from __future__ import annotations

import json
import sys
from fractions import Fraction
from math import prod
from pathlib import Path

from audit_2607_04365 import EXPECTED_COMMIT, EXPECTED_TAG, run


B_EXPECTED = 59
M_EXPECTED = 18
FLOOR = 27  # paper cor:support-floors for q in {11, 13, 17}
SIEVE_LIMIT = 20_000

# The paper text must still assert the support floor and the tail-count
# hypothesis this audit plays against each other.
PAPER_SNIPPETS = [
    "5,7 & 12,\\\\",
    "11,13,17 & 27.",
    "which gives \\(\\omega(N)\\ge27\\) in this situation",
    "at most \\(M\\) such further support-prime slots remain",
]

# Every tail record in the three bundles, as (record id -> list of envelope
# kernels).  forced_or_pure records contribute their forced kernel and their
# pure kernel.  Pinned from the frozen bundles.
EXPECTED_KERNELS = {
    "q11": {
        "q11_strict_tail_n1": [(11, 23)],
        "q11_strict_tail_n5": [(11, 31)],
        "q11_strict_tail_e1": [(11, 23)],
        "q11_strict_tail_e2": [(11, 13), (11, 241)],
        "q11_strict_tail_e5": [(11, 31)],
        "q11_strict_tail_e10": [(11, 31)],
        "q11_e2_phi2_pure_parametric_tail": [(11, 241)],
    },
    "q13": {
        "q13_strict_tail_n1": [(13, 53)],
        "q13_strict_tail_n3": [(13, 19)],
        "q13_strict_tail_e1": [(13, 53)],
        "q13_strict_tail_e2": [(13, 17), (13, 337)],
        "q13_strict_tail_e3": [(13, 19)],
        "q13_strict_tail_e6": [(13, 19)],
        "q13_e2_phi2_pure_parametric_tail": [(13, 337)],
    },
    "q17": {
        "q17_strict_tail_n1": [(17, 103)],
        "q17_strict_tail_e1": [(17, 103)],
        "q17_strict_tail_e2": [(17, 19), (17, 577)],
        "q17_e2_phi2_pure_parametric_tail": [(17, 577)],
    },
}

# Complete allowlist of record types per bundle: the three bundles must
# contain no other record type that could carry an alternative closure of the
# omega(N) >= 27 region.
EXPECTED_TYPES = {
    "q11": {
        "q11_pure_diophantine_filter",
        "q11_e2_pure_parametric_tail",
        "strict_q11_forced_or_pure_tail_closure",
        "q11_first_input_coverage_wrapper",
    },
    "q13": {
        "q13_pure_exception_filter",
        "q13_e2_pure_parametric_tail",
        "strict_q13_forced_or_pure_tail_closure",
        "q13_first_input_coverage_wrapper",
    },
    "q17": {
        "q17_endpoint_certificate",
        "q17_e2_pure_parametric_tail",
        "strict_q17_forced_or_pure_tail_closure",
        "q17_first_input_coverage_wrapper",
    },
}

# Exact regression values computed by this script from the pinned kernels.
# M_max is the largest M with H(K) * (59/58)^M < 2; m_w is the least count of
# distinct primes >= 59 outside K with H(K union P_m) >= 2.
EXPECTED_BOUNDS = {
    (11, 13): (30, 151),
    (11, 23): (32, 191),
    (11, 31): (33, 206),
    (11, 241): (34, 257),
    (13, 17): (32, 190),
    (13, 19): (32, 198),
    (13, 53): (34, 251),
    (13, 337): (35, 285),
    (17, 19): (33, 226),
    (17, 103): (36, 327),
    (17, 577): (36, 327),
}


def primes_below(limit: int) -> list[int]:
    sieve = bytearray([1]) * limit
    sieve[0:2] = b"\x00\x00"
    for p in range(2, int(limit ** 0.5) + 1):
        if sieve[p]:
            sieve[p * p :: p] = bytearray(len(sieve[p * p :: p]))
    return [i for i in range(limit) if sieve[i]]


def envelope(kernel: tuple[int, ...]) -> Fraction:
    return prod((Fraction(k, k - 1) for k in kernel), start=Fraction(1))


def tail_ok_fraction(kernel: tuple[int, ...], b: int, m: int) -> bool:
    return envelope(kernel) * Fraction(b, b - 1) ** m < 2


def tail_ok_integer(kernel: tuple[int, ...], b: int, m: int) -> bool:
    lhs = prod(kernel) * b ** m
    rhs = 2 * prod(k - 1 for k in kernel) * (b - 1) ** m
    return lhs < rhs


def m_max(kernel: tuple[int, ...], b: int) -> int:
    m = 0
    while True:
        ok_f = tail_ok_fraction(kernel, b, m + 1)
        ok_i = tail_ok_integer(kernel, b, m + 1)
        assert ok_f == ok_i, (kernel, b, m + 1)
        if not ok_f:
            assert tail_ok_fraction(kernel, b, m), (kernel, b, m)
            return m
        m += 1


def distinct_prime_witness(
    kernel: tuple[int, ...], b: int, primes: list[int]
) -> tuple[int, list[int]]:
    """Least m and witness list P_m of distinct primes >= b outside the kernel
    with H(kernel + P_m) >= 2, verified minimal."""
    value = envelope(kernel)
    witness: list[int] = []
    for p in primes:
        if p < b or p in kernel:
            continue
        if value >= 2:
            break
        witness.append(p)
        value *= Fraction(p, p - 1)
    if value < 2:
        raise AssertionError(f"sieve limit too small for kernel {kernel}")
    assert envelope(kernel + tuple(witness[:-1])) < 2 <= envelope(kernel + tuple(witness))
    return len(witness), witness


def record_kernels(record: dict) -> list[tuple[int, ...]]:
    """Envelope kernels asserted by one tail record."""
    kernels: list[tuple[int, ...]] = []
    if record.get("type", "").startswith("strict_"):
        base = tuple(record["K_base"])
        kernels.append(base + (record["forced_prime_lower_bound"],))
        if record.get("mode") == "forced_or_pure":
            kernels.append(tuple(record["pure_kernel"]))
        else:
            assert record.get("mode") == "forced", record["id"]
    else:  # pure parametric tail record
        kernels.append(tuple(record["pure_kernel"]))
    return kernels


def audit_bundle(branch: str, records: list[dict]) -> dict[tuple[int, ...], list[str]]:
    """Check every tail record; return kernel -> [record ids] map."""
    types = {r.get("type") for r in records}
    assert types == EXPECTED_TYPES[branch], (branch, sorted(types))

    tail_records = [
        r
        for r in records
        if r.get("type", "").startswith("strict_") or "pure_parametric_tail" in r.get("type", "")
    ]
    seen: dict[str, list[tuple[int, ...]]] = {}
    kernel_users: dict[tuple[int, ...], list[str]] = {}
    for record in tail_records:
        assert record["B"] == B_EXPECTED, record["id"]
        assert record["M"] == M_EXPECTED, record["id"]
        kernels = record_kernels(record)
        seen[record["id"]] = kernels
        for kernel in kernels:
            assert len(kernel) == 2, record["id"]
            # REPRODUCE: the accepted inequality is exactly true.
            assert tail_ok_fraction(kernel, B_EXPECTED, M_EXPECTED), record["id"]
            assert tail_ok_integer(kernel, B_EXPECTED, M_EXPECTED), record["id"]
            # VACUITY: total budget below the paper's own support floor.
            assert len(kernel) + M_EXPECTED < FLOOR, record["id"]
            kernel_users.setdefault(kernel, []).append(record["id"])
        # Stored endpoint values must match the recomputation.
        if "endpoint_fraction" in record:
            num, den = record["endpoint_fraction"].split("/")
            stored = Fraction(int(num), int(den))
            recomputed = envelope(tuple(record["pure_kernel"])) * Fraction(59, 58) ** 18
            assert stored == recomputed, record["id"]
        if "endpoint_decimal" in record:
            recomputed = envelope(tuple(record["pure_kernel"])) * Fraction(59, 58) ** 18
            assert abs(float(record["endpoint_decimal"]) - float(recomputed)) < 1e-12, record["id"]

    expected = {k: [tuple(t) for t in v] for k, v in EXPECTED_KERNELS[branch].items()}
    assert seen == expected, (branch, seen)
    return kernel_users


def selftest() -> None:
    primes = primes_below(200)
    # Exact envelope value.
    assert envelope((17, 103)) == Fraction(17 * 103, 16 * 102)
    # The two inequality implementations agree on a grid.
    for kernel in [(11, 13), (17, 103), (13, 337), (3,), (59, 61)]:
        for m in range(0, 41):
            assert tail_ok_fraction(kernel, 59, m) == tail_ok_integer(kernel, 59, m)
    # Hand-checked small case: H({3}) = 3/2, B = 5.
    # M=1: (3/2)(5/4) = 15/8 < 2.  M=2: (3/2)(25/16) = 75/32 >= 2.
    assert m_max((3,), 5) == 1
    # Hand-checked witness: H({3}) * 5/4 = 15/8 < 2; * 7/6 = 35/16 >= 2.
    count, witness = distinct_prime_witness((3,), 5, primes)
    assert (count, witness) == (2, [5, 7])
    # The witness search must skip kernel members.
    count_skip, witness_skip = distinct_prime_witness((3, 5), 5, primes)
    assert 5 not in witness_skip and witness_skip[0] == 7
    # Vacuity classifier: 2 + 18 = 20 < 27 flagged, 2 + 25 = 27 not flagged.
    assert 2 + 18 < FLOOR
    assert not (2 + 25 < FLOOR)
    # A record whose M makes the inequality fail must be rejected.
    assert not tail_ok_fraction((17, 103), 59, 40)
    bad = {
        "type": "strict_q17_forced_or_pure_tail_closure",
        "id": "synthetic",
        "mode": "forced",
        "K_base": [17],
        "forced_prime_lower_bound": 103,
        "B": 59,
        "M": 40,
    }
    for kernel in record_kernels(bad):
        assert not tail_ok_fraction(kernel, bad["B"], bad["M"])
    # Missing paper snippet must be detected.
    try:
        check_paper("this text lacks the support floor table")
    except AssertionError:
        pass
    else:
        raise AssertionError("check_paper accepted text without the floor")
    print("SELFTEST OK: envelope, dual inequality, M_max, witness, vacuity tests passed")


def check_paper(text: str) -> None:
    for snippet in PAPER_SNIPPETS:
        assert snippet in text, f"paper: missing audited clause {snippet!r}"


def main(argv: list[str]) -> int:
    if len(argv) == 2 and argv[1] == "--selftest":
        selftest()
        return 0
    if len(argv) != 2:
        print(__doc__)
        return 2
    repo = Path(argv[1]).resolve()
    try:
        selftest()
        assert run(repo, "git", "rev-parse", "HEAD") == EXPECTED_COMMIT
        assert run(repo, "git", "describe", "--tags", "--exact-match") == EXPECTED_TAG
        assert run(repo, "git", "status", "--porcelain") == ""

        check_paper((repo / "arxiv_q5_q17_closure.tex").read_text(encoding="utf-8"))

        primes = primes_below(SIEVE_LIMIT)
        kernel_users: dict[tuple[int, ...], list[str]] = {}
        for branch in ("q11", "q13", "q17"):
            records = [
                json.loads(line)
                for line in (repo / f"{branch}_master_bundle.jsonl").read_text().splitlines()
                if line.strip()
            ]
            for kernel, users in audit_bundle(branch, records).items():
                kernel_users.setdefault(kernel, []).extend(users)

        assert set(kernel_users) == set(EXPECTED_BOUNDS), sorted(kernel_users)
        report = {}
        for kernel in sorted(kernel_users):
            mm = m_max(kernel, B_EXPECTED)
            count, witness = distinct_prime_witness(kernel, B_EXPECTED, primes)
            assert (mm, count) == EXPECTED_BOUNDS[kernel], (kernel, mm, count)
            # The repair band [FLOOR - |K|, M_max] must be nonempty for the
            # vacuity finding to be repairable-in-principle at this B; report
            # it either way rather than assuming.
            needed = FLOOR - len(kernel)
            report[kernel] = {
                "records": kernel_users[kernel],
                "M_release": M_EXPECTED,
                "M_max": mm,
                "slots_required_by_floor": needed,
                "repair_band": [needed, mm] if needed <= mm else None,
                "distinct_prime_witness_count": count,
                "witness_last_prime": witness[-1],
            }

        for kernel, row in sorted(report.items()):
            print(
                f"kernel {kernel}: M_release={row['M_release']} "
                f"M_max={row['M_max']} floor_slots={row['slots_required_by_floor']} "
                f"repair_band={row['repair_band']} "
                f"m_w={row['distinct_prime_witness_count']} "
                f"(last witness prime {row['witness_last_prime']}) "
                f"records={len(row['records'])}"
            )
    except (AssertionError, OSError, ValueError) as exc:
        print(f"AUDIT FAIL: {exc}")
        return 1

    print("AUDIT OK: all tail records in q11/q13/q17 have |K|=2, B=59, M=18")
    print("Verified: every accepted inequality H(K)*(59/58)^18<2 reproduced exactly")
    print("Verified: every record's support budget |K|+M=20 is below the paper's")
    print("         own omega(N)>=27 floor for these branches (cor:support-floors)")
    print("Verified: no other record type exists in these bundles to close the")
    print("         omega(N)>=27 region")
    print("Conclusion: the tail-envelope closures apply only to a sub-branch the")
    print("         paper's own floor proves empty; the branch closures for")
    print("         q=11,13,17 do not follow from the frozen release")
    print("Conclusion: for each kernel, budgets M>M_max fail the released")
    print("            inequality, while the static threshold/avoidance data")
    print("            admit arbitrarily large support sets; the release does")
    print("            not prove the needed count bound")
    print("Repair remains possible if richer branch structure proves a count")
    print("bound in the reported [floor_slots, M_max] band")
    print("Not decided: the mathematical truth of the branch-closure propositions")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
