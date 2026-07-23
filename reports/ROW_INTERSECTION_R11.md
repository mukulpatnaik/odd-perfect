# Round 11: closure-complete row intersections

## Disposition

Round 11 starts from a methodological comparison, not from a claimed OPN
theorem.  The July 2026 GPT-5.6 attack on the Dinitz--Garg--Goemans cost
conjecture repeatedly produced abstract obstructions which failed after all
graph paths were included.  The final certificate is instead closed under
path splicing and compresses to the stable-set inequality of a triangle.  A
seven-vertex network has exactly six source--terminal paths and eight
unsplittable routings; exact enumeration gives fractional cost 58 and minimum
capacity-good integral cost 60.

This repository independently reproduced those finite claims.  The last
primary status source checked here, Swamy--Traub--Vargas Koch--Zenklusen
(SOSA 2026), still called the conjecture open.  The certificate therefore
requires ordinary external statement, priority, and publication audit before
being treated as established history.  The research lesson is usable now:

> Build the completion operations of the original problem into the
> representation, and seek a nonlinear facet of the resulting complete
> object.

For OPN work, the analogue of an omitted splice path is an omitted external
sigma supplier.  The immediate Euler-bridge proposal below transfers exactly
but fails to force diversity.  It is stopped.  The surviving direction is a
pre-code proposal for the complete weighted row-intersection hypergraph.

## Why the analogy is limited

The DGG and Jacobian conjectures were universal statements which could be
refuted by one small finite object.  The OPN problem is existential.  A
positive solution is one completely factored integer; a negative solution
must control every possible factorization.  The published bounds already
force a positive witness above `10^1500` with at least ten distinct prime
factors.

Verification can nevertheless be tiny relative to discovery.  A completely
factored candidate is checked by the exact identity

```text
product_p sigma(p^a_p) = 2 * product_p p^a_p.
```

A short construction or contradiction is not ruled out.  What is ruled out
by an elementary limit is the most literal fixed-support deformation.  If
the exponents and number of components are fixed and all bases tend to
infinity, then

```text
product_i sigma(p_i^e_i)/p_i^e_i -> 1,
```

not 2.  Thus an OPN analogue of the Jacobian family would have to be an
isolated arithmetic object, have growing support, retain fixed small
components in a nontrivial way, or be a universal descent rather than a
positive-dimensional family.  This observation is elementary and is not
presented as a new theorem.

## The exact Euler bridge

Let a hypothetical OPN have Eulerian form

```text
N = q^alpha * m^2,
q == alpha == 1 (mod 4),
gcd(q,m)=1.
```

Put

```text
A = sigma(m^2)/q^alpha,
B = sigma(q^alpha)/2.
```

Both are positive odd integers and perfectness gives

```text
A*B = m^2.                                             (1)
```

Consequently `A` and `B` have the same squarefree kernel `d`; uniquely,

```text
A = d*u^2,
B = d*v^2,
m = d*u*v.                                             (2)
```

This is a canonical global coupling between the Euler row and the complete
non-Euler block.  Extra sigma suppliers are already included in `A`, so they
do not invalidate (1)--(2).

Hirakawa proves that when `alpha>1`, `A` is neither a square nor a square
times one prime.  Hence in that branch

```text
omega(d) >= 2.                                         (3)
```

Every prime in `d` occurs to odd valuation in the Euler-row quotient `B` and
also to odd aggregate valuation in the non-Euler quotient `A`.  It was
tempting to infer that two bridge primes force two distinct non-Euler source
rows.  That inference is false.

## Exact concentration falsifier

Take the locally OPN-shaped Euler component `5^5`.  Direct factorization gives

```text
sigma(5^5)/2 = 3^2 * 7 * 31,
```

so its squarefree kernel is `7*31`.  The single permissible non-Euler row
`67^20` satisfies

```text
sigma(67^20)
  = 3 * 7^3 * 31 * 43 * 175897 * 522061
      * 511067593 * 52399044853.
```

Thus both bridge primes 7 and 31 occur to odd valuation in one non-Euler
row.  This is not an OPN or a partial completion claim.  It is an exact
row-level falsifier showing that the squarefree bridge alone has no distinct
source cost.  Its extra factors simply move the unfinished closure into the
environment, exactly as in the earlier squareclass and excess-ledger
failures.

The finite identities and primalities are checked by
`checks/row_intersection_r11.py`.

## Surviving representation proposal

For a hypothetical OPN

```text
N = product_(i in I) p_i^a_i,
```

define one row vertex `i` for each component.  For every odd support prime
`r`, define a weighted hyperedge

```text
H_r = {(i, v_r(sigma(p_i^a_i))) : v_r(sigma(p_i^a_i)) > 0}.
```

The target capacity is exact:

```text
sum_(i in H_r) v_r(sigma(p_i^a_i)) = a_r.             (4)
```

Every actual OPN transfers to the complete collection `(H_r)_r`.  An extra
supplier enlarges the already present hyperedge `H_r`; it does not act as an
unmodelled environment slot.  This is a change of emphasis from a directed
support topology.  The intended information is the joint realizability of
several row intersections as common divisors of cyclotomic values.

Equation (4) by itself is only the old incoming ledger.  A candidate earns
work only if it proves a **nonlinear facet**, for example an inequality on
three or more row intersections which follows from common cyclotomic
divisors, a resultant, or another algebraic compatibility condition and is
not a sum of target-wise valuation bounds.

## Mandatory hostile controls

Any proposed facet must survive both exact environments:

```text
sigma(7^2)  = 3*19,
sigma(3^4)  = 11^2,
sigma(11^2) = 7*19,
```

and

```text
sigma(5^5)/2 = 3^2*7*31,
7 and 31 both occur oddly in sigma(67^20).
```

The first permits directed feedback and shared targets among small rows.  The
second permits several distinguished bridge parities to concentrate in one
row.  Arbitrary additional hyperedge members must not destroy the statement.

## Literature gate

Before code, compare the exact proposed inequality against:

- Pomerance and Nielsen on order, primitive divisors, common suppliers,
  residual capacity, and factor chains;
- Nielsen 2015, especially the bounded common-prime-divisor computation;
- Dandapat--Hunsucker--Pomerance interaction density;
- Chen--Chen cross-block index-shape exclusions;
- Rodgers II's unrefereed congruence-debt lemma;
- Dris's GCD identities for the Euler and non-Euler blocks;
- Hirakawa's Diophantine restriction on
  `sigma(m^2)/q^alpha`; and
- primary literature on gcds and resultants of repunits or cyclotomic values.

Nearest sources already read for this opening proposal:

- S. Hirakawa, *A note on the Diophantine equation
  `2 l n^2 = 1+q+...+q^alpha` and application to odd perfect numbers*
  ([arXiv:2309.17084](https://arxiv.org/abs/2309.17084)).
- J. A. B. Dris, *A new approach to odd perfect numbers via GCDs*
  ([arXiv:2202.08116](https://arxiv.org/abs/2202.08116)).
- C. Swamy, V. Traub, L. Vargas Koch, and R. Zenklusen,
  *Unsplittable Cost Flows from Unweighted Error-Bounded Variants*
  ([SOSA 2026](https://doi.org/10.1137/1.9781611978964.42)).
- The released DGG research transcript
  ([shared conversation](https://chatgpt.com/share/6a60b2eb-0b64-83ee-9c76-7931ca1de063));
  this is provenance, not a primary mathematical publication.

## Finite target and stop rule

A successful proposal session proves one explicit three-row or odd-set
inequality, proves that an OPN must activate it, and identifies a meaningful
infinite structural class which it excludes.  A numerical common-divisor
census is not a result.

Open code only after the hand inequality survives both hostile controls and
the primary-source gate.  Stop the direction if the candidate is:

1. a sum or reduction of (4);
2. a primitive-order conflict graph or congruence-debt restatement;
3. defeated by repeated targets or one-row concentration;
4. conditional on a sparse or smooth event not forced in an OPN; or
5. useful only after enumerating a larger fixed support box.

The constructive moonshot remains an isolated ``odd Euclid--Euler'' template
whose sigma closure is automatic and whose remaining conditions are explicit
prime values.  No such template is currently known, and spoof repair does not
constitute a bridge to it.
