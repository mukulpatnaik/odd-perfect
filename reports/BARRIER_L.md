# The certificate barrier: limit models and seed states

Status: the definitions are precise; the reduction theorem is stated
with a complete proof-obligation list; Lemmas C1–C3 are proved in
sketch here and NOT yet at referee grade. The finite objects (seed
states) are verified exactly by `checks/barrier_witness.py`. Nothing
in this file should be cited as a theorem until the lemmas pass
adversarial review and the limit-object concept passes a targeted
literature search (supernatural/formal perfect objects).

## 1. The hypothesis class

Fix a finite set `S` of odd primes. `C(S)` is the divisibility-only
class: all odd perfect `N` with `S ⊆ supp(N)`. No bound on `omega(N)`,
no constraint on other primes. (Bounded-omega classes are explicitly
OUT of scope: the barrier below does not apply to them, because limit
models violate any support-size bound.)

## 2. The certificate language L

An L-certificate for `C(S)` is a finite branch tree. Interior nodes
branch on: the Euler prime (member of the known support, or external);
residues of known primes modulo fixed integers; valuations
`v_l(e_p + 1)` of known exponents; and membership of a new prime
forced by sigma-divisibility (factor-chain steps: if the branch
determines `r | sigma(p^{e_p})`, then `r` joins the known support).
Leaves close by one of:

- **(E)** excess: the product of `h`-floors of branch-determined slots
  exceeds 2, where non-Euler slots floor at `h(p^2)` (or the branch's
  sharper exponent bound) and unknown slots floor at 1;
- **(V2)** the `v_2` row: total 2-adic inflow of determined slots
  forced different from 1 with no consistent completion;
- **(Q)** an exact contradiction among determined valuation rows and
  Pomerance rows, evaluated with worst-case semantics for unknown
  slots (unknown slots contribute arbitrary nonnegative inflow at odd
  primes and zero at 2 for even exponents).

This language is intended to subsume the abundance/cyclotomic/
valuation/Fermat reasoning applied to divisibility-only hypotheses in
Pomerance 1974, Voight, Nielsen, and Ochem–Rao (their bounded-omega
and size-bound arguments use hypotheses outside `C(S)` and are not
claimed to be subsumed).

## 3. Limit models

A **limit model** is an infinite formal product `Prod p_i^{e_i}` over
distinct odd primes with:

1. exactly one slot with odd exponent (the Euler slot), `p ≡ e ≡ 1
   (mod 4)`, and total 2-adic inflow `sum v_2(sigma(p_i^{e_i})) = 1`;
2. exact valuation balance at every odd prime `q`:
   `sum_i v_q(sigma(p_i^{e_i})) = e_q` (with `e_q = 0` off support,
   and every sum finite);
3. summability: `sum 1/p_i < infinity`; and
4. exact abundance: the convergent product
   `Prod sigma(p_i^{e_i})/p_i^{e_i} = 2`.

Every finite odd perfect number is a limit model. Every rule of L is
sound for limit models: (E) because condition 4 makes any sub-product
of actual `h`-values at most 2 (each factor exceeds 1); (V2) by
condition 1; (Q) because conditions 1–2 are exactly the rows. A
limit model with `S ⊆ supp` therefore survives some root-to-leaf path
of ANY L-certificate for `C(S)`:

**Reduction Theorem (conditional).** If a limit model exists with
`S ⊆ supp`, then no L-certificate closes `C(S)`.

The proof of the reduction itself is immediate from soundness (the
model provides a consistent assignment at every branch). The content
is the EXISTENCE of limit models, which is where the lemmas live.

## 4. Seed states and the cascade

A **seed state** for `S` is a finite slot set `A = {(p_i, e_i)}`
(distinct odd primes, exactly one Euler slot with `p ≡ e ≡ 1 mod 4`)
with ledger `in(q) = sum_A v_q(sigma(p^e))` satisfying:

- `in(2) = 1` exactly;
- `S ⊆ {p_i}`;
- for every slot prime: `e_p >= in(p)`; write `def(p) = e_p - in(p)`
  (finalized means `def(p) = 0`);
- **owed primes** (appearing in some sigma but having no slot) are
  listed with their inflow;
- **headroom**: `H = log 2 - sum_A log h(p^e) > 0`; and
- **budget**: `H > sum_{owed w} c/w + sum_{def(p)>0} def(p) * c/X_p`,
  where `X_p` is the promised minimum scale of future feeders of `p`
  and `c` is the cascade constant of Lemma C2.

**Lemma C1 (steered extension).** Let `F` be any finite set of
finalized primes and `w` an owed or deficit-bearing prime. Then (a)
for any bound `X` there are infinitely many primes `r > X` and even
exponents `e_r` with `v_w(sigma(r^{e_r})) = 1` and
`sigma(r^{e_r})` coprime to every prime of `F` (feeders exist at all
scales: take `d` odd dividing `w - 1` if one exists — order-`d`
channel — else the unit channel `r ≡ 1 (mod w)`, `e_r = w - 1`; avoid
`F` by CRT on `r`); and (b) for any owed `w` there are infinitely
many even `e_w` with `sigma(w^{e_w})` coprime to `F` (take
`e_w + 1` a prime exceeding every relevant order; then all factors of
`Phi_{e_w+1}(w)` are `≡ 1 mod (e_w+1)`, hence fresh).
Sketch tools: Dirichlet on the steering congruences; the order
conditions are nonempty exactly as claimed. TO BE REFEREED.

**Lemma C2 (weight control).** A cascade launched from an owed prime
`w` (choosing exponents and feeders by C1, all at doubly-exponentially
growing scales) can be completed to balance every prime it touches,
with total added `sum log h < c/w` for an absolute constant `c`
(`c = 4` is claimed with slack; the checker uses it as a budget
constant, not a theorem). TO BE PROVED: the bookkeeping that every
touched prime is eventually finalized while scales grow fast enough.

**Lemma C3 (exact hit).** The set of achievable total cascade weights
from scale `X` upward is dense in `(0, eta_X)` and closed under the
greedy limit, so the remaining headroom can be consumed EXACTLY in
the limit (condition 4 with equality). Sketch: available increments
`log h(r^{e})` for admissible `r` are positive, arbitrarily small,
and their sum over admissible `r` diverges; a greedy Cantor-product
argument then hits any target in the interval. TO BE PROVED with the
balance constraint interleaved.

**Main construction (conditional on C1–C3).** From any seed state,
iterate: feed every deficit at its promised scale, absorb every owed
prime with a steered exponent, and spend remaining headroom by C3.
The limit is a limit model containing `S`.

**Corollary (conditional).** If a seed state for `S` exists, no
L-certificate closes `C(S)`.

## 5. What is verified today

`checks/barrier_witness.py` verifies seed states EXACTLY (all ledger
arithmetic, the Euler and v2 conditions, headroom, and the budget
inequality with `c = 4`), and verifies the impossibility direction for
excess-closed classes (if every Euler branch of the bare-S floors
already exceeds 2, no seed state containing S can exist, since h-floors
only grow — consistent with the framework: excess-closed classes must
NOT admit limit models).

First witness: `S = {3,5}` (the class `15 | N`). Seed:

```text
Euler slot 5^1:  sigma(5)    = 6   = 2 * 3
slot 3^2:        sigma(3^2)  = 13
slot 13^2:       sigma(13^2) = 183 = 3 * 61
slot 61^4:       sigma(61^4) = 14076605 = 5 * 131 * 21491
```

Books: `in(2) = 1` exactly; `in(3) = 2 = e_3` (finalized, fed by the
Euler slot and the 13-slot); `in(5) = 1 = e_5` (finalized, fed by the
61-slot); `in(13) = 1`, deficit 1; `in(61) = 1`, deficit 3; owed:
131, 21491. Abundance `1.908205`, headroom `0.04698`, budget
`0.03074` at `c = 4`. Since the slot set contains 13, the same seed
witnesses `{3,5,13}`.

Two further seeds ride on cyclotomic coincidences:

- `{3,5,11}`: slots `5^1, 3^4, 11^4`. The move is
  `sigma(3^4) = 121 = 11^2` (`Phi_5(3)`), which feeds 11 twice and
  produces NO 13; `sigma(11^4) = 16105 = 5 * 3221` feeds the Euler
  prime exactly once. Owed: 3221 only.
- `{3,5,17}`: slots `5^1, 3^6, 17^2`. Here `sigma(3^6) = 1093`
  (prime) dodges both 13 and 11, and `sigma(17^2) = 307` (prime);
  17's deficit is fed later through its unit channel
  (`r ≡ 1 mod 17`, `e_r = 16`). Owed: 1093, 307. Headroom `0.0454`
  against budget `0.0167`.

Modulo Lemmas C1–C3: **none of the classes `15 | N`, `165 | N`,
`195 | N`, `255 | N` is closable in L** — the standard
divisibility-only machinery cannot rule out odd perfect numbers
divisible by any of them. `{3,5,17}` is the core of the dominant
omega-5 stuck family from the bounded-omega engine, so the stuck
inventory is now explained: those branches were not missing a rule;
their divisibility content is unclosable in the language. (Bounded-
omega closure of those branches remains possible and out of the
barrier's scope.) Consistency check: no seed can exist for `{3,5,7}`,
matching the classical 105 exclusion.

## 6. Honesty ledger

- The reduction theorem is trivial once limit models exist; ALL
  mathematical risk is in C1–C3, especially C2's bookkeeping and
  C3's interleaving with balance.
- The concept of a limit model needs a literature check (supernatural
  numbers, formal/profinite perfect objects) before any novelty claim.
- L's coverage claim ("subsumes the divisibility-only fragment of the
  standard machinery") must be audited against the actual papers —
  a rule outside L used on divisibility-only classes would breach the
  barrier's scope.
- Bounded-omega and size-bound arguments are NOT covered, by design.
