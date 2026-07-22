# Round 7: representation tournament

## The bottleneck (fixed for the whole round)

Let `N = prod p_i^{e_i}` be odd with distinct primes `p_i`. Then `N` is
perfect iff the **valuation-balance system** holds: for every prime `q`,

```text
sum_i v_q(sigma(p_i^{e_i})) = e_q + [q = 2],
```

where `e_q` is the exponent of `q` in `N` (zero if `q` is not in the
support). This system, together with positivity, primality, distinctness,
and the trivial identity `sigma(p^e) = prod_{d | e+1, d>1} Phi_d(p)`, is
*equivalent* to `sigma(N) = 2N`: one direction is multiplicativity of
`sigma` plus taking `v_q`; the converse holds because two positive
integers with identical valuations at every prime are equal. Every
formulation below is a representation of this one system, but their
transfers are NOT uniformly exact (adversarial review, 2026-07-22). Each
entry classifies its own transfer honestly:

- **equivalence** (two-way) only where every ingredient of the balance
  system is retained and realizability by actual primes remains part of
  the object: F1 as constructed from prime components;
- **sound exclusion** (one-way: an infeasibility certificate excludes the
  class, satisfiability proves nothing): F3, F6, F8;
- **reweighting or renaming of F1** until a genuinely new tool is
  applied: F2 (no capacities yet), F4 (the LTE formula itself), F5
  (until an actual S-unit theorem is invoked);
- **exact numerology without structure**: F7 — the count identity is
  exact, but no map, involution, or quotient currently realizes it.

Two controls every formulation must handle:

- **Even-perfect control** `2^{k-1} M` with `M = 2^k - 1` prime: the system
  balances (`sigma(2^{k-1}) = M`, `sigma(M) = 2^k`).
- **Descartes control** `3^2 7^2 11^2 13^2 22021`: honest refactoring
  `19^2 * 61` breaks balance (a computable deficit vector); the spoof form
  hides the deficit inside the composite base `22021`. A formulation must
  locate the dishonesty at the composite base, not merely fail opaquely.

## The eight formulations

### F1. Cyclotomic factor hypergraph

**Object.** Directed multigraph whose vertex set is the support, `{2}`,
and every emitted prime (an unbalanced candidate can emit primes outside
its support; the audit graph must contain them). Vertex `(p, e_p)` emits,
for each `d | e_p + 1`, `d > 1`, edges to the prime factors `q` of
`Phi_d(p)`, labeled by `(d, v_q(Phi_d(p)))`. Balance = weighted in-degree
of `q` equals `e_q + [q=2]`.

**Transfer.** Equivalence, but only for graphs constructed from actual
prime components: an OPN is precisely a balanced such graph on distinct
odd primes with one Euler slot. An abstract balanced graph is NOT an OPN
until cyclotomic realizability by concrete primes is exhibited.

**Key visible structure.** Edge targets are constrained by `d`. Precisely
(Nagell's lemma; stated as Lemma 2.3 of Voight's survey, which attributes
it to Nagell's 1951 textbook — the separate existence statement for
primitive divisors is Bang/Birkhoff–Vandiver, Voight's Prop. 2.6):
suppose `q` is prime,
`q` does not divide `p` (automatic here, since `Phi_d(p)` divides
`p^d - 1`), `d > 1`, and `q | Phi_d(p)`. Write `m = ord_q(p)`. Then
`d / m` is a power of `q` (possibly `q^0 = 1`), and:

- if `d = m` (primitive case), `d | q - 1`, so `q ≡ 1 (mod d)`;
- if `d = m q^j` with `j >= 1` (non-primitive case) and `q` is odd, then
  `v_q(Phi_d(p)) = 1` exactly (the exceptional case is `q = 2`, `d = 2`).

Non-Euler slots have even `e`, so `e+1` is odd, so **all their emission
labels `d` are odd**, and every order `m` occurring divides an odd `d`.
Consequently a prime `q` whose `q - 1` is a 2-power (Fermat prime:
3, 5, 17, 257, 65537) admits no feed with `m > 1` from a non-Euler slot
(`m` would have to be odd and divide `q - 1`); its valuation can be fed by
a non-Euler slot only through the `m = 1` channel `p ≡ 1 (mod q)` with
`q | e_p + 1`, where exactly `v_q(sigma(p^{e_p})) = v_q(e_p + 1)`. The
Euler slot (odd `alpha`, `alpha + 1 ≡ 2 (mod 4)`) can use only orders
`m ∈ {1, 2}` at a Fermat prime. **This feeding identity is known**: it is
Pomerance's lemma (Pomerance 1974; stated as Lemma 2.5 in Voight's OPN
survey, with attribution), and the same Fermat-prime valuation machinery
is used extensively by Nielsen. It carries no novelty; its role here is
as a row generator for F3.

**Cheapest falsifier.** Compute feed graphs for the controls; verify the
Fermat-prime channel lemma numerically over a large exact grid.

**Stopping rule.** If after the channel census no graph invariant emerges
beyond restating lifting-the-exponent, park it.

### F2. Divisibility-poset flow

**Object.** The same linear system read as a circulation: node `(p_i, e_i)`
has supply `log sigma(p_i^{e_i})`, distributed to prime nodes `q` in
amounts `v_q(...) log q`; conservation demands inflow `e_q log q` at each
support prime and exactly `log 2` at the sink `2`.

**Transfer.** A row-wise reweighting of the balance system — sound, but
this is NOT yet an integral circulation (the edge weights are real
multiples of logs) and no capacities are defined, so F2 is currently F1
with weights, not a distinct mechanism. It earns separate status only if
a capacity structure is defined that makes min-cut arguments available.

**Target.** A max-flow/min-cut obstruction: a cut whose capacity (bounded
by cyclotomic growth, e.g. `sigma(p^e) < p^{e+1}/(p-1)`) is below the
demand it must carry, for a structurally described class.

**Cheapest falsifier.** LP feasibility at shape level (no primality). If
the relaxation is always feasible, pure flow cannot obstruct alone and the
value of F2 is only as a language for F3 duals.

**Stopping rule.** One session of LP experiments; keep only if some cut
beats the classical abundance cut `sum log(sigma/p^e) = log 2`.

### F3. Valuation-balance LP duality (obstruction-oriented)

**Object.** Certificates of infeasibility for an explicitly defined
system, in exact rational/integer arithmetic — no logarithms anywhere.
Fix a class `C` described by: a finite set of required primes with
exponent constraints, residue constraints, and an unknown remainder of
the support. The available rows are:

- *valuation rows* (integer equations): for each prime `q`,
  `sum_i v_q(sigma(p_i^{e_i})) = e_q + [q=2]`;
- *Pomerance rows* (integer equations linking valuation demand to
  residue-class counts): for Fermat `q`,
  `e_q = eps + sum_{p ≡ 1 (q)} v_q(e_p + 1)`;
- *abundance rows* (exact rational inequalities, compared by
  cross-multiplication of integers): for any sub-multiset `T` of the
  components, `prod_{T} sigma(p^e)/p^e <= 2`, strict for proper `T`; and
  the deficiency bound `prod_{supp} p/(p-1) > 2`.

A certificate is a finite case tree over residues, orders, and exponent
classes in which every leaf is closed by an integer-arithmetic
contradiction among these rows. "LP duality" is only the *search
heuristic* for finding leaf-closing nonnegative rational row weights;
the certificate itself never contains a real number. This is exactly the
schema `verify_branch_ledger.py` already implements for the abundance
rows alone; F3 adds the valuation and Pomerance row types.

**Transfer.** Sound exclusion (one-way): a verified certificate excludes
every OPN in `C`. Feasibility of the relaxation says nothing.

**Bar (literature, verified against the primary source 2026-07-22).**
The closest existing machinery is not abstract LP duality but certified
factor-chain proof trees. Voight's survey (Props. 3.1, 3.6 and Theorem
4.1: `omega(N) = 8` implies `5 | N`) already deploys exactly the
combination proposed here — quantitative Pomerance-row feeder counting
plus abundance bounds `h(...) < 2` / `> 2` — and Ochem–Rao and Nielsen
industrialized it. An F3 result counts only if its certificate closes a
class not already closed by that machinery — not merely because the
proof tree is rewritten as a dual vector.

**Target.** Close a class that pure excess cannot. Baseline computed this
round: `{3,5,7}` is the *only* triple with entries `<= 300` closed by pure
minimal-abundance excess (`verify_branch_ledger.py --classify 300`). The
target is a mixed certificate (abundance row + a `v_q` row, e.g. the `v_2`
row that encodes Euler parity, or a Fermat-prime row from F1) closing a
pair or triple outside that list.

**Cheapest falsifier.** Reproduce 105 in the LP language; then run exact
rational LP over small classes.

**Stopping rule.** If mixed duals close nothing beyond classically known
exclusions (Steuerwald/McDaniel-type) in two sessions, record and stop.

### F4. r-adic sigma-dynamics

**Object.** For each small prime `r`, the map `(p, e) -> v_r(sigma(p^e))`
via lifting the exponent: for `q` odd, `q` coprime to `p`, with
`d = ord_q(p)`:

```text
v_q(sigma(p^e)) = [d | e+1, d > 1] * (v_q(p^d - 1) + v_q((e+1)/d))
                 + [d = 1] * v_q(e+1).
```

Caveat (review): this is NOT a function of `p mod r^k` and `e mod ord`
for any fixed `k` — the valuations `v_q(p^d - 1)` and `v_q(e+1)` are
unbounded, so any finite-precision residue model truncates and must say
so. The `r = 2` row of the balance system forces Euler's theorem
(`q ≡ alpha ≡ 1 (mod 4)`). The formulation asks what the `r = 3, 5` rows
force.

**Transfer.** Sound congruence restrictions on any OPN; but mechanically
this is the same LTE content as F1, so F4 is a distinct mechanism only if
a genuinely dynamical tool (iteration, invariant measure, cycle
structure) is brought to bear, which has not happened yet.

**Cheapest falsifier.** Symbolically enumerate the `r = 3` row over
residue shapes; compare against Touchard-type congruences
(`N ≡ 1 (mod 12)` or `N ≡ 9 (mod 36)`) from the literature.

**Stopping rule.** If rows `r > 2` only re-derive known congruences, cite
and stop.

### F5. Norm / S-unit formulation (construction-oriented)

**Object.** `Phi_d(p) = Norm_{Q(zeta_d)/Q}(p - zeta_d)`. The balance
system says: the set `S = support ∪ {2}` must make every
`Norm(p_i - zeta_d)` (for `d | e_i + 1`) an `S`-unit, with the product of
norms equal to `2N`. An OPN is a solution of an `S`-unit norm equation in
which `S` is exactly the primes appearing.

**Transfer.** The norm identity is exact, but the S-unit condition is
only *closure* (support containment), which is necessary, not
sufficient: the exact valuation demands and exponent equations remain
after closure, so "only primality remains" was an overclaim. F5 is F1
renamed through norms until an actual S-unit finiteness or construction
theorem is applied. Construction direction: pick a cyclotomic field and
a small prime set `S` engineered (splitting conditions, as in the
unit-distance counterexample's class-field trick) so that many
`p - zeta_d` are `S`-units, then attack the remaining balance equations
inside that controlled support.

**Cheapest falsifier.** Express both controls this way; audit against
Heath-Brown's `N < 4^{4^k}` for `omega = k` (if the S-unit view only
re-derives that finiteness, it needs a genuinely constructive twist to
survive).

**Stopping rule.** If no explicit field/S pair makes even a three-slot
closed configuration (ignoring primality) after two sessions, park.

### F6. Order-matrix combinatorics

**Object.** The matrix `O[q][p] = ord_q(p)` over distinct support pairs
`q != p` (the diagonal is undefined and excluded). The balance system
constrains only: which `O`-entries divide which `e_p + 1`, the residues
`q mod d`, and the LTE valuations. Forget the primes; keep the matrix,
the exponent multiset, and the compatibility conditions
(`O[q][p] | q - 1`, symmetry-free otherwise).

**Transfer.** One-way relaxation only: every OPN induces an admissible
order matrix, so a class of matrices shown unsatisfiable excludes the
corresponding OPN class; but admissibility is far from sufficient for
simultaneous realization by actual primes, so a satisfiable matrix
proves nothing.

**Target.** A finite combinatorial obstruction, e.g. shapes where the
demand rows cannot be covered by any assignment of odd orders.

**Cheapest falsifier.** Extract matrices for the controls; run a small
exact CSP over shapes with `omega <= 4` and verify it is UNSAT for reasons
*independent of* size bounds (else it adds nothing to Nielsen's
`omega >= 10`).

**Stopping rule.** If shape-level CSP is satisfiable for essentially all
matrices once primality is dropped, the representation lacks power; record.

### F7. Projective-count double cover (construction-oriented)

**Object.** `sigma(p^e) = #P^e(F_p)` (points of projective `e`-space).
So `sigma(N) = 2N` reads: the finite set
`X = P^{e_1}(F_{p_1}) x ... x P^{e_k}(F_{p_k})` has exactly twice the
cardinality of its open cell `A^{e_1} x ... x A^{e_k}` (which has `N`
points). An OPN is a product of projective spaces over distinct odd prime
fields that is a *combinatorial double cover* of its big cell.

**Transfer.** Exact numerology WITHOUT structure: the fields have
distinct characteristics, so `X` is a product of finite sets, not a
variety over a common field, and no map, involution, or quotient
currently realizes the factor 2. The research content is whether one
can. Control, stated correctly (an earlier draft wrongly localized the
doubling at the point at infinity): for even perfects
`X = P^{k-1}(F_2) x P^1(F_M)` with `M = 2^k - 1`, indeed `|X| = 2N`, but
the doubling is multiplicative across the factors — the first
contributes ratio `M / 2^{k-1}` relative to its big cell and the second
`2^k / M`, and only the product is 2. The boundary decomposes as
`P^{k-2}(F_2) x A^1(F_M)` (size `(2^{k-1}-1) M`) plus
`P^{k-1}(F_2) x {inf}` (size `M`); the infinity piece is only `M` of the
`N` boundary points. The strongest adjacent canonical structure found is
Singer's theorem (1938): `P^e(F_p)` carries a cyclic collineation acting
regularly on its `sigma(p^e)` points — but it does not preserve the big
cell or produce the required 2-to-1 quotient.

**Target.** A mark/forget or covering construction (Jacobian-lesson
style) on these point sets whose existence/nonexistence forces valuation
constraints — at minimum a geometric re-derivation of Euler parity via
fixed-point counting of an involution on `X`.

**Cheapest falsifier.** Construct the involution explicitly for even
perfects; attempt it for Descartes-honest and observe the exact
obstruction.

**Stopping rule.** If after two sessions the doubling has no equivariant
realization beyond the numerical identity, park it.

### F8. Residue-shape constraint model (global SAT/CSP)

**Object.** A finite model: choose `omega`, an exponent multiset, and for
each slot a residue vector mod `M = lcm(small d)` plus order variables;
impose only *necessary* conditions from F1/F4 (odd-order emission,
Fermat-prime channels, `v_2` row, and the abundance bounds stated with
their truncation explicit: `prod_{supp} p/(p-1) > 2`, and for every
*proper* sub-multiset `T` of components
`prod_T sigma(p^e)/p^e < 2` — the full product equals 2 exactly, so
strictness holds only for proper `T`). UNSAT for a shape class excludes
it unconditionally.

**Transfer.** Sound exclusion only ("exact for UNSAT" means the
implication is sound, not that the model is an equivalence). SAT tells
nothing.

**Cheapest falsifier.** The model must be SAT on shape classes containing
the known lower-bound frontier (else the encoding is wrong).

**Stopping rule.** If UNSAT results only reproduce classical exclusions,
fold the encoding into F3 and stop.

## Round protocol

Initial cheap experiments live in `checks/tournament_lab.py`
(self-tested; note its primality caveat: sympy `isprime` is deterministic
below `2^64` and BPSW probable-prime above — census results involving
larger factors are BPSW-grade, not certificate-grade). Survivor policy
after the 2026-07-22 adversarial review: F3 is safe to explore as a
certificate language using the known Pomerance row, with the bar set by
Ochem–Rao/Nielsen factor-chain machinery. F7 is NOT safe to deepen until
a nontrivial canonical equivariant structure compatible with the big cell
is exhibited (Singer's cyclic action is the only adjacent lead and does
not suffice). F2, F4, F5 are currently repackagings of F1; F6 and F8 are
forgetful relaxations; none should be deepened before F3 reports.

## References for this round

Attributions below were verified against Voight's PDF directly on
2026-07-22 (his reference [21] is the Pomerance paper; his Lemma 2.5
cites it; his Lemma 2.3 cites Nagell [19]).

- C. Pomerance, "Odd perfect numbers are divisible by at least seven
  distinct primes," Acta Arith. 25 (1974), 265–300. (Source of the
  Fermat-prime feeding lemma = Voight's Lemma 2.5.)
- T. Nagell, *Introduction to Number Theory*, Wiley, 1951, 164–168.
  (Order/valuation dichotomy for `Phi_n` mod `q` = Voight's Lemma 2.3.)
- J. Voight, "On the nonexistence of odd perfect numbers" (1999, rev.
  2001): Lemmas 2.3–2.5, Props. 2.6, 3.1, 3.6, Theorem 4.1
  (`omega = 8` implies `5 | N`).
  https://jvoight.github.io/articles/opn-mass-rev-060211.pdf
- P. P. Nielsen, "Odd perfect numbers, Diophantine equations, and upper
  bounds," Math. Comp. 84 (2015). (Fermat-prime valuation machinery at
  scale.)
- J. Singer, "A theorem in finite projective geometry...", Trans. AMS 43
  (1938). (Cyclic regular action on `P^e(F_p)`.)
