# Excess-ledger proposal: literature gate and stop

Date: 2026-07-22

## Verdict

The proposed excess identity is correct, but it does not supply a new row for
the stopped omega engine. Its global count is the difference of an existing
`Omega` lower bound and the elementary capacity bound for a loopless directed
graph. Its arithmetic refinement is the standard order/valuation split
already used quantitatively in OPN factor-chain work. Published work also
uses stronger feed-capacity inequalities that exploit congruence classes and
primitive divisors, whereas the raw excess count permits all excess to
concentrate on a few small targets.

No validator or search was opened. The result is retained below as exact
bookkeeping, without a novelty claim.

## The correct identity

Let

```text
N = product over p in P of p^e_p
```

be an odd perfect number. Make the directed odd sigma graph on `P`: an edge
`p -> q` is present when `q | sigma(p^e_p)`, and give it weight

```text
w(p,q) = v_q(sigma(p^e_p)).
```

There are no loops, since `p` does not divide `sigma(p^e_p)`. Exact odd
valuation balance gives

```text
sum_p w(p,q) = e_q
```

for every `q`. If `E` is the number of distinct directed edges, then

```text
Omega(N) - E
  = sum_(p->q) (w(p,q)-1)
  = sum_q (e_q-indeg(q)) >= 0.                    (1)
```

Consequently, for the hypothetical case `omega(N)=10`, Ochem--Rao's
`Omega(N)>=101` and `E<=10*9` imply

```text
Omega(N) - E >= 11.                              (2)
```

This means eleven units counted with multiplicity. It does **not** mean
eleven distinct high-valuation edges, eleven distinct Wieferich pairs, or
eleven large components.

## Correct valuation refinement

Put `n=e_p+1`, `d=ord_q(p)`, and let `p` and `q` be distinct odd primes. If
`p -> q`, then `d | n`, and the standard valuation formula gives

```text
d > 1:  v_q(sigma(p^e_p))
          = v_q(p^d-1) + v_q(n/d),
d = 1:  v_q(sigma(p^e_p)) = v_q(n).
```

Thus, when `d>1`, the edge excess decomposes exactly as

```text
w(p,q)-1
  = (v_q(p^d-1)-1) + v_q(n/d).                   (3)
```

The first term is the support-Wieferich contribution; the second is exponent
divisibility. For `d=1`, the excess is `v_q(n)-1`. This is sharper than the
proposal's statement that each excess unit merely chooses one of two
branches: a single edge can contribute several units, split between the two
terms in (3).

As a local corollary, if a non-Euler target `q` has exactly one supplier `p`,
then `w(p,q)=e_q>=2`. Hence either the base contribution is nonzero
(`q^2 | p^d-1`) or the exponent contribution is nonzero. In the latter case
`qd | e_p+1` for `d>1`, giving `e_p>=2q-1`; for `d=1`, one has
`q^2 | e_p+1`. This unique-supplier dichotomy is correct but is a direct
instance of the same classical valuation rule.

The round-7 motif is a useful regression check:

```text
sigma(7^2)  = 3*19,
sigma(3^4)  = 11^2,
sigma(11^2) = 7*19.
```

The `7 -> 3` contribution comes from `3 | e_7+1`; `3 -> 11` has one excess
unit because `11^2 | 3^5-1`; and the other displayed edges have weight one.
The motif therefore demonstrates both payment mechanisms without producing
an obstruction.

## Primary-source absorption

- [Nielsen 2007, Lemma 2](https://mathdept.byu.edu/~pace/NotEight_web.pdf)
  states the order/valuation formula above. Proposition 7 then counts copies
  of a target prime that known and unknown components can supply; Lemma 9 and
  Proposition 10 explicitly separate square divisibility arising from a
  Fermat-quotient congruence from divisibility of the source exponent. This
  is the proposed tag mechanism used as actual factor-chain capacity
  bookkeeping, not merely adjacent background.
- [Nielsen 2015](https://mathdept.byu.edu/~pace/BestBound_web.pdf) again uses
  valuations `v_p(sigma(q^(ord_p(q)-1)))` and explicit Wieferich-pair
  searches in the proof of `omega(N)>=10`.
- [Hare 2005/06](https://arxiv.org/abs/math/0501070) organizes its
  `Omega(N)>=75` computation around contradictions named "excess of a given
  prime" and "excess of number of primes". The implementation tracks forced
  sigma factors with multiplicity against the available total-prime-factor
  budget.
- [Ochem--Rao 2012](https://www.lirmm.fr/~ochem/opn/opn.pdf) strengthens this
  factor-chain bookkeeping to `Omega(N)>=101`.
- [Ochem--Rao 2014](https://www.lirmm.fr/~ochem/opn/opnf.pdf) proves the
  stronger coupled inequalities `Omega(N)>=(18*omega(N)-31)/7` and
  `Omega(N)>=2*omega(N)+51` by separating exponent classes and counting the
  primes forced by sigma feeds. That machinery distinguishes supplier and
  congruence types that (1) discards.

The notation `Omega-E` was not located verbatim in these sources. That is
not a useful open edge: (1) is an immediate summation of exact column balance,
and the cited sources already exploit stronger versions of the arithmetic
content. No absence claim over the entire OPN literature is needed for this
verdict.

## Why the proposed `11` does not reopen the omega engine

The bound (2) has no anti-concentration term. Repeated exponent divisibility
can pay many units into a small column, especially the column at 3, while
remaining fully compatible with (1). Conversely, a base-Wieferich edge can
carry more than one unit. The count therefore forces neither many distinct
rare pairs nor a contradiction with known component sizes.

The proposed ledger validator would only recompute exact valuations already
checked inside factor-chain states. Adding it would not test a new theorem,
so it would violate the program's rule against certificate engineering
without a new row.

## Reopen condition

Reopen this direction only with a proved anti-concentration or cost theorem
that applies to every actual OPN and yields a stronger inequality than the
published `Omega`--`omega` and Fermat-feeding machinery. Examples of the
required shape would be a bound on how many excess units one target or source
can absorb, or a lower bound on distinct new support forced per excess unit.
It must survive the displayed `7 -> 3 -> 11 -> 7` motif and arbitrary
additional suppliers. The cheapest falsifier remains a hand-built weighted
ledger concentrating all required units at small targets.
