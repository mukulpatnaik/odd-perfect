# Research directions

This file is a planning document, not a statement of results. Claims without a
derivation, a script in `checks/`, or a primary-source citation are marked
**UNVERIFIED** and must be checked before use.

## 1. Euler exponent-one quotient search

Suppose `N = m^2 k`, where `k` is prime and `k` does not divide `m`. By
multiplicativity,

```text
sigma(N) = sigma(m^2)(k + 1).
```

Thus `sigma(N) = 2N` implies

```text
k = sigma(m^2) / (2m^2 - sigma(m^2)).
```

This is **DERIVED** by rearranging the preceding identity. It suggests a
concrete search question: for which odd `m` is the quotient an integer, prime,
and coprime to `m`? Additional congruence filters should be added only after
their exact statements have been sourced.

Scope (**DERIVED**): the substitution `N = m^2 k` fixes the exponent of the
distinguished prime to
1. A search over this equation is complete only for that branch and says
nothing about exponents `5, 9, 13, ...`. **UNVERIFIED here:** the general Euler
form theorem, including its congruence conditions. Conditional on that theorem,
multiplicativity gives

```text
sigma(m^2) sigma(p^alpha) = 2 m^2 p^alpha,
```

and treating `alpha > 1` explicitly is the harder, unfixed version of this
angle. Every result statement from this section must name its branch.

The classical Descartes near-miss uses `m = 3003 = 3 * 7 * 11 * 13` and
forces `k = 22021 = 19^2 * 61`; the arithmetic is **CHECKED** (regression
tests in `checks/verify_candidate.py`, both the spoof form and the honest
composite form). The historical attribution is **SOURCED** to Descartes's
15 November 1638 letter to Mersenne; see `CONSTRAINTS.md` for the exact edition
and pages.

Possible work:

- reproduce the Descartes example in the candidate checker;
- enumerate small integral quotients and record why each fails; and
- look for congruence obstructions or parametric families that explain when
  the quotient is integral.

**CHECKED bounded census (R3).** Two independent exact implementations enumerate
all 500,000,000 positive odd integers `m <= 10^9`.  Their hit lists, count of
positive denominators, and two global 64-bit checksums agree.  The only integral
positive-denominator quotients are the degenerate `(m,k)=(1,1)` and Descartes's
`(3003,22021)`; neither has prime `k`.  Re-run the independent verifier with

```text
python3 checks/verify_exp1_census.py \
  results/exp1_segmented_1b.jsonl results/exp1_recursive_1b.jsonl
```

**DERIVED strategic consequence.** This does not exclude a sparse or algebraic
family above the bound, and it says nothing about distinguished exponents above
one.  It does show that integrality is not plentiful in this exact positive
one-slot branch at ordinary scales.  A next family search should therefore be
inverse/structural (derive divisibility identities or recursively forced
factorizations), not another undirected scan of consecutive `m`.

**R4 obstruction (DERIVED + CHECKED).** In the spoof formalism, any local move
that raises (or keeps) the exponent of a positive base while adjoining new
bases needs the adjoined abundance product to equal
`x^s sigma_a(x) / sigma_{a+s}(x) <= 1`, impossible for positive adjoins; the
unique one-adjoin exponent-one solution is `-sigma_{a+s}(x)/sigma_{s-1}(x)`,
always negative, and at `s=1` it is exactly BYU equation (6.1).  So no
exponent-raising move generates a positive family from Descartes; growth in
the positive one-slot class must come from exponent-lowering or
base-replacement moves (open) or from wholly new skeletons.  Re-run
`python3 checks/verify_growth_obstruction.py`.

**R4 fixed-base-count census (CHECKED).** `checks/enumerate_oneslot_spoofs.py`
completely enumerates the positive pairwise-coprime one-slot class `S_r`
(bases odd `>= 3` squared, one exponent-one slot `k >= 3` odd coprime): for
`r <= 5` the only member is Descartes `(3,7,11,13; 22021)` at `r = 4`,
consistent with Dittmer's fewer-than-seven-factor theorem.  The `r = 6` tree
(seven factors, beyond Dittmer's completed range) is much larger; see
`ROUNDS.md` R4 and R5 for its status.

**R5 exchange emptiness (DERIVED + CHECKED theorem).** `A(x) = A(y)A(z)` has
no integer solutions `3 <= x < y <= z`: the discriminant
`w^2(x+2)^2 + 6xw - 3` of the forced quadratic in `y+z+1` lies strictly
between consecutive squares.  No skeleton can split one squared base into two
abundance-preservingly.  Scope (R6-sharpened): with R4 this closes, within
the exponent-2 class, every single-base move adjoining at most two squared
bases; general exponent-lowering, simultaneous multi-base changes, and the
global 1->3 and 2->2 surfaces remain open.  R6 correction: fixing the
minimum base bounds the whole 2->2 tuple, so the committed reversed
enumeration proves 2->2 empty for min base `x1 <= 300` with `x2` unbounded.
Re-run `python3 checks/verify_exchange_obstruction.py`.

**R5 two-slot repair census (CHECKED, complete).** For every odd core
`m <= 10^6`, the only solutions of
`sigma(m^2)(s^2+s+1)(k+1) = 2 m^2 s^2 k` are Descartes's own four
re-slottings (`m*s = 3003, k = 22021`); the Descartes core `m = 3003` admits
none.  The conditional-existence route needs three or more undetermined
slots, or a different core shape.  Re-run
`python3 checks/scan_twoslot_repair.py --selftest`.

## 2. Closure under the divisor-sum map

For a prime power,

```text
sigma(p^a) = (p^(a + 1) - 1) / (p - 1)
           = product(Phi_d(p) for d | (a + 1), d > 1),
```

where `Phi_d` is the `d`th cyclotomic polynomial. This is **DERIVED** from the
factorization of `x^n - 1` into cyclotomic polynomials.

**DERIVED:** if `N` is odd and `sigma(N) = 2N`, every odd prime dividing any
component `sigma(p^a)` divides `sigma(N)` and hence divides `N`; moreover,
`v_2(sigma(N)) = v_2(2N) = 1`. Thus generated prime factors must be absorbed by
the factorization of `N`, apart from that single factor of `2`. That viewpoint
suggests a factor-chain representation in which
vertices are prime powers and edges record forced prime divisors.

Possible work:

- implement the factor-chain data structure and exact local checks;
- encode small-prime congruence constraints;
- log the precise reason each branch becomes inconsistent; and
- test whether graph invariants can prune branches before factorization.

## 3. Near-misses and adjacent structures

Near-misses may reveal which constraints are genuinely restrictive. Leads to
source and reproduce include:

- Descartes-type spoof perfect numbers;
- variants that relax the sign or primality of one factor;
- odd amicable pairs as divisor-sum cycles of length two; and
- perfect-polynomial analogues over finite fields.

The existence, attribution, and exact scope of these examples are
partly **SOURCED** in `CONSTRAINTS.md`; claims not recorded there remain
**UNVERIFIED**. They should enter a proof only with a primary-source record and
a reproducible computation.

## 4. Constraint web

Before attempting a large search, encode the known necessary conditions for an
odd perfect number as individually testable filters. Candidate topics include
Euler-form restrictions, size bounds, lower bounds on prime factors, and
congruence conditions. Their exact statements and current best constants are
**UNVERIFIED** here and require a primary-source literature pass.

The useful artifact is not merely a list of constraints. It is an executable
model showing which filters apply, their dependencies, and why a proposed
factorization fails.

## Suggested order

1. Build the candidate checker and reproduce a known near-miss.
2. Source and encode the constraint web.
3. Explore the exponent-one quotient (and state the `alpha > 1`
   generalization explicitly before any completeness claim).
4. Build factor-chain tooling.
5. Investigate adjacent divisor-sum structures when they provide a testable
   technique for the integer problem.
