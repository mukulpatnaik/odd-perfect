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
  independent-implementation cross-check for the divisor-sum computation.
  Self-tests pass.
- Doc amendments from accepted review findings: ANGLES section 1 rescoped
  and retitled to the Euler exponent-one branch, with the general-exponent
  equation stated; README deliverable classes (REPRODUCTION / CONDITIONAL /
  NEW); the README context section marked as motivation with primary
  records; LOOP.md wild-proposal activation pre-registration rule; Jacobian
  conjecture age corrected from 85 to 87 years in LOOP.md.

**Verified claims (CHECKED, scripts or in-session CAS).**

- `sigma(3003^2) = 18035199`; `2 * 3003^2 - sigma(3003^2) = 819`; forced
  quotient `k = 22021 = 19^2 * 61` (composite): the Descartes spoof form.
- Honest form `D = 3^2 7^2 11^2 13^2 19^2 61 = 198585576189` has
  `sigma(D) = 426027470778 != 397171152378 = 2D` (ratio `23622/11011`).
  Both forms are regression tests in `checks/verify_candidate.py`.
- For odd `r` and `sigma(N) = 2N`:
  `v_r(N) = sum(v_r(sigma(p^a)))` over prime-power components (derived;
  spot-checked numerically).
- `2026 - 1939 = 87`: the review's age correction is right.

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
