# Round 8 representation proposals: three gates, no survivor

Date: 2026-07-22

## Outcome

This round tested three mechanisms that couple several divisor-sum rows:

1. a sparse-polynomial/toric realization system;
2. a squareclass and quadratic-reciprocity code; and
3. a finite-field root-capacity constraint at the largest support prime.

All three transfer exactly from an actual odd perfect number.  None earns
code.  The squareclass proposal collapses to exact valuation balance modulo
two once its one classical local input is separated.  The largest-prime
capacity is a correct order-counting lemma, but Nielsen's factor-chain
machinery already uses stronger versions with multiplicity and residual
supplier capacity.  The toric system is the only genuinely different
representation, but the accessible result -- finiteness for a fixed exponent
and valuation matrix -- is far weaker than classical fixed-`omega` finiteness,
and no uniform resultant or face obstruction survived the environmental test.

The round therefore adds negative strategic information and no theorem about
odd perfect numbers.  No search, validator, or realization code was opened.

## Common notation and hostile control

Write a hypothetical OPN as

```text
N = product_i p_i^e_i
```

with one Euler slot and let

```text
w_ij = v_{p_j}(sigma(p_i^e_i)).
```

Then `w_ii=0`, every column balances,

```text
e_j = sum_i w_ij,
```

and the exact row equations are

```text
sigma(p_i^e_i) = 2^delta_i product_j p_j^w_ij,       (R)
```

where `delta_i=1` at the Euler source and is zero elsewhere.

Every proposal was tested against

```text
sigma(7^2)  = 3*19,
sigma(3^4)  = 11^2,
sigma(11^2) = 7*19.                                  (M)
```

Thus `(M)` contains the cycle `7 -> 3 -> 11 -> 7`, with both 7 and
11 feeding 19.  It is a partial subsystem, not an OPN: external rows must
finish the incoming balances, notably at 3 and 7.

## Candidate A: the sparse sigma variety

### Exact transfer

For fixed positive exponents `e=(e_i)` and a nonnegative loopless integer
matrix `W=(w_ij)` satisfying column balance and Euler parity, define

```text
F_i(x_1,...,x_k)
  = 1 + x_i + ... + x_i^e_i
    - 2^delta_i product_j x_j^w_ij.                  (A1)
```

Every OPN gives a positive integral point of `F_1=...=F_k=0` with distinct
odd prime coordinates.  Conversely, such a point is an OPN once primality,
distinctness, Euler parity, and the stated full-support row factorization are
checked.  An abstract complex or positive-real point is not an OPN.

The transfer is global.  Adding an external supplier adds a variable and a
row and changes the target's column balance; it does not invalidate (A1) for
the old source rows.  Therefore only an invariant of the full system can be
universal.  A resultant of a fixed small motif is not environment-stable.

### Proposed mechanism

Each polynomial has one coordinate segment and one cross-row monomial in its
Newton support.  The hoped-for mechanism was a sparse resultant, a toric face
obstruction, or a logarithmic Jacobian statement which couples all rows at
once rather than propagating individual prime divisors.  A successful version
would eliminate an infinite structural family of balanced matrices `W`, not
enumerate more primes.

### Cheapest hand attacks

First take logarithms at a positive solution.  Put `h_i=sigma(p_i^e_i)/p_i^e_i`,
`D=diag(e_i)`, and `L=D-W`.  Column balance gives `1^T L=0`, while (R) gives

```text
L (log p_i)_i = (delta_i log 2 - log h_i)_i.         (A2)
```

For a strongly connected support, `L` has rank `k-1`.  Hence the sole real
linear compatibility condition in (A2) is

```text
sum_i (delta_i log 2 - log h_i) = 0,
```

which is exactly `product_i h_i=2`.  Thus the attractive Laplacian,
matrix-tree, and potential formulations add nothing beyond abundance.

Second, the motif is an exact positive integral partial solution:

```text
x_7^2+x_7+1             = x_3*x_19,
1+x_3+x_3^2+x_3^3+x_3^4 = x_11^2,
x_11^2+x_11+1           = x_7*x_19
```

at `(x_3,x_7,x_11,x_19)=(3,7,11,19)`.  Any local elimination that rejects
these three rows is false; arbitrary further rows can be attached to repair
the target balances.

Third, the standard sparse-polynomial outcome is a bound on isolated complex
solutions for one fixed `(e,W)`.  Even if nondegeneracy of every relevant face
were proved, this would not approach the OPN frontier: Dickson already proved
finiteness for fixed `omega`, and Heath-Brown gives the explicit bound
`N < 4^(4^k)` for an OPN with at most `k` distinct prime factors.  A fixed
matrix is a much smaller class.  The factor 2 does make the all-leading
binomial face special -- multiplying its putative equations would give
`1=2` -- but no argument was found that controls every other face uniformly
over the infinitely many exponent and matrix patterns.

### Position relative to known machinery

This is not a factor chain, an `Omega` count, an index shape, a DHP density
bound, an abundance cut, the sink-SCC lemma, an F5 topology census, a pure-row
Nagell--Ljunggren reduction, or a spoof relaxation.  It is a genuinely
different algebraic packaging of the full row equations.

The reachable theorem, however, is strategically absorbed:

- Dandapat--Hunsucker--Pomerance classify the two-block property-S system.
- Yamada proves effective finiteness for the nearby two-cycle equations
  `sigma(N)=aM`, `sigma(M)=bN` under fixed support parameters.
- Heath-Brown proves the far stronger global finiteness bound above for every
  OPN of fixed `omega`, without fixing a topology or exponent matrix.
- Bernstein--Kushnirenko theory bounds isolated roots of a fixed sparse system
  by mixed volume; generic sharpness is not a special OPN invariant.

A targeted search for `odd perfect` together with `resultant`, `toric`,
`sparse polynomial`, and `algebraic geometry` found no primary source using
exactly (A1).  That supports at most a new-formulation description; it is not
an exhaustive absence proof and does not make the formulation useful.

### Finite target and stop rule

The proposed one-session result was either:

1. a proof that every strongly connected balanced `(e,W)` has a
   zero-dimensional positive realization space with an explicit mixed-volume
   bound; or, preferably,
2. one uniform face/resultant obstruction excluding an infinite family of
   matrices induced by actual OPNs.

The first is too weak even if true, and no candidate for the second survived
the motif or full-environment requirement.  Reopen only after a hand proof of
a uniform family obstruction or an environment-stable elimination identity.
A fixed-matrix solver, mixed-volume census, or numerical homotopy run is not a
reason to reopen.

## Candidate B: squareclasses and Hilbert reciprocity

### Exact transfer

For each row take the squareclass of its odd part.  Equivalently, let

```text
s_i = (w_ij mod 2)_j in F_2^P.
```

Since the exponent vector is even except at the Euler prime `pi`, exact
balance gives

```text
sum_i s_i = unit vector at pi.                       (B1)
```

For a non-Euler source `p^(2a)`, `s_i=0` exactly when the repunit
`sigma(p^(2a))` is a square.  Ljunggren's square-repunit theorem shows that
the only such non-Euler row is

```text
sigma(3^4)=11^2.                                    (B2)
```

Also, if an odd prime `q` divides a non-Euler row, then `ord_q(p)` is odd,
so `p` is a quadratic residue modulo `q`.  The proposed mechanism was to
combine (B1), (B2), quadratic reciprocity, and the global Hilbert product
formula into a nonlocal parity obstruction.

### Hostile test and hand falsifier

The motif row squareclasses are

```text
[sigma(7^2)]  = [3*19],
[sigma(3^4)]  = [1],
[sigma(11^2)] = [7*19].
```

Their product has squareclass `3*7=21`: the two copies of 19 and the two
copies of 11 cancel.  In a completed OPN, external rows merely have to supply
the missing odd parities at 3 and 7.  Those refills are already forced by the
ordinary incoming ledger and are not forbidden by reciprocity.  In
particular, the all-`3 mod 4` cycle in `(M)` defeats the most obvious cycle-sign
rule.

There is also an exact one-step environmental completion, not merely a formal
parity assignment:

```text
sigma(13^2) = 3*61,
sigma(23^2) = 7*79.
```

Multiplying these rows into the motif cancels the squareclass at 3 and 7 and
moves it to `61*79`.  Both new rows obey the same odd-order/quadratic-residue
rule.  Thus the putative local obstruction propagates outward as an ordinary
factor chain; it does not resist environmental completion.

After (B2) is separated, (B1) is exactly column balance reduced modulo two.
Hilbert symbols can relabel the same edge restrictions, but no cross-row term
was found that arbitrary external rows cannot cancel.  The only immediate
edge-count consequences are weaker than DHP and factor-chain information.

### Literature and verdict

The primary inputs nearest this proposal are Ljunggren's 1943 complete
square-repunit theorem, Broughan--Delbourgo--Zhou's use of the same theorem for
a square Euler index, and Nielsen's order/valuation lemmas.  The repository's
pure-row theorem already extracts the useful uniquely-fed consequence of
Ljunggren.  The squareclass code supplies no new theorem beyond that local
input and exact balance modulo two.

The proposed finite target was an unavoidable odd-valuation cycle or a lower
bound on rows with at least two odd-weight targets.  The motif plus arbitrary
refill kills the first, and the second reduces to weak parity counting.
Reopen only with an explicit Hilbert-symbol expression proved invariant under
adding arbitrary rows and shown not to be a transform of (B1).

## Candidate C: root capacity at the largest prime

### Exact transfer

Let `Q` be the largest prime divisor of an OPN.  Every supplier `p -> Q`
satisfies `p<Q`, so distinct supplier primes give distinct nonzero residues
modulo `Q`.  Put

```text
d_p = ord_Q(p).
```

Then `d_p | e_p+1`.  For any set `D` of divisors of `Q-1`, the suppliers whose
orders lie in `D` are distinct roots of

```text
product_(d in D) Phi_d(X)  modulo Q.
```

The exact root-capacity bound is therefore

```text
#{p -> Q : d_p in D} <= sum_(d in D) phi(d).         (C1)
```

This uses a Vandermonde/root-count mechanism and survives arbitrary external
inflow: every extra supplier is included, and no two suppliers below `Q` can
use the same residue.  It is false in this form at a non-largest target,
where distinct supplier primes can be congruent modulo the target.

### Hostile test and hand falsifier

At the motif target `Q=19`,

```text
ord_19(7)=ord_19(11)=3.
```

Indeed 7 and 11 are exactly the two roots of

```text
Phi_3(X)=X^2+X+1  modulo 19.
```

Thus (C1) is sharp: two order-3 suppliers use all `phi(3)=2` available
residues.  It forbids a third order-3 supplier but does not stop a supplier of
another order or a larger valuation on either existing edge.  Consequently it
does not turn exponent demand at `Q` into distinct support cost.

### Literature absorption and verdict

Nielsen 2007, Lemmas 1--6, starts with precisely the cyclotomic order
classification and primitive-divisor production behind (C1).  Proposition 7
then counts residual copies of a target prime against known and unknown
supplier capacity; the later Wieferich/Fermat-quotient branches retain
multiplicity information which (C1) discards.  Pomerance's Fermat-prime row is
the special case where the available odd-order alphabet collapses to the unit
channel.  Hare and Ochem--Rao subsequently combine these capacities with
global exponent budgets.

The proposed one-session theorem was a lower bound on the number of distinct
order labels needed by the largest-prime suppliers.  Equation (C1) proves the
elementary form, but it is known machinery and is too weak without a new
valuation anti-concentration theorem.  Reopen only if a bound on edge
multiplicity or order-label diversity demonstrably improves Nielsen's
capacity inequalities and survives the saturated 19 example.

## Ranking and program decision

1. **Sparse sigma variety:** strongest only because its algebraic mechanism is
   genuinely different and its transfer is global.  Stopped because the
   accessible fixed-system theorem is strategically subsumed and no uniform
   obstruction was found.
2. **Largest-prime root capacity:** the strongest actual inequality, but an
   elementary instance of published order/feeder machinery.  Stopped.
3. **Squareclass/Hilbert code:** clean exact transfer, but after Ljunggren it is
   balance modulo two and is defeated by environmental parity refill.  Stopped.

No candidate satisfies all of the round's opening requirements.  In
particular, none both couples rows beyond exact balance and yields a finite
OPN result beyond existing factor-chain, index, or fixed-`omega` machinery.
No code should be written from this round.

## Sources read for the gates

- D. R. Heath-Brown, *Odd perfect numbers*, Math. Proc. Cambridge Philos.
  Soc. 115 (1994), 191--196
  ([Oxford primary copy](https://ora.ox.ac.uk/objects/uuid%3A3ab59839-d766-4377-9a9b-c744593cb34c)).
- T. Yamada, *On finiteness of odd superperfect numbers*, J. Theorie des
  Nombres de Bordeaux 32 (2020), 341--361
  ([primary PDF](https://www.numdam.org/item/10.5802/jtnb.1121.pdf)).
- G. Dandapat, J. Hunsucker, and C. Pomerance, *Some new results on odd
  perfect numbers*, Pacific J. Math. 57 (1975), 359--364
  ([primary PDF](https://msp.org/pjm/1975/57-2/pjm-v57-n2-p07-p.pdf)).
- P. P. Nielsen, *Odd perfect numbers have at least nine distinct prime
  factors*, Math. Comp. 76 (2007), 2109--2126
  ([author copy](https://mathdept.byu.edu/~pace/NotEight_web.pdf)).
- W. Ljunggren, *Noen setninger om ubestemte likninger av formen
  (x^n-1)/(x-1)=y^q*, Norsk Mat. Tidsskr. 25 (1943), 17--20
  ([primary scan](https://msleziak.com/temp/Ljunggren.pdf)).
- K. A. Broughan, D. Delbourgo, and Q. Zhou, *Improving the Chen and Chen
  result for odd perfect numbers*, Integers 13 (2013), A39
  ([author PDF](https://kevinbroughan.nz/papers/chenchenformatted.pdf)).

The sparse-polynomial comparison also uses the standard
Bernstein--Kushnirenko mixed-volume theorem only for positioning: it bounds
isolated torus solutions of a fixed sparse system and is generically sharp.
No claim about a new application of that theorem is made here.

## Exact control performed

The motif arithmetic, its squareclass, and the order-3 saturation at 19 were
checked locally with exact integer arithmetic.  The two environmental rows
above were also factored exactly.  The output was:

```text
valuation totals across the three rows: {3:1, 19:2, 11:2, 7:1}
squareclass core: 21
ord_19(7)=ord_19(11)=3
roots of Phi_3 modulo 19: [7,11]
sigma(13^2)=3*61
sigma(23^2)=7*79
```

This is a regression calculation, not a theorem or a search.
