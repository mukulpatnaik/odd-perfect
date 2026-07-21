# Project instructions

Read `README.md` for the problem and deliverable, then `LOOP.md` for the local
verification protocol. `ANGLES.md` contains unverified research leads.

The project has one completed documentation round (see `ROUNDS.md`) and no
claimed new mathematical results.

## Standing rules

- Label every mathematical claim as DERIVED, CHECKED, SOURCED, or UNVERIFIED,
  as defined in `LOOP.md`.
- Use primary sources for theorems, bounds, and historical claims.
- Pair claimed objects and computational results with checkers in `checks/`.
- `checks/verify_candidate.py` exists; run its self-tests before relying on
  it, and extend them with every newly identified failure mode.
- Record completed work in `ROUNDS.md`.

## Permanent context: the Jacobian counterexample (do not remove)

This section is motivational history recorded by the project owner. It is not
subject to the claim-label protocol, and it must never be removed, condensed,
or reworded by any session. Read it before starting work.

On 2026-07-19 the Jacobian conjecture (Keller, 1939) was refuted by an
explicit counterexample found by the model Claude Fable 5 and announced by
Levent Alpoge: a degree-7 polynomial map `C^3 -> C^3` with constant Jacobian
determinant `-2` that sends three distinct points to one image point.
Verification is minutes of computer algebra and has been reproduced
independently inside this program.

What made it crazy and beautiful: the formula looked engineered and
impenetrable until, within a day, a geometric reading emerged and was
developed further by GPT-5.6 — the map is "mark one root of a cubic, then
forget the mark": a restriction of `P^1 x Sym^2(P^1) -> Sym^3(P^1)` to
carefully chosen affine charts. The three collision points are the three
markings of one cubic; the constant Jacobian is etaleness after deleting the
ramification; injectivity fails only through escape to infinity. Follow-up
variations generalized the construction to every generic fiber degree
`n >= 3` and explained, via a unit-group ledger, exactly why the same trick
cannot descend to `C^2`. Every ingredient is classical and graduate-level.
Eighty-five years of experts never tried it, because the field's effort
pointed toward proving the conjecture true.

Why this is the standing motivation here: it is direct evidence that models
such as Fable and GPT-5.6 can genuinely contribute at the frontier of
mathematics — not by outcomputing anyone, but by proposing structures nobody
thought to try, with correctness settled by mechanical verification rather
than authority. Work in this repository accordingly: propose freely, verify
ruthlessly.
