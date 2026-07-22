#!/usr/bin/env python3
"""Audit whether the pinned 2607.04365 release proves its tail-count inputs.

This is deliberately narrower than a verdict on the paper.  It checks the
released artifact's verifier contract: whether branch-specific cardinality
data are reconstructed, or merely read as certificate fields.  It also makes
two semantics-destroying mutations to fields presented as tail provenance and
requires the released branch wrappers to continue accepting the bundles.

Usage:
  python3 checks/audit_tail_count_provenance.py /path/to/release-checkout
"""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

from audit_2607_04365 import EXPECTED_COMMIT, EXPECTED_TAG, run


TERMINALS = {
    "q5": "q=5 branch inventory exhausted",
    "q7": "q=7 branch inventory exhausted",
    "q11": "q=11 branch inventory exhausted",
    "q13": "q=13 branch inventory exhausted",
    "q17": "q=17 branch inventory exhausted",
}

WRAPPERS = {
    "q5": "q5_branch_closure_verifier_strict.py",
    "q7": "q7_branch_closure_verifier.py",
    "q11": "q11_branch_closure_verifier.py",
    "q13": "q13_branch_closure_verifier.py",
    "q17": "q17_branch_closure_verifier.py",
}


def read_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def write_jsonl(path: Path, records: list[dict]) -> None:
    path.write_text("".join(json.dumps(r, separators=(",", ":")) + "\n" for r in records))


def numeric_m(record: dict) -> int | None:
    value = record.get("M", record.get("tail_count_bound"))
    return value if isinstance(value, int) and not isinstance(value, bool) else None


def run_wrapper(repo: Path, branch: str, bundle: Path) -> None:
    result = subprocess.run(
        [sys.executable, str(repo / WRAPPERS[branch]), str(bundle)],
        cwd=repo,
        text=True,
        capture_output=True,
        timeout=120,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert TERMINALS[branch] in result.stdout.splitlines(), result.stdout


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__)
        return 2
    repo = Path(argv[1]).resolve()
    try:
        assert run(repo, "git", "rev-parse", "HEAD") == EXPECTED_COMMIT
        assert run(repo, "git", "describe", "--tags", "--exact-match") == EXPECTED_TAG
        assert run(repo, "git", "status", "--porcelain") == ""

        bundles = {q: read_jsonl(repo / f"{q}_master_bundle.jsonl") for q in TERMINALS}
        summaries: dict[str, dict] = {}
        for branch, records in bundles.items():
            with_m = [r for r in records if numeric_m(r) is not None]
            tail_records = [r for r in records if r.get("type") == "tail_count_certificate"]
            summaries[branch] = {
                "records": len(records),
                "records_with_numeric_M": len(with_m),
                "numeric_M_values": dict(sorted(Counter(numeric_m(r) for r in with_m).items())),
                "tail_count_records": len(tail_records),
                "symbolic_tail_records": sum(r.get("symbolic") is True for r in tail_records),
                "numeric_tail_records": sum(numeric_m(r) is not None for r in tail_records),
                "tail_records_with_branch_ledger": sum("branch_ledger" in r for r in tail_records),
                "tail_records_with_unresolved_slots": sum("unresolved_slots" in r for r in tail_records),
            }

        # Q5 presents four fields as local tail provenance in 97 records.  The
        # generic verifier never reads them in verify_tail_count_certificate.
        # Destroy their asserted relations while preserving field types.
        q5 = bundles["q5"]
        q5_mutated = 0
        for record in q5:
            if record.get("type") != "tail_count_certificate":
                continue
            touched = False
            if "M_t_plus_1" in record:
                record["M_t_plus_1"] = 1_000_000
                touched = True
            if "child_count_bound" in record:
                record["child_count_bound"] = 1_000_000
                touched = True
            if "forced_set" in record:
                record["forced_set"] = []
                touched = True
            if "new_forced_cofactors" in record:
                record["new_forced_cofactors"] = []
                touched = True
            q5_mutated += touched
        assert q5_mutated == 97, q5_mutated

        # Q7's six older records offer only prose-like symbolic strings.  Make
        # those strings mathematically meaningless while keeping them strings.
        q7 = bundles["q7"]
        q7_mutated = 0
        for record in q7:
            if record.get("type") != "tail_count_certificate" or record.get("symbolic") is not True:
                continue
            record["tail_set"] = "NOT A DEFINED SET"
            record["bound"] = "NOT A CARDINALITY BOUND"
            record["statement"] = "NO MATHEMATICAL CLAIM"
            q7_mutated += 1
        assert q7_mutated == 6, q7_mutated

        with tempfile.TemporaryDirectory(prefix="opn-tail-audit-") as temp:
            temp_path = Path(temp)
            q5_path = temp_path / "q5-mutated.jsonl"
            q7_path = temp_path / "q7-mutated.jsonl"
            write_jsonl(q5_path, q5)
            write_jsonl(q7_path, q7)
            run_wrapper(repo, "q5", q5_path)
            run_wrapper(repo, "q7", q7_path)

        paper = (repo / "arxiv_q5_q17_closure.tex").read_text()
        asserted = [
            "at most \\(M\\) such further support-prime slots remain",
            "specific node, kernel tuple, and branch ledger named in that record",
        ]
        for phrase in asserted:
            assert phrase in paper, phrase

        # Pin the decisive implementation behavior instead of attempting a
        # fragile parser for Python source.
        generic = (repo / "cert_verifier_domain_extension_parametric_q5_all_q5n.py").read_text()
        assert 'M = int_value(raw_m, "tail_count_bound")' in generic
        assert "lhs = h * (Fraction(B, B - 1) ** M)" in generic
        assert 'str_value(tail_set, "tail_set")' in generic
        assert 'isinstance(bound, (str, int))' in generic
    except (AssertionError, OSError, ValueError, subprocess.SubprocessError) as exc:
        print(f"AUDIT FAIL: {exc}")
        return 1

    print(json.dumps(summaries, sort_keys=True))
    print("AUDIT OK: 97 q5 provenance-field mutations still accepted")
    print("AUDIT OK: 6 q7 semantics-destroying symbolic mutations still accepted")
    print("Verified: released wrappers validate supplied M inequalities, not tail cardinality")
    print("Not decided: the branch-specific tail-cardinality propositions themselves")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
