#!/usr/bin/env python3
"""Exact controls for the Ljunggren pure-row rigidity lemma.

For an odd perfect number, call the row of a component p^a pure when
sigma(p^a) has only one distinct odd prime divisor.  The mathematical
result documented in reports/PURE_ROW_RIGIDITY.md is:

    If p^(2a) -> q^(2b) is a pure non-Euler row and q has no other
    incoming sigma row, then p^(2a) = 3^4 and q^(2b) = 11^2.

It is a consequence of Ljunggren's complete classification of square
repunits, not of a bounded computation.  This file supplies exact regression
controls only: it checks the exceptional row and its forced 7,19 branch, and
enumerates every square repunit up to a stated integer limit.  The bounded
scan is deliberately not presented as a proof of Ljunggren's theorem.

Usage:
  python3 checks/pure_row_rigidity.py --selftest
  python3 checks/pure_row_rigidity.py --scan-limit 1000000000000
"""

from __future__ import annotations

import argparse
import json
from math import isqrt


LJUNGGREN_SOLUTIONS = ((3, 5, 11), (7, 4, 20))


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def sigma_prime_power(p: int, exponent: int) -> int:
    if p <= 1 or exponent < 0:
        raise ValueError("p must exceed 1 and exponent must be nonnegative")
    return (p ** (exponent + 1) - 1) // (p - 1)


def valuation(n: int, p: int) -> int:
    if n <= 0 or p <= 1:
        raise ValueError("valuation expects n > 0 and p > 1")
    out = 0
    while n % p == 0:
        n //= p
        out += 1
    return out


def square_repunit_hits(limit: int):
    """Return all (base, length, root, value) with value <= limit.

    The repunit has length at least three and base at least two.  The base
    bound is exact because the shortest value is x^2+x+1.
    """
    if limit < 7:
        return []
    max_base = (isqrt(4 * limit - 3) - 1) // 2
    hits = []
    for base in range(2, max_base + 1):
        power = base * base
        value = 1 + base + power
        length = 3
        while value <= limit:
            root = isqrt(value)
            if root * root == value:
                hits.append((base, length, root, value))
            power *= base
            value += power
            length += 1
    return hits


def check_exceptional_motif():
    """Check 3^4 -> 11^2 -> {7,19} and the two refill parities."""
    first = sigma_prime_power(3, 4)
    second = sigma_prime_power(11, 2)
    return {
        "sigma_3_4": first,
        "sigma_11_2": second,
        "motif_primes_valid": all(is_prime(p) for p in (3, 7, 11, 19)),
        "first_row_exact": first == 11 ** 2,
        "second_row_exact": second == 7 * 19,
        "v7_from_11": valuation(second, 7),
        "v19_from_11": valuation(second, 19),
        "refill_needed_at_7": valuation(second, 7) % 2 == 1,
        "refill_needed_at_19": valuation(second, 19) % 2 == 1,
    }


def selftest() -> None:
    motif = check_exceptional_motif()
    assert motif == {
        "sigma_3_4": 121,
        "sigma_11_2": 133,
        "motif_primes_valid": True,
        "first_row_exact": True,
        "second_row_exact": True,
        "v7_from_11": 1,
        "v19_from_11": 1,
        "refill_needed_at_7": True,
        "refill_needed_at_19": True,
    }

    # Positive controls for Ljunggren's two solutions.
    for base, length, root in LJUNGGREN_SOLUTIONS:
        assert sigma_prime_power(base, length - 1) == root * root

    # Tampering and parity controls.
    assert sigma_prime_power(3, 3) != 11 ** 2
    assert sigma_prime_power(3, 4) != 13 ** 2
    assert sigma_prime_power(11, 2) != 7 ** 2
    assert valuation(133, 7) == valuation(133, 19) == 1
    assert valuation(133, 11) == 0
    assert is_prime(2) and is_prime(19)
    assert not is_prime(1) and not is_prime(21)

    # Bounded regression only.  Ljunggren, not this scan, proves completeness.
    hits = square_repunit_hits(10 ** 10)
    assert hits == [(3, 5, 11, 121), (7, 4, 20, 400)]
    assert square_repunit_hits(120) == []
    assert square_repunit_hits(121) == [(3, 5, 11, 121)]
    print("SELFTEST OK: pure-row motif and bounded square-repunit controls passed")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--selftest", action="store_true")
    parser.add_argument("--scan-limit", type=int)
    args = parser.parse_args()
    if not args.selftest and args.scan_limit is None:
        parser.error("choose --selftest or --scan-limit LIMIT")
    if args.selftest:
        selftest()
    if args.scan_limit is not None:
        hits = square_repunit_hits(args.scan_limit)
        print(json.dumps({
            "scope": ("all integer bases x >= 2 and lengths n >= 3 with "
                      "(x^n-1)/(x-1) <= limit"),
            "limit": args.scan_limit,
            "hits": [
                {"base": x, "length": n, "root": y, "value": value}
                for x, n, y, value in hits
            ],
            "proof_status": ("bounded exact regression; completeness over all "
                             "integers is Ljunggren's theorem"),
        }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
