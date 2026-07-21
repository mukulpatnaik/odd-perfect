# Research and verification protocol

This protocol applies only to the `odd-perfect` project. Its purpose is to keep
exploratory work reproducible and to separate evidence from conjecture.

## Claim labels

Every mathematical claim must use one of these labels:

- **DERIVED** — a complete derivation is included and can be checked line by
  line.
- **CHECKED** — a committed script in `checks/` verifies the exact claim.
- **SOURCED** — a primary source is cited for the statement, with hypotheses
  and scope recorded accurately.
- **UNVERIFIED** — the statement is a lead, recollection, or conjecture and must
  not be used as an established premise.

More than one label may apply. A correction is a new claim and is held to the
same standard as the statement it replaces.

## Checker standard

- Deliver an object and its checker together.
- Map every substantive assertion in a checker to the documented claim it
  supports.
- Check the claimed property itself, not a nearby identity or proxy.
- Include negative, boundary, and degenerate tests where they are meaningful.
- Keep arithmetic exact. If a numerical check is useful, make it independent
  of the exact symbolic check.
- Do not describe a checker capability unless a test exercises it.

Passing one filter makes an object a survivor of that filter, not a candidate
solution. Failed constructions remain useful when the failure condition is
recorded reproducibly.

## Source standard

Use primary sources for mathematical theorems, computational bounds, and
historical claims. Record enough bibliographic detail to locate the source and
state only what the source actually establishes. Search snippets, secondary
summaries, and database metadata may help locate a source but are not evidence
for a theorem or priority claim.

## Candidate acceptance ladder

A proposed odd perfect number advances only after:

1. exact verification from its factored representation;
2. independent validation of every prime factor;
3. negative tests demonstrating that the checker rejects altered inputs;
4. an adversarial review of the representation and checker; and
5. independent expert review and formalization if the claim survives.

## Round record

Each entry in `ROUNDS.md` should state the objective, inputs, artifacts,
verified claims, unresolved claims, failed approaches, and next action. Clearly
label speculative ideas; rigor is required before accepting them, not before
recording them.
