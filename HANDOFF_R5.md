# R5 handoff prompt

Copy the prompt below into the next research task.

```text
Continue the odd-perfect-number research project in
/Users/mukul/code/math/odd-perfect. Read AGENTS.md, README.md, LOOP.md,
ANGLES.md, CONSTRAINTS.md, and ROUNDS.md before acting. Preserve the claim
labels DERIVED, CHECKED, SOURCED, and UNVERIFIED exactly. Use primary sources
for frontier claims, pair computations with committed checkers, run
checks/verify_candidate.py --selftest first, and record completed work as R6.
Pre-register any WILD activation in ROUNDS.md before spending time on it.

Current state after R5 (see ROUNDS.md R1-R5 for full detail):

1. Audits (R2-R4, unchanged in R5)
   - arXiv:2607.04365 release C-small-2026-07 at commit
     4f59cde9ca5b0562565109ff562130770ba92b7c
     (github.com/Mantovanelli1110/opn-small-prime-closure-certificates):
     twelve SHA mismatches; wrappers verify only supplied-M inequalities;
     and the q=11/13/17 closures are vacuous against the paper's own
     omega(N)>=27 floor (support budget |K|+M = 20 < 27), with exact
     M_max/witness irreparability bounds pinned. Referee report material is
     complete and unaffected by R5.

2. Local-move program (scope stated precisely; R6-corrected)
   - R4 (checks/verify_growth_obstruction.py): raising or keeping any
     positive base's exponent while adjoining positive bases is
     sign-obstructed; the unique one-adjoin solution is BYU (6.1)'s negative
     base.
   - R5 (checks/verify_exchange_obstruction.py): THEOREM - the 1->2
     abundance exchange A(x)=A(y)A(z) is EMPTY over integers >= 3
     (discriminant w^2(x+2)^2+6xw-3 squeezed between consecutive squares).
   - R6 correction and upgrade: the R5 note that no finite x2 bound exists
     for fixed x1 was FALSE (y, z are bounded by A(y)^2 > A(x1) and
     A(z) > A(x1)/A(y); x2 is then determined). The committed reversed
     enumeration proves the nontrivial 2->2 surface empty for min base
     x1 <= 300 with x2 UNBOUNDED; 1->3 empty for x <= 300.
   - Still open: global 2->2 and 1->3 theorems, exponent-lowering moves,
     simultaneous multi-base changes, base replacements. "Every small move
     is closed" is NOT a correct summary; only raise/keep moves and the
     1->2 split are closed globally.

3. Slot censuses: Descartes-only everywhere reachable
   - One-slot (R3): m <= 10^9, only (1,1) and (3003, 22021).
   - Two-slot (R5, checks/scan_twoslot_repair.py): for ALL odd cores
     m <= 10^6, the only solutions are Descartes's four re-slottings
     (m*s = 3003, k = 22021); the m = 3003 core admits no repair; zero
     capped cores. The conditional-existence (Schinzel-reduction) bet
     failed at gate one.
   - S_r positive pairwise-coprime one-slot class
     (checks/enumerate_oneslot_spoofs.py): complete for r <= 5, Descartes
     only. S_6: hybrid budgeted run searched 5.1*10^8 nodes, ZERO members,
     wall-truncated with 1,496 residual final-level equations recorded in
     results/oneslot_spoofs_r6_budgeted.json.

R6 direction (adversarial review adopted in R6 part 1; see ROUNDS.md):

The R5 recommendations (2->2 theorem, S_6 residuals, three-slot repair)
are DEPRIORITIZED per the adopted review: do not extend the
spoof/local-move program further unless a precise transfer lemma is
supplied ("every actual OPN satisfying explicit hypotheses H induces
object X, and checked obstruction Y excludes X"). Any WILD item must use
positivity, primality, or coprimality essentially; another formal
abundance identity is not enough.

R6 part 2 priorities:

A. Package the R2-R4 certificate-vacuity audit on arXiv:2607.04365 as a
   concise referee-grade report: exact release and commit, the unmet
   tail_count_certificate hypothesis, the mutation acceptances, the
   support-floor contradiction with per-kernel M_max and witness bounds,
   and the repair requirements (recursive factor-chain records).

B. Construct a proof-carrying factor-chain/branch-ledger certificate
   format for an actual OPN small-prime branch, with a checker that
   recomputes every forced cofactor and every terminal inequality from
   the ledger. Target either a complete checked branch closure or a new
   explicit restriction on genuine OPN factorizations, compared honestly
   against Ochem-Rao's published branch counts.

Required verification before finishing:
  python3 checks/verify_candidate.py --selftest
  python3 checks/audit_2607_04365.py CHECKOUT
  python3 checks/audit_tail_count_provenance.py CHECKOUT
  python3 checks/audit_tail_budget_vacuity.py CHECKOUT
  python3 checks/verify_growth_obstruction.py
  python3 checks/verify_exchange_obstruction.py
  python3 checks/enumerate_oneslot_spoofs.py --selftest
  python3 checks/scan_twoslot_repair.py --selftest
  python3 checks/verify_exp1_census.py \
    results/exp1_segmented_1b.jsonl results/exp1_recursive_1b.jsonl
  python3 checks/verify_amicable_example.py
(CHECKOUT = a fresh clone of the release repo at the pinned tag.)

Lead the R6 report with the result, state scope failures adversarially, and
record unsuccessful construction moves with exact counterexamples/checkers.
```
