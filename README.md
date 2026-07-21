# odd-perfect — the odd perfect number problem [LOTTERY TIER]

**The problem.** Does an odd number n exist with σ(n) = 2n (sum of all divisors
equals twice the number)? Euclid and Euler settled the even case; the odd case
is arguably the oldest open problem in mathematics (~2300 years). Target: an
explicit odd perfect number in factored form, or contributions to the
nonexistence program.

## Why this target (lottery tier — low odds, historic payoff)

- **Certificate:** a factored integer. σ is multiplicative, so verification =
  primality certificates for the factors + one product identity. Instant, even
  though n itself exceeds 10^1500.
- **Honest odds:** heuristics (Pomerance-style counting) argue strongly that
  none exists, and the constraint web tightens every decade. This repo is a
  lottery ticket held because (a) the heuristic is not a theorem, (b) the July
  2026 events showed 85-year expert consensus can be one construction away
  from false, and (c) the payoff would be the biggest number-theory news in
  centuries. Before this month the fair price of this ticket was zero;
  post-JC₃ it is epsilon — and epsilon times "oldest problem alive" clears
  the bar for a dormant folder.
- **Two-sided value:** the *spoof* program (Descartes numbers; the BYU/Nielsen
  spoof census) turns near-witnesses into obstructions. Rounds here can bank
  real, publishable negative structure even while the jackpot stays unclaimed.

## Structure (constraints any witness must satisfy)

Classical/recent, stated from memory — primary-source each before relying on
exact figures (L5): Euler form n = p^a·m² with p ≡ a ≡ 1 (mod 4), p ∤ m;
n > 10^1500 (Ochem–Rao); Ω(n) ≥ 101 prime factors with multiplicity; ω(n) ≥ 10
distinct primes (Nielsen); largest prime factor > 10^8 (Goto–Ohno); abundant
component-by-component congruence conditions. The witness, if it exists, is a
*constructed* object (multiplicative constraint satisfaction over primes) —
which is idea-shaped, not search-shaped: no grid will ever find it, but a
Ramanujan-mode identity might assemble it.

## First-round agenda (when activated)

1. `checks/verify_candidate.py`: factored-form σ computation + primality
   (sympy), negative tests (L3).
2. Encode the full known constraint web as an executable filter — make the
   search space's *shape* visible (this artifact is valuable independent of
   the jackpot; it is also the obstruction program's substrate).
3. Spoof mining: reproduce the Descartes number, enumerate small spoofs,
   study which single constraint each violates — the "why near-misses fail"
   map, as in the magic-square repo.
4. WILD: abundancy-index chaining, cyclotomic σ(p^a) factorization trees
   steered by models — log every dead branch as a constraint (L2).

## Context: why this is plausible at all (July 2026)

Scaffolded days after the Jacobian Conjecture (87 years) fell to an explicit
AI-found counterexample (2026-07-19, Claude Fable 5 + Alpöge; verified in this
program) — the third AI refutation in ten weeks. Nobody claims this problem is
comparable in tractability. The claim is narrower: the cost of holding wild
tickets has collapsed, because proposals are free and verification is instant
(LOOP.md, Move 37 clause). A dormant repo with an executable constraint web
loses nothing and is ready the day a model produces something strange.

Protocol: LOOP.md (synced). Status: DORMANT — scaffolded 2026-07-21, no rounds run.
