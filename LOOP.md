<!-- SYNCED COPY: this protocol file is intentionally identical across ALL sibling
problem repos under ~/code/math/ (originally jc2/, hadamard-668/, tenfold/ — split from
the shared LOOP.md on 2026-07-20 — extended 2026-07-21 to the eight new programs:
magic-square-of-squares/, conway-99/, zero-divisor/, chromatic-6/, odd-perfect/,
collatz-cycle/, r55/, beal/). If you amend the protocol or lessons, propagate the same
edit to every sibling repo in the same round. Per-project round logs: ROUNDS.md. -->

# The Loop — cross-model adversarial iteration protocol

Shared protocol for the sibling problem repos under ~/code/math/ (the three original programs plus the eight scaffolded 2026-07-21), kept as a synced copy in each repo.
The thesis, demonstrated 2026-07-19/20 by the Jacobian Conjecture counterexample: the
propose → attack → generalize → verify cycle that historically took the math community
months per iteration runs at conversation speed between frontier models, provided every
claim is mechanically checkable or explicitly flagged.

## Participants & roles

- **Claude (Fable 5)** — in-session: verification (sympy/numeric), generalization,
  program design, file/repo upkeep.
- **GPT-5.6 / Codex — the SAME participant** (Mukul confirmed 2026-07-21; earlier
  round labels used the names interchangeably): adversarial audit, literature
  checks, independent derivations, delegated implementation rounds. Instructed to
  *attack, not affirm*. Track record: caught real errors in R3/R5/R6/R7; produced
  one false correction itself (L5) — audit it like everyone else.
- **Mukul** — orchestrator, relay, compute provider, final judgment on what ships.

## Standards (non-negotiable)

1. Every mathematical claim is one of: **verified in-head (shown)**, **CAS-checked
   (script committed to `checks/`)**, or **explicitly flagged UNVERIFIED**.
2. Primary sources for every theorem invoked. Search-result snippets are not sources
   (lesson: the mis-cited unit-distance paper, caught by GPT within hours).
3. Deliverables are **object + checker**, never trust-me reasoning (tenfold's contract).
4. Disagreement is stated bluntly; it has been the most productive part of every round.
5. A new counterexample/lemma claim goes: exact symbolic check → independent numeric
   check → cross-model refutation attempt → (if it survives) human expert + Lean.

## The Move 37 clause (creative leaps are a deliverable, not a risk)

The standards above exist to make wildness *cheap*, not to forbid it. The JC₃
counterexample did not come from grinding known families harder — it was an
alien-but-elementary reframing (mark a root, forget the mark) that 85 years of
experts never tried, because the field's sunk costs pointed the other way. Models
don't inherit sunk costs; that stance is the loop's main asset. Therefore:

- Every round SHOULD table unfashionable proposals alongside the rigorous work:
  new construction principles, imports from distant fields, attacks in the
  direction *opposite* to consensus belief. Tag them **WILD**. No plausibility
  argument is required to table one.
- Wildness is free because verification is instant: a WILD proposal enters as an
  object the checker adjudicates in milliseconds. Taste does not gatekeep; the
  checker does.
- Failed ansätze are logged with *why* they fail — every failure is a constraint
  (cf. L2). An unlogged failure is wasted; a logged one narrows the space.
- Asymmetric standards: zero rigor to propose, full verification ladder to
  believe. What's forbidden is never the wild idea — only the unverifiable one
  presented as a result.
- Ratio guide: per round, aim for at least 1 WILD proposal per 3 rigorous items.
  If a round contains no WILD item, say why.

## Lessons

- **L1 (from R5):** a checker must verify the exact proof step, not a neighboring
  identity. `verify_no_go.py` v1 passed while THEOREM.md v1 stated a wrong top
  degree/coefficient — the script checked identity I but not claim C, and its test
  grid (all-coprime weights) masked the primitive-invariant requirement. Fixed in v2.
  Rule: every assert maps to a numbered claim in the doc; test grids must include the
  degenerate strata (non-coprime, zero, boundary cases).
- **L2 (from R5):** the ledger is necessary, not sufficient — the first
  ledger-balanced candidate (𝔽₁) failed one filter later (Riemann–Hurwitz). Report
  survivors of ANY single filter as "passed filter k", never as "candidate".
- **L3 (from hadamard R6):** never document a capability without a test — the
  hadamard v1 README claimed a Goethals–Seidel composer that didn't exist. Every
  README capability claim ("the checker can X") maps to a self-test exercising X,
  including negative tests. Corollary: optimism belongs in the *why* (target
  choice, precedent, the loop); the *how* (representations, budgets, feasibility
  numbers) gets the same adversarial standard as a theorem.
- **L4 (from jc2 R6):** a claimed counterexample-to-a-claim is itself a claim —
  CAS-check witness points before they enter a doc. Codex's §3.3 non-transport
  witness (4−2s,0,2) was a fixed point of the map (v = 0); conclusion survived via
  a corrected witness (2,(1−s)/2,2), defect 4s(s−1)(2s−3). See jc2/r6-audit.md.
- **L5 (from hadamard R7):** corrections are claims too, and a database field is
  not a history. Codex "corrected" the order-92 date to Wallis 1971 from a
  database's construction entry; the primary source (Baumert–Golomb–Hall, Bull.
  AMS 68 (1962)) confirms 1962 — Wallis 1971 is the *skew* order-92, a different
  object. Rule: an audit finding that contradicts a stated fact gets the same
  primary-source check as the fact did; "listed in the database as X" only
  supports "the database lists X". Companion instance, same round: v2's
  "exhaustive brute force" test stopped at the first witness — self-described
  test strength is also a claim to audit (extends L1/L3).

## Prompt template for GPT rounds

Ask for: (1) attack a specific stated result, step by step; (2) verify a named theorem
citation + scope; (3) literature/novelty check; (4) propose next concrete computations
with verdicts shown. Close with the standards block above. See `jc2/README.md` for the
current outstanding prompt.
