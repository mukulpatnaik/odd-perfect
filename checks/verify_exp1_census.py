#!/usr/bin/env python3
"""Verify two independent censuses of the Euler exponent-one quotient.

The searched domain is every positive odd m <= LIMIT.  A hit satisfies

    k = sigma(m^2) / (2*m^2 - sigma(m^2))

with positive denominator and integral k.  This is only the distinguished
prime exponent-one branch; a hit is not an OPN unless k is prime, coprime to m,
and satisfies the usual role conditions.

Usage:
  python3 checks/verify_exp1_census.py --selftest
  python3 checks/verify_exp1_census.py first.jsonl second.jsonl
"""

from __future__ import annotations

import json
import math
import subprocess
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parent
SOURCES = [ROOT / "exp1_census_segmented.cpp", ROOT / "exp1_census_recursive.cpp"]


def factor(n: int) -> list[tuple[int, int]]:
    result = []
    p = 2
    while p * p <= n:
        if n % p:
            p = 3 if p == 2 else p + 2
            continue
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        result.append((p, e))
        p = 3 if p == 2 else p + 2
    if n > 1:
        result.append((n, 1))
    return result


def sigma_square(n: int) -> int:
    value = 1
    for p, e in factor(n):
        value *= (p ** (2 * e + 1) - 1) // (p - 1)
    return value


def is_prime_64(n: int) -> bool:
    if n < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for p in small:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    # Deterministic for unsigned 64-bit integers.
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def load(path: Path) -> tuple[dict, list[dict]]:
    rows = [json.loads(line) for line in path.read_text().splitlines() if line.strip()]
    assert rows, f"empty census: {path}"
    header, hits = rows[0], rows[1:]
    expected_header = {
        "implementation", "limit", "odd_processed", "positive_denominator",
        "sum_sigma_mod_2^64", "weighted_sigma_mod_2^64", "integral_count",
    }
    assert set(header) == expected_header, f"bad header fields: {path}"
    assert header["integral_count"] == len(hits), f"bad hit count: {path}"
    assert header["odd_processed"] == (header["limit"] + 1) // 2, f"incomplete domain count: {path}"
    assert [r["m"] for r in hits] == sorted({r["m"] for r in hits}), f"unordered/duplicate hits: {path}"
    return header, hits


def verify(path_a: Path, path_b: Path) -> tuple[dict, list[dict]]:
    head_a, hits_a = load(path_a)
    head_b, hits_b = load(path_b)
    assert head_a["implementation"] != head_b["implementation"], "same implementation named twice"
    for key in head_a.keys() - {"implementation"}:
        assert head_a[key] == head_b[key], f"independent implementations disagree on {key}"
    assert hits_a == hits_b, "independent implementations disagree on hit records"

    for record in hits_a:
        assert set(record) == {"m", "sigma_m2", "denominator", "k", "gcd_m_k"}
        m = record["m"]
        assert 1 <= m <= head_a["limit"] and m % 2 == 1
        sigma = sigma_square(m)
        denominator = 2 * m * m - sigma
        assert denominator > 0
        assert sigma % denominator == 0
        k = sigma // denominator
        assert record == {
            "m": m, "sigma_m2": sigma, "denominator": denominator,
            "k": k, "gcd_m_k": math.gcd(m, k),
        }
    return head_a, hits_a


def compile_and_run(limit: int, directory: Path) -> list[Path]:
    outputs = []
    for source in SOURCES:
        binary = directory / source.stem
        subprocess.run(
            ["g++", "-O3", "-std=c++17", "-Wall", "-Wextra", "-pedantic", str(source), "-o", str(binary)],
            check=True,
        )
        output = directory / f"{source.stem}.jsonl"
        with output.open("w") as handle:
            subprocess.run([str(binary), str(limit)], stdout=handle, check=True, timeout=120)
        outputs.append(output)
    return outputs


def selftest() -> None:
    with tempfile.TemporaryDirectory(prefix="opn-exp1-selftest-") as temp:
        paths = compile_and_run(10_000, Path(temp))
        header, hits = verify(*paths)
        naive_hits = []
        positive = 0
        sum_sigma = weighted = 0
        mask = (1 << 64) - 1
        for m in range(1, 10_001, 2):
            sigma = sigma_square(m)
            sum_sigma = (sum_sigma + sigma) & mask
            weighted = (weighted + sigma * m) & mask
            denominator = 2 * m * m - sigma
            if denominator <= 0:
                continue
            positive += 1
            if sigma % denominator == 0:
                naive_hits.append(m)
        assert [r["m"] for r in hits] == naive_hits
        assert header["positive_denominator"] == positive
        assert header["sum_sigma_mod_2^64"] == sum_sigma
        assert header["weighted_sigma_mod_2^64"] == weighted
        assert any(r["m"] == 3003 and r["k"] == 22021 for r in hits)

        # The parser must reject both an omitted hit and a falsified quotient.
        rows = paths[0].read_text().splitlines()
        bad = Path(temp) / "bad.jsonl"
        bad.write_text("\n".join(rows[:-1]) + "\n")
        try:
            load(bad)
        except AssertionError:
            pass
        else:
            raise AssertionError("truncated census accepted")
        tampered = [json.loads(x) for x in rows]
        tampered[1]["k"] += 1
        bad.write_text("".join(json.dumps(x) + "\n" for x in tampered))
        try:
            verify(bad, paths[1])
        except AssertionError:
            pass
        else:
            raise AssertionError("tampered quotient accepted")


def main(argv: list[str]) -> int:
    try:
        if argv[1:] == ["--selftest"]:
            selftest()
            print("SELFTEST OK: two implementations agree with naive census through 10000")
            return 0
        if len(argv) != 3:
            print(__doc__)
            return 2
        header, hits = verify(Path(argv[1]), Path(argv[2]))
    except (AssertionError, OSError, ValueError, subprocess.SubprocessError) as exc:
        print(f"VERIFY FAIL: {exc}")
        return 1

    prime_hits = [r for r in hits if r["gcd_m_k"] == 1 and is_prime_64(r["k"])]
    desc = next((r for r in hits if r["m"] == 3003), None)
    print(json.dumps(header, sort_keys=True))
    print(f"Verified: {len(hits)} integral positive-denominator quotients")
    print(f"Verified: {len(prime_hits)} have prime k coprime to m")
    print(f"Verified: Descartes record {json.dumps(desc, sort_keys=True)}")
    print("prime-coprime records: " + json.dumps(prime_hits, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
