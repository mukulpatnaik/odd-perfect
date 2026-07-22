#!/usr/bin/env python3
"""Reproduce the release-integrity observations for arXiv:2607.04365.

This audits a local checkout of the authors' certificate repository.  Success
means that the audit observations were reproduced: the checkout is the named
tag/commit, the same twelve manifest entries mismatch by the same hashes, all
five released entry points print their promised terminal line, and the pinned
paper/code still contain the audited tail-count interfaces.  It does not prove
or disprove the paper's mathematical result.

Usage:
  python3 checks/audit_2607_04365.py /path/to/opn-small-prime-closure-certificates
"""

from __future__ import annotations

import hashlib
import subprocess
import sys
from pathlib import Path


EXPECTED_COMMIT = "4f59cde9ca5b0562565109ff562130770ba92b7c"
EXPECTED_TAG = "C-small-2026-07"

OBSERVED_MISMATCHES = {
    "arxiv_q5_expanded_detail.tex": "a096e196b8c2676f3c252a8dafa1532a96f916136d46d6d00c5d249c24d78d61",
    "cert_verifier_domain_extension_parametric_q5_all_q5n.py": "8bb4066d43586936c90520c8131c8834be259521941de962a1b110a65d20120c",
    "cert_verifier_q5_strict.py": "1f076ec59c1984e9cdcb43dd0abdf22cfea148fbb47546881c69ab5b6fd3e5b8",
    "cert_verifier_q7_strict.py": "7d22609ad2212c501a63bf5617bf84bfbafa8282f32a4f0b7cb8f663535e2002",
    "q11_branch_closure_verifier.py": "ce726570a1beeabb6cbf04e00f336dd449a8895848d575e21a19c554bdf81d95",
    "q11_master_bundle.jsonl": "f0c0c95422b40c9f625d1eb0e8df103da9059b8dac2b8ab13202edadd034c17d",
    "q13_branch_closure_verifier.py": "9b9f1f4753f74c5ba3365f052625d91ba0d1a36f357f9259ddcc078b75fa77cc",
    "q13_master_bundle.jsonl": "baf89e130d80b9219ec1daf92813ecb37179600dc1e1f6312c61cef9ad7378db",
    "q5_branch_closure_verifier_strict.py": "23bb16b7a76691901781784f7071625c837f7d3a53918388e3d0d0a13906ee81",
    "q5_master_bundle.jsonl": "148ac889b9dd8271bf741144bddb7635d1ec3c9103cb470d06ea5af810730ea9",
    "q7_branch_closure_verifier.py": "c6ab6a8ec2d8ce078ad4b0e0dbf7b13eb3ee67c09d5780fdc545ac798e713850",
    "q7_master_bundle.jsonl": "02b0099700491f560bd6b7b7061d3da0b20e21890fbb9b85276e2b300f23fd6f",
}

ENTRY_POINTS = [
    ("q5_branch_closure_verifier_strict.py", "q5_master_bundle.jsonl", "q=5 branch inventory exhausted"),
    ("q7_branch_closure_verifier.py", "q7_master_bundle.jsonl", "q=7 branch inventory exhausted"),
    ("q11_branch_closure_verifier.py", "q11_master_bundle.jsonl", "q=11 branch inventory exhausted"),
    ("q13_branch_closure_verifier.py", "q13_master_bundle.jsonl", "q=13 branch inventory exhausted"),
    ("q17_branch_closure_verifier.py", "q17_master_bundle.jsonl", "q=17 branch inventory exhausted"),
]

PINNED_CODE_SNIPPETS = {
    "q17_branch_closure_verifier.py": [
        "M = rec.get('M')",
        "assert B == 59 and M == 18",
        "return H(kernel) * tail(B, M)",
    ],
    "q11_branch_closure_verifier.py": ["B = rec.get('B'); M = rec.get('M')"],
    "q13_branch_closure_verifier.py": ["B = rec.get('B'); M = rec.get('M')"],
    "cert_verifier_q5_strict.py": [
        'M = int_field(record, "M") if "M" in record else int_field(record, "tail_count_bound")',
        "exact_H(K) * (Fraction(B, B - 1) ** M)",
    ],
    "cert_verifier_q7_strict.py": [
        "tail_value(kernel, rec.get('B'), rec.get('M'))",
        "rec.get('M') != M_EXPECTED",
    ],
}

PAPER_SNIPPETS = [
    r"\Hfun(K_{\rm env})",
    "most \\(M\\) such remaining primes can occur",
    r"\left(\frac{B}{B-1}\right)^M<2",
    "It is release data: each strict frontier",
]


def run(repo: Path, *args: str) -> str:
    result = subprocess.run(
        args, cwd=repo, text=True, capture_output=True, timeout=120, check=False
    )
    if result.returncode != 0:
        raise AssertionError(
            f"command failed ({result.returncode}): {' '.join(args)}\n"
            f"stdout:\n{result.stdout}\nstderr:\n{result.stderr}"
        )
    return result.stdout.strip()


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__)
        return 2
    repo = Path(argv[1]).resolve()
    if not repo.is_dir():
        print(f"AUDIT FAIL: not a directory: {repo}")
        return 1

    try:
        commit = run(repo, "git", "rev-parse", "HEAD")
        tag = run(repo, "git", "describe", "--tags", "--exact-match")
        status = run(repo, "git", "status", "--porcelain")
        assert commit == EXPECTED_COMMIT, f"expected commit {EXPECTED_COMMIT}, got {commit}"
        assert tag == EXPECTED_TAG, f"expected tag {EXPECTED_TAG}, got {tag}"
        assert status == "", "checkout has local modifications or untracked files"

        manifest = {}
        for line in (repo / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
            expected, filename = line.split(maxsplit=1)
            manifest[filename] = expected
        observed = {name: sha256(repo / name) for name in manifest}
        mismatches = {name: value for name, value in observed.items() if value != manifest[name]}
        assert mismatches == OBSERVED_MISMATCHES, "manifest mismatch set or observed hashes changed"

        for script, bundle, terminal in ENTRY_POINTS:
            output = run(repo, sys.executable, script, bundle)
            assert terminal in output.splitlines(), f"{script}: missing terminal output {terminal!r}"

        for filename, snippets in PINNED_CODE_SNIPPETS.items():
            source = (repo / filename).read_text(encoding="utf-8")
            for snippet in snippets:
                assert snippet in source, f"{filename}: missing audited interface {snippet!r}"
        paper = (repo / "arxiv_q5_q17_closure.tex").read_text(encoding="utf-8")
        for snippet in PAPER_SNIPPETS:
            assert snippet in paper, f"paper: missing audited clause {snippet!r}"
    except (AssertionError, OSError, subprocess.SubprocessError, ValueError) as exc:
        print(f"AUDIT FAIL: {exc}")
        return 1

    print(f"AUDIT OK: {tag} at {commit}")
    print("Verified: exact 12-file SHA-256 mismatch reproduced")
    print("Verified: all five released verifier terminal lines reproduced")
    print("Verified: pinned paper premise and certificate-supplied M interfaces present")
    print("Not established: mathematical derivation of the branch-specific M bound")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
