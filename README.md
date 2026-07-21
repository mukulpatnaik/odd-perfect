# Odd perfect numbers

An integer `n` is perfect when the sum-of-divisors function satisfies
`sigma(n) = 2n`. This project studies whether an odd perfect number exists.

Five documentation, audit, and bounded-computation rounds have been run (see
`ROUNDS.md`). No new results about odd perfect numbers themselves are claimed.
R4-R5 record checker-verified findings about a third-party certificate
release, obstruction theorems for local moves on spoof factorizations, and
complete Descartes-only slot censuses.

## Goal and deliverable

The primary goal is either:

- an odd perfect number given in completely factored form; or
- a reproducible obstruction that narrows the possible factorizations.

A candidate witness must be accompanied by a checker that:

1. validates the factorization and the primality of every stated factor;
2. confirms that the represented integer is positive and odd; and
3. computes
   `sigma(n) = product((p^(a + 1) - 1) / (p - 1))`
   and verifies `sigma(n) = 2n` exactly.

Research artifacts should likewise pair each claimed object, bound, or filter
with a script that checks the precise claim.

An obstruction-type result must declare its class:

- **REPRODUCTION** — an existing theorem or computation reproduced
  independently;
- **CONDITIONAL** — a precisely quantified family excluded under explicit,
  stated assumptions; or
- **NEW** — a previously unknown restriction, compared against the published
  baseline.

## Context: the Jacobian counterexample (July 2026)

**SOURCED** for the displayed counterexample and public attribution, from the
two primary records below; **UNVERIFIED** for the comparative and causal claims
in the following paragraphs.

On 2026-07-19 the Jacobian conjecture, open since 1939, was refuted by an
explicit counterexample: a degree-7 polynomial map on C^3 with constant
Jacobian determinant -2 that sends distinct points to the same image
(announced by Levent Alpoge; found with the model Claude Fable 5). It was the
third model-found refutation of a long-open conjecture in ten weeks, after an
Erdos unit-distance conjecture and a group-scheme question of Grothendieck.
It validates that models such as Fable and GPT-5.6 can produce solutions to
open problems no one imagined, when the deliverable is a finite object a
machine can verify. The refutation is a few lines of computer algebra and has
been reproduced independently. **UNVERIFIED here:** this repository contains no
committed program that performs that reproduction.

Why it was surprising, and what to internalize: the counterexample contains
no new mathematics. It is built from classical parts at a level a graduate
student can verify. The move was not superhuman in its components; it was a
move the field was culturally trained not to try, because decades of effort
flowed toward proving the conjecture true, and experts rarely attack
statements they believe. Models do not inherit that deference.

So the standing question for this project is not "is current methodology
strong here?" but "is this problem hard because of what everyone believes,
rather than what anyone knows?" Weigh directions by
P(an alien-but-elementary idea exists) x P(a model finds it) x verifiability.
Unfashionable proposals are cheap: every claim ships with a checker, so the
verifier, not taste, decides.

This section is motivation, not a premise; nothing in it may be cited in a
proof. Primary records: the announcement
([X post](https://x.com/__alpoge__/status/2079028340955197566)) and the
formalization
([pull request](https://github.com/google-deepmind/formal-conjectures/pull/4474)).

## Repository map

- `LOOP.md` defines the local research and verification protocol.
- `REPORT_2607_04365.md` is the referee-grade audit report on the
  arXiv:2607.04365 certificate release.
- `ANGLES.md` records possible research directions. It is a planning document,
  not a list of established results.
- `CONSTRAINTS.md` records primary-source theorem scopes and adjacent baselines.
- `ROUNDS.md` records completed research rounds and their artifacts.
- `checks/` contains the candidate checker and reproducible audit scripts.
- `results/` contains the two independently generated R3 census outputs.
- `HANDOFF_R5.md` is the ready-to-paste continuation prompt
  (`HANDOFF_R3.md` and `HANDOFF_R4.md` are earlier rounds').

## Activation checklist

1. Run `python3 checks/verify_candidate.py --selftest` before relying on the
   candidate checker, and extend its negative tests for each new failure mode.
2. Verify the exact statements and scopes of known constraints against primary
   sources before encoding them.
3. Reproduce a known near-miss and record exactly which witness condition it
   fails.
4. Choose a bounded research direction from `ANGLES.md` and define its output
   and checker before beginning the search.

See `LOOP.md` for the claim labels and acceptance standard used by this repo.
