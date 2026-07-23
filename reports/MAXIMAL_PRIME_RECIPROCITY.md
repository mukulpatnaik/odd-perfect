# Maximal-prime reciprocal-supplier rigidity

## Outcome

Let `N` be an odd perfect number and let `R` be its largest prime divisor.
There is an unconditional coupling between distinct sigma rows feeding `R`:

> If two supplier primes `p,q<R` satisfy `p*q = 1 (mod R)`, then at most one
> of the two edges into `R` has valuation greater than one.

Equivalently, reciprocal residue classes cannot both be Wieferich suppliers
to the maximal target.  This is not exact balance in new notation: it compares
two different sigma rows modulo `R^2`.  It survives every additional supplier,
applies whether either source is Euler or non-Euler, and gives a strict
capacity saving whenever both members of a reciprocal pair occur.

The result is a theorem, not a computation.  Its proof is elementary once
the standard order/valuation and primitive-divisor lemmas are in place.  A
targeted literature gate did not find this OPN corollary or its capacity form.
The underlying Fermat-quotient homomorphism is classical, so the responsible
position is **plausibly new OPN application, not an established novelty
claim**.  The theorem advances the local state of the art if the priority
search is complete, but it does not by itself improve a published numerical
bound on `omega`, `Omega`, `N`, or the largest prime factor.

## Exact transfer from every OPN

Write

```text
N = product_(r in S) r^a_r,        R = max S.
```

For a component `p^a_p`, put `n_p=a_p+1`.  If `p` supplies `R`, set

```text
d_p = ord_R(p),
w_p = v_R(sigma(p^a_p)).
```

There is no self-supply at `R`, since `sigma(R^a_R)=1 (mod R)`, so every
supplier satisfies `p<R`.

### Lemma 1: the row length is below the maximal prime

For every component of `N`,

```text
n_p <= R-1.                                             (1)
```

If `n_p=2`, this is immediate because `R>=3`.  If `n_p>2`, the Bang--Zsigmondy lemma in the
form used by Nielsen supplies a prime `t | Phi_(n_p)(p)` with
`ord_t(p)=n_p`; its two exceptional cases do not occur for an OPN component.
Thus `t | sigma(p^a_p)`.  Sigma closure puts the odd prime `t` in `S`, so
`t<=R`, while `n_p | t-1`.  Hence `n_p<=t-1<=R-1`.

This proof does not use the parity of `a_p`; in particular it includes the
Euler component.

### Lemma 2: no incoming multiplier term at `R`

If `p` supplies `R`, then `d_p>1`, `d_p | n_p`, and the standard valuation
formula gives

```text
w_p = v_R(p^d_p - 1) + v_R(n_p/d_p).                   (2)
```

By (1), `n_p<R`, so the second term vanishes:

```text
w_p = v_R(p^d_p - 1).                                  (3)
```

Thus *all* incoming valuation at the maximal prime is base-order valuation;
there is no exponent-multiplier contribution, even from an Euler source.
This is slightly stronger in scope than the non-Euler maximal-prime
obstruction isolated in the unrefereed Rodgers preprint.

## Reciprocal-supplier theorem

**Theorem.**  Let `p` and `q` be two primes dividing an odd perfect number
`N`, and let `R` be the largest prime divisor of `N`.  Suppose both `p` and
`q` supply `R` and

```text
p*q = 1 (mod R).
```

Then

```text
min(v_R(sigma(p^a_p)), v_R(sigma(q^a_q))) = 1.          (4)
```

**Proof.**  Inversion preserves multiplicative order, so

```text
d = ord_R(p) = ord_R(q).
```

Because `1<p,q<R-1`, there is an integer `k` with

```text
p*q = 1 + k*R,                 1 <= k <= R-2.           (5)
```

Indeed `p*q>1`, while `p,q<=R-2` gives
`p*q<1+(R-1)R`, so the integral quotient `k=(p*q-1)/R` lies in the stated
range.

Define the order-`d` lift residues

```text
lambda_p = (p^d-1)/R (mod R),
lambda_q = (q^d-1)/R (mod R).
```

Expanding `(p*q)^d` modulo `R^2` in the two ways supplied by (5) gives

```text
lambda_p + lambda_q = d*k (mod R).                      (6)
```

Here `d | R-1`, so `1<d<R`, and (5) has `0<k<R`.  The right side of (6) is
therefore nonzero modulo `R`.  Consequently `lambda_p` and `lambda_q` cannot
both vanish.  By (3), their respective edge weights exceed one exactly when
the corresponding lambda vanishes.  This proves (4).

In classical terminology, `w_p>1` is equivalent to the Fermat quotient

```text
Q_R(p) = (p^(R-1)-1)/R (mod R)
```

vanishing.  The familiar identity `Q_R(xy)=Q_R(x)+Q_R(y) (mod R)` and
`Q_R(1+kR)=-k (mod R)` give the same proof.  Equation (6) keeps the exact
order stratum visible for the OPN application.

## Capacity corollary

For a divisor `d>2` of `R-1`, let `S_d` be the set of supplier primes of
exact order `d` modulo `R`.  Put

```text
s_d = |S_d|,
t_d = number of inverse pairs {p,p^-1} wholly contained in S_d,
V_d = sum_(p in S_d) v_R(sigma(p^a_p)).
```

There are no order-one suppliers.  An order-two supplier would be the
residue `R-1`, which is even and greater than two, so only `d>2` occurs.

For every supplier,

```text
R^w_p <= p^d-1 < R^d,
```

and hence `w_p<=d-1`.  The theorem improves a complete inverse pair from the
independent-row allowance `2(d-1)` to `d`.  Therefore

```text
V_d <= s_d(d-1) - t_d(d-2).                             (7)
```

Distinct supplier primes below `R` occupy distinct residue classes.  The
`phi(d)` exact-order residues form `phi(d)/2` inverse pairs.  Pigeonhole then
gives

```text
t_d >= max(0, s_d - phi(d)/2),                          (8)
```

so (7) is a capacity bound depending only on the number of suppliers in the
order stratum.  In particular,

```text
V_d <= d*phi(d)/2.                                      (9)
```

Exact incoming balance now has the genuinely coupled form

```text
a_R = sum_(d | R-1, d>2) V_d,
```

with each `V_d` subject to (7)--(9).  A factor-chain implementation can use
(7) as soon as both reciprocal suppliers are known, or (8) once more than
half an order stratum is occupied.  It is not necessary to know or bound the
other incoming rows.

### Parity and the order-three boundary

Every non-Euler component has odd row length `a_p+1`, so its order modulo `R`
is odd.  Only the single Euler component can supply an even-order stratum.
Consequently at most one even-order stratum is occupied, it has `s_d<=1`,
and reciprocal pairing has no content there.

For `d=3`, the two roots of `Phi_3(X)=X^2+X+1` modulo `R` form the sole
inverse pair.  Thus two order-three suppliers `p,q` automatically satisfy

```text
p+q = R-1,                  R = p+q+1.                  (10)
```

However, this does **not** provide a useful activation of the new valuation
bound.  An order-three supplier arising from an exponent-two row already has

```text
R | sigma(p^2),             1 < sigma(p^2) < R^2,
```

and therefore edge weight exactly one, without using reciprocity.  Hence two
such suppliers have `V_3=2`, stronger than the reciprocal allowance `V_3<=3`.
If every supplier of `R` has exponent two, root capacity gives at most two
suppliers and exact parity forces `a_R=2` when `R` is non-Euler and `a_R=1`
when `R` is Euler.  This corollary is correct but belongs to the elementary
order-three/size machinery already stopped in round 8; it is not new leverage
from the reciprocal theorem.

### Infinite structural exclusion

As an immediate theorem-shaped consequence, no OPN can have a maximal prime
`R` for which all suppliers have one common order `d` and

```text
a_R > d*phi(d)/2.
```

More generally, any prescribed collection of order strata is impossible if
its right sides in (7) cannot meet `a_R`.  This is an infinite structural
class exclusion, not a finite empty search box.  Its present quantitative
strength is modest because suppliers can evade pressure by occupying sparse
or different order strata.

## Hostile environmental test

Extra sigma suppliers are harmless to the statement.  They add new elements
to some `S_d`; they cannot alter (5) or (6) for an existing reciprocal pair.
An extra supplier in a new inverse-pair box receives the ordinary
single-row allowance.  Filling the inverse mate activates the strict saving
in (7).  Thus arbitrary inflow can dilute the usefulness of the theorem by
spreading across order strata, but it cannot falsify or move the defect.

The mandatory motif is an exact positive control:

```text
sigma(7^2)  = 3*19,
sigma(3^4)  = 11^2,
sigma(11^2) = 7*19.
```

At the maximal target `R=19`, the two suppliers are reciprocal:

```text
7*11 = 1 + 4*19,
ord_19(7) = ord_19(11) = 3.
```

Moreover

```text
(7^3-1)/19  = 18        (mod 19),
(11^3-1)/19 = 13        (mod 19),
18+13 = 3*4             (mod 19).
```

Both edges have weight one, so their total `2` respects the pair allowance
`d=3`.  The additional feeds into 7 and the other motif edges do not touch
this calculation.

The cheapest positive-Wieferich control is `R=11`, order `d=5`: the inverse
pair is `3*4=1+11`, and

```text
v_11(3^5-1)=2,          v_11(4^5-1)=1.
```

This shows that the theorem allows a genuine high-valuation edge but forbids
its inverse mate from also being high.

## Why this is not the stopped machinery

- **Pomerance/Nielsen factor chains.**  Their order and valuation lemmas are
  inputs to the transfer.  Their published supplier capacities count rows,
  exponent multipliers, forced descendants, or explicit exceptional pairs
  one at a time.  Equation (6) is a non-additive relation between two source
  rows.  No reciprocal-pair capacity was found in those papers.
- **Hare/Ochem--Rao bookkeeping.**  Those arguments count total exponents,
  excess copies, and forced prime factors.  They do not couple two base-order
  lifts modulo the square of the maximal target.
- **Chen--Chen index shapes and abundancy cuts.**  Neither retains the
  `R^2` residue of a pair of suppliers.
- **DHP interaction density, sink SCC, and F5 topology.**  These see whether
  edges exist, not whether two exact-order residues are inverses or have
  simultaneous Wieferich depth.
- **Pure-row rigidity.**  That is a Nagell--Ljunggren reduction of one pure
  row plus a unique target.  The present theorem allows arbitrary row
  factorization and arbitrary target indegree.
- **Spoofs/local moves.**  The OPN transfer uses primality, sigma closure,
  and the actual largest support prime to prove (1)--(3).  It is not inferred
  from a multiplicative relaxation.

## Literature gate and priority position

The gate searched the equivalent languages *Fermat quotient*, *Wieferich
pair*, *power residue modulo `p^2`*, *Teichmueller lift*, *inverse/reciprocal
residue*, *largest-prime supplier*, and *sigma graph*.

- Pomerance's 1974 paper develops the Fermat-prime feeding machinery that
  underlies later capacity arguments.  No reciprocal supplier coupling was
  found ([primary scan](https://matwbn.icm.edu.pl/ksiazki/aa/aa25/aa2533.pdf)).
- Nielsen 2007, Lemmas 1--3, gives the order, valuation, and primitive-divisor
  tools used above.  Sections 4--5 bound residual supplier capacity and treat
  exceptional square-divisibility/Wieferich cases, including computations
  with solutions modulo prime powers.  The treatment is per source, not by
  inverse pairs
  ([author copy](https://mathdept.byu.edu/~pace/NotEight_web.pdf)).
- Nielsen 2015 computes when two rows can share a large prime divisor
  (Theorem 2.6) and again treats listed Wieferich exceptions (Lemma 3.1), but
  does not give (4) or (7)
  ([author copy](https://mathdept.byu.edu/~pace/BestBound_web.pdf)).
- Hare 2005/06 and Ochem--Rao 2012/2014 were checked for their excess,
  exponent, and supplier accounting.  They provide the quantitative bar but
  no inverse-residue `R^2` coupling
  ([Hare](https://arxiv.org/abs/math/0501070),
  [Ochem--Rao 2012](https://www.lirmm.fr/~ochem/opn/opn.pdf),
  [Ochem--Rao 2014](https://www.lirmm.fr/~ochem/opn/opnf.pdf)).
- Shparlinski records the well-known Fermat-quotient homomorphism used in the
  alternative proof.  This confirms that the congruence itself is classical,
  not new ([primary paper](https://arxiv.org/abs/1104.3909)).
- Rodgers' February 2026 weighted-sigma-graph preprint proves a non-Euler
  maximal-prime multiplier obstruction, then explicitly identifies control
  of Wieferich depth and supplier multiplicity as missing.  It counts at most
  `phi(d)` suppliers in an order stratum but does not pair inverse classes.
  The preprint is unrefereed and is used only as a priority check and a precise
  statement of the open edge
  ([record](https://doi.org/10.5281/zenodo.18446275)).
- The third unrefereed Rodgers preprint states `v_R(N)<=R-2` as Lemma 3.1,
  using the same Zsigmondy ceiling at the component `R`.  Its printed proof
  invokes a primitive divisor also when `a_R+1=2`, where the standard
  Zsigmondy exception must instead be handled trivially; the conclusion is
  still correct.  Lemma 1 above overlaps that ceiling at `p=R` and extends
  the row-length bound uniformly to every component
  ([record](https://doi.org/10.5281/zenodo.18453978)).

The phrase *Wieferich pair* usually denotes a different, symmetric condition
between two prime moduli.  Here the precise object is a **reciprocal supplier
pair at the common target `R`**; future searches should not conflate the two.

This was a targeted, terminology-aware search, not proof that the observation
has never appeared.  Until broader expert review, cite the classical inputs
normally and describe (4)/(7) as an apparently unrecorded OPN corollary.

## Exact controls

Run locally:

```bash
python3 checks/maximal_prime_reciprocity.py --selftest
python3 checks/maximal_prime_reciprocity.py --prime-limit 1000
```

The self-test checks the motif, the positive high-weight pair at 11, an
OPN-shaped odd-prime pair at target 653, named row-level multiplier controls,
the order-three size boundary, a multiset counterexample to a naive
three-factor extension, every nontrivial reciprocal residue pair for odd
primes through 200, and the order-stratum capacity inequality.  The optional
bounded control reports its scope explicitly.  Neither command proves the
theorem or searches for an OPN; the proof above is the mathematical artifact.

## Boundary of the binary mechanism

The nonzero carry in (6) is intrinsically binary: `p*q<R^2` prevents
`p*q=1 (mod R^2)`.  It cannot be extended merely by replacing an inverse pair
with an arbitrary product-one tuple.  For example, modulo `11^2`, the
order-five high residues `3,9,9` satisfy

```text
3*9*9 = 1 + 2*11^2.
```

This kills the naive multiset relation, but it repeats the composite residue
9 and is not an OPN-shaped counterexample with three distinct supplier
primes.  A small exact control found no distinct high-residue triple through
target 700; that negative computation is not a theorem and does not justify
a new search.  Accordingly, neither a generic tuple extension nor a claim
that all prime-distinct higher relations are impossible is currently open.

## Stop and reopen criteria

This lemma is **landed**, but a generic large-prime census is not open.

Reopen for implementation inside a factor-chain branch only if one of these
occurs:

1. a live branch has two suppliers whose residues can be proved reciprocal;
2. a branch forces more than half of a higher odd-order stratum to be occupied;
3. another theorem forces high-weight suppliers into reciprocal boxes; or
4. expert/literature review confirms priority and suggests a quantitatively
   stronger use of (7).

Stop further development if the lemma is located in prior OPN literature, or
if every relevant branch can spread suppliers among order strata so that
`t_d=0` and (8) never activates.  Do not run a broad Wieferich search merely
to collect examples.

An independent hostile review proposed exponent-two/order-three suppliers as
the next activation target.  The size argument above falsifies that proposal:
those edges already have weight one individually.  Generic reciprocal-pair
forcing is also quantitatively implausible because the OPN has very few
suppliers relative to the available inverse-pair boxes.  No computational
follow-up is currently justified.  A real reopen theorem must force an actual
reciprocal pair in a higher odd-order stratum using OPN-specific information,
not residue-box saturation alone.

## The failed route that led here

The initial round-9 proposal was a matrix-tree potential for the weighted
sigma Laplacian.  The full polynomial row equations do give a global sparse
system and its logarithmic Laplacian compatibility, but the Descartes
positive spoof satisfies that complete formal balance with a composite
component.  Therefore any invariant derived only from those equations,
including a spanning-tree potential or prime ordering inequality, lacks the
primality bridge to actual OPNs.  That route was stopped by hand before code.
The maximal-prime argument survives precisely because primitive divisors and
primality restore the missing bridge.
