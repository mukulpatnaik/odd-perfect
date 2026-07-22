# The certificate barrier: limit models and seed states

Status after adversarial review (Codex, 2026-07-22): the four seed
states are independently verified (exact arithmetic, certified log
inequality); the reduction idea is semantically valid; the coverage
audit found no published support-class exclusion using a rule outside
L; but **the barrier is NOT established** — C2 has unresolved
bookkeeping and quantitative gaps, and C3 (exact hit) is the decisive
hole: density of unbalanced root increments does not give density or
closure for completed balanced cascade weights. The conditional
corollaries below are NOT theorems. Prior art: Pollack already defines
abundancy and perfection (`h = 2`) on supernatural numbers; the
narrower object here (exact valuation balance + Euler slot + summable
support + abundance exactly 2) was not found in the search, but no
novelty claim is justified yet.

## 1. The hypothesis class

Fix a finite set `S` of odd primes. `C(S)` is the SUPPORT class: all
odd perfect `N` with `S ⊆ supp(N)`. No bound on `omega(N)`, no
constraint on other primes, and — review caveat — no exponent content:
"825 | N"-type exclusions in the literature involve `5^2` and are NOT
instances of `C(S)`; the phrase "divisibility-only" is avoided below
because it misleadingly suggests they are. Bounded-omega classes are
explicitly OUT of scope: limit models violate any support-size bound.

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
valuation/Fermat reasoning applied to support-class hypotheses in
Pomerance 1974, Voight, Nielsen, and Ochem–Rao (their bounded-omega
and size-bound arguments use hypotheses outside `C(S)` and are not
claimed to be subsumed).

Review obligations on this section (2026-07-22): L is not yet a
formal language. The (Q) rule family must be explicitly enumerated
(each row type with its worst-case semantics) before "every Q rule is
sound over limit models" is checkable; unbounded valuation branchings
need explicit exhaustive tail cases; and the reduction must be
restated over the formalized syntax. The coverage audit (Zelinsky
2023 Lemma 15 for 105; Kanold, McDaniel, Fletcher–Nielsen–Ochem all
using extra structure outside `C(S)`) found no scope breach, which is
evidence for, not proof of, the coverage claim.

## 3. Limit models

Prior art (review finding): Pollack, "Finiteness theorems for perfect
numbers and their kin", defines abundancy `h` on supernatural
(Steinitz) numbers as a possibly-infinite product and calls a
supernatural number perfect when `h = 2`; his erratum shows `h` is
discontinuous on that space (prime mass escaping in the tail). The
broad concept of infinite perfect-like objects is therefore NOT new.
Laatsch (1986) proved finite abundancy indices are dense in
`(1, inf)` by greedy products — close to the unbalanced part of C3.
The BYU spoof paper's closing discussion is prior LIMITATION
literature (multiplicative-sigma-identity arguments cannot alone prove
nonexistence). What was not found in print is the combination below.

A **limit model** is a formal product `Prod p_i^{e_i}` (finite or
infinite) over distinct odd primes with:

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

**Lemma C1 (steered extension) — plausible, corrected per review.**
Let `P` be any finite PROTECTED set of primes (review correction: not
merely the finalized ones — every existing slot whose books must not
be disturbed, finalized or not, is protected) and `w` a target. Then
(a) for any bound `X` there are infinitely many primes `r > X` and
even `e_r` with `v_w(sigma(r^{e_r})) = 1` and `sigma(r^{e_r})`
coprime to every prime of `P` (order-`d` channel for odd
`d | w - 1`, else the unit channel `r ≡ 1 (mod w)`, `e_r = w - 1`;
avoidance by CRT and Dirichlet); (b) for any owed `w` there are
infinitely many even `e_w` with `sigma(w^{e_w})` coprime to `P`
(take `e_w + 1` a prime exceeding every relevant order; factors of
`Phi_{e_w+1}(w)` are then `≡ 1 (mod e_w+1)` OR equal `e_w + 1`
itself — review correction: the non-primitive factor `l = e_w + 1`
is possible and must be handled, e.g. by also requiring
`e_w + 1 > max P` and absorbing `l` as a fresh owed prime).
TO BE REFEREED.

**Lemma C2 (weight control) — NOT proved; review gap list.** Claim: a
cascade launched from an owed prime `w` can be completed to balance
every prime it touches with total added `sum log h < c/w`. The review
identified four gaps that the eventual proof must close: (1)
avoidance must cover unfinished slots, not just finalized ones —
overfeeding an open slot is irreversible; (2) "every touched prime is
eventually finalized" needs a global scheduling invariant, not FIFO
language; (3) there is no quantitative control yet on the number and
reciprocal mass of prime factors created by cyclotomic sigma-values,
so growing scales alone do not give `sum log h < c/w`; (4) each move
must be charged on both sides (absorbing new owed primes AND filling
the introduced feeder's own exponent deficit); the constant `c = 4`
has no derivation and is only a checker budget.

**Lemma C3 (exact hit) — review verdict: the central hole. 2026-07-22
second pass: proof skeleton, standard tools named, verification
points listed.** The reformulation that dissolves the
completed-cascade objection: the construction is a SEED-TO-SEED
ALGORITHM. A round maps a valid seed state (the exact finite object
verified by `checks/barrier_witness.py`) to a deeper valid seed state
with geometrically smaller gap; the limit model is the union of the
rounds; C3 becomes "the algorithm never stalls and its gap tends to
0", and no cascade is ever 'completed' — the seed invariant carries
all bookkeeping at every finite stage. Components:

- *Gap exactness.* The gap is `log G` with `G = 2/h(seed)` an exact
  rational at every stage; all comparisons are rational.
- *Round structure.* Each round: (i) absorb every owed prime; (ii)
  feed scheduled deficit units; (iii) TUNE: add steered absorber
  slots whose weights greedily enter the fixed-ratio window
  `(g/3, g/2)` — increments are kept `< g/100`, so entering the
  window cannot overshoot. New gap is in `(g/10, 2g/3)`: geometric
  decay, always positive, so the total weight converges to exactly
  `eta` (partial products increase to 2, never reach it).
- *Mass control (answers C2 gaps 3–4).* Absorb owed `w` with
  `e_w = l - 1`, `l ~ w^K` prime, `w != 1 mod l`: every factor of
  `Phi_l(w)` is `= 1 mod l`, hence `>= 2w^K`, and their count is at
  most `log_2(Phi_l(w)) ~ w^K log w / (K log w)`, so the spawned
  reciprocal mass is `<= 1/(2K)` — arbitrarily small in K. The huge
  exponent's own book (`l - 1` inflow units) is charged explicitly:
  its feeders sit at scales chosen AFTER the count is known
  (two-sided charging).
- *Steering analytics (answers the window problem).* Tuning slots
  need admissible primes in `(x, 2x)` only — constant-ratio windows.
  Conditions split three ways: the FIXED small modulus `Q_0` (seed
  primes and a fixed roughness floor `Y_0`; Dirichlet/Siegel–Walfisz,
  modulus fixed as `x -> inf`); the growing family of huge protected
  primes BELOW the window (genuine congruence conditions, but their
  reciprocal mass is summable by scale choice — removals bounded by
  Brun–Titchmarsh, valid to `f < x^{1-eps}`); protected primes ABOVE
  the window (at most 2 integers each to dodge — trivial). Roughness
  of sigma-values (`no factor < Y_0` except intended targets) holds
  for a positive proportion by Mertens (`prod (1 - 2/p)` over
  `p < Y_0` is positive for fixed `Y_0`). No short-interval or
  Linnik-type input anywhere.
- *Liveness.* Obligations are FIFO'd with per-obligation budgets
  `eps/2^k`; every obligation is discharged in its round; every book
  is exact in the limit.

REMAINING VERIFICATION POINTS (for the next adversarial pass): (a)
the Brun–Titchmarsh bookkeeping when protected primes enter
`(x^{1-eps}, x)`; (b) `v_p(Phi_d(r)) = 1` exactness for feeders
(retry on the rare `>= 2`); (c) uniformity of the Mertens roughness
constant as the roughness floor interacts with shrinking gaps; (d)
the formal interleaving statement.

### Skeleton v2 (after the third adversarial review, 2026-07-22)

The third review localized the fatal flaw of v1: a tuner of weight
`g ~ 1/r` with exponent 2 spawns the factors of `r^2 + r + 1`, whose
reciprocal mass under any unconditionally provable roughness is
`~ g^theta` with `theta < 1` — eventually dwarfing the gap it was
meant to spend. Fixed-`Y_0` Mertens cannot repair this, and letting
`Y_0` grow destroys the fixed-modulus analytics. The v1 tuner is
dead. The repair removes the sieve from the tuner entirely:

- **Huge-exponent tuner.** Tune with `(r, l-1)`, `l` prime `> r^r`
  (Bertrand; `r != 1 mod l` is automatic since `r < l`). Then
  `sigma(r^{l-1}) = Phi_l(r)` alone; the weight is
  `log(sigma/r^{l-1}) ~ 1/r` INDEPENDENT of `l`; every prime factor
  `q` of `Phi_l(r)` has `ord_q(r) = l`, hence `q = 1 (mod l)`, hence
  `q >= 2l + 1 > r^r`; and with `t log(2l) <= log Phi_l(r) ~ l log r`
  (the review's corrected count), the spawned reciprocal mass is
  `<= log r / (2 log 2l) <= 1/(2r)` — the same order as the weight.
  Avoidance of every protected prime `< l` is AUTOMATIC (`ord_q(r)
  = l | q - 1` forces `q > l`). No roughness sieve, no
  Brun–Titchmarsh, no window analytics: primes `r` in `(x, 2x)` by
  Bertrand/PNT, nothing else. The tuner's own book (`l - 1` inflow
  units) is priced at promised scales `>= l^3`: budget `<= c/l^2`,
  negligible; its (astronomically many, astronomically cheap)
  feeders are generation-scheduled.
- **Absorbers** stay as in v1 (`e_w = l - 1`, `l > w^{K}`), with the
  review's two corrections adopted: the count estimate uses
  `t log(2l)`, and matching the released budget `~ c/w` needs
  `K ~ w`, i.e. astronomically large exponents — harmless for an
  existence construction.
- **Feeders** (the only place any sieve remains): to feed a deficit
  unit at `p`, use `e_r + 1 = d * l'` with `d` the chosen channel
  order, `l'` a huge prime — all sigma blocks except `Phi_d(r)` then
  spawn only `>= 2l'`-sized factors. The one moderate block
  `Phi_d(r)` is handled by a FIXED-dimension fundamental-lemma
  sieve, applied per instance: a positive proportion of admissible
  `r ~ x` have `P^-(Phi_d(r)/p^{v}) > x^{1/3}`, so choosing
  `x ~ Y^3` with `Y ~ X_p log^2 X_p` makes the spawned budget
  `< theta` times the released budget. Deficit budgets are FIXED at
  promise time (decoupled from the shrinking gap), so per-instance
  sieving with per-instance moduli suffices — existence, not
  uniformity, and only for feeders.
- **Scheduling** adopts the review's generation snapshots: each
  round discharges the finite obligation set that existed at the
  round's start; children join the next generation. Every obligation
  has finite birth generation; liveness is structural.
- **The paper's first lemma** is the review's proposal, adopted
  verbatim as the target statement: a *budgeted finite extension
  lemma* — from a finite protected seed and finitely many
  obligations with total allowance `eps`, produce a larger finite
  seed discharging them, assigning all newly created obligations
  total allowance `< theta * eps` for a fixed `theta < 1`, and
  adding less than `eps` logarithmic abundance. In v2 architecture,
  tuners and absorbers meet this with `theta ~ 1/r` and feeders with
  `theta` from the fundamental-lemma constants. The main theorem
  then reads: every finite seed satisfying the derived budget
  condition extends to a countable odd-prime supernatural product
  with one Euler slot, summable support, exact coordinatewise
  sigma-valuation balance, and abundancy 2.

Status of v2: WRITTEN OUT at near-referee grade in
`reports/EXTENSION_LEMMA.md` (2026-07-22, same day): Lemmas D1
(absorption), D2 (feeding, both channels, with the mod-p^2
exact-valuation lift), T (tuning), B (contraction/scheduling), U
(union), and the conditional theorem, with full proofs except ONE
quoted external ingredient (Proposition S: fixed-modulus polynomial
roughness at prime arguments via the weighted sieve — citation to be
pinned). The allowance constant 4 there matches the seed checker's
C_BUDGET. The lemma document lists its own attack surface (Sec. 4).
Until it survives adversarial review, nothing is a theorem.

PROTOTYPE RESULTS (`checks/barrier_cascade.py`, executed on the
dragon host, exact books throughout): starting from the verified
`{3,5}` seed, the round algorithm ran 8 rounds with the seed
invariant re-verified after every round and zero invariant
violations. The log-gap decayed geometrically for four rounds
(0.04698 -> 0.00730, factor ~0.55/round as designed, 48 slots) and
then plateaued (~0.0068 by round 8; ~0.0065 at a 20-round stress
run). Third-review diagnosis, adopted over our earlier one: the owed
budget becomes binding (at round 12, `4 * sum 1/q = 0.00646` against
gap `0.00653`); no owed prime is absorbed after round 2; no tuner
commits after round 5 (failed trial commits were not counted as
stalls — fixed); post-round-4 progress came from the three feeder
operations alone. So the plateau reflects both the prototype caps
AND v1's genuine analytic flaw; and since v2 tuners/absorbers use
astronomically large exponents by design (exact books would require
factoring `Phi_l` at those sizes), the prototype demonstrates the v1
regime only and cannot demonstrate v2. The review also found, and we
fixed: non-atomic trial rollback (failed trials silently raised
scale promises — improving budgets without discharging anything, and
letting at least one candidate pass that had failed pre-trial), the
negative-scale hole in verify_seed, and undocumented floating-point
GREEDY decisions (invariant checks were always exact; the decisions
were floats — now stated). Until the v2 lemmas are written at
referee grade, no corollary below is a theorem.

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
  (prime) dodges both 13 and 11, and `sigma(17^2) = 307` (prime).
  Deficits (review correction — all three, not just 17's): 5 at the
  prime 3, 1 at the Euler prime 5, and 2 at 17 (fed later through its
  unit channel `r ≡ 1 mod 17`, `e_r = 16`). Owed: 1093, 307.
  Headroom `0.0454` against budget `0.0167`.

All four seeds were verified independently in the 2026-07-22 review
(exact abundances `5630642/2950753`, `6442/3267`, `671102/351135`;
same deficits, owed sets, and certified inequalities), and the
checker now performs the headroom-vs-budget comparison in exact
rational arithmetic via `log x > 2(x-1)/(x+1)` rather than floats.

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

## 6. Honesty ledger (updated after the 2026-07-22 review)

- The barrier is NOT established. The risk ordering is: C3 (central
  hole — completed-cascade weight density/closure), then C2 (charged
  bookkeeping with protected-slot avoidance and a real derivation of
  the constant), then formalizing L and enumerating the Q rows, then
  the reduction restated over the formal syntax.
- Prior art to cite in any writeup: Pollack (supernatural abundancy
  and perfection, plus the discontinuity erratum), Laatsch (dense
  abundancy via greedy products), Erdos 1935 (distribution
  background), the BYU spoof paper (coarser semantic barrier),
  Zelinsky 2023 (modern in-L support-class proofs). "Infinitary
  perfect numbers" (Cohen) is unrelated despite the name.
- The coverage audit found no published support-class exclusion using
  a rule outside L — supporting evidence, not proof, of the scope
  claim. Exponent-laden exclusions (825-type) are outside `C(S)` and
  make no counterexample.
- Bounded-omega and size-bound arguments are NOT covered, by design.
- The novelty claim, if the lemmas are ever proved, is limited to:
  the exact-balance limit-model object, the seed-state reduction, and
  the formal barrier statement — not the infinite-object idea itself
  (Pollack) and not the informal sentiment (BYU).
