# The budgeted finite extension lemma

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

(F3) For `r >= 3` and any `E >= 1`:
`1/r < log h(r^E) < log(r/(r-1)) <= 1/(r-1)`.
(The product form `h(r^E) = (r - r^{1-E})/(r-1)` gives both sides.)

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
many fixed intended prime divisors. [Standard weighted-sieve /
fundamental-lemma statement for polynomial values at prime
arguments, with Bombieri–Vinogradov supplying the level of
distribution; to be pinned to Richert 1969 / Halberstam–Richert
Ch. 10 / Greaves, *Sieves in Number Theory*, in the referee pass.
Only positive-proportion roughness at some fixed small exponent is
needed; no uniformity in `M`, since `M` is fixed per instance and
`x` is free.]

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
the least such `d`. Choose a prime `l` with `l > max(P(A), X, d, p)`
and `log(2l)` larger than any prescribed threshold (as in D1), and
set `e + 1 = d l`. The sigma-value factors into the blocks
`Phi_{d'}(r)` for `d' | dl`, `d' > 1`, i.e. `d' | d` (small blocks)
or `l | d'` (large blocks).

Steering congruences on `r`: (i) mod `p^2`: pick `g` of order `d`
in `(Z/p)^*` (exists, `d | p - 1`); among its `p` lifts mod `p^2`
exactly one satisfies `g'^d = 1 (mod p^2)`; choose a lift `g~` that
does not, and impose `r = g~ (mod p^2)`. Then `ord_p(r) = d`, and by
(F2) `v_p(sigma(r^e)) = v_p(r^d - 1) + v_p(dl/d) = 1 + 0 = 1`
(`p != l`), landing in the block `Phi_d(r)` alone. (ii) mod each
protected odd `f != p`: `f | sigma(r^e)` requires `ord_f(r) | dl`;
orders divisible by `l` need `l | f - 1`, impossible for
`f < l`; so the bad residues mod `f` form the subgroup of order
`gcd(d, f-1)`, which is proper — it equals the full group only if
`f - 1 | d`, forcing `f - 1` odd, `f = 2`, excluded. Choose a good
residue mod `f`. (iii) mod `l`: exclude the `<= d` residues with
`ord_l(r) | d` (so `l` itself never divides any block). All
conditions combine by CRT into one class `b (mod M)`, `M` fixed.

Existence and cost: by Proposition S applied to
`F = prod_{d' | d, d' > 1} Phi_{d'}` (degree `d - 1`, fixed) with
`T = p`, choose `x > max(X, x_0)` with `x^{eta} > max(16 d X / 1,
4(d-1)log x / delta_1)` for the desired thresholds and take the
resulting prime `r` in `(x, 2x]`. Then: weight `< 1/(r-1) < 2/X` by
(F3). Small-block spawn: all prime factors of `F(r)/p` exceed
`x^{eta}`, and there are at most `(d-1) log r / (eta log x) <=
2(d-1)/eta` of them, so their allowance sum is `< 8(d-1)/(eta
x^{eta})`, which is `< min(1/(2X), delta/2)` for `x` large. Large
blocks: every prime factor is `= 1 (mod l)`, hence `> 2l`, with
count `< (e+1) log r / log(2l)`; as in D1 their allowance sum is
`< 2 d log r / log(2l) < min(1/(2X), delta/2)` by the choice of
`l`. Deficit units: `e < dl` units at promise `16 r e` cost
`< 4 dl/(16 r) < 1/(2X)` for `r > 8 d l X`— absorbed into the
choice of `x`. Total: item 2 holds with room. Cleanness was built
into (ii)–(iii). `e` is even (`d, l` odd). QED.

*(b) Unit channel* (needed when `p - 1` is a power of 2, i.e. `p`
Fermat): impose `r = 1 (mod p)` but `r^p != 1... ` precisely: choose
the lift class mod `p^2` with `v_p(r - 1) = 1`, set `e + 1 = p l`
with `l` as above. By (F2), `v_p(sigma(r^e)) = v_p(p l) = 1`. The
small block is `Phi_p(r)` (degree `p - 1`, fixed since `p` is
fixed); everything else is as in (a) with `d` replaced by `p`. QED.

**Lemma T (tuning).** Let `A` be a seed with protected set `P`, and
let `0 < u < u_0(P)` (explicitly, `u_0 = 1/(2 x_1(|P|))` with `x_1`
from (F4)). Then there is a one-slot clean extension `A' = A +
(r, l-1)` with added weight in `(u, 2u)` whose new obligations have
total allowance `< u^2`.

*Proof.* By (F4) the interval `(1/(2u), 1/u]`, of ratio 2, contains
more than `|P|` primes; pick `r` in it, `r` not in `P`. Then (F3)
pins the weight: `log h(r^{l-1}) in (1/r - r^{-l}, 1/(r-1)) subset
(u, 2u)` for any `l >= 3` (the `r^{-l}` correction is dwarfed).
Choose `l` prime, `l` not dividing `r - 1`, with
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

**Lemma U (union).** Run rounds from a valid seed `A_0`: each round
discharges the current generation (Lemma B) and then tunes once
(Lemma T) with `u` chosen in `(g/3, g/2)`-window terms so that the
post-round gap satisfies `g' in (g/10, 2g/3)`, while maintaining
`Pool < g/4` (possible: discharges only shrink the pool;
tuner adds `< u^2 < g^2`; the explicit induction is routine). Then:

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

## 4. Loose ends the review should attack

1. Proposition S: the citation must be pinned and its hypotheses
   (prime arguments, fixed modulus, cyclotomic product F, the
   `T(r)` normalization) matched exactly. This is the single
   external analytic input. A fallback that avoids prime arguments
   for feeders (using semiprime bases) would need the slot notion
   generalized — NOT undertaken.
2. Lemma U's induction (`Pool < g/4` maintained while tuning) is
   sketched in one line and should be written out.
3. D2's constant bookkeeping (the interplay of `x`, `l`, `X`,
   `delta`) is fiddly; an error there is repairable but must be
   caught.
4. The Euler slot of the seed is never touched; confirm no
   obligation type ever requires odd-exponent additions.
5. The allowance constant 4 matches `C_BUDGET` in
   `checks/barrier_witness.py`; the seed-validity inequality
   (headroom > pool) is exactly what Lemma U consumes at round 0.
