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

## Wild proposals

The verification standard above exists to make wildness cheap, not to forbid
it. The Jacobian counterexample did not come from grinding known families
harder; it was an alien-but-elementary reframing (mark a root of a cubic,
then forget the mark) that 87 years of experts never tried, because the
field's sunk costs pointed the other way. Models do not inherit sunk costs;
that stance is this project's main asset.

- Every round should table unfashionable proposals alongside the rigorous
  work: new construction principles, imports from distant fields, attacks in
  the direction opposite to consensus belief. Tag them WILD. No plausibility
  argument is required to table one.
- Activating a WILD item — spending a round on it — requires a short
  pre-registration in ROUNDS.md: the precise object or lemma sought, the
  cheapest falsifier, a time or compute budget, and a stopping condition.
  Tabling stays free; activation is accountable.
- Wildness is cheap because verification is mechanical: a WILD proposal
  enters as an object the checker adjudicates. Taste does not gatekeep; the
  checker does.
- Standards are asymmetric: zero rigor to propose, the full acceptance ladder
  to believe. The only forbidden object is the unverifiable one presented as
  a result.
- Log failed proposals with the reason they fail; a recorded failure narrows
  the space, an unrecorded one is wasted.
- Aim for at least one WILD item per three rigorous items in a round; if a
  round contains none, say why.

## Round record

Each entry in `ROUNDS.md` should state the objective, inputs, artifacts,
verified claims, unresolved claims, failed approaches, and next action. Clearly
label speculative ideas; rigor is required before accepting them, not before
recording them.
