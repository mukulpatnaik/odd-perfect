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

2. Local-move program: every small move is now closed
   - R4 (checks/verify_growth_obstruction.py): raising or keeping any
     positive base's exponent while adjoining positive bases is
     sign-obstructed; the unique one-adjoin solution is BYU (6.1)'s negative
     base.
   - R5 (checks/verify_exchange_obstruction.py): THEOREM - the 1->2
     abundance exchange A(x)=A(y)A(z) is EMPTY over integers >= 3
     (discriminant w^2(x+2)^2+6xw-3 squeezed between consecutive squares).
     Bounded: 1->3 empty for x<=300; nontrivial 2->2 empty on the box
     x1<=150, x2<=2000. No finite x2 bound exists for fixed x1, so 2->2
     needs a theorem, not a scan.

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

Recommended R6, in priority order:

A. 2->2 exchange emptiness theorem (pre-registered as WILD in R5 tabling)
   Route: fix x1; A(x1)A(x2) = A(y)A(z) clears to a quadratic in
   (y+z+1) analogous to R5's S4 after the substitution x1x2 | (yz)*g
   bookkeeping; seek the same between-consecutive-squares squeeze with
   x1-dependent constants. Success closes ALL local moves touching at most
   two squared bases, making "no local rewriting of positive skeletons"
   a clean theorem worth writing up with R4+R5.

B. S_6 residual family obstruction
   Each residual node is ((u-v)x^2 - vx - v) | v(x^2+x+1) for an exact
   c = u/v; derive congruence/reciprocity obstructions per prefix family
   (start with the recorded 1,496 in
   results/oneslot_spoofs_r6_budgeted.json). Killing them all completes
   S_6 = {nothing beyond r<=5} - publishable with Dittmer/BYU context.

C. Three-slot repair for tiny cores (tabled WILD; pre-register first)
   m in {1,3,...,105}, skeleton m^2 s1^2 s2^2 k: the first stratum the
   two-slot negative does not touch. Needs a 2-D window argument; the
   hybrid split in scan_twoslot_repair.py is the building block.

D. Upstream the R4 referee report on arXiv:2607.04365.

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
