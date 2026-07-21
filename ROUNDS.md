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
