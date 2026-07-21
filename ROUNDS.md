# Research rounds

For each completed round, record the date, objective, inputs, artifacts,
verified claims, unresolved claims, failed approaches, and next action.

## R1 — 2026-07-21 — adversarial documentation review and verification

**Objective.** Subject the scaffold to hostile review before activation.

**Inputs.** An external adversarial review (Codex) of the repository docs;
an independent verification session (Claude, CAS-checked).

**Artifacts.**

- `checks/verify_candidate.py` (initial version): canonical candidate
  format, verdict codes, the two-form Descartes regression (spoof form
  rejected at the primality gate; honest form rejected at the perfection
  check with exact regression values), negative-test taxonomy, and an
  second-implementation cross-check for the divisor-sum computation (the
  second path still uses the same SymPy dependency and is not an independent
  software trust base).
  Self-tests pass.
- Doc amendments from accepted review findings: ANGLES section 1 rescoped
  and retitled to the Euler exponent-one branch, with the general-exponent
  equation stated; README deliverable classes (REPRODUCTION / CONDITIONAL /
  NEW); the README context section marked as motivation with primary
  records; LOOP.md wild-proposal activation pre-registration rule; Jacobian
  conjecture age corrected from 85 to 87 years in LOOP.md.

**Claims recorded as verified in R1.** R2 found that "in-session CAS" does not
satisfy this repository's definition of **CHECKED**; corrections follow each
affected item.

- `sigma(3003^2) = 18035199`; `2 * 3003^2 - sigma(3003^2) = 819`; forced
  quotient `k = 22021 = 19^2 * 61` (composite): the Descartes spoof form.
  **R2 correction:** these exact quotient values were not asserted by the R1
  self-tests, so the claim was not **CHECKED** at the end of R1. R2 added the
  exact regression, making it **CHECKED** now.
- **CHECKED:** honest form `D = 3^2 7^2 11^2 13^2 19^2 61 = 198585576189` has
  `sigma(D) = 426027470778 != 397171152378 = 2D` (ratio `23622/11011`).
  Both forms are regression tests in `checks/verify_candidate.py`.
- For odd `r` and `sigma(N) = 2N`:
  `v_r(N) = sum(v_r(sigma(p^a)))` over prime-power components (derived;
  spot-checked numerically). **R2 correction:** this is not **CHECKED** because
  no committed checker asserts it. It is **DERIVED**: multiplicativity gives
  `sigma(N) = product sigma(p^a)`; applying `v_r` and using odd `r` gives
  `sum v_r(sigma(p^a)) = v_r(2N) = v_r(N)`.
- **DERIVED:** `2026 - 1939 = 87` by decimal subtraction; the review's age
  correction is right.

**Unresolved claims (UNVERIFIED here; round-2 sourcing targets).**

- Published constraint statements cited in the review (Ochem-Rao 2012;
  Nielsen 2015; Goto-Ohno 2008; Ochem-Rao 2014 `Omega >= 2*omega + 51`;
  Battiato-Borho 1988 odd amicable pairs; reported unpublished
  `N > 10^2200` computations).
- The review's audit of arXiv:2607.04365 (existence of the preprint and its
  certificate release CONFIRMED from the abstract page; the claimed SHA
  manifest failures and the `M = 18` tail-budget circularity NOT yet
  reproduced here).

**Failed approaches.** None (documentation round).

**Next action.** Reproduce the arXiv:2607.04365 certificate audit end to
end from the released artifacts; then the constraint-registry sourcing pass.

## R2 — 2026-07-21 — response audit, primary sourcing, and certificate reproduction

**Objective.** Attack the R1 implementation, correct its evidence labels,
upgrade the literature claims from primary sources, and independently reproduce
the release-level observations about arXiv:2607.04365.

**Inputs.** Commit `23a9f7c`; the R1 response brief; the published or
author-hosted primary papers listed in `CONSTRAINTS.md`; Descartes's letter in
the Adam--Tannery edition; and release tag `C-small-2026-07` at commit
`4f59cde9ca5b0562565109ff562130770ba92b7c`.

**Artifacts.**

- `CONSTRAINTS.md`: theorem numbers, exact quantified scopes, printed pages,
  DOIs, and proof types.
- `checks/audit_2607_04365.py`: pins the release commit/tag, reproduces the
  exact twelve SHA-256 mismatches, runs all five release entry points, and
  checks that the audited paper premise and certificate-supplied `M` interfaces
  remain present.
- `checks/verify_candidate.py`: strict JSON-list enforcement, clean MALFORMED
  handling for invalid JSON/read failures, a non-mathematical RESOURCE_LIMIT
  verdict for oversized JSON integer tokens, exact Descartes quotient regression,
  regressions for the newly found representation failures, and a non-accepting
  `PROVISIONAL` verdict for otherwise-perfect candidates whose large bases have
  only passed the BPSW gate.

**Checked claims.**

- **CHECKED:** `python3 checks/verify_candidate.py --selftest` passes after the
  R2 regressions.
- **DERIVED** from the original source at commit `23a9f7c` and reproduced before
  patching: Python tuples were accepted despite C1's JSON-list contract;
  malformed JSON and a 5000-digit JSON integer escaped as tracebacks.
  **CHECKED:** the patched self-tests require `MALFORMED` for both tuple cases
  and invalid JSON, and `RESOURCE_LIMIT` for the valid but oversized integer
  token.
- **CHECKED:** the Descartes quotient regression now asserts `m = 3003`,
  `sigma(m^2) = 18035199`, denominator `819`, and quotient `22021` exactly.
- **CHECKED:** input `[[18446744073709551629, 1]]` reaches `NOT_PERFECT` and
  now reports its large-base primality as PROVISIONAL; a factored object that
  reaches the perfection identity with such a base receives a non-accepting
  `PROVISIONAL` verdict rather than `OK`.
- **CHECKED:** the tagged arXiv certificate checkout reproduces exactly twelve
  manifest mismatches while all five released verifier commands print their
  promised branch-exhaustion terminal lines. Re-run with
  `python3 checks/audit_2607_04365.py CHECKOUT`.
- **CHECKED:** the pinned paper's tail lemma assumes at most `M` remaining
  support primes, while the pinned verifiers read `M` from certificate records
  and recompute only the resulting abundance inequality.

**Sourced claims.** The published constraints and adjacent results in
`CONSTRAINTS.md` are **SOURCED** there to primary papers with their exact scope.

**Unresolved claims.**

- **UNVERIFIED:** a branch-independent derivation of the certificate release's
  `M = 18` tail-count bound. The audit script establishes the data path, not the
  absence of a proof outside the pinned artifacts.
- **UNVERIFIED:** the mathematical bounds `N > 10^2200` and `Omega(N) >= 115`
  reported on Ochem's project page, and the stronger bibliographic claim that
  they remain unpublished. Required upgrade artifacts are listed in
  `CONSTRAINTS.md`.

**Failed approaches.** A one-second subprocess test of
`verify([[3, 100000000]])` timed out and was terminated. This is an availability
limit for adversarial input, not a demonstrated wrong mathematical verdict; the
checker now states that it assumes operator-controlled artifacts and has no
resource SLA.

**Next action.** Resolve the certificate's tail-count provenance before relying
on its branch closures, then run the first bounded exponent-one quotient search
with an independent completeness checker.

## R3 — 2026-07-21 — tail-provenance audit and exponent-one census

**Objective.** Execute both R2 next actions, then use the results and primary
frontier literature to adversarially assess the proposed "Move 37" reduction
strategy.

**Inputs.** Release tag `C-small-2026-07` at commit
`4f59cde9ca5b0562565109ff562130770ba92b7c`; every positive odd
`m <= 10^9`; the BYU spoof-factorization paper (2022), Toth's positive
one-slot census (2021), the perfect-polynomial papers recorded in
`CONSTRAINTS.md`, and the proposed strategy supplied by the user.

**Artifacts.**

- `checks/audit_tail_count_provenance.py`: classifies every released master
  bundle's tail-count schema and performs semantics-destroying mutation tests.
- `checks/exp1_census_segmented.cpp`: exact segmented factor-sieve enumeration.
- `checks/exp1_census_recursive.cpp`: independent enumeration by unique ordered
  prime-power factorizations.
- `checks/verify_exp1_census.py`: third, simple exact implementation for the
  self-test range; output agreement, domain-count, checksum, hit arithmetic,
  truncation, and tampering checks for large saved runs.
- `results/exp1_segmented_1b.jsonl` and `results/exp1_recursive_1b.jsonl`: the
  two complete saved censuses.
- `checks/verify_amicable_example.py`: exact factorization and divisor-sum
  regression for `(12285,14595)`.

**Checked claims.**

- **CHECKED:** the q=5 release has 251 records typed
  `tail_count_certificate`: 184 carry numeric `M` and 77 are symbolic. Across
  the whole q=5 bundle, 290 records carry numeric `M`. None of its typed tail
  records contains `branch_ledger` or `unresolved_slots`. The q=11, q=13, and
  q=17 bundles respectively carry 7, 7, and 4 numeric-`M` records but no
  records typed `tail_count_certificate`; q=7 carries six symbolic tail records
  and six other numeric-`M` records.
- **CHECKED:** all 97 q=5 tail records containing `M_t_plus_1`,
  `child_count_bound`, `forced_set`, or `new_forced_cofactors` remain accepted
  by the released q=5 wrapper after those asserted relations are destroyed
  while preserving JSON types. All six q=7 symbolic tail records remain
  accepted after their set, cardinality bound, and mathematical statement
  strings are replaced by nonsense.
- **DERIVED from the paper premise and CHECKED verifier behavior:** the release
  verifies the abundance inequality conditional on supplied `M`; it does not
  verify the branch-specific proposition that at most `M` unresolved support
  slots remain. This is a proof-artifact gap, not a disproof of that proposition.
- **CHECKED:** both census implementations process exactly 500,000,000 odd
  `m <= 10^9` and agree on `492047117` positive denominators, both global
  checksums, and every hit. The only integral positive-denominator quotients are
  `(m,k)=(1,1)` and `(3003,22021)`. Thus this bounded exponent-one domain has no
  prime, coprime `k` hit. Novelty relative to all prior computations is
  **UNVERIFIED**.
- **CHECKED:** the quotient verifier self-test agrees with a direct third
  implementation for all odd `m <= 10000`, includes the Descartes regression,
  and rejects truncated and arithmetically altered output.
- **CHECKED:** `(12285,14595)` is odd amicable, both full divisor sums are
  `26880`, and their gcd is `105`.

**Adversarial strategy assessment.**

- **DERIVED:** the proposed target is correctly shifted from a lucky huge
  witness to a verifiable reduction. If an infinite family made the exponent-one
  quotient a positive integer and produced a prime value coprime to `m`, the
  identity would give an odd perfect number.
- **SOURCED scope correction:** published infinite odd spoof families do not
  provide that reduction. They use a generalized integer-base formalism that
  permits negative, repeated, or non-coprime bases, and they necessarily grow
  the number of bases. The same primary paper proves finiteness for any fixed
  number of bases among nontrivial odd primitive spoof factorizations.
- **DERIVED from the census:** raw consecutive search is now low priority. A
  viable family attack must explain why it evades the observed isolation of
  Descartes and the fixed-base finiteness result; inverse construction or a
  structural obstruction is the appropriate next form.
- **CHECKED/SOURCED scope correction:** the named odd amicable pair exists, but
  its shared factor `105` makes the fixed-point/2-cycle analogy much less local
  than the rhetoric suggests. No transfer lemma to odd perfect numbers has been
  supplied.
- **SOURCED through 2022, UNVERIFIED current-to-2026:** Canaday's binary
  perfect-polynomial conjecture was open and odd examples were excluded through
  degree 200. It is a legitimate calibration lane, but no concrete transfer to
  the integer problem is known here.
- **UNVERIFIED:** the claim that the usual nonexistence heuristic would also
  forbid even perfect numbers, or that independence failure specifically leaves
  an odd resonance as the whole problem. No primary formulation establishing
  that characterization was found, so it is not a premise.

**Failed approaches and limitations.** The RTX 4090 was irrelevant: both large
runs are exact CPU integer arithmetic. The recursive implementation used about
649 MB and 10 seconds on `dragon`; the segmented implementation used about
27 MB and 12 seconds. These timings are operational observations, not
mathematical claims. The saved outputs prove only the stated bounded domain and
only distinguished exponent one.

**Next action.** Request or construct proof-carrying branch ledgers for every
tail record before relying on arXiv:2607.04365. In parallel, replace raw quotient
scanning with an inverse search that enumerates positive, pairwise-coprime
primitive one-slot spoof skeletons, records the number of bases, and seeks either
(i) a construction whose complexity genuinely grows while preserving an exact
identity, or (ii) an effective obstruction strengthening fixed-base finiteness.
Keep the polynomial analogue as a bounded side lane, and deprioritize amicable
cycles until a precise transfer lemma is proposed.

## R4 — 2026-07-21 — tail-budget vacuity audit and positive-growth obstruction

**Objective.** Execute both R3 next actions: (A) reconstruct the q=17 branch
ledger behind the release's `M = 18` tail budgets, building a checker that
computes rather than reads the tail data; (B) settle whether any local
identity-preserving growth move can stay inside the positive pairwise-coprime
one-slot class, and enumerate that class by number of bases.

**Inputs.** Release tag `C-small-2026-07` at commit
`4f59cde9ca5b0562565109ff562130770ba92b7c` (re-cloned this round from
`github.com/Mantovanelli1110/opn-small-prime-closure-certificates`); the
author-hosted BYU 2022 spoof paper, read directly this round (Definition 1.1,
Propositions 4.1--4.2, equation (6.1), Theorem 6.2, Sections 6--7); the R1--R3
checkers and censuses.

**Artifacts.**

- `checks/audit_tail_budget_vacuity.py`: exact reproduction of every accepted
  q=11/q=13/q=17 tail inequality, the support-budget vacuity check, the
  `M_max` and distinct-prime-witness computations with pinned regression
  values, dual (Fraction and pure-integer) inequality implementations, and
  self-tests including synthetic non-vacuous and inequality-violating records.
- `checks/verify_growth_obstruction.py`: exact verification of the
  exponent-raise obstruction identities, the forced-adjoin closed form, and
  reproductions of the BYU (6.1) examples, with negative tests.
- `checks/enumerate_oneslot_spoofs.py`: complete enumerator of the positive
  pairwise-coprime one-slot class `S_r`, with a documented max-factor
  completeness argument, exact rational arithmetic, independent `S_2`
  cross-check, planted-target control, and Descartes recovery test.
- `results/oneslot_spoofs_r5.json`: hits and search statistics for `r <= 5`.
- `CONSTRAINTS.md`: exact BYU statements (Definition 1.1, Prop 4.1, Prop 4.2,
  eq (6.1), the 21-item census, the Section 7 open question) now recorded
  from the primary paper with that version's page numbers.

**Checked claims (A: the release's q>=11 closures are vacuous where they
matter).**

- **CHECKED:** every tail record in the q=11, q=13, and q=17 bundles (15
  records, 11 distinct envelope kernels) has a 2-element kernel, `B = 59`,
  `M = 18`, and its accepted inequality `H(K)*(59/58)^18 < 2` is exactly
  true; stored endpoint values match recomputation.
- **CHECKED:** the pinned paper's own Corollary `cor:support-floors` asserts
  `omega(N) >= 27` for the q=11,13,17 branches, while every record's total
  support budget is `|K| + M = 20 < 27`; and no other record type exists in
  those bundles.
- **DERIVED:** hypothesis (ii) of the paper's own `tail_count_certificate`
  definition ("at most M further support-prime slots remain") therefore fails
  for every odd perfect number those branches could contain: the tail-envelope
  lemma closes only the sub-branch `omega(N) <= 20`, which the paper's floor
  already proves empty, and the region `omega(N) >= 27` is addressed by no
  record. The branch-closure theorems for q=11,13,17 do not follow from the
  frozen release. This sharpens R3's provenance gap into an internal
  contradiction; it is still not a disproof of the propositions themselves.
- **CHECKED (irreparability bounds, exact):** per kernel, the largest budget
  the released inequality tolerates is `M_max` between 30 and 36 (pinned per
  kernel), while the floor requires at least 25 unresolved slots, so a
  repaired record needs `M` in `[25, M_max]` *and* a certified count bound;
  and explicit witnesses of `m_w` distinct primes `>= 59` (between 151 and
  327 per kernel, pinned) satisfy every recorded leaf constraint while
  pushing the envelope to 2. No `(B, M)` record at `B = 59` can close the
  branch: the count hypothesis is not certifiable from any recorded data
  because the leaf constraints admit support sets of every cardinality.
- **Missing-data specification (A deliverable).** A sound certificate cannot
  keep the `tail_count_certificate(B, M)` schema for these leaves. The
  minimal sufficient replacement is a recursive factor-chain record type:
  each node names its resolved components, the forced cofactor of the next
  unresolved component with provenance (cyclotomic factor and order), and
  terminates either in an exact abundance contradiction for a fully
  enumerated support set or in a certified child archive; count bounds must
  then be theorems of the tree shape, not record fields. The release contains
  no such records, so the q=5 and q=7 closures (whose budgets are not
  floor-contradicted but share the schema) remain unproven by the artifacts
  as well.

**Checked claims (B: positive growth is sign-obstructed; the class census).**

- **DERIVED and CHECKED:** for `s >= 1`, the polynomial identity
  `x^s*sigma_a(x) - sigma_{a+s}(x) = -sigma_{s-1}(x)` forces any
  identity-preserving move that raises a positive base's exponent by `s` and
  adjoins only positive bases to need adjoined abundance `< 1`, impossible;
  with `s = 0` the requirement is `= 1`, also impossible for a nonempty
  adjoin. The unique one-adjoin exponent-one base is
  `-sigma_{a+s}(x)/sigma_{s-1}(x) < 0`; at `s = 1` this is exactly BYU
  equation (6.1). The BYU seed family `1^1 -> ... -> (-1807)^1` and the
  modified Descartes `3^2 7^2 11^2 13^2 22021^2 (-484946463)^1` are
  reproduced exactly. Conclusion: every exponent-raising local move exits the
  positive class through a forced negative base; the published infinite
  families are not merely examples that happen to use negative bases, they
  are the only way that move class can close.
- **CHECKED:** the positive pairwise-coprime one-slot class `S_r` is
  completely enumerated for `r <= 5` (up to six factors): the only member is
  Descartes `(3, 7, 11, 13; 22021)` at `r = 4`. `S_1` emptiness also has a
  two-line hand proof recorded in the checker. Consistent with Dittmer's
  theorem; this narrower-class reproduction is independent of his program.
- **CHECKED:** zero integral-slot rejections occurred for `r <= 5`: no
  near-miss tuple produced an integral `k` that failed only oddness,
  size, or coprimality.

**Unresolved claims.**

- **UNVERIFIED:** the `r = 6` (seven-factor) stratum of `S_r`. The search
  tree grows steeply (the same wall where Dittmer's general positive
  computation needed 13.3 CPU-hours and BYU's odd `k = 7` search needed
  processor-years); the run did not complete within this round's 30-minute
  budget. Recorded stopping condition: no result is claimed for `r = 6`.
- **UNVERIFIED:** exponent-lowering and base-replacement moves. Lowering
  `x^a -> x^{a-s}` requires adjoined abundance
  `sigma_a(x)/(x^s*sigma_{a-s}(x)) > 1`, which positive adjoins *can*
  supply; no obstruction or construction is known here. This is the live
  residual class for a positive growth family.
- **UNVERIFIED:** whether the release authors possess unreleased branch
  ledgers that would repair the q>=11 closures; the audit constrains the
  artifacts, not the authors.

**Failed approaches.**

- Reconstructing a per-leaf branch ledger for q=17 from the frozen artifacts
  is not merely blocked by missing fields: it is impossible at the recorded
  leaf granularity, because the recorded constraints cannot bound the
  unresolved-slot count that the schema requires (witnesses above). The
  correct response was the vacuity audit plus schema specification, not a
  "repaired" `M`.
- A first `--selftest` version of the enumerator asserted class membership
  against the fixed target 2 and failed on the planted-target control; fixed
  by threading the target through the verifier. The failure is kept as a
  regression (planted and perturbed targets).

**WILD proposals tabled (not activated).**

- **WILD:** search for identity-preserving *exchange* moves: replace one
  squared base by two new squared bases with equal abundance product
  (`A(x) = A(y)A(z)` exactly), which the sign obstruction does not forbid;
  a hit would allow rewriting skeletons without leaving positivity. Cheapest
  falsifier: exhaustive scan of `A(x) = A(y)A(z)` in odd integers up to a
  bound (it is a quadratic Diophantine surface).
- **WILD:** treat the vacuity pattern as a positive tool: formalize the
  minimal certificate language in which *any* correct small-prime branch
  closure must be expressible, and prove a lower bound on its size for
  q=17, turning "the release is too small to be a proof" into a theorem
  about all certificates of that shape.

**Next action.** (1) Attempt `S_6` with an optimized enumerator (the k-loop
near `c -> 1` dominates; a Diophantine treatment of the final two slots would
remove the blowup) or record a proof that a specific sub-tree is empty.
(2) Attack the exchange-move surface `A(x) = A(y)A(z)` (WILD item one) since
it is the only unobstructed local move class left for positive growth.
(3) Offer the vacuity finding upstream: the audit scripts pin everything
needed for a referee report on arXiv:2607.04365.

## R5 pre-registrations — 2026-07-21

Activation records required by `LOOP.md` before work begins.

**Activation 1 (was R4 WILD: exchange-move surface).**
- Object sought: integer solutions of `A(x) = A(y)A(z)` with
  `A(t) = (t^2+t+1)/t^2` and `3 <= x < y <= z` (the 1->2 abundance-preserving
  base split), or a proof of emptiness; secondarily, bounded scans of the
  1->3 surface `A(x) = A(y)A(z)A(u)` and the nontrivial 2->2 surface
  `A(x1)A(x2) = A(y)A(z)`.
- Cheapest falsifier: exact scan (for each admissible prefix the last
  variable satisfies an explicitly solvable quadratic); any claimed emptiness
  proof must be verified step-by-step by a committed checker plus an
  independent brute-force scan.
- Budget: one session-day; scans capped at stated bounds.
- Stopping condition: either a verified solution, or a checker-verified proof
  for 1->2 plus bounded-emptiness records for 1->3 and 2->2, or recorded
  failure.

**Activation 2 (new WILD: two-slot repair / conditional-existence program).**
- Object sought: the complete solution set of
  `sigma(m^2) * (s^2+s+1) * (k+1) = 2 m^2 s^2 k` for fixed honest odd cores
  `m` (all odd `m <= 10^4`, plus `m = 3003`), with `s` odd `>= 3` and `k` odd
  `>= 3` quasi-prime slots; the long-range goal is a parametric family
  reducing OPN existence to a named prime-value conjecture.
- Method note making the search complete: for fixed `m`, `k(s)` decreases to
  `k_inf = sigma(m^2)/(2m^2 - sigma(m^2))`, so integral `k` forces `k` into
  the finite window `(k_inf, k(s_min)]` and each candidate `k` yields `s` from
  one quadratic; abundant cores (`sigma(m^2) > 2m^2`) admit no solution.
- Cheapest falsifier: the planted control `m = 231, s = 13, k = 22021`
  (Descartes with the base 13 moved into the unknown slot) must be recovered;
  every reported hit must re-verify exactly.
- Budget: one session-day; per-core window capped at `2 * 10^6` candidates
  with any capped core recorded explicitly.
- Stopping condition: complete solution lists for the stated core ranges (with
  any caps disclosed), classification of every hit (`s` prime, `k` prime,
  congruences, coprimality), and OPN-candidate handoff to
  `checks/verify_candidate.py` for any fully prime hit; or recorded failure.

**Activation 3 (workhorse, not WILD): `S_6` retry** with the same t-window
quadratic solver replacing the beta k-loop at final-base nodes; per-node cap
`2 * 10^6` candidates; wall budget 45 minutes; nodes exceeding the cap are
recorded as exact residual Diophantine statements rather than claimed.
(Executed with per-node cap 200,000 hybrid candidates; see the R5 record.)

## R5 — 2026-07-21 — exchange emptiness theorem and two-slot repair census

**Objective.** Execute the three pre-registered activations above.

**Inputs.** The R4 obstruction framework and enumerator; no external data.

**Artifacts.**

- `checks/verify_exchange_obstruction.py`: the 1->2 exchange emptiness
  theorem with every derivation step (S1--S5) verified exactly, an exact
  scanner, an independent brute force, a control surface with known
  solutions, and bounded 1->3 / 2->2 scans.
- `checks/scan_twoslot_repair.py`: complete two-slot repair solver with the
  hybrid direct-scan/k-window split, planted Descartes control, abundant-core
  refusal, tamper rejections, and OPN-candidate classification.
- `results/twoslot_repair_1e4.json`, `results/twoslot_repair_1e5.json`,
  `results/twoslot_repair_1e6.json`: complete censuses.
- `checks/enumerate_oneslot_spoofs.py`: hybrid final-level solver
  (`--cap`, `--wall`), residual-node reporting, hybrid-vs-baseline
  agreement self-tests.
- `results/oneslot_spoofs_r6_budgeted.json`: the budgeted `S_6` attempt.

**Checked claims (Activation 1: exchange surfaces).**

- **DERIVED and CHECKED (theorem):** `A(x) = A(y)A(z)` with
  `A(t) = (t^2+t+1)/t^2` has no integer solutions `3 <= x < y <= z`.
  Derivation: in any solution `x | yz` (write `yz = xw`), the Eisenstein
  norm-product identity turns the surface into a quadratic in `s = y+z+1`
  whose discriminant `w^2(x+2)^2 + 6xw - 3` lies strictly between
  consecutive squares for every `x >= 3, w >= x+3`.  Every step is verified
  exactly; the scan machinery is validated on a control surface
  (`(1+1/x) = (1+1/y)(1+1/z)`) with known solutions `(2,3,8), (2,4,5)`.
  Consequence: no spoof skeleton of any kind can split one squared base into
  two while preserving its abundance factor.  Combined with R4, every local
  move on a single squared base adjoining at most two squared bases is now
  obstructed or empty.
- **CHECKED (bounded):** the 1->3 surface is empty for `x <= 300` (later
  variables unbounded: the last is solved exactly); the nontrivial 2->2
  surface is empty on the box `x1 <= 150, x2 <= 2000`.  A first version of
  the 2->2 scan had an always-true break that silently reduced coverage to
  `x2 = x1+1`, and its printed claim overstated the box; both were fixed and
  the claim now names the exact box.  ~~**DERIVED scope warning:** no finite
  `x2` bound exists for fixed `x1`, so a full 2->2 result needs its own
  theorem, not a bigger scan.~~  **R6 correction: this scope warning was
  FALSE.**  Fixing the minimum `x1` bounds `y` via `A(y)^2 > A(x1)` and then
  `z` via `A(z) > A(x1)/A(y)`, and `x2` is determined by injectivity of `A`;
  the enumeration-order artifact was mistaken for a mathematical fact.  R6
  implements the reversed complete enumeration and upgrades the result to
  `x1 <= 300` with `x2` unbounded.

**Checked claims (Activation 2: two-slot repair).**

- **CHECKED (complete for every stated core; zero capped cores):** for every
  odd `m <= 10^6`, the only solutions of
  `sigma(m^2)(s^2+s+1)(k+1) = 2 m^2 s^2 k` with odd `s, k >= 3` are the four
  re-slotted views of Descartes's number: `(m,s) in {(231,13), (273,11),
  (429,7), (1001,3)}`, all with `k = 22021` and `m*s = 3003`.  In
  particular there are 7,988 abundant cores (refused with proof: the `s^2`
  coefficient is negative) and **no OPN candidate and no genuinely new
  spoof**.
- **CHECKED:** the Descartes core `m = 3003` itself admits **no** two-slot
  repair at all: complete solve of its window `[22022, 44039]` plus direct
  scan `s <= 44047` returns nothing.  Descartes cannot be extended by
  inserting one more squared slot.
- Method note: the naive k-window for `m = 3003` is `~10^13` because `k(s)`
  blows up near the denominator root; the hybrid split (direct s-scan up to
  `S0`, k-window beyond) reduces it to `~33,000` candidates.  The same
  structure was then reused in the `S_6` solver.

**Adversarial reading of the two-slot result.** The conditional-existence
program (reduce OPN existence to a prime-value conjecture) FAILED at its
first gate: there is no parametric family because there are no solutions
beyond Descartes's own re-slottings through `10^6`.  The wild bet bought a
strong negative: one-slot (R3, to `10^9`) and now two-slot (R5, to `10^6`)
integrality is Descartes-only.  Any surviving construction route must use
at least three undetermined slots or leave the square-core shape entirely.

**Checked claims (Activation 3: budgeted `S_6`).**

- **CHECKED (partial; no completeness claim):** the hybrid `S_6` run
  (per-node cap 200,000; 45-minute wall) searched 509,657,988 nodes, found
  **zero members**, was wall-truncated, and recorded 1,496 residual
  final-level nodes exactly (prefix and exact residual fraction), e.g.
  prefixes `(3,5,11,67,1399)` through `(3,5,11,71,641)`.  The blowup is not
  engineering: each near-miss five-base prefix leaves a two-unknown
  divisibility problem `d(x) | v*(x^2+x+1)` with window `~1/(c-1)` up to
  `10^8`, and there are thousands of such prefixes.  `S_6` completion
  requires a theorem about the near-miss family, not more compute.
- The r<=5 rerun inside the same budget reconfirmed R4's results with the
  hybrid path (hybrid-vs-baseline agreement is also a self-test).

**Unresolved claims.** `S_6` beyond the recorded search (zero hits so far;
1,496 residual equations plus the unsearched remainder of the wall-truncated
tree).  1->3 and 2->2 beyond their scanned bounds.  Two-slot beyond `10^6`.

**Failed approaches.** Recorded inline: the 2->2 scan break bug (fixed, with
the fix regression-tested by the trivial-identity control) and the
under-estimated naive k-window (fixed by the hybrid).

**WILD proposals tabled (not activated).**

- **WILD:** prove 2->2 emptiness via the same Eisenstein-discriminant
  route: `A(x1)A(x2) = A(y)A(z)` clears to a biquadratic in which the
  known-solution control surfaces suggest a two-squares squeeze may again
  apply after fixing `x1`.
- **WILD:** three-slot repair `m^2 s1^2 s2^2 k` for tiny cores
  (`m in {1, 3, ..., 105}`): the first stratum the two-slot negative does
  not touch; needs a genuinely two-dimensional window argument.

**Next action.** (1) Attempt the 2->2 emptiness theorem via the
Eisenstein-discriminant route (tabled WILD; a success would, with R4+R5,
close every one- and two-base local move).  (2) Attack the `S_6` residual
family as mathematics: for a near-miss prefix with residual `c = u/v`, the
final level is `((u-v)x^2 - vx - v) | v(x^2+x+1)` — seek congruence or
quadratic-reciprocity obstructions that kill whole prefix families.
(3) Three-slot repair for tiny cores.  (4) Upstream the R4 vacuity referee
report; it is unaffected by R5.

## R6 (part 1) — 2026-07-21 — adversarial review adopted

**Objective.** Verify and adopt an external adversarial review (Codex) of
R5, per its strict direction item 1.

**Inputs.** The review text; commit `33495e1`.

**Verification of the review's claims.**

- **CONFIRMED:** the 1->2 theorem is untouched.
- **CONFIRMED (correction accepted):** R5's claim that no finite `x2` bound
  exists for fixed `x1` in the 2->2 surface was false.  The reversed
  derivation (bound `y` by `A(y)^2 > A(x1)`, then `z` by
  `A(z) > A(x1)/A(y)`, then `x2` determined by injectivity of `A`) was
  re-derived independently here before adoption.
- **CONFIRMED by committed re-run:** the reviewer's in-session enumeration
  numbers (5,356,475 admissible `(y,z)` pairs, max `z = 22502`, zero
  collisions for `x1 <= 150`) match this repository's independent
  implementation exactly, and are now CHECKED (they were UNVERIFIED as
  review text).
- **CONFIRMED:** the previous "2->2 regression" exercised only `solve_last`,
  not the scanning loops, and would not have caught a recurrence of the
  always-true-break coverage bug.
- **CONFIRMED (scope):** "every small move is closed" was too broad;
  exponent-lowering, simultaneous multi-base changes, base replacements, and
  global 1->3 / 2->2 remain open.

**Artifacts.**

- `checks/verify_exchange_obstruction.py`: `scan_2to2_complete` (reversed
  complete enumeration, `x2` unbounded), pinned coverage counts
  (`x1 <= 150`: 5,356,475 pairs, max z 22502; `x1 <= 300`: 49,056,911
  pairs, max z 90002), a box-vs-complete agreement cross-check, and a
  control-abundance 2->2 scan whose known collision `(2,9,3,4)`
  exercises the full loop path — all three would fail under the old bug.
- Corrections applied to `ROUNDS.md` (R5 entry annotated), `HANDOFF_R5.md`,
  and `ANGLES.md`.

**Checked claims.**

- **CHECKED:** the nontrivial 2->2 surface `A(x1)A(x2) = A(y)A(z)` is empty
  for minimum base `x1 <= 300` with `x2` unbounded.
- **UNVERIFIED:** global 2->2 emptiness (needs a theorem; time-boxed per the
  review, not attempted in this cleanup).

**Adopted direction for the remainder of R6** (from the review, agreed
here): stop extending the spoof/local-move program absent a precise
transfer lemma of the form "every actual OPN satisfying hypotheses H
induces object X, and checked obstruction Y excludes X"; prioritize
(a) packaging the R2-R4 certificate-vacuity audit as a referee-grade
report and (b) a proof-carrying factor-chain/branch-ledger format for an
actual OPN small-prime branch, targeting a checked branch closure or a new
explicit restriction; WILD items must use positivity, primality, or
coprimality essentially.

**Next action.** Execute (a) and (b) above as R6 part 2.

## R6 (part 2) — 2026-07-21 — referee report and proof-carrying branch ledgers

**Objective.** Execute the adopted review's frontier priorities: (a) the
referee-grade report on arXiv:2607.04365; (b) a proof-carrying
branch-ledger format demonstrated on an actual OPN branch.

**Artifacts.**

- `REPORT_2607_04365.md`: findings F1 (manifest), F2 (M read not verified;
  mutation acceptances), F3 (q=11/13/17 vacuity against the paper's own
  floor), F4 (no `(B,M)` record can repair; exact M_max and witness
  bounds), F5 (repair requirement), with scope statement and one-command
  reproduction per finding.
- `checks/verify_branch_ledger.py` and
  `results/no_opn_divisible_by_105.ledger.json`: divisibility-branch ledger
  format v1.  Ledgers are pure data; the checker recomputes every
  justification (Euler split coverage per L3, exact excess bounds per
  L1+L2) and rejects asserted-count leaves of the
  `tail_count_certificate(B,M)` kind by design.

**Checked claims.**

- **CHECKED (REPRODUCTION):** no odd perfect number is divisible by
  `105 = 3*5*7`.  Proof tree: Euler split (only 5 can be the Euler prime
  among {3,5,7}); case Euler=5 has exact abundance floor
  `(13/9)(6/5)(57/49) = 494/245 > 2`; case Euler-outside has floor
  `(13/9)(31/25)(57/49) = 7657/3675 > 2`; both contradict
  `sigma(N)/N = 2`.  Foundations: multiplicativity (DERIVED), component
  monotonicity `A_{e+1}(p) - A_e(p) = p^e/p^{2e+1} > 0` (DERIVED, grid
  verified), Euler form (SOURCED via BYU 2022 Prop 4.1; mod-4 case table
  re-verified computationally).  Historical priority of the 105 theorem is
  **UNVERIFIED** here (it is classical; we claim only the checked
  reproduction).
- **CHECKED:** `{3,5,7}` is the ONLY odd prime triple with entries `<= 300`
  whose divisibility branch the pure excess schema closes.  Honest reading:
  minimal-abundance splits close almost nothing; every deeper branch needs
  forced-cofactor chains — quantifying exactly why the release's missing
  machinery is essential and why its `(B,M)` shortcut was fatal.
- **CHECKED:** the ledger checker rejects five tamper classes, including a
  literal `tail_count_certificate` leaf inserted into a valid ledger.

**Unresolved claims.** The format has no forced-cofactor or pure-row node
types yet; those are required for any branch beyond pure-excess reach and
carry genuine Diophantine obligations (the release's "pure rows" show the
shape).  Extending the format to a first forced-chain closure (e.g. a
support-restricted branch where cyclotomic order arguments bound the
escape primes) is the natural R7 target.

**Failed approaches.** None new this part; the review-driven corrections
are recorded in part 1.

**WILD proposals tabled (not activated; positivity/primality-essential per
the adopted direction).**

- **WILD:** ledger-size lower bounds: formalize "any sound closure of the
  q=17 branch in this format needs at least K forced-cofactor nodes" and
  extract K from the support floor plus envelope divergence — turning the
  R4 vacuity finding into a theorem about all certificates of this shape.
- **WILD:** a forced-chain ledger for the branch "support of N contained in
  {3,5,13} union {primes > X}" where order/valuation arguments (ord_5(3)=4
  never divides an odd number, so 5 never divides sigma(3^{2a})) do real
  primality-essential work.

**Next action.** (1) Extend the ledger format with forced_cofactor and
pure_row obligation nodes and close one branch that needs them.  (2) Send
`REPORT_2607_04365.md` upstream if the owner chooses.  (3) Keep the spoof
program frozen absent a transfer lemma.
