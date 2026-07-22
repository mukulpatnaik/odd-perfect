#!/usr/bin/env python3
"""Round-7 representation-tournament lab.

Exact small-scale experiments for the valuation-balance system

    sum_i v_q(sigma(p_i^{e_i})) = e_q + [q = 2]   for every prime q,

which, for positive odd N = prod p_i^{e_i} with distinct prime bases and
exponents >= 1, is equivalent to sigma(N) = 2N.  See
reports/TOURNAMENT_R7.md.

Primality/factorization caveat: factorizations use sympy.factorint and
are re-multiplied to confirm the product; compositeness splits are
therefore certain.  Primality of the resulting factors uses
sympy.isprime, which is deterministic below 2^64 and BPSW probable-prime
above (no counterexamples known, but not certificate-grade).  Census
results involving factors above 2^64 are BPSW-grade, and are labeled as
such in HISTORY.md.

The Fermat-prime feeding identity exercised here is Pomerance's lemma
(Pomerance 1974; Voight's OPN survey, Lemmas 2.3-2.5).  It is known
mathematics; the lab verifies our implementation of it, not its novelty.

Usage:
  --selftest            controls, contracts, LTE grid, Pomerance identity,
                        channel separation, 17-first-feed claim
  --experiment feeds    per-cyclotomic-factor channel census
  --experiment euler    v_2 row vs Euler shape on random odd shapes
"""

import argparse
import sys
from sympy import divisors, factorint, isprime, mobius, n_order, primerange

# ---------------------------------------------------------------- helpers


def v(q: int, n: int) -> int:
    """q-adic valuation of n != 0."""
    if n == 0:
        raise ValueError("valuation of 0 is undefined")
    n = abs(n)
    k = 0
    while n % q == 0:
        n //= q
        k += 1
    return k


def sigma_pe(p: int, e: int) -> int:
    if p < 2 or e < 1:
        raise ValueError(f"sigma_pe needs p >= 2, e >= 1, got ({p},{e})")
    return (p ** (e + 1) - 1) // (p - 1)


def cyclotomic_value(d: int, p: int) -> int:
    """Phi_d(p) via the Moebius product, exact integers only."""
    num, den = 1, 1
    for t in divisors(d):
        term = p ** (d // t) - 1
        mu = mobius(t)
        if mu == 1:
            num *= term
        elif mu == -1:
            den *= term
    assert num % den == 0
    return num // den


def factor_checked(n: int) -> dict:
    """factorint with the product re-multiplied (splits are certain;
    primality of factors is deterministic < 2^64, BPSW above)."""
    f = factorint(n)
    prod = 1
    for q, k in f.items():
        prod *= q ** k
    assert prod == n
    return f


def is_power_of(x: int, q: int) -> bool:
    if x < 1:
        return False
    while x % q == 0:
        x //= q
    return x == 1


def lte_sigma_valuation(q: int, p: int, e: int) -> int:
    """v_q(sigma(p^e)) for ODD PRIME q, integer p >= 2, e >= 1.

    Returns 0 when q | p (then sigma(p^e) = 1 mod q).  Otherwise, with
    d = ord_q(p) and m = e + 1:
      d = 1        -> v_q(m)
      d | m, d > 1 -> v_q(p^d - 1) + v_q(m // d)
      d not | m    -> 0
    Raises ValueError on q = 2, composite q, or out-of-contract p, e.
    """
    if q == 2 or not isprime(q):
        raise ValueError(f"lte_sigma_valuation needs an odd prime q, got {q}")
    if p < 2 or e < 1:
        raise ValueError(f"lte_sigma_valuation needs p >= 2, e >= 1, "
                         f"got ({p},{e})")
    if p % q == 0:
        return 0
    d = n_order(p, q)
    m = e + 1
    if d == 1:
        return v(q, m)
    if m % d == 0:
        return v(q, p ** d - 1) + v(q, m // d)
    return 0


def v2_sigma(p: int, e: int) -> int:
    """v_2(sigma(p^e)) for odd p >= 3: 0 for e even, else
    v_2(p+1) + v_2((e+1)/2)  (LTE at 2)."""
    if p < 3 or p % 2 == 0 or e < 1:
        raise ValueError(f"v2_sigma needs odd p >= 3, e >= 1, got ({p},{e})")
    if e % 2 == 0:
        return 0
    return v(2, p + 1) + v(2, (e + 1) // 2)


# ------------------------------------------------------------- the ledger


def balance_ledger(components, strict=True):
    """components: list of (p, e).  Returns (deficits, diagnostics).

    deficits maps prime q -> inflow - demand, where
      inflow(q) = sum_i v_q(sigma(p_i^{e_i}))
      demand(q) = e_q + [q == 2].

    Contract, always enforced (ValueError): nonempty list, integer bases
    >= 2, integer exponents >= 1, distinct bases.  With strict=True,
    composite bases are also errors; with strict=False they are permitted
    and flagged in diagnostics so spoofs can be audited (the ledger then
    measures the SPOOF identity, with the composite base treated as a
    formal prime, and localizes its dishonesty as deficits/surpluses).

    Under the enforced contract with all bases prime, all-zero deficits
    hold if and only if sigma(N) = 2N for N = prod p^e.  N being an odd
    perfect number additionally requires every diagnostic to be empty
    (odd bases, exactly one Euler slot of the right shape).
    """
    if not components:
        raise ValueError("empty component list")
    for p, e in components:
        if not isinstance(p, int) or not isinstance(e, int):
            raise ValueError(f"non-integer component ({p},{e})")
        if p < 2:
            raise ValueError(f"base {p} < 2")
        if e < 1:
            raise ValueError(f"exponent {e} < 1 at base {p}")
    bases = [p for p, _ in components]
    if len(set(bases)) != len(bases):
        raise ValueError("repeated base")

    diag = []
    for p, e in components:
        if not isprime(p):
            if strict:
                raise ValueError(f"composite base {p} (use strict=False "
                                 f"to audit spoofs)")
            diag.append(f"composite base {p}")
        if p % 2 == 0:
            diag.append(f"even base {p}")
    odd_exp = [(p, e) for p, e in components if e % 2 == 1]
    if len(odd_exp) != 1:
        diag.append(f"euler slots = {len(odd_exp)} (need exactly 1)")
    else:
        p, e = odd_exp[0]
        if p % 4 != 1 or e % 4 != 1:
            diag.append(f"euler slot ({p},{e}) not 1 mod 4")

    inflow = {}
    for p, e in components:
        for q, k in factor_checked(sigma_pe(p, e)).items():
            inflow[q] = inflow.get(q, 0) + k
    demand = {2: 1}
    for p, e in components:
        demand[p] = demand.get(p, 0) + e
    deficits = {}
    for q in sorted(set(inflow) | set(demand)):
        d = inflow.get(q, 0) - demand.get(q, 0)
        if d != 0:
            deficits[q] = d
    return deficits, diag


# --------------------------------------------------------- Pomerance row


def pomerance_inflow(q: int, components) -> int:
    """Predicted total inflow at Fermat-type odd prime q for a shape with
    exactly one Euler slot (p0, alpha), alpha = 1 mod 4, all other
    exponents even (Pomerance's lemma; requires q - 1 a power of 2):

      eps + sum over non-Euler (p, e) with p = 1 mod q of v_q(e + 1),

      eps = v_q(alpha + 1)                     if p0 =  1 mod q
          = v_q(p0 + 1) + v_q((alpha+1) // 2)  if p0 = -1 mod q
          = 0                                  otherwise.
    """
    if q == 2 or not isprime(q) or not is_power_of(q - 1, 2):
        raise ValueError(f"{q} is not an odd Fermat prime")
    euler = [(p, e) for p, e in components if e % 2 == 1]
    if len(euler) != 1 or euler[0][1] % 4 != 1:
        raise ValueError("shape needs exactly one Euler slot, alpha=1 mod 4")
    p0, alpha = euler[0]
    if p0 % q == 1:
        eps = v(q, alpha + 1)
    elif p0 % q == q - 1:
        eps = v(q, p0 + 1) + v(q, (alpha + 1) // 2)
    else:
        eps = 0
    total = eps
    for p, e in components:
        if e % 2 == 0 and p % q == 1:
            total += v(q, e + 1)
    return total


# ------------------------------------------------------------ experiments


def experiment_feeds(pmax: int, emax: int):
    """Per-cyclotomic-factor channel census for odd primes p <= pmax and
    even exponents e <= emax (non-Euler slots).  Each prime factor q of
    each Phi_d(p), d | e+1, d > 1, is classified by m = ord_q(p):

      primitive: m = d           (then q = 1 mod d)
      unit:      m = 1, d = q^j  (then p = 1 mod q, v_q(Phi_d(p)) = 1)
      mixed:     1 < m < d       (then d = m q^j, v_q(Phi_d(p)) = 1)

    Every classification invariant is asserted, and the per-(p,e) totals
    are checked against the closed LTE formula.  Note (review 2026-07-22):
    an earlier version classified whole sigma-valuations, silently merging
    primitive and non-primitive contributions such as v_7(Phi_3(11)) and
    v_7(Phi_21(11)) inside sigma(11^20); this version separates them.
    """
    targets = {}
    feeds = 0
    for p in primerange(3, pmax + 1):
        for e in range(2, emax + 1, 2):
            total = {}
            for d in divisors(e + 1):
                if d == 1:
                    continue
                for q, k in factor_checked(cyclotomic_value(d, p)).items():
                    assert p % q != 0  # Phi_d(p) divides p^d - 1
                    m = n_order(p, q)
                    if m == d:
                        channel = "primitive"
                        assert (q - 1) % d == 0
                    else:
                        assert d % m == 0 and is_power_of(d // m, q)
                        assert k == 1, (p, e, d, q, k)
                        channel = "unit" if m == 1 else "mixed"
                    total[q] = total.get(q, 0) + k
                    rec = targets.setdefault(
                        q, {"primitive": 0, "unit": 0, "mixed": 0})
                    rec[channel] += 1
                    feeds += 1
            for q, k in total.items():
                assert k == lte_sigma_valuation(q, p, e), (p, e, q, k)
    print(f"feed census: p <= {pmax}, even e <= {emax}, {feeds} "
          f"cyclotomic-factor feeds verified against LTE")
    for q in (3, 5, 17, 257, 65537):
        rec = targets.get(q, {"primitive": 0, "unit": 0, "mixed": 0})
        print(f"  Fermat prime {q}: primitive {rec['primitive']}, "
              f"unit {rec['unit']}, mixed {rec['mixed']}")
        # Pomerance: no odd order > 1 divides a 2-power, so only "unit"
        assert rec["primitive"] == 0 and rec["mixed"] == 0, q
    print("  confirmed: Fermat primes were fed only through the unit "
          "channel (Pomerance's lemma)")
    return targets


def experiment_euler(trials: int, seed: int):
    """v_2 row: on random odd shapes, inflow at 2 equals 1 iff the shape
    has exactly one odd-exponent slot (p, e) with p = e = 1 mod 4."""
    import random

    rng = random.Random(seed)
    for _ in range(trials):
        k = rng.randint(1, 5)
        comps, seen = [], set()
        while len(comps) < k:
            p = rng.choice([3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37])
            if p in seen:
                continue
            seen.add(p)
            comps.append((p, rng.randint(1, 6)))
        inflow2 = sum(v(2, sigma_pe(p, e)) for p, e in comps)
        assert inflow2 == sum(v2_sigma(p, e) for p, e in comps), comps
        euler_ok = (
            sum(1 for p, e in comps if e % 2 == 1) == 1
            and all(p % 4 == 1 and e % 4 == 1
                    for p, e in comps if e % 2 == 1)
        )
        assert (inflow2 == 1) == euler_ok, comps
    print(f"euler experiment: {trials} random shapes, v_2 row == 1 "
          f"coincides with the Euler shape in all cases")


# --------------------------------------------------------------- selftest


def selftest():
    failures = []

    def check(name, cond):
        if not cond:
            failures.append(name)

    def raises(name, fn):
        try:
            fn()
        except (ValueError, TypeError):
            return
        failures.append(name + " (no error raised)")

    # cyclotomic product identity: prod_{d | e+1, d>1} Phi_d(p) = sigma(p^e)
    for p in (3, 7, 13, 61, 22021):
        for e in (1, 2, 4, 5, 6, 9):
            prod = 1
            for d in divisors(e + 1):
                if d > 1:
                    prod *= cyclotomic_value(d, p)
            check(f"cyclo {p}^{e}", prod == sigma_pe(p, e))

    # LTE formula vs direct valuation on an exact grid (all < 2^64)
    for q in (3, 5, 7, 11, 13, 17):
        for p in primerange(3, 60):
            for e in range(1, 13):
                check(
                    f"lte {q},{p},{e}",
                    lte_sigma_valuation(q, p, e) == v(q, sigma_pe(p, e)),
                )

    # v_2 formula vs direct valuation
    for p in primerange(3, 60):
        for e in range(1, 13):
            check(f"v2 {p},{e}", v2_sigma(p, e) == v(2, sigma_pe(p, e)))

    # contracts (adversarial review 2026-07-22)
    raises("lte q=2", lambda: lte_sigma_valuation(2, 3, 1))
    raises("lte composite q", lambda: lte_sigma_valuation(9, 4, 2))
    raises("lte e=-1", lambda: lte_sigma_valuation(3, 5, -1))
    raises("lte e=0", lambda: lte_sigma_valuation(3, 5, 0))
    check("lte q|p returns 0", lte_sigma_valuation(3, 3, 2) == 0)
    raises("v of 0", lambda: v(3, 0))
    raises("ledger base 1", lambda: balance_ledger([(1, 2), (7, 1)]))
    raises("ledger negative base", lambda: balance_ledger([(-3, 2), (7, 1)]))
    raises("ledger exponent 0", lambda: balance_ledger([(3, 2), (11, 0)]))
    raises("ledger exponent -1", lambda: balance_ledger([(3, -1)]))
    raises("ledger repeated base",
           lambda: balance_ledger([(2, 1), (2, 1), (7, 1)]))
    raises("ledger empty", lambda: balance_ledger([]))
    raises("ledger strict composite",
           lambda: balance_ledger([(3, 2), (22021, 1)], strict=True))

    # even-perfect controls balance
    for k in (2, 3, 5, 7, 13):
        m = 2 ** k - 1
        deficits, _ = balance_ledger([(2, k - 1), (m, 1)])
        check(f"even perfect k={k}", deficits == {})

    # Descartes honest refactoring: the EXACT deficit vector
    honest = [(3, 2), (7, 2), (11, 2), (13, 2), (19, 2), (61, 1)]
    deficits, diag = balance_ledger(honest)
    check("descartes honest vector",
          deficits == {3: 1, 7: -1, 11: -2, 13: -1, 31: 1, 127: 1})
    check("descartes honest no diag", diag == [])

    # Descartes spoof (strict=False): dishonesty localized exactly
    spoof = [(3, 2), (7, 2), (11, 2), (13, 2), (22021, 1)]
    deficits, diag = balance_ledger(spoof, strict=False)
    check("descartes spoof localized",
          deficits == {19: 2, 61: 1, 22021: -1})
    check("descartes spoof flagged composite",
          any("composite base 22021" in d for d in diag))

    # tampering: 2^3 * 7 = 56 is not perfect
    deficits, _ = balance_ledger([(2, 3), (7, 1)])
    check("tampered even perfect", deficits != {})

    # channel separation: sigma(11^20) has v_7 = 2, one primitive copy
    # from Phi_3(11) = 133 and one non-primitive from Phi_21(11)
    check("mixed channels total", lte_sigma_valuation(7, 11, 20) == 2)
    check("mixed channels Phi_3", v(7, cyclotomic_value(3, 11)) == 1)
    check("mixed channels Phi_21", v(7, cyclotomic_value(21, 11)) == 1)
    check("mixed channels ord", n_order(11, 7) == 3)

    # Pomerance identity, both Euler eps branches, exact targets:
    #   41 = 1 mod 5, alpha=9:  eps = v_5(10) = 1
    #   29 = -1 mod 5, alpha=9: eps = v_5(30) + v_5(5) = 2
    check("pomerance eps +1", v(5, sigma_pe(41, 9)) == 1
          and pomerance_inflow(5, [(41, 9)]) == 1)
    check("pomerance eps -1", v(5, sigma_pe(29, 9)) == 2
          and pomerance_inflow(5, [(29, 9)]) == 2)

    # Pomerance identity on random admissible shapes
    import random
    rng = random.Random(11)
    eulers = [p for p in primerange(5, 400) if p % 4 == 1]
    others = list(primerange(3, 400))
    for q in (3, 5, 17):
        for _ in range(40):
            p0 = rng.choice(eulers)
            alpha = rng.choice([1, 5, 9, 13, 17])
            comps = [(p0, alpha)]
            seen = {p0}
            for _ in range(rng.randint(0, 4)):
                p = rng.choice(others)
                if p in seen:
                    continue
                seen.add(p)
                comps.append((p, rng.choice([2, 4, 6, 8, 10, 16])))
            actual = sum(lte_sigma_valuation(q, p, e) for p, e in comps
                         if p != q)
            check(f"pomerance {q} {comps}",
                  actual == pomerance_inflow(q, comps))

    # 17-first-feed claim from the census: for p <= 120, even e <= 16,
    # the ONLY feed to 17 is (103, 16), with valuation exactly 1
    feeds17 = [(p, e) for p in primerange(3, 121)
               for e in range(2, 17, 2)
               if lte_sigma_valuation(17, p, e) > 0]
    check("17 first feed", feeds17 == [(103, 16)]
          and lte_sigma_valuation(17, 103, 16) == 1)

    if failures:
        print("SELFTEST FAILURES:", failures[:20],
              f"... ({len(failures)} total)" if len(failures) > 20 else "")
        return 1
    print("SELFTEST OK: cyclotomic identity, LTE and v_2 grids, contract "
          "enforcement, even-perfect controls, exact Descartes vectors, "
          "tamper, channel separation, Pomerance identity (both eps "
          "branches + random shapes), 17-first-feed")
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--experiment", choices=["feeds", "euler"])
    ap.add_argument("--pmax", type=int, default=200)
    ap.add_argument("--emax", type=int, default=10)
    ap.add_argument("--trials", type=int, default=2000)
    ap.add_argument("--seed", type=int, default=7)
    args = ap.parse_args()
    if args.selftest:
        sys.exit(selftest())
    if args.experiment == "feeds":
        experiment_feeds(args.pmax, args.emax)
    elif args.experiment == "euler":
        experiment_euler(args.trials, args.seed)
    else:
        ap.print_help()


if __name__ == "__main__":
    main()
