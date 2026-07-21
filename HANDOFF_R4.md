# R4 handoff prompt

Copy the prompt below into the next research task.

```text
Continue the odd-perfect-number research project in
/Users/mukul/code/math/odd-perfect. Read AGENTS.md, README.md, LOOP.md,
ANGLES.md, CONSTRAINTS.md, and ROUNDS.md before acting. Preserve the claim
labels DERIVED, CHECKED, SOURCED, and UNVERIFIED exactly. Use primary sources
for frontier claims, pair computations with committed checkers, run
checks/verify_candidate.py --selftest first, and record completed work as R5.

Current state after R4:

1. Candidate checker, literature registry, exponent-one census (R1-R3)
   - checks/verify_candidate.py: strict input handling, exact Descartes
     regressions, PROVISIONAL verdict for BPSW-only large bases.
   - CONSTRAINTS.md: primary-source scopes for N>10^1500, Omega>=101,
     omega>=10, largest prime >10^8, largest component >10^62,
     Omega>=2*omega+51, plus exact BYU 2022 statements (Def 1.1, Prop 4.1,
     Prop 4.2, eq (6.1)) read from the author-hosted paper in R4.
   - The 10^9 exponent-one quotient census (two independent enumerators,
     agreeing checksums) has exactly two integral hits: (1,1) and Descartes
     (3003, 22021). Novelty relative to prior computations UNVERIFIED.

2. arXiv:2607.04365 release audit (R2-R4) — now an internal contradiction
   - Frozen release: tag C-small-2026-07, commit
     4f59cde9ca5b0562565109ff562130770ba92b7c, at
     github.com/Mantovanelli1110/opn-small-prime-closure-certificates.
   - checks/audit_2607_04365.py: twelve exact SHA-256 manifest mismatches;
     all five wrappers still print success lines.
   - checks/audit_tail_count_provenance.py: wrappers read M and verify only
     H(K)*(B/(B-1))^M<2; semantics-destroying mutations are accepted.
   - checks/audit_tail_budget_vacuity.py (R4): every q=11/q=13/q=17 tail
     record has |K|=2, B=59, M=18, so support budget 20, while the paper's
     own cor:support-floors asserts omega(N)>=27 for those branches. The
     closures therefore cover only a sub-branch the paper itself proves
     empty; omega(N)>=27 is addressed by no record. Exact per-kernel bounds
     are pinned: M_max in [30,36], distinct-prime witnesses m_w in [151,327]
     show no (B,M) record at B=59 can ever close these branches. The q=5/q=7
     closures share the uncertifiable schema without the floor contradiction.
   - Correct posture: CHECKED artifact-level refutation of the release's
     proof, not a disproof of the branch propositions. A sound schema needs
     recursive factor-chain records (specification in ROUNDS.md R4).

3. Positive-growth obstruction (R4)
   - checks/verify_growth_obstruction.py: DERIVED+CHECKED — any local move
     raising (or keeping) a positive base's exponent by s while adjoining
     only positive bases needs adjoined abundance
     x^s*sigma_a(x)/sigma_{a+s}(x) <= 1, impossible; the unique one-adjoin
     exponent-one base is -sigma_{a+s}(x)/sigma_{s-1}(x) < 0, which at s=1
     is exactly BYU eq (6.1). Positive growth cannot come from
     exponent-raising moves; the BYU negative-base families are forced.
   - Exponent-LOWERING moves need adjoined abundance > 1 and are NOT
     obstructed: this is the live residual class (UNVERIFIED).
   - checks/enumerate_oneslot_spoofs.py: the positive pairwise-coprime
     one-slot class S_r is completely enumerated for r<=5; only Descartes
     (3,7,11,13; 22021) at r=4. Zero integral-slot near-misses. r=6 (seven
     factors, beyond Dittmer's completed range) did not finish in the round
     budget; no claim recorded.

Recommended R5, in priority order:

A. Exchange-move surface (tabled WILD, now the main open door)
   The only local move class not sign-obstructed for positive growth is
   abundance-preserving exchange/lowering: e.g. A(x) = A(y)A(z) with
   A(x) = (x^2+x+1)/x^2, or the general lowering requirement
   sigma_a(x)/(x^s*sigma_{a-s}(x)) = prod of adjoined abundances. Either
   find integer solutions (a checker-verified new spoof-rewriting move) or
   prove the surface empty for odd x,y,z >= 3 (a genuine new obstruction).
   Cheapest falsifier: clear denominators and scan the resulting quadratic
   Diophantine surface exactly to a stated bound; then attempt descent.

B. S_6 completion
   The r=6 stratum needs an algorithmic improvement, not more patience: in
   checks/enumerate_oneslot_spoofs.py the beta k-loop near c->1 dominates.
   Treat the final TWO slots as one Diophantine step (for fixed prefix, the
   pair (x_r, k) satisfies a Pell-like equation; enumerate integer k near
   1/(c-1) and solve quadratics) and S_6 likely closes. A complete S_6 is
   publishable-grade REPRODUCTION+extension; any non-Descartes member would
   be major.

C. Upstream the vacuity finding
   The three audit scripts pin everything a referee needs for
   arXiv:2607.04365. Draft the report from ROUNDS.md R4; do not soften the
   vacuity statement and do not overclaim (the propositions may still be
   true).

D. Side lanes (unchanged)
   F2[T] at most 10-15% absent a transferable lemma; amicable cycles
   deprioritized until a transfer lemma is stated.

Required verification before finishing:
  python3 checks/verify_candidate.py --selftest
  python3 checks/audit_2607_04365.py CHECKOUT
  python3 checks/audit_tail_count_provenance.py CHECKOUT
  python3 checks/audit_tail_budget_vacuity.py CHECKOUT
  python3 checks/verify_growth_obstruction.py
  python3 checks/enumerate_oneslot_spoofs.py --selftest
  python3 checks/verify_exp1_census.py \
    results/exp1_segmented_1b.jsonl results/exp1_recursive_1b.jsonl
  python3 checks/verify_amicable_example.py
(CHECKOUT = a fresh clone of the release repo at the pinned tag.)

Lead the R5 report with the result, state scope failures adversarially, and
record unsuccessful construction moves with exact counterexamples/checkers.
```
