#!/usr/bin/env python3
"""F5: exact sigma-closure topology enumeration for 3--4 slots.

A topology has n prime-power slots, with slot 0 distinguished as Euler.
For i != j, w[i][j] = v_{p_j}(sigma(p_i ** a_i)); a positive entry is
the directed edge i -> j.  The factor 2 is kept as a separate row:

    v_2(sigma(p_0 ** a_0)) = 1,
    v_2(sigma(p_i ** a_i)) = 0  (i != 0).

Exact topology-level balance is therefore

    a_j = sum_i w[i][j],

with a_0 == 1 (mod 4) and every other a_j positive and even.  No loop is
allowed because p does not divide sigma(p ** a).  This file deliberately
does NOT decide whether primes realize the row equations

    sigma(p_i ** a_i) = 2 ** [i == 0] * product_j p_j ** w[i][j].

Those are the later Diophantine layer.  In particular a one-target row is
a Nagell--Ljunggren-type equation, not a solved primitive.

The finite classification is of simple directed supports (the positions
w[i][j] > 0), up to permutations fixing the Euler slot.  Every retained
support is paired with a canonical minimal positive valuation matrix; all
of its balanced valuation matrices are described independently, column by
column, by positive compositions of 4u+1 at the Euler target and 2u at a
non-Euler target.

Two topology-level necessary conditions are imposed before realization:

* strong connectivity.  This follows from exact balance and sigma(M)>M:
  a sink strongly connected component without the Euler slot would have
  sigma(M)/M <= 1.  A sink containing the Euler slot can have no external
  inflow, since then sigma(M)/M = 2/R < 1 for an odd integer R >= 3.
  Hence the condensation has only one component.
* Dandapat--Hunsucker--Pomerance non-property-S condition. Their Theorem 1
  corollary gives at least one edge inside the induced non-Euler graph, hence
  at least two incident vertices. Theorem 2 gives the same threshold 2 for
  n=3,4 and is therefore redundant at these sizes.

This is tiny exact enumeration (at most 2^12 labelled supports) and is
intended to run locally.  It is not a numerical search over primes.

Usage:
  python3 checks/f5_topology_enum.py --selftest
  python3 checks/f5_topology_enum.py --enumerate
  python3 checks/f5_topology_enum.py --enumerate --output results/f5_topologies_3_4.json
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from collections import Counter


def edge_order(n: int):
    return tuple((i, j) for i in range(n) for j in range(n) if i != j)


def mask_to_edges(n: int, mask: int):
    order = edge_order(n)
    return frozenset(edge for bit, edge in enumerate(order) if mask >> bit & 1)


def edges_to_bits(n: int, edges) -> str:
    return "".join("1" if edge in edges else "0" for edge in edge_order(n))


def permute_edges(edges, perm):
    return frozenset((perm[i], perm[j]) for i, j in edges)


def rooted_permutations(n: int):
    """Permutations fixing the distinguished Euler vertex 0."""
    for tail in itertools.permutations(range(1, n)):
        yield (0,) + tail


def canonical_form(n: int, edges):
    forms = [(edges_to_bits(n, candidate), candidate)
             for candidate in (permute_edges(edges, perm)
                               for perm in rooted_permutations(n))]
    return min(forms, key=lambda item: item[0])


def canonical_bits(n: int, edges) -> str:
    return canonical_form(n, edges)[0]


def reaches_all(n: int, edges, start: int, reverse: bool = False) -> bool:
    adjacency = [[] for _ in range(n)]
    for i, j in edges:
        a, b = (j, i) if reverse else (i, j)
        adjacency[a].append(b)
    seen = {start}
    todo = [start]
    while todo:
        i = todo.pop()
        for j in adjacency[i]:
            if j not in seen:
                seen.add(j)
                todo.append(j)
    return len(seen) == n


def strongly_connected(n: int, edges) -> bool:
    return (reaches_all(n, edges, 0) and
            reaches_all(n, edges, 0, reverse=True))


def dhp_threshold(n: int) -> int:
    nu = n - 1
    return nu + 1 - ((nu + 1).bit_length() - 1)


def dhp_incident_vertices(n: int, edges):
    out = set()
    for i, j in edges:
        if i != 0 and j != 0:
            out.update((i, j))
    return frozenset(out)


def has_directed_hamilton_cycle(n: int, edges) -> bool:
    for tail in itertools.permutations(range(1, n)):
        cycle = (0,) + tail
        if all((cycle[i], cycle[(i + 1) % n]) in edges for i in range(n)):
            return True
    return False


def minimal_target_sum(indegree: int, euler_target: bool) -> int:
    """Least exponent at least indegree with the required parity class."""
    residue, modulus = (1, 4) if euler_target else (0, 2)
    value = indegree
    while value < 1 or value % modulus != residue:
        value += 1
    return value


def canonical_matrix(n: int, edges):
    """Canonical least exponents and a deterministic positive composition."""
    w = [[0] * n for _ in range(n)]
    for target in range(n):
        sources = sorted(i for i in range(n) if (i, target) in edges)
        if not sources:
            raise ValueError(f"target {target} has no incoming edge")
        total = minimal_target_sum(len(sources), target == 0)
        for source in sources:
            w[source][target] = 1
        w[sources[0]][target] += total - len(sources)
    exponents = [sum(w[i][j] for i in range(n)) for j in range(n)]
    return w, exponents


def support_admissible(n: int, edges) -> bool:
    return (strongly_connected(n, edges) and
            len(dhp_incident_vertices(n, edges)) >= dhp_threshold(n))


def rooted_orbit_size(n: int, edges) -> int:
    return len({permute_edges(edges, perm) for perm in rooted_permutations(n)})


def edge_minimal(n: int, edges) -> bool:
    return all(not support_admissible(n, edges - {edge}) for edge in edges)


def verify_weighted_topology(w, exponents, v2_rows=None, require_dhp=True):
    """Exact checker for an abstract weighted topology.

    Returns (ok, reason).  It checks the bookkeeping only, not Diophantine
    realization by primes.
    """
    n = len(w)
    if n not in (3, 4):
        return False, "slot count must be 3 or 4"
    if any(len(row) != n for row in w):
        return False, "valuation matrix must be square"
    if len(exponents) != n:
        return False, "wrong exponent-vector length"
    if v2_rows is None:
        v2_rows = [1] + [0] * (n - 1)
    if v2_rows != [1] + [0] * (n - 1):
        return False, "v_2 row must be exactly one unit from the Euler slot"
    for i in range(n):
        for j in range(n):
            x = w[i][j]
            if not isinstance(x, int) or x < 0:
                return False, "valuations must be nonnegative integers"
            if i == j and x != 0:
                return False, "self valuation is impossible"
    inflow = [sum(w[i][j] for i in range(n)) for j in range(n)]
    if inflow != exponents:
        return False, f"valuation imbalance: inflow={inflow}, exponents={exponents}"
    if exponents[0] < 1 or exponents[0] % 4 != 1:
        return False, "Euler exponent must be positive and 1 mod 4"
    if any(a < 2 or a % 2 for a in exponents[1:]):
        return False, "non-Euler exponents must be positive and even"
    edges = frozenset((i, j) for i in range(n) for j in range(n) if w[i][j])
    if not strongly_connected(n, edges):
        return False, "support digraph is not strongly connected"
    if require_dhp and len(dhp_incident_vertices(n, edges)) < dhp_threshold(n):
        return False, "fails Dandapat-Hunsucker-Pomerance interaction condition"
    return True, "topology-level constraints verified; realization unchecked"


def topology_record(n: int, edges):
    w, exponents = canonical_matrix(n, edges)
    ok, reason = verify_weighted_topology(w, exponents)
    if not ok:
        raise AssertionError(reason)
    indegrees = [sum((i, j) in edges for i in range(n)) for j in range(n)]
    outdegrees = [sum((i, j) in edges for j in range(n)) for i in range(n)]
    pure_rows = [i for i, degree in enumerate(outdegrees) if degree == 1]
    equations = []
    for i in range(n):
        rhs = (["2"] if i == 0 else []) + [
            f"p{j}^{w[i][j]}" for j in range(n) if w[i][j]
        ]
        equations.append(f"sigma(p{i}^{exponents[i]})=" + "*".join(rhs))
    return {
        "canonical_bits": canonical_bits(n, edges),
        "edges": [list(edge) for edge in sorted(edges)],
        "edge_count": len(edges),
        "indegrees": indegrees,
        "outdegrees": outdegrees,
        "dhp_incident_non_euler": sorted(dhp_incident_vertices(n, edges)),
        "hamiltonian": has_directed_hamilton_cycle(n, edges),
        "edge_minimal": edge_minimal(n, edges),
        "rooted_orbit_size": rooted_orbit_size(n, edges),
        "pure_rows": pure_rows,
        "minimal_matrix": w,
        "minimal_exponents": exponents,
        "minimal_equations": equations,
        "weight_family": {
            "edge_weights": "w_ij >= 1 exactly on the listed edges",
            "euler_column": "sum_i w_i0 = 4*u0+1",
            "non_euler_columns": "sum_i w_ij = 2*uj (j>0)",
            "parameter_bounds": (
                "u0>=0 and 4*u0+1>=indegree(0); "
                "uj>=1 and 2*uj>=indegree(j)"
            ),
        },
    }


def enumerate_n(n: int):
    representatives = {}
    strong_representatives = set()
    labelled = Counter()
    for mask in range(1 << (n * (n - 1))):
        edges = mask_to_edges(n, mask)
        if not strongly_connected(n, edges):
            continue
        labelled["strong"] += 1
        strong_representatives.add(canonical_bits(n, edges))
        if len(dhp_incident_vertices(n, edges)) < dhp_threshold(n):
            continue
        labelled["dhp"] += 1
        bits = canonical_bits(n, edges)
        representatives.setdefault(bits, canonical_form(n, edges)[1])
    records = [topology_record(n, representatives[bits])
               for bits in sorted(representatives)]
    return records, {
        "labelled_strong": labelled["strong"],
        "labelled_after_dhp": labelled["dhp"],
        "unlabelled_strong": len(strong_representatives),
        "unlabelled_after_dhp": len(records),
    }


def summarize(records):
    by_edges = Counter(record["edge_count"] for record in records)
    by_pure = Counter(len(record["pure_rows"]) for record in records)
    minimal = [record for record in records if record["edge_minimal"]]
    return {
        "unlabelled_count": len(records),
        "by_edge_count": {str(k): v for k, v in sorted(by_edges.items())},
        "by_number_of_pure_rows": {
            str(k): v for k, v in sorted(by_pure.items())
        },
        "hamiltonian": sum(record["hamiltonian"] for record in records),
        "non_hamiltonian": sum(not record["hamiltonian"] for record in records),
        "edge_minimal_count": len(minimal),
        "edge_minimal_by_edge_count": {str(k): v for k, v in sorted(Counter(
            record["edge_count"] for record in minimal).items())},
    }


def census():
    result = {
        "scope": "rooted loopless directed sigma-closure supports",
        "euler_vertex": 0,
        "realization_status": "not checked",
        "sizes": {},
    }
    for n in (3, 4):
        records, labelled = enumerate_n(n)
        result["sizes"][str(n)] = {
            "labelled_counts": labelled,
            "summary": summarize(records),
            "topologies": records,
        }
    canonical = json.dumps(result, sort_keys=True, separators=(",", ":"))
    result["sha256_without_digest"] = hashlib.sha256(canonical.encode()).hexdigest()
    return result


def selftest():
    failures = []

    def check(name, condition):
        if not condition:
            failures.append(name)

    cycle3 = frozenset({(0, 1), (1, 2), (2, 0)})
    w, a = canonical_matrix(3, cycle3)
    check("three-cycle canonical matrix",
          w == [[0, 2, 0], [0, 0, 2], [1, 0, 0]] and a == [1, 2, 2])
    ok, _ = verify_weighted_topology(w, a)
    check("three-cycle verifies", ok)

    star3 = frozenset({(0, 1), (1, 0), (0, 2), (2, 0)})
    check("star is strong", strongly_connected(3, star3))
    check("star fails DHP", len(dhp_incident_vertices(3, star3)) == 0)
    w_star, a_star = canonical_matrix(3, star3)
    ok, reason = verify_weighted_topology(w_star, a_star)
    check("checker rejects DHP failure", not ok and "Dandapat" in reason)

    two_cycles = frozenset({(0, 1), (1, 0), (2, 3), (3, 2)})
    check("disconnected cycles rejected", not strongly_connected(4, two_cycles))

    bad_a = list(a)
    bad_a[1] += 2
    ok, reason = verify_weighted_topology(w, bad_a)
    check("balance tamper rejected", not ok and "imbalance" in reason)
    ok, reason = verify_weighted_topology(w, a, v2_rows=[0, 1, 0])
    check("v2 tamper rejected", not ok and "v_2" in reason)
    bad_w = [row[:] for row in w]
    bad_w[0][0] = 1
    bad_a2 = [a[0] + 1, a[1], a[2]]
    ok, reason = verify_weighted_topology(bad_w, bad_a2)
    check("loop rejected", not ok and "self" in reason)

    swap12 = (0, 2, 1)
    check("rooted canonical invariant",
          canonical_bits(3, cycle3) ==
          canonical_bits(3, permute_edges(cycle3, swap12)))

    data = census()
    expected = {
        "3": {
            "labelled_strong": 18, "labelled_after_dhp": 17,
            "unlabelled_strong": 10, "unlabelled_after_dhp": 9,
        },
        "4": {
            "labelled_strong": 1606, "labelled_after_dhp": 1605,
            "unlabelled_strong": 287, "unlabelled_after_dhp": 286,
        },
    }
    for n_text, block in data["sizes"].items():
        n = int(n_text)
        bits = [r["canonical_bits"] for r in block["topologies"]]
        check(f"n={n} representatives unique", len(bits) == len(set(bits)))
        check(f"n={n} records are canonical", all(
            edges_to_bits(n, set(map(tuple, record["edges"]))) ==
            record["canonical_bits"] for record in block["topologies"]))
        check(f"n={n} pinned census", block["labelled_counts"] == expected[n_text])
        check(f"n={n} orbit sum",
              sum(r["rooted_orbit_size"] for r in block["topologies"]) ==
              block["labelled_counts"]["labelled_after_dhp"])
        for idx, record in enumerate(block["topologies"]):
            ok, _ = verify_weighted_topology(record["minimal_matrix"],
                                             record["minimal_exponents"])
            check(f"n={n} record {idx} verifies", ok)

    if failures:
        print("SELFTEST FAIL:")
        for failure in failures:
            print(" ", failure)
        raise SystemExit(1)
    print("SELFTEST OK: topology, balance, DHP, tampering, and canonicalization")
    for n, block in data["sizes"].items():
        print(f"  n={n}: {block['summary']['unlabelled_count']} topologies")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--selftest", action="store_true")
    parser.add_argument("--enumerate", action="store_true")
    parser.add_argument("--output")
    args = parser.parse_args()
    if args.selftest:
        selftest()
    if args.enumerate:
        data = census()
        for n, block in data["sizes"].items():
            print(f"n={n}: labelled strong="
                  f"{block['labelled_counts']['labelled_strong']}, "
                  f"after DHP={block['labelled_counts']['labelled_after_dhp']}, "
                  f"unlabelled={block['summary']['unlabelled_count']}")
            print("  by edges:", block["summary"]["by_edge_count"])
            print("  by pure rows:", block["summary"]["by_number_of_pure_rows"])
            print("  Hamiltonian/non:", block["summary"]["hamiltonian"],
                  block["summary"]["non_hamiltonian"])
            print("  edge-minimal:", block["summary"]["edge_minimal_count"],
                  block["summary"]["edge_minimal_by_edge_count"])
        print("sha256:", data["sha256_without_digest"])
        if args.output:
            with open(args.output, "w") as handle:
                json.dump(data, handle, indent=1, sort_keys=True)
                handle.write("\n")
            print("written:", args.output)
    if not args.selftest and not args.enumerate:
        parser.error("choose --selftest and/or --enumerate")


if __name__ == "__main__":
    main()
