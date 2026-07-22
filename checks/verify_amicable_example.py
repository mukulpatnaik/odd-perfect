#!/usr/bin/env python3
"""Exact regression for the smallest odd-odd amicable pair used as a lead."""

from math import gcd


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


def sigma(n: int) -> int:
    value = 1
    for p, e in factor(n):
        value *= (p ** (e + 1) - 1) // (p - 1)
    return value


def main() -> None:
    a, b = 12285, 14595
    assert factor(a) == [(3, 3), (5, 1), (7, 1), (13, 1)]
    assert factor(b) == [(3, 1), (5, 1), (7, 1), (139, 1)]
    assert sigma(a) == sigma(b) == a + b == 26880
    assert sigma(a) - a == b and sigma(b) - b == a
    assert gcd(a, b) == 105
    print("Verified: (12285,14595) is odd amicable; sigma values 26880; gcd 105")


if __name__ == "__main__":
    main()
