#!/usr/bin/env python3
"""Exact controls for maximal-prime reciprocal supplier rigidity.

The theorem documented in reports/MAXIMAL_PRIME_RECIPROCITY.md is a proof,
not a bounded computation.  If R is the largest prime divisor of an odd
perfect number and two incoming suppliers a,b<R are inverse modulo R, then
at most one of their edges into R can have valuation greater than one.

This file checks only the elementary congruence behind that theorem, the
resulting order-stratum capacity inequality for primes below a stated bound,
and the exact 7 -> 3 -> 11 -> 7 motif at target 19.  It does not search for
odd perfect numbers and it does not prove the transfer from OPNs.

Usage:
  python3 checks/maximal_prime_reciprocity.py --selftest
  python3 checks/maximal_prime_reciprocity.py --prime-limit 1000
"""

from __future__ import annotations

import argparse
import json
from collections import defaultdict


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


def valuation(n: int, p: int) -> int:
    if n <= 0 or p <= 1:
        raise ValueError("valuation expects n > 0 and p > 1")
    out = 0
    while n % p == 0:
        n //= p
        out += 1
    return out


def sigma_prime_power(p: int, exponent: int) -> int:
    if p <= 1 or exponent < 0:
        raise ValueError("p must exceed 1 and exponent must be nonnegative")
    return (p ** (exponent + 1) - 1) // (p - 1)


def multiplicative_order(a: int, p: int) -> int:
    if not 0 < a < p or not is_prime(p):
        raise ValueError("require prime p and 0 < a < p")
    value = 1
    for d in range(1, p):
        value = value * a % p
        if value == 1:
            return d
    raise AssertionError("Fermat's theorem failed")


def fermat_quotient(a: int, p: int) -> int:
    """Return (a^(p-1)-1)/p modulo p for gcd(a,p)=1."""
    if not 0 < a < p or not is_prime(p):
        raise ValueError("require prime p and 0 < a < p")
    return ((a ** (p - 1) - 1) // p) % p


def reciprocal_record(p: int, a: int) -> dict[str, int | bool]:
    if not is_prime(p) or not 1 < a < p - 1:
        raise ValueError("require prime p and 1 < a < p-1")
    b = pow(a, -1, p)
    d = multiplicative_order(a, p)
    if multiplicative_order(b, p) != d:
        raise AssertionError("inversion changed multiplicative order")
    k, remainder = divmod(a * b - 1, p)
    if remainder:
        raise AssertionError("inverse product is not 1 modulo p")
    lam_a = ((a ** d - 1) // p) % p
    lam_b = ((b ** d - 1) // p) % p
    w_a = valuation(a ** d - 1, p)
    w_b = valuation(b ** d - 1, p)
    return {
        "p": p,
        "a": a,
        "b": b,
        "order": d,
        "carry": k,
        "lambda_a": lam_a,
        "lambda_b": lam_b,
        "lambda_identity": (lam_a + lam_b - d * k) % p == 0,
        "fermat_a": fermat_quotient(a, p),
        "fermat_b": fermat_quotient(b, p),
        "weight_a": w_a,
        "weight_b": w_b,
        "exclusive_high_weight": min(w_a, w_b) == 1,
        "pair_capacity": w_a + w_b <= d,
    }


def exhaustive_control(prime_limit: int) -> dict[str, int]:
    """Check every nontrivial reciprocal residue pair for p <= prime_limit."""
    if prime_limit < 3:
        raise ValueError("prime_limit must be at least 3")
    primes_checked = 0
    pairs_checked = 0
    strata_checked = 0
    for p in range(3, prime_limit + 1, 2):
        if not is_prime(p):
            continue
        primes_checked += 1
        by_order: dict[int, list[int]] = defaultdict(list)
        for a in range(2, p - 1):
            d = multiplicative_order(a, p)
            by_order[d].append(a)
            b = pow(a, -1, p)
            if a < b:
                record = reciprocal_record(p, a)
                assert record["lambda_identity"]
                assert record["exclusive_high_weight"]
                assert record["pair_capacity"]
                assert 1 <= record["carry"] <= p - 2
                pairs_checked += 1

        for d, residues in by_order.items():
            # Every d>2 stratum partitions into reciprocal pairs.  Giving
            # every residue its actual base-order valuation must obey the
            # uniform consequence sum weights <= phi(d)*d/2.
            if d <= 2:
                continue
            strata_checked += 1
            weights = [valuation(a ** d - 1, p) for a in residues]
            assert len(residues) % 2 == 0
            assert sum(weights) <= len(residues) * d // 2

    return {
        "prime_limit": prime_limit,
        "primes_checked": primes_checked,
        "reciprocal_pairs_checked": pairs_checked,
        "order_strata_checked": strata_checked,
    }


def motif_control() -> dict[str, int | bool]:
    pair = reciprocal_record(19, 7)
    return {
        "sigma_7_2": sigma_prime_power(7, 2),
        "sigma_3_4": sigma_prime_power(3, 4),
        "sigma_11_2": sigma_prime_power(11, 2),
        "seven_times_eleven": 7 * 11,
        "inverse_mod_19": 7 * 11 % 19 == 1,
        "common_order": pair["order"],
        "carry": pair["carry"],
        "lambda_7": pair["lambda_a"],
        "lambda_11": pair["lambda_b"],
        "weight_7_to_19": valuation(sigma_prime_power(7, 2), 19),
        "weight_11_to_19": valuation(sigma_prime_power(11, 2), 19),
        "pair_capacity": pair["pair_capacity"],
    }


def selftest() -> None:
    motif = motif_control()
    assert motif == {
        "sigma_7_2": 57,
        "sigma_3_4": 121,
        "sigma_11_2": 133,
        "seven_times_eleven": 77,
        "inverse_mod_19": True,
        "common_order": 3,
        "carry": 4,
        "lambda_7": 18,
        "lambda_11": 13,
        "weight_7_to_19": 1,
        "weight_11_to_19": 1,
        "pair_capacity": True,
    }

    # Positive Wieferich control: 3^5 == 1 (mod 11^2).  Its inverse 4
    # has the same order 5 but only valuation one, as the theorem predicts.
    exceptional = reciprocal_record(11, 3)
    assert exceptional["b"] == 4
    assert exceptional["order"] == 5
    assert exceptional["weight_a"] == 2
    assert exceptional["weight_b"] == 1
    assert exceptional["lambda_a"] == 0
    assert exceptional["lambda_b"] == 5
    assert exceptional["lambda_identity"]
    assert exceptional["exclusive_high_weight"]
    assert exceptional["pair_capacity"]

    # Tampering controls.
    assert 7 * 12 % 19 != 1
    assert fermat_quotient(7, 19) != 0
    assert fermat_quotient(11, 19) != 0
    assert valuation(3 ** 5 - 1, 11) == 2
    assert valuation(4 ** 5 - 1, 11) == 1

    counts = exhaustive_control(200)
    assert counts == {
        "prime_limit": 200,
        "primes_checked": 45,
        "reciprocal_pairs_checked": 2045,
        "order_strata_checked": 263,
    }
    print("SELFTEST OK: reciprocal-supplier congruence and motif controls passed")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--selftest", action="store_true")
    parser.add_argument("--prime-limit", type=int)
    args = parser.parse_args()
    if not args.selftest and args.prime_limit is None:
        parser.error("choose --selftest or --prime-limit LIMIT")
    if args.selftest:
        selftest()
    if args.prime_limit is not None:
        print(json.dumps({
            "scope": ("all reciprocal residue pairs 1<a,b<p-1 and all "
                      "exact-order strata for odd primes p <= prime_limit"),
            **exhaustive_control(args.prime_limit),
            "proof_status": ("bounded exact regression; the OPN theorem is "
                             "proved in reports/MAXIMAL_PRIME_RECIPROCITY.md"),
        }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
