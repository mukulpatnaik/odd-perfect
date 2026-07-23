#!/usr/bin/env python3
"""Exact finite controls for the round-11 row-intersection proposal.

Scope:
  * verify the displayed 5^5 / 67^20 sigma factorizations and primalities;
  * verify that 7 and 31 have odd valuation in sigma(67^20); and
  * independently enumerate the finite DGG network certificate which
    motivated the closure-complete representation rule.

This is a regression checker for two named finite controls.  It does not
search for an odd perfect number or prove a row-intersection inequality.
"""

from __future__ import annotations

import argparse
from itertools import product


def sigma_prime_power(p: int, exponent: int) -> int:
    return (p ** (exponent + 1) - 1) // (p - 1)


def valuation(n: int, prime: int) -> int:
    value = 0
    while n % prime == 0:
        n //= prime
        value += 1
    return value


def is_prime_u64(n: int) -> bool:
    """Deterministic Miller--Rabin for n < 2^64."""

    if n < 2:
        return False
    small_primes = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for prime in small_primes:
        if n % prime == 0:
            return n == prime

    odd_part = n - 1
    power_of_two = 0
    while odd_part % 2 == 0:
        odd_part //= 2
        power_of_two += 1

    for base in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if base % n == 0:
            continue
        witness = pow(base, odd_part, n)
        if witness in (1, n - 1):
            continue
        for _ in range(power_of_two - 1):
            witness = witness * witness % n
            if witness == n - 1:
                break
        else:
            return False
    return True


def verify_euler_bridge_control() -> None:
    bridge_factors = {3: 2, 7: 1, 31: 1}
    row_factors = {
        3: 1,
        7: 3,
        31: 1,
        43: 1,
        175897: 1,
        522061: 1,
        511067593: 1,
        52399044853: 1,
    }

    assert sigma_prime_power(5, 5) // 2 == product_from_factorization(
        bridge_factors
    )
    row_value = sigma_prime_power(67, 20)
    assert row_value == product_from_factorization(row_factors)
    assert all(is_prime_u64(prime) for prime in row_factors)
    assert valuation(row_value, 7) == 3
    assert valuation(row_value, 31) == 1

    # Tampering controls: the neighboring exponent and a changed large factor
    # must not pass the displayed identities.
    assert sigma_prime_power(67, 18) != product_from_factorization(row_factors)
    tampered = dict(row_factors)
    tampered[52399044853] = 2
    assert row_value != product_from_factorization(tampered)


def product_from_factorization(factors: dict[int, int]) -> int:
    value = 1
    for prime, exponent in factors.items():
        value *= prime**exponent
    return value


def enumerate_paths(
    source: str, target: str, adjacency: dict[str, tuple[str, ...]]
) -> list[tuple[tuple[str, str], ...]]:
    paths: list[tuple[tuple[str, str], ...]] = []

    def visit(vertex: str, vertices: tuple[str, ...]) -> None:
        if vertex == target:
            paths.append(tuple(zip(vertices, vertices[1:])))
            return
        for successor in adjacency.get(vertex, ()):
            if successor not in vertices:
                visit(successor, vertices + (successor,))

    visit(source, (source,))
    return paths


def verify_dgg_control() -> None:
    arcs = (
        ("s", "t1"),
        ("s", "t2"),
        ("s", "u"),
        ("u", "t3"),
        ("u", "v"),
        ("v", "t1"),
        ("v", "w"),
        ("w", "t2"),
        ("w", "t3"),
    )
    fractional_load = dict(zip(arcs, (10, 6, 24, 10, 14, 5, 9, 4, 5)))
    unit_cost = dict(zip(arcs, (2, 3, 0, 2, 0, 0, 0, 0, 0)))
    demands = {"t1": 15, "t2": 10, "t3": 15}
    max_demand = max(demands.values())

    adjacency_lists: dict[str, list[str]] = {}
    for tail, head in arcs:
        adjacency_lists.setdefault(tail, []).append(head)
    adjacency = {
        vertex: tuple(successors)
        for vertex, successors in adjacency_lists.items()
    }
    paths = {
        target: enumerate_paths("s", target, adjacency) for target in demands
    }
    assert {target: len(options) for target, options in paths.items()} == {
        "t1": 2,
        "t2": 2,
        "t3": 2,
    }

    fractional_cost = sum(
        fractional_load[arc] * unit_cost[arc] for arc in arcs
    )
    assert fractional_cost == 58

    routings = []
    targets = tuple(demands)
    for choices in product(*(paths[target] for target in targets)):
        loads = {arc: 0 for arc in arcs}
        cost = 0
        for target, path in zip(targets, choices):
            demand = demands[target]
            for arc in path:
                loads[arc] += demand
                cost += demand * unit_cost[arc]
        good = all(
            loads[arc] <= fractional_load[arc] + max_demand for arc in arcs
        )
        routings.append((cost, good))

    assert len(routings) == 8
    good_costs = [cost for cost, good in routings if good]
    assert len(good_costs) == 4
    assert min(good_costs) == 60
    assert min(good_costs) > fractional_cost


def selftest() -> None:
    verify_euler_bridge_control()
    verify_dgg_control()
    print("SELFTEST OK: DGG and Euler-bridge controls verified")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--selftest", action="store_true")
    args = parser.parse_args()
    if not args.selftest:
        parser.error("this checker currently supports only --selftest")
    selftest()


if __name__ == "__main__":
    main()
