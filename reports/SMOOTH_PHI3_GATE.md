# Smooth values of `Phi_3`: literature and strategy gate

## Question audited

The proposal was to determine, for a useful bound such as `B = 150`, the
complete set

```text
L(B) = {prime p : P(p^2 + p + 1) <= B},
```

where `P(n)` is the largest prime factor of `n`.  If a hypothetical odd
perfect number has a non-Euler component `p^2` whose divisor sum is
`B`-smooth, then support closure forces `p` to belong to `L(B)`.  The proposed
use was a finite alphabet of squared slots for later construction.

This is an exact conditional transfer, but it is not a restriction on every
OPN, nor even on every OPN having an exponent-two component: the additional
assumption that the row is `B`-smooth is exactly the property being
classified.  Steuerwald's theorem excludes the case in which *all*
non-Euler exponents are two; it does not supply the missing smooth-row
hypothesis.

## Exact arithmetic reduction

For an odd prime `p`, put `X = 2p + 1`.  Then

```text
4 Phi_3(p) = 4(p^2 + p + 1) = X^2 + 3.
```

Moreover, every prime divisor `q != 3` of `Phi_3(p)` satisfies
`q = 1 (mod 3)`, and `v_3(Phi_3(p)) <= 1`.  Thus at `B = 150` the odd
support can use only `3` and the fifteen primes at most 150 that are one
modulo three.  The problem is a generalized Ramanujan--Nagell equation

```text
X^2 + 3 = 4 y,        y an S-unit,
```

or, equivalently, an S-unit equation over the Eisenstein field after
factoring `Phi_3(p) = Norm(p - omega)`.  Standard theory therefore gives
effective finiteness for every fixed `S`.  Effective finiteness is not the
same thing as a practical complete `B = 150` computation.

## Nearest complete computation

Buchmann, Gyory, Mignotte, and Tzanakis treated the relevant `+3` form in
their 1991 primary paper.  Their Section 1 reduces the small-prime case to
the sixteen norm-minus-three equations obtained from the four possible odd
primes `3, 7, 13, 19`, then studies the associated recurrences separately.
Their table gives the complete small-bound computation and the consequence
`P(x^3 + 1) >= 31` outside the displayed range.  Najman's 2010 primary paper
states explicitly that this work determines all solutions of
`P(X^2 + 3) < 31`.

This is not the routine Stormer computation suggested by the proposal.
Najman explains that his uniform Pell/Lucas/Lehmer method for large smoothness
bounds applies only to `X^2 + k` with `k` in `{+/-1, +/-2, +/-4}`.  The `+3`
case required the earlier case-by-case treatment even at four admissible odd
primes.  For comparison, Najman's `X^2 + 1`, `B = 200` computation already
handled `2^22 - 1 = 4,194,303` Pell equations using compact
representations; that primitive-divisor mechanism does not transfer as
stated to `+3`.

## General algorithms do not make `B = 150` ready

Petho and de Weger give a practical linear-forms method for products of
prime powers in hyperbolic binary recurrences.  Von Kanel and Matschke later
give exact algorithms for the generalized Ramanujan--Nagell equation
`x^2 + b = c y` with `y` an S-unit.  Their Algorithm 6.2 is complete in
principle, but it requires `3^|S|` Mordell--Weil bases.  Here `|S| = 16`;
even using `v_3(y) <= 1` merely splits the problem into two runs with fifteen
free primes, for `2 * 3^15 = 28,697,814` bases before the integral and
primality filters.  The paper's completed database reaches much smaller
sets for this equation family.

A newer public number-field S-unit repository is still marked in progress:
its README says the solver code is forthcoming and warns that existing
tables may need recomputation because an S-unit-group bug defeated the
author's earlier bug detection.  It is not a certificate-producing artifact
that can simply be pointed at this instance.

Consequently the sentence "prove `L(150)` by de Weger reduction on dragon"
does not specify an executable completeness proof.  A bounded factor scan
would find examples but could not certify that the list is complete.

## Verdict

No code is opened for this proposal.  The underlying Diophantine problem is
legitimate and a complete result beyond `P(X^2 + 3) < 31` may be new, but in
the present OPN program it is an adjacent conditional alphabet rather than a
frontier obstruction.  The proposed `B = 150` target substantially
understates the completeness work.

Reopen only if both of the following are supplied:

1. a concrete, auditable algorithm for this exact `+3` instance, including
   how every recurrence/S-unit branch is exhausted and how the output is
   independently certified; and
2. an OPN lemma that forces a bounded-smooth squared row, or another use of
   the complete list that yields more than the defining conditional
   restriction.

A sensible algorithmic pilot would be the first admissible prime beyond the
published strict bound, not `B = 150`; it still does not enter the OPN program
without item 2.

## Primary sources and implementation audit

- J. Buchmann, K. Gyory, M. Mignotte, and N. Tzanakis,
  *Lower bounds for P(x^3+k), an elementary approach*, Publ. Math. Debrecen
  38 (1991), 145--163
  ([journal PDF](https://publi.math.unideb.hu/paper/3929/download/10_5486_PMD_1991_38_1-2_15.pdf),
  DOI 10.5486/PMD.1991.38.1-2.15).
- F. Najman, *Smooth values of some quadratic polynomials* (2010), especially
  the discussion preceding Section 2
  ([author PDF](https://web.math.pmf.unizg.hr/~fnajman/smooth.pdf)).
- A. Petho and B. M. M. de Weger, *Products of Prime Powers in Binary
  Recurrence Sequences. Part I: The Hyperbolic Case, with an Application to
  the Generalized Ramanujan--Nagell Equation*, Math. Comp. 47 (1986),
  713--727 ([author PDF](https://math.deweger.net/papers/%5B2%5DPtdW-PowRecI-MathComp%5B1986%5D.pdf)).
- R. von Kanel and B. Matschke, *Solving S-unit, Mordell, Thue, Thue--Mahler
  and generalized Ramanujan--Nagell equations via Shimura--Taniyama
  conjecture* (2016), Algorithms 6.1--6.2 and Theorem F
  ([arXiv](https://arxiv.org/abs/1605.06079)).
- B. Matschke, public number-field S-unit project
  ([repository and completeness warning](https://github.com/bmatschke/s-unit-equations)).
