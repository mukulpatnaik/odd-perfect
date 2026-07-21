# R3 handoff prompt

Copy the prompt below into the next research task.

```text
Continue the odd-perfect-number research project in
/Users/mukul/code/math/odd-perfect. Read AGENTS.md, README.md, LOOP.md,
ANGLES.md, CONSTRAINTS.md, and ROUNDS.md before acting. Preserve the claim
labels DERIVED, CHECKED, SOURCED, and UNVERIFIED exactly. Use primary sources
for frontier claims, pair computations with committed checkers, run
checks/verify_candidate.py --selftest first, and record completed work as R4.

Current state and results:

1. Candidate-checker and literature baseline (R1-R2)
   - checks/verify_candidate.py has strict input handling, exact Descartes
     regressions, negative tests, resource-limit handling, and a nonaccepting
     PROVISIONAL verdict for large bases that have only passed BPSW.
   - CONSTRAINTS.md contains exact theorem scopes and primary citations for
     N>10^1500, Omega>=101, omega>=10, largest prime >10^8, largest component
     >10^62, and Omega>=2*omega+51.
   - Do not use the author-page-only N>10^2200 or Omega>=115 as established.

2. arXiv:2607.04365 release audit (R2-R3)
   - The frozen release is tag C-small-2026-07, commit
     4f59cde9ca5b0562565109ff562130770ba92b7c.
   - checks/audit_2607_04365.py reproduces twelve exact SHA-256 manifest
     mismatches while all five release wrappers print their success lines.
   - checks/audit_tail_count_provenance.py establishes the deeper issue. The
     paper's tail lemma assumes at most M unresolved support-prime slots, but
     the wrappers read M and verify only H(K)*(B/(B-1))^M<2.
   - q5 has 251 typed tail-count records (184 numeric, 77 symbolic), but none
     has branch_ledger or unresolved_slots. q11/q13/q17 have 7/7/4 numeric-M
     closure records and no typed tail-count record. q7 has six symbolic tail
     records plus six numeric-M closure records.
   - All 97 q5 records with auxiliary fields M_t_plus_1,
     child_count_bound, forced_set, or new_forced_cofactors still pass after
     those relations are destroyed. All six q7 symbolic records still pass
     after their set, bound, and statement strings become nonsense.
   - Correct conclusion: CHECKED artifact-level proof gap, not a disproof of
     the branch-specific cardinality propositions. Do not rely on those branch
     closures until a checker reconstructs each M from a frozen branch ledger.

3. Exact exponent-one quotient census (R3)
   - The branch is N=m^2*k with distinguished exponent one and
       k = sigma(m^2)/(2*m^2-sigma(m^2)).
   - checks/exp1_census_segmented.cpp and checks/exp1_census_recursive.cpp are
     independent complete enumerators. The latter enumerates unique ordered
     prime-power factorizations; it does not reuse the segmented sieve.
   - results/exp1_segmented_1b.jsonl and results/exp1_recursive_1b.jsonl cover
     every one of the 500,000,000 positive odd m<=10^9.
   - Both agree on 492,047,117 positive denominators, sum-sigma checksum
     2753734259454277504 mod 2^64, weighted checksum 4252797158643245320 mod
     2^64, and exactly two integral hits:
       (m,k)=(1,1), and
       m=3003, sigma(m^2)=18035199, denominator=819, k=22021=19^2*61.
     Thus there is no prime-coprime k hit in this bounded domain.
   - checks/verify_exp1_census.py independently refactors every saved hit,
     compares all output and checksums, and has a third naive implementation
     through 10,000 plus truncation/tamper negative tests.
   - Novelty of the 10^9 bound relative to every prior computation remains
     UNVERIFIED. Toth (2021) SOURCED a broader one-slot search through
     non-pseudo-prime component n<=10^12; our square subdomain reaches
     n=m^2<=10^18.

4. Adversarial assessment of the “Move 37” framing
   - The good core is DERIVED: target a reduction/resonance identity rather
     than hope for a random huge prime witness. An integral positive quotient
     family with a prime value coprime to m would indeed produce an OPN.
   - The analogy was oversold. The BYU 2022 infinite odd spoof families permit
     negative, repeated, and non-coprime integer bases. Their main growth
     identity raises an exponent and adjoins a negative base. Theorem 6.2 says
     nontrivial odd primitive spoof factorizations are finite for each fixed
     number of bases; the infinite families necessarily grow the base count.
     For positive odd spoof factorizations, Proposition 4.2 gives an effective
     bound at fixed base count. These results do not furnish a positive
     Mersenne-style one-prime-slot family.
   - The raw census strongly disfavors more undirected scanning: Descartes is
     isolated through 10^9. It does not exclude sparse families above the
     bound, recursively growing skeletons, or Euler exponent alpha>1.
   - checks/verify_amicable_example.py confirms (12285,14595), but their gcd is
     105. The shared core makes the fixed-point/2-cycle analogy structurally
     loose; no transfer lemma is known here.
   - Canaday's odd-perfect-polynomial conjecture over F2[T] was still open in
     the primary literature through 2022, with degree<=200 excluded. Its exact
     current-to-2026 status is UNVERIFIED. Treat it as a calibration side lane,
     not evidence for the integer case.
   - The claim that the standard nonexistence heuristic “would also forbid
     even perfect numbers” and therefore makes resonance the whole problem is
     UNVERIFIED. No primary formulation supporting that exact claim was found.

Recommended R4, in priority order:

A. Proof-carrying tail counts (highest confidence contribution)
   Pick the smallest q=11 or q=17 terminal closure. Reconstruct the complete
   branch ledger from the frozen paper/bundle, define exactly what an
   unresolved support-prime slot is, and build a checker that computes M rather
   than reads it. If the information is absent, produce a minimal missing-data
   specification and a concrete certificate schema. Do not “repair” M by
   importing Omega or omega lower bounds; tail abundance needs an upper bound
   on remaining support slots.

B. Positive-growth obstruction / inverse spoof search (highest Move-37 value)
   Do not scan consecutive m again. Start from the BYU base-expansion identity
   (equation 6.1) and ask for a theorem: can any local identity-preserving
   growth move preserve positivity, oddness, pairwise coprimality, Euler parity,
   and exactly one exponent-one pseudo-prime slot? Either find and verify such
   a move, or prove a sign/divisibility obstruction for a precisely defined
   class of moves. The cheapest falsifier is symbolic substitution plus exact
   factor/valuation tests on the first several iterates.

   In parallel, adapt the finite partial-factorization algorithm behind BYU
   Theorem 6.2/Dittmer to the much narrower positive pairwise-coprime Euler-form
   class. Enumerate by number of bases, not by magnitude of m. Every leaf must
   record the forced cyclotomic factor, role assignment, and exact rejection
   reason. A useful deliverable is a proof-producing classification or new
   effective obstruction at 7 bases; do not claim relevance to actual OPNs
   without accounting for Nielsen's omega>=10.

C. Mechanized factor chains
   Reuse the ledger/checker format from A for independent Ochem-Rao-style
   branches. Seek graph invariants that safely reduce branching, but separate
   heuristic branch ordering from proof rules. GPU use is unlikely to help;
   exact CPU arithmetic, factoring, and certificate verification dominate.

D. Side lanes
   Spend at most 10-15% on F2[T] unless a precise transferable lemma is stated.
   Deprioritize amicable cycles until someone states a checkable lemma linking
   a 2-cycle invariant to the one-cycle obstruction.

Required verification before finishing:
  python3 checks/verify_candidate.py --selftest
  python3 checks/audit_2607_04365.py /path/to/pinned/release
  python3 checks/audit_tail_count_provenance.py /path/to/pinned/release
  python3 checks/verify_exp1_census.py \
    results/exp1_segmented_1b.jsonl results/exp1_recursive_1b.jsonl
  python3 checks/verify_amicable_example.py

Lead the R4 report with the result, state scope failures adversarially, and
record unsuccessful construction moves with exact counterexamples/checkers.
```
