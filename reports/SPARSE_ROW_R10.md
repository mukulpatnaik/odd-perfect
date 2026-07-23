# Round 10: sparse simultaneous-row proposals

## Outcome

Round 10 asked for a mechanism coupling a **sparse** collection of sigma rows,
without assuming that an order stratum is densely occupied.  Three genuinely
different mechanisms were transferred exactly from an OPN and attacked before
code:

1. prime points in the vanishing-Fermat-quotient (Teichmueller) slice;
2. cyclotomic cofactor branching from a high maximal-prime edge; and
3. a primitive-order conflict graph for recycling across different rows.

None opens a new direction.  The first is a direct application of
Granville--Shparlinski bounds at a quantitatively useless scale.  The second
is precisely the pure-row Nagell--Ljunggren regime, with only conditional
branching and no distinct support cost.  The third is correct and genuinely
multi-row, but its stronger set-valued form is already Rodgers' unrefereed
**congruence debt lemma**, which also records the same multiplicity-blind
failure.  Nielsen's published order and primitive-divisor lemmas contain all
of its authoritative inputs.

No checker or search was written.  This is a strategic exhaustion result:
the natural sparse-row representations available from the maximal-prime
Fermat quotient, the row cofactor, and primitive-order reuse all reduce to
known machinery.

## Shared setup

Let

```text
N = product_(p in S) p^a_p
```

be an odd perfect number and let `R=max S`.  If `p` supplies `R`, write

```text
n_p = a_p+1,
d_p = ord_R(p),
w_p = v_R(sigma(p^a_p)).
```

Round 9 proved

```text
n_p <= R-1,
w_p = v_R(p^d_p-1).
```

Hence `w_p>=2` exactly when the Fermat quotient

```text
Q_R(p) = (p^(R-1)-1)/R (mod R)
```

vanishes.  The hostile controls are:

- the motif at `R=19`, where 7 and 11 both supply 19 with weight one; and
- the OPN-shaped reciprocal prime pair at `R=653`, where 179 and 197 have
  common odd order 163 and weights one and two respectively.

These examples test both ordinary and high maximal-prime supply.

## Candidate A: the prime Teichmueller slice

### Exact transfer

Let

```text
H_R = {p in S\{R} : p supplies R and w_p>=2}.
```

Every member is a distinct prime `p<R` satisfying `Q_R(p)=0`.  Equivalently,
its residue modulo `R^2` lies in the subgroup `G_R` of `R`th-power units,
which has exactly `R-1` elements.

This transfer is unconditional for every OPN and includes an Euler source.

### Mechanism

The intended coupling was multiplicative occupancy of a thin subgroup, not
valuation balance.  If `h=|H_R|`, all unordered products

```text
p_i*p_j,       1 <= i <= j <= h,
```

are distinct by unique factorization, lie strictly below `R^2`, and remain in
`G_R`.  Therefore

```text
h(h+1)/2 <= R-1.                                        (A1)
```

This is a real non-additive restriction on several high rows.  It survives
arbitrary other suppliers because adding a high prime only adds new distinct
products.

### Hostile tests

- At `R=19`, neither motif supplier is high, so `h=0`.
- At `R=653`, 197 is a prime high supplier and 179 is not.  Bound (A1) merely
  gives `h<=35`; it has no branch-closing force.
- Extra suppliers can occupy unused subgroup points.  The available capacity
  grows like `sqrt(R)`, whereas the project has no OPN theorem forcing more
  than that many high suppliers.

The cheapest proposed strengthening, an absolute or logarithmic bound, has
no support from this product argument.

### Literature gate and disposition

Shparlinski defines exactly

```text
R_R(X) = {prime l <= X : Q_R(l)=0}
```

and, improving Granville's 1987 argument, proves in Theorem 7 that

```text
#R_R(X) << u*X*R^(-1/ceil(alpha*u)),
u = log(R)/log(X),       alpha > 463/252.
```

At `X=R` this is the same `R^(1/2)` scale as (A1).  Thus the representation
and its natural quantitative output are known analytic Fermat-quotient
machinery, not a new OPN invariant
([primary paper](https://arxiv.org/abs/1104.3910), Theorem 7).

**Stop.**  Reopen only with an OPN-specific upper bound placing all high
suppliers in a much shorter interval `p<=R^theta`, or with an analytic bound
on prime zeros strong enough to compete with actual OPN supplier demand.
Neither is presently available.  A census of zeros is not progress.

## Candidate B: cyclotomic cofactor branching

### Exact conditional transfer

Suppose a high supplier row has no odd target other than `R`.  Then

```text
sigma(p^(n-1)) = R^b,          b>=2.                    (B1)
```

This is a Nagell--Ljunggren equation.  Bennett--Levin prove that a solution
of the relevant repunit perfect-power equation must have

```text
Omega(n) <= 3.
```

Consequently, if a high supplier has `Omega(n)>=4`, its row must contain an
additional odd prime target besides `R`.

### Mechanism

The proposed support cost came from exponential-Diophantine non-purity of the
whole cyclotomic row, rather than order propagation or subgroup occupancy.
It survives external **incoming** supply because it is a statement about the
source row's outgoing factorization.

### Hostile tests

- The exact motif contains the pure high row
  `sigma(3^4)=11^2`, with row length 5 and `Omega(5)=1`.  Thus high valuation
  does not universally force a cofactor.
- The prime high supplier 197 at target 653 has minimal compatible row length
  163, again with `Omega(163)=1`.  The OPN-shaped positive control lies outside
  the only forced-branch range.
- Even when `Omega(n)>=4` forces another target, several high rows may all use
  the same environmental target.  The theorem provides no distinct support
  cost per row.

### Literature position and disposition

This is exactly the pure-row/Nagell--Ljunggren machinery already audited in
rounds 7--8.  Bennett--Levin's result is a necessary restriction on a pure
perfect-power row, not a classification of all such rows
([primary paper](https://personal.math.ubc.ca/~bennett/BeLe-Mona-2015.pdf),
Theorem 1).  Pure-row rigidity obtains a stronger conclusion only after exact
balance makes the target exponent a square and Ljunggren's complete square
classification applies.

**Stop.**  The proposal is conditional on a row-length shape not forced in an
OPN, and its extra targets can concentrate.  Reopen only with a theorem making
`Omega(n)>=4` unavoidable for a high maximal-prime supplier and making the
resulting cofactors distinct.  That is substantially stronger than (B1).

## Candidate C: the primitive-order conflict graph

### Exact transfer

For each component `p^a_p` and each divisor `d>2` of `a_p+1`, Bang--Zsigmondy
gives a primitive prime divisor

```text
r | Phi_d(p),             ord_r(p)=d.
```

Sigma closure puts `r` in `S`, hence `r<=R`.  Regard `(p,d)` as a primitive
obligation and select one such target `r` for it.

Make two obligations `(p,d)` and `(q,e)` adjacent when

```text
lcm(d,e) > R-1.                                        (C1)
```

They cannot select the same target: a common target `r` would have both
`d|r-1` and `e|r-1`, hence `lcm(d,e)|r-1<=R-1`, contradicting (C1).  Therefore
the selected targets give a proper coloring of this conflict graph, and the
graph's chromatic number is a lower bound for the number of distinct support
primes needed to discharge the obligations.

This is an exact, non-additive, multi-row transfer.  Arbitrary additional
sigma edges do not allow adjacent obligations to share a primitive target.

### Hand tests

- The motif labels at target 19 are both 3, and `lcm(3,3)=3<=18`; recycling
  at 19 is allowed.
- The `R=653` pair has common label 163 and
  `lcm(163,163)=163<=652`; again the graph correctly permits recycling.
- At a hypothetical maximal prime `R=31`, obligations with labels 5 and 7
  satisfy `lcm(5,7)=35>30`, so their primitive targets must be distinct.

The failure is equally clear: arbitrarily many obligations carrying the same
label, or labels supported on the same small prime powers, create no new
conflicts.  External rows can recycle the same eligible targets indefinitely.

### Comparison with existing machinery

The graph is a repackaging of order propagation and primitive-divisor
recycling, not a new row type.  Nielsen 2007 Lemmas 1--4 are the published
authoritative inputs.  Nielsen 2015 goes materially further in bounded
factor-chain branches: Theorem 2.6 computes that two relevant sigma rows
cannot share a large prime divisor in its stated range, rather than relying
only on their order labels
([primary paper](https://mathdept.byu.edu/~pace/BestBound_web.pdf)).

The closest exact formulation is Rodgers II, Section 5.  For every target
`r`, it defines the labels of primitive obligations recycled at `r` and proves

```text
lcm(Debt(r)) | r-1.                                    (C2)
```

Lemma (C2) is stronger than the pairwise graph: it constrains the lcm of the
entire color class.  The same paper immediately identifies the decisive
failure—congruence debt is multiplicity-blind and can be evaded by repeated
labels with small prime support.  This preprint is unrefereed and is not used
as authority, but it settles priority and strategic duplication for this
proposal
([Rodgers II record](https://doi.org/10.5281/zenodo.18451695), Lemma 5.1 and
Section 5.4).

An adjacent 2000 research report by Simon Davis also studies collisions of
arithmetic primitive factors across repunits with different prime bases.  Its
abstract is a further terminology warning, not a load-bearing source here
([primary record](https://www.maths.usyd.edu.au/u/ResearchReports/Nonlinear/Dav/2000-21.html)).

### Finite outcome and stop

The proposed single-session theorem was the chromatic support lower bound.
It is correct, but (C2) already contains it and explains why it does not close:
no OPN theorem forces enough pairwise lcm diversity.  Global `Omega` lower
bounds permit exponent mass to concentrate in repeated small-prime-supported
row lengths, precisely the congruence-debt loophole.

**Stop.**  Do not implement a conflict-graph solver.  Reopen only with a new
theorem forcing diverse prime support among several row lengths.  Such a
theorem would be the substantive input; the graph itself would add no
mathematics.

## Ranking

1. **Primitive-order conflict graph:** strongest exact transfer and genuinely
   multi-row, but already present in stronger form and multiplicity-blind.
2. **Prime Teichmueller slice:** unconditional quantitative coupling, but
   known and of order `sqrt(R)`, far outside useful OPN scale.
3. **Cyclotomic cofactor branching:** can force another target only under the
   known `Omega(n)>=4` condition, and supplies no distinct cost.

All three fail the SOTA gate.  The first two are correct known mechanisms; the
third is a conditional use of known Diophantine machinery.  None justifies
code.

## What the failures teach

The obstruction is no longer merely “extra suppliers.”  Sparse rows have
three independent escape valves:

- high suppliers occupy a known but still enormous thin subgroup slice;
- a high row can remain pure at admissible small-prime-supported lengths; and
- primitive obligations can recycle targets whenever their order labels have
  low lcm diversity.

Thus a future mechanism must force **diversity that an OPN cannot choose to
avoid**—diversity of row-length prime support, distinct cofactors, or another
canonical invariant not selectable one row at a time.  Merely encoding the
available residues, cofactors, or order labels is exhausted.

No next computational task is open.  A future proposal round should begin
only after stating an exact source of unavoidable diversity and comparing it
with Rodgers' congruence-debt loophole and Nielsen's shared-divisor machinery.
