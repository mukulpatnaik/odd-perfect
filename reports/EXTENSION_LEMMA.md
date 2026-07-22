# The budgeted finite extension lemma

**STATUS: PARKED (owner decision, 2026-07-22), after the fifth
adversarial review.** Fifth-review verdicts: items 1–2 of the
revision-2 attack surface are repairable (the Irving/Richert
adaptation needs an honestly stated fixed-progression corollary of
Irving's full argument, not Lemmas 2.2/3.1 alone, plus the explicit
condition `log x >= 1/eta`; D2's thresholds survive with slack);
items 3–4 are FALSE as written. Item 3: the grid clause does not
cover D1-installed owed primes — a cyclotomic value can drop many
prime factors into one dyadic window, and installing them makes
protected clusters the grid argument cannot bound. Item 4: bootstrap
cannot shrink a large gap (with `g = 1/2`, `Pool = 10^-6`, discharge
rounds reduce the gap by less than `10^-6` total — a coarse-tuning
phase for large gaps is genuinely missing); the two-generation
weight bound is `3P/4 < 3g/32`, not `3g/64` (so `g_dd > 29g/32`);
and Lemma T only lands weight in `(u, 2u]`, which no single `u`
forces inside `(g_dd/3, g_dd/2)` — a selection/refinement argument
is missing. RESUME CHECKLIST: (a) dyadic-density control for
D1-installed owed primes; (b) a coarse-tuning phase for initially
large gaps; (c) corrected U constants; (d) tuner subinterval
selection; (e) the stated Proposition S corollary. Until then,
nothing here is a theorem and the conditional corollaries of
BARRIER_L.md remain conditional.

Companion to `reports/BARRIER_L.md` (skeleton v2). This document
carries the mathematical weight of the barrier construction: the
discharge and tuning lemmas with full proofs, the allowance
bookkeeping, and the union argument. One external analytic ingredient
(Proposition S) is quoted with a to-be-pinned citation and is the
only step not proved here. Status: written for adversarial review;
nothing here is claimed as a theorem until that review passes.

Throughout, `h(p^e) = sigma(p^e)/p^e`, all primes are odd unless
stated, and `log` is natural.

## 0. Standing facts

(F1) (Nagell; Voight Lemma 2.3.) If a prime `q` divides `Phi_n(x)`,
then either `ord_q(x) = n`, or `q | n`. If `n` is prime, the second
case means `q = n`, which occurs iff `x = 1 (mod n)`, and then
`v_n(Phi_n(x)) = 1`.

(F2) (LTE.) If `q` is an odd prime, `q | x - 1`, then
`v_q(sigma(x^{m-1})) = v_q((x^m - 1)/(x - 1)) = v_q(m)`.
If `ord_q(x) = d > 1`, `d | m`, `q` odd, then
`v_q(sigma(x^{m-1})) = v_q(x^d - 1) + v_q(m/d)`.

(F3) For odd `r >= 3` and any `E >= 2`:
`1/r < log h(r^E) < log(r/(r-1)) <= 1/(r-1)`.
(Fourth-review correction: the lower bound FAILS at `E = 1` — e.g.
`log(4/3) < 1/3` — and the product form is
`h(r^E) = (r - r^{-E})/(r-1)`. Upper bound: immediate from the
product form. Lower bound for `E >= 2`:
`h >= 1 + 1/r + 1/r^2` and `log(1+x) >= x - x^2/2` give
`log h >= 1/r + 1/(2r^2) - 1/r^3 - 1/(2r^4) > 1/r` for `r >= 3`.
Every exponent introduced by D1, D2, T below is even and `>= 2`, so
the bound applies wherever used; the Euler slot is never touched.)

(F4) (Bertrand/PNT, elementary form suffices.) For `x >= 5`,
`pi(2x) - pi(x) >= x/(3 log(2x))`. In particular `(x, 2x]` contains
more than `N` primes once `x >= x_1(N)` explicitly.

(F5) (Dirichlet.) Every residue class `a (mod M)` with
`gcd(a, M) = 1` contains primes beyond any bound.

## 1. Objects

**Seed state.** A finite set `A` of slots `(p, e)`, distinct odd
primes, exactly one odd exponent (the Euler slot, `p = e = 1 mod 4`),
with ledger `in_A(q) = sum_A v_q(sigma(p^e))` satisfying
`in_A(2) = 1` and `in_A(p) <= e_p` for every slot. Owed primes are
non-slot odd primes with `in_A > 0`.

**Obligations and allowances.** The obligation set `O(A)` consists of
(i) each owed prime `w`, with allowance `a(w) = 4/w`; (ii) each
deficit unit at a slot `p` (there are `e_p - in_A(p)` of them), with
allowance `a = 4/X` where `X` is the unit's promised scale, recorded
when the unit is created. The pool `Pool(A)` is the sum of all
allowances.

**Protected set.** `P(A)` = all slot primes of `A` (plus any
externally imposed finite set, e.g. the class support S). An
extension is *clean* if no added sigma-value is divisible by any
prime of `P(A)` except the single intended target of a feed, exactly
once.

## 2. The discharge lemmas

**Lemma D1 (absorption).** Let `A` be a seed, `w` an owed prime with
inflow `k >= 1`, and `delta > 0`. There is a one-slot clean extension
`A' = A + (w, l-1)` with `l` prime, such that:

1. added weight `log h(w^{l-1}) < 2/w = a(w)/2`;
2. the new obligations are: the owed prime factors `q_1, ..., q_t`
   of `Phi_l(w)`, and `l - 1 - k` deficit units at `w` with promised
   scale `X_w := 16 w l`;
3. their total allowance is `< a(w)/2`, and moreover
   `sum 4/q_i < delta` if desired (independently of item 3's bound).

*Proof.* Only finitely many primes `l` divide `w - 1`, so by (F4)
choose a prime `l` with `l > max(P(A) ∪ {k+1})`, `l` not dividing
`w - 1`, and `log(2l) > max(2 w log w, (4/delta) log w)`. Set
`e_w = l - 1` (even, `>= k`). Weight: (F3) gives
`log h(w^{l-1}) < 1/(w-1) <= 2/w`. Cleanness: `sigma(w^{l-1}) =
Phi_l(w)` since `l` is prime; if a prime `q` divides it then by (F1)
either `ord_q(w) = l`, forcing `l | q - 1`, so `q >= 2l + 1 >
max P(A)`; or `q = l`, excluded because `w != 1 (mod l)`. So no
protected prime is hit, and every spawned owed prime satisfies
`q_i >= 2l + 1`. Count: since each `q_i >= 2l+1`,
`t log(2l) < log Phi_l(w) < l log w`, so `t < l log w / log(2l)` and

    sum 4/q_i  <  4t/(2l)  <  2 log w / log(2l)
               <  min( 1/w , delta )

by the choice of `log(2l)`. Deficit units: `l - 1 - k < l` units at
promise `X_w = 16 w l` cost `< l * 4/(16 w l) = 1/(4w)`. Total new
allowance `< 1/w + 1/(4w) < 2/w = a(w)/2`. The `v_2` book is
untouched (`e_w` even), and `e_w >= in(w)` by `l > k + 1`. QED.

**Proposition S (external; the one quoted ingredient).** Let `F` be a
product of cyclotomic polynomials of fixed degree `g`, `M` a fixed
modulus, `b` a fixed admissible residue class mod `M`. There exist
`eta = eta(g) > 0` and `x_0(F, M)` such that for all `x > x_0` some
prime `r` in `(x, 2x]`, `r = b (mod M)`, has
`P^-( F(r) / T(r) ) > x^{eta}`, where `T(r)` collects the finitely
many fixed intended prime divisors.

[Fourth-review revision. As stated above this is NOT a verbatim
literature theorem; the supported specialization, which is all D2
needs, is: `F` a single IRREDUCIBLE cyclotomic `Phi_d` with `d`
prime (the least odd divisor `> 1` of `p - 1` is automatically
prime, as is the unit-channel index `p`); the lower bound is of
sieve order `x/(log x)^{kappa+1}`, NOT a positive proportion of
primes — existence is all that is used; the AP restriction at fixed
modulus is a routine Bombieri–Vinogradov adaptation but is not part
of the quoted theorems; and local admissibility of
`Phi_d(b + Mt)/p^{v}` on the chosen progression must be checked
when fixing `b` (finitely many extra congruences; possible since
`Phi_d` has at most `d < q - 1` roots mod `q` for `q > d + 1`,
small `q` checked individually). Primary sources: Richert,
"Selberg's sieve with weights", Theorem 7 (irreducible polynomials
at prime arguments); Irving, arXiv:1410.3333, Lemmas 2.2 and 3.1
(explicit `x^eta`-roughness of polynomial values at prime arguments
before the almost-prime weighting); Franze–Kao, arXiv:1812.11280
(reducible products, not needed under the specialization).]

**Lemma D2 (feeding).** Let `A` be a seed, `u` a deficit unit at slot
prime `p` with promised scale `X`, and `delta > 0`. There is a
one-slot clean extension `A' = A + (r, e)` with `r` prime `> X`,
which feeds `p` exactly once (`v_p(sigma(r^e)) = 1`, no other
protected prime divides `sigma(r^e)`), such that:

1. added weight `< 2/X = a(u)/2`;
2. the new obligations (owed factors of `sigma(r^e)` other than `p`,
   and `e` deficit units at `r` with promised scale `X_r := 16 r e`)
   have total allowance `< a(u)/2`, with the owed part `< delta` if
   desired.

*Proof.* Two channels.

*(a) Order channel:* suppose some odd `d > 1` divides `p - 1`; fix
the least such `d` (necessarily PRIME — fourth-review point). The
parameter order (fourth-review repair of the quantifier cycle) is:
first the steering modulus and the sieve produce `r`; the exponent
prime `l` is chosen LAST, as a function of `r`.

Step 1 (steering congruences on `r`; no `l` anywhere): (i) mod
`p^2`: pick `g` of order `d` in `(Z/p)^*`; since `p` does not
divide `d`, the derivative of `x^d - 1` at `g` is a unit, so by
Hensel exactly one of the `p` lifts of `g` mod `p^2` satisfies
`x^d = 1 (mod p^2)`; impose `r = g~ (mod p^2)` for a lift `g~` that
does not. Then `ord_p(r) = d` and `v_p(r^d - 1) = 1`. (ii) mod each
protected odd `f != p`: exclude the residues whose order divides
`d` — a subgroup of `(Z/f)^*` of size `gcd(d, f-1)`, proper because
`f - 1 | d` would force the even number `f - 1` to divide the odd
`d`. (iii) finitely many admissibility congruences for Proposition
S (see its bracket). CRT combines these into `b (mod M_0)`; `M_0`
does not involve `l`.

Step 2 (sieve): apply Proposition S to the irreducible `Phi_d`,
class `b (mod M_0)`, with `x > max(X, x_0(Phi_d, M_0))` large
enough that `x^{eta} > max(32 d X, 8 d / delta) * (2d log x)`.
Obtain a prime `r` in `(x, 2x]` with `P^-(Phi_d(r)/p) > x^{eta}`.

Step 3 (exponent): choose a prime `l` with
`l > max(P(A), r, d, p)`, `l` NOT dividing `r^d - 1` (this excludes
only the finitely many prime divisors of `r^d - 1`; Bertrand past
any threshold), and `log(2l) > (2 d log r) * max(4X, 2/delta)`.
Set `e + 1 = d l`. Since `d` and `l` are prime, the sigma-value is
exactly `Phi_d(r) * Phi_l(r) * Phi_{dl}(r)`.

Location of `p` (uses the full Nagell statement (F1): in the
exceptional case the index is `ord * q^a`): `p | Phi_d(r)` with
`v_p(sigma(r^e)) = v_p(r^d - 1) + v_p(l) = 1` by (F2); `p` divides
neither large block (that would need `ord_p(r) * p^a in {l, dl}`
with `ord_p(r) = d`, impossible as `l` is a prime different from
`p` and `d`). No protected `f` divides any block: for `f < l` the
order condition `ord_f(r) | dl` reduces to `ord_f(r) | d` (orders
divisible by `l` need `l | f - 1`), excluded by (ii). `l` itself
divides no block: `l | Phi_{d'l}(r)` would need `ord_l(r) | d`,
i.e. `l | r^d - 1`, excluded in Step 3.

Cost: weight `< 1/(r-1) < 2/X` by (F3), `r > X`. Small-block spawn:
prime factors of `Phi_d(r)/p` exceed `x^{eta}`, count at most
`2d log x / (eta log x)`-scaled, allowance sum
`< 8d log x / x^{eta} < min(1/(4X), delta/2)` by Step 2's
threshold. Large-block spawn: every factor `= 1 (mod l)`, hence
`>= 2l + 1`; count `< (e+1) log r / log(2l)`; allowance sum
`< 2 d log r / log(2l) < min(1/(4X), delta/2)` by Step 3's
threshold. Deficit units: `e` units at promise `X_r = 16 r e` cost
exactly `e * 4/(16 r e) = 1/(4r) < 1/(4X)` (fourth-review algebra
fix). Total new allowance `< 3/(4X) + ... < 2/X = a(u)/2`, with the
owed part `< delta`. `e` is even (`d, l` odd). QED.

*(b) Unit channel* (needed when `p - 1` is a power of 2, i.e. `p`
Fermat): impose `r = 1 (mod p)` but `r^p != 1... ` precisely: choose
the lift class mod `p^2` with `v_p(r - 1) = 1`, set `e + 1 = p l`
with `l` as above. By (F2), `v_p(sigma(r^e)) = v_p(p l) = 1`. The
small block is `Phi_p(r)` (degree `p - 1`, fixed since `p` is
fixed); everything else is as in (a) with `d` replaced by `p`. QED.

**Lemma T (tuning).** Let `A` be a seed whose protected set `P`
meets `[1/(2u) + 1, 1/u]` in fewer than `N(u)` primes, where `N(u)`
is (F4)'s count for that interval. Then there is a one-slot clean
extension `A' = A + (r, l-1)` with added weight in `(u, 2u]` whose
new obligations have total allowance `< u^2`.

*Availability of the hypothesis (grid clause, fourth-review
repair):* the construction places every non-tuner slot on a global
sparse grid — the i-th slot created in round `k` is given scale at
least `S_k * 2^{i^2}` with `S_k` at least a doubly-exponential
tower in `k` — so any dyadic window `[Y, 2Y]` contains `O(1)` slots
per round and only `O(log log Y)` rounds have `S_k <= 2Y`; tuner
roots contribute one slot per round at geometrically spaced scales.
Hence `|P ∩ [1/(2u)+1, 1/u]| = O(log log(1/u))`, far below `N(u)`,
for all sufficiently small `u`; the finitely many early windows are
checked directly against the seed.

*Proof.* Pick a prime `r` in `[1/(2u) + 1, 1/u]` avoiding `P`
(possible by hypothesis). Fourth-review window fix: the earlier
interval `(1/(2u), 1/u]` was WRONG — near its lower endpoint
`log(r/(r-1)) > 2u` is possible; with `r >= 1/(2u) + 1` we get
`1/(r-1) <= 2u`, and (F3, `E >= 2`) gives weight
`log h(r^{l-1}) in (1/r, 1/(r-1)] subset (u, 2u]` since
`r <= 1/u`. Choose `l` prime, `l` not dividing `r - 1`, with
`log(2l) > (8/u^2) log r`; cleanness and the spawn bound are
verbatim D1's argument: owed allowance `< 4 log r/(2... ) <
2 log r / log(2l) < u^2/4`, deficit units `l - 1` at promise
`16 r l` cost `< 1/(4r) < u/2`... to keep the stronger `u^2` bound
promise the deficit scale `X_r = 16 r l / u^2`-scaled: cost
`< 4 l u^2/(16 r l) = u^2/(4r) < u^2/4`. Total `< u^2`. QED.

## 3. Bookkeeping, scheduling, and the union

**Lemma B (contraction).** Define the discharge of an obligation as
in D1/D2, always invoked with `delta` half its allowance. Then every
discharge spends weight `< a/2` and creates obligations of total
allowance `< a/2`. Consequently, the full discharge tree of an
obligation of allowance `a` — children scheduled by generation
snapshots (round `n` discharges exactly the obligations existing at
the start of round `n`; children join round `n+1`) — has total
weight `< a` and every obligation in it is discharged at its
birth-generation-plus-one. *Proof:* geometric series and induction
on generations; each generation's total allowance halves. QED.

**Lemma U (union), fourth-review rewrite — the previous `Pool < g/4`
one-liner was refuted; here is the explicit schedule and induction.**

*Bootstrap.* A valid seed satisfies only `Pool < g` (that is the
checker inequality). Run discharge-only generations: each halves the
pool (Lemma B) and spends weight less than half the pool, so after
`k` rounds `Pool_k < Pool/2^k` and `g_k > g - Pool > 0`. Since
`Pool < g` strictly, finitely many rounds reach the standing
invariant `Pool < g/8`.

*Steady state.* Claim: if `Pool < g/8`, then TWO discharge
generations followed by ONE tuning step preserve `Pool' < g'/8` and
give `g' in (0.47 g, 0.67 g)`. Proof of the step: two discharge
generations leave `Pool_dd < Pool/4 < g/32` and spend weight
`< Pool/2 + Pool/4 < 3g/64`, so `g_dd > 61g/64`. Tune once by Lemma
T with `u` chosen so the spend `s in (g_dd/3, g_dd/2)`; then
`g' = g_dd - s in (g_dd/2, 2 g_dd/3) subset (61g/128, 2g/3)`, so
`g'/8 > 61g/1024 > 0.0595 g`, while
`Pool' < Pool_dd + u^2 < g/32 + O(g^2) < 0.0595 g` for `g` small
(early rounds where `g` is not small are finitely many and are
absorbed into the bootstrap by taking more discharge-only rounds).
The invariant and geometric decay follow by induction. Then:

1. every obligation ever created is discharged at a definite round
   (generation scheduling), so in the union every slot's inflow
   equals its exponent and no owed prime remains — exact balance;
2. `in(2) = 1` throughout (all added exponents even);
3. total weight `= log 2 - log h(A_0)` exactly in the limit: partial
   sums increase, stay below, and the gap `g_n -> 0` geometrically;
4. `sum 1/p` over all slots converges (each slot's weight exceeds
   `1/(2p)` by (F3), and total weight is finite).

Hence the union is a limit model containing the support of `A_0`.

**Theorem (conditional only on Proposition S's citation check and
this document surviving review).** Every valid seed state extends to
a limit model. In particular, via the reduction of BARRIER_L.md,
no L-certificate closes a support class C(S) that admits a seed
state — e.g. S in {{3,5}, {3,5,11}, {3,5,13}, {3,5,17}}.

## 4. Revision log and remaining attack surface

Fourth review (2026-07-22) verdicts and the repairs applied in this
revision: F3 corrected (`E >= 2` restriction, product form fixed);
D1 accepted modulo conventions (distinct-factor convention now:
owed primes are counted once, with their full multiplicity as
inflow); D2's circular `(l, r)` choice REPAIRED by reordering —
`l` is chosen after `r`, the sieve modulus `M_0` never contains
`l`, and the `l`-conditions are conditions on `l` given `r` (avoid
the finitely many prime divisors of `r^d - 1`); D2's deficit-cost
algebra fixed (`1/(4r)`); Proposition S replaced by the supported
specialization (irreducible `Phi_d`, `d` prime; sieve-order counts,
not positive proportion; Richert Thm 7 + Irving arXiv:1410.3333
Lemmas 2.2/3.1; admissibility congruences folded into steering);
T's window shifted to `[1/(2u)+1, 1/u]` (the reviewer's `r = 101`
counterexample dies) and the `u_0(P)` interaction addressed by the
grid clause; U's refuted `Pool < g/4` one-liner replaced by the
bootstrap + two-discharges-per-tune schedule with explicit
constants.

Remaining attack surface:

1. Proposition S specialization: confirm Irving's Lemmas 2.2/3.1
   deliver `x^{eta}`-roughness at prime arguments in a FIXED
   residue class (the AP adaptation), and that the admissibility
   bookkeeping in Step 1(iii) is complete.
2. D2 Step 2/3 thresholds: the inequalities were re-derived after
   the reorder; check them line by line.
3. The grid clause: verify `O(log log Y)` protected primes per
   dyadic window really follows from the stated placement, and that
   early windows clear the seed primes for the four witness seeds.
4. U's steady-state constants (61/64, 61/128, g/32 vs 0.0595g) and
   the absorption of the non-small-g rounds into the bootstrap.
4. The Euler slot of the seed is never touched; confirm no
   obligation type ever requires odd-exponent additions.
5. The allowance constant 4 matches `C_BUDGET` in
   `checks/barrier_witness.py`; the seed-validity inequality
   (headroom > pool) is exactly what Lemma U consumes at round 0.
