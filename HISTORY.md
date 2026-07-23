# Research history and evidence

This file is the compact durable record of what the project has tried, what
survived verification, and what was learned. It replaces the old round logs,
constraint registry, and angle list. The original detailed chronology remains
available in git history through commit `d97d78d`.

## Published baseline

Here `omega(N)` counts distinct prime factors and `Omega(N)` counts prime
factors with multiplicity.

- Ochem and Rao proved `N > 10^1500`, `Omega(N) >= 101`, and that the largest
  prime-power component exceeds `10^62` (*Math. Comp.* 81 (2012), Theorems
  1–3). [DOI](https://doi.org/10.1090/S0025-5718-2012-02563-4) ·
  [author copy](https://www.lirmm.fr/~ochem/opn/opn.pdf)
- Nielsen proved `omega(N) >= 10` (*Math. Comp.* 84 (2015), Theorem 3.8).
  [DOI](https://doi.org/10.1090/S0025-5718-2015-02941-X) ·
  [author copy](https://mathdept.byu.edu/~pace/BestBound_web.pdf)
- Goto and Ohno proved that the largest prime factor exceeds `10^8`
  (*Math. Comp.* 77 (2008), Theorem 1.1).
  [DOI](https://doi.org/10.1090/S0025-5718-08-02050-4) ·
  [expanded paper and programs](https://www.ma.noda.tus.ac.jp/u/tg/perfect/perfect.pdf)
- Ochem and Rao proved `Omega(N) >= 2*omega(N) + 51` (*Math. Comp.* 83
  (2014), Theorem 2).
  [DOI](https://doi.org/10.1090/S0025-5718-2013-02776-7) ·
  [author copy](https://www.lirmm.fr/~ochem/opn/opnf.pdf)

Later bounds `N > 10^2200` and `Omega(N) >= 115` appear on an author project
page, but this repository has not located a frozen proof artifact adequate to
audit them. Do not treat those values as a reproduced baseline.

## Adjacent literature that shaped the program

- Descartes's 1638 near-miss is
  `3^2 * 7^2 * 11^2 * 13^2 * 22021`, where
  `22021 = 19^2 * 61`. Dittmer proved that it is the only positive odd spoof
  with fewer than seven quasi-prime factors (*Math. Comp.* 83 (2014), Theorem
  6.1). [DOI](https://doi.org/10.1090/S0025-5718-2013-02793-7)
- The BYU Computational Number Theory Group constructed rich infinite
  families of generalized odd spoof factorizations and proved finiteness at a
  fixed number of bases. Their definition permits negative, repeated, and
  non-coprime bases. This is the central warning that multiplicativity alone
  is too permissive. [DOI](https://doi.org/10.1016/j.jnt.2021.07.028) ·
  [author copy](https://mathdept.byu.edu/~pace/Spoof_web.pdf)
- Tóth's broader positive one-slot computation found no odd spoof other than
  Descartes through non-pseudo-prime component `10^12`.
  [DOI](https://doi.org/10.12921/cmst.2021.0000005)
- Battiato and Borho exhibited odd amicable pairs not divisible by three. The
  checked example `(12285,14595)` has common factor `105`, which weakens its
  usefulness as a local fixed-point model.
  [DOI](https://doi.org/10.1090/S0025-5718-1988-0929559-5)

## Lessons from recent AI-assisted mathematics

The project reviewed several primary records current to 21 July 2026. They
show multiple distinct discovery modes rather than a single phenomenon called
"AI solving mathematics."

- **Representation change:** GPT-5.4 Pro's solution of Erdős problem #1196
  introduced a Markov-chain method on the divisibility poset. The decisive
  choice was the von Mangoldt transition weight, which fits the target
  `1/(n log n)` through the exact divisor identity for `Lambda`. Human authors
  then generalized and digested the idea into a framework resolving several
  further conjectures. [paper](https://arxiv.org/abs/2605.00301) ·
  [Tao's account](https://terrytao.wordpress.com/2026/05/03/primitive-sets-and-von-mangoldt-chains-erdos-problem-1196-and-beyond/)
- **Persistent cross-field construction:** the autonomous unit-distance
  counterexample generalizes the Gaussian-integer lattice idea to high-degree
  CM fields, using prescribed splitting in class-field towers to create
  exponentially many norm-one directions. The released reasoning trace is
  long and repeatedly identifies and abandons plausible but inadequate
  constructions before the correct entropy balance appears. External experts
  simplified and strengthened the result afterward.
  [proof and provenance](https://cdn.openai.com/pdf/74c24085-19b0-4534-9c90-465b8e29ad73/unit-distance-proof.pdf) ·
  [human remarks](https://arxiv.org/abs/2605.20695) ·
  [explicit exponent](https://arxiv.org/abs/2605.20579)
- **Diverse portfolio plus adversary:** GPT-5.6 Sol Ultra's cycle-double-cover
  proof used up to 64 agents. Its prompt explicitly required independent
  approach families, delayed cross-pollination, concrete missing lemmas, and
  audits for circular reductions and global compatibility. The surviving proof
  converts a nowhere-zero `F_2^3` flow into an exact-two cycle cover via an
  elementary linear system. It has independent human expositions and a Lean
  formalization.
  [prompt](https://cdn.openai.com/pdf/04d1d1e4-bc75-476a-97cf-49055cd98d31/cdc_prompt.pdf) ·
  [proof](https://cdn.openai.com/pdf/04d1d1e4-bc75-476a-97cf-49055cd98d31/cdc_proof.pdf) ·
  [Oum exposition](https://arxiv.org/abs/2607.16356) ·
  [Lean repository](https://github.com/openai/cdc-lean)
- **Computation as a structure microscope:** Claude's attack on Knuth's cycle
  decomposition tried linear formulas, DFS, fiber coordinates, backtracking,
  and simulated annealing. At exploration 31 it compressed small solutions
  into a uniform rule for every odd parameter. Knuth supplied the proof and
  later exact enumeration showed that hundreds of nearby generalizable rules
  existed. The force was moderate and targeted at learning where to look, not
  enumerating the full construction space.
  [Knuth's account](https://cs.stanford.edu/~knuth/papers/claude-cycles.pdf)
- **Expert dialogue exposing a latent invariant:** Parisi and Zamponi used
  Claude to reproduce old numerical calculations and then asked it to explain
  the observed identity `a+b=1`. The initial proof had errors, but its central
  idea survived human correction; the result was already latent in the scaling
  equations rather than dependent on a large external search.
  [paper](https://arxiv.org/abs/2606.03300) ·
  [released conversations](https://zenodo.org/records/20633432)
- **Closure first, then a minimal facet:** a released GPT-5.6 transcript on
  the Dinitz--Garg--Goemans cost conjecture used four terse user prompts but
  about five hours and twenty-four minutes of research. The model twice
  reported failure, identified path splicing and source-prefix borrowing as
  fatal transfer gaps, and only then produced a seven-vertex certificate. Its
  final mechanism is the stable-set inequality of a triangle, not the larger
  braid and cube searches which preceded it. This repository independently
  enumerated all six source--terminal paths and eight routings and reproduced
  fractional cost 58 versus minimum good integral cost 60. The latest primary
  source checked, published in January 2026, still called the conjecture open;
  external audit and publication are still required before making a settled
  historical claim. The durable OPN lesson is to include every completion
  operation in the representation before trusting a local obstruction.
  [released transcript](https://chatgpt.com/share/6a60b2eb-0b64-83ee-9c76-7931ca1de063) ·
  [January 2026 status source](https://doi.org/10.1137/1.9781611978964.42)
- **Formal long-tail sweep:** AlphaProof Nexus formally attacked 353 listed
  open Erdős problems and resolved nine; a simpler generate-and-Lean-check loop
  replicated all nine successes at higher cost. This is evidence that breadth,
  persistence, and a hard verifier can harvest attention-limited problems. It
  is not evidence that nine uniformly difficult frontier problems fell: the
  Erdős project itself warns about uneven difficulty, weak literature review,
  selection bias, ambiguous statements, and prior results discovered only
  after an AI proof.
  [DeepMind paper](https://arxiv.org/abs/2605.22763) ·
  [proof artifacts](https://github.com/google-deepmind/alphaproof-nexus-results) ·
  [Erdős-project caveats](https://github.com/teorth/erdosproblems/wiki/Disclaimers-and-caveats)
- **Mixed orchestration rather than autonomous novelty:** Erdős problem #1026
  combined human reformulation, exact small values, an autonomous Lean proof,
  AlphaEvolve optimization, pattern recognition, literature search, and a
  final synthesis. The first AI proof was close to existing work; the
  optimization run was most valuable for revealing a sharper pattern.
  [Tao's reconstruction](https://terrytao.wordpress.com/2025/12/08/the-story-of-erdos-problem-126/)

Tao's useful division is proof generation, proof verification, and proof
digestion. AI and formal tools can make the first two much faster while the
third remains an expert bottleneck. For this repository, "digestion" means an
independently explainable mechanism, a correct statement and transfer audit,
literature context, and consequences for the next OPN question—not merely a
passing checker. [Tao's discussion](https://mathstodon.xyz/@tao/116450581967483825)

The durable strategic conclusion is that the earlier OPN scans optimized
inside inherited coordinates. The better bet is a portfolio search over
coordinates themselves, with small computation used to expose invariants and
exact verification retained as the rejection engine. Factor-chain motifs are
one promising representation, not the program's identity.

## Candidate checker

`checks/verify_candidate.py` accepts a factored representation, validates its
shape and parity, checks stated factors for primality, and computes the divisor
sum exactly. Its self-tests cover malformed input, oversized integer tokens,
altered Descartes regressions, and provisional large-base primality.

```bash
python3 checks/verify_candidate.py --selftest
```

The Descartes regressions pin

```text
m = 3003
sigma(m^2) = 18035199
2*m^2 - sigma(m^2) = 819
k = 22021 = 19^2 * 61
```

and reject both the spoof representation and the honest composite
factorization as odd perfect numbers.

## Certificate-release audit

The project audited release `C-small-2026-07` at commit
`4f59cde9ca5b0562565109ff562130770ba92b7c` of the certificate repository for
arXiv:2607.04365.

The durable findings are:

- twelve manifest entries do not match their SHA-256 hashes, although the five
  entry points print their advertised exhaustion lines;
- the released wrappers read tail bounds `B` and `M` and verify the resulting
  abundance inequality, but do not derive the branch-specific cardinality
  bound represented by `M`;
- provenance-like q=5 fields and all six q=7 symbolic tail statements can be
  destroyed without rejection; and
- every q=11, q=13, and q=17 terminal tail has a two-slot kernel with
  `B=59, M=18`, giving total support budget 20, while the paper itself invokes
  `omega(N) >= 27` on those branches. Thus those terminal inequalities close
  only a region already excluded by the paper's support floor and do not
  certify the advertised branches.

The audit does not decide whether the branch-closure propositions are true or
whether the authors possess an unreleased proof. The local `(B,M)` schema is
insufficient by itself; a sound repair could attach a genuine count theorem or
a proof-carrying factor chain. The existing `verify_branch_ledger.py` is only a
small abundance-ledger prototype, not that full repair.

See `reports/REPORT_2607_04365.md` and reproduce with a fresh pinned checkout:

```bash
python3 checks/audit_2607_04365.py CHECKOUT
python3 checks/audit_tail_count_provenance.py CHECKOUT
python3 checks/audit_tail_budget_vacuity.py CHECKOUT
```

## Exponent-one quotient census

For `N=m^2 k` with distinguished exponent one, multiplicativity forces

```text
k = sigma(m^2) / (2*m^2 - sigma(m^2)).
```

Two independent exact implementations enumerated every positive odd
`m <= 10^9`. The only integral positive-denominator quotients were `(1,1)` and
Descartes's `(3003,22021)`; neither gives an odd perfect number.

```bash
python3 checks/verify_exp1_census.py \
  results/exp1_segmented_1b.jsonl results/exp1_recursive_1b.jsonl
```

Lesson: integrality is extremely sparse in this branch at ordinary scales.
Another consecutive scan is not a promising discovery method, and the result
says nothing about distinguished exponents `5,9,13,...`.

## Positive spoof skeletons and local moves

The completed structural and computational results are:

- Raising or keeping a positive base's exponent while adjoining positive
  bases is sign-obstructed. The one-adjoin solution is the negative base from
  the BYU expansion identity. Exponent lowering and coordinated changes are
  not covered.
- For `A(t)=(t^2+t+1)/t^2`, the equation `A(x)=A(y)A(z)` has no integer
  solutions with `3 <= x < y <= z`; the discriminant is squeezed between
  consecutive squares.
- A reversed exact enumeration finds no nontrivial
  `A(x1)A(x2)=A(y)A(z)` for minimum base `x1 <= 300`, with `x2` unbounded.
  Global two-to-two emptiness remains open.
- The positive pairwise-coprime one-slot class is complete through five
  squared bases; Descartes is the only member. The six-base attempt examined
  about `5.1e8` nodes, found no member, and stopped with 1,496 exact residual
  equations. It is incomplete.
- For every odd core `m <= 10^6`, the two-slot repair equation has only the
  four re-slotted descriptions of Descartes; the core `m=3003` admits none.

Relevant commands:

```bash
python3 checks/verify_growth_obstruction.py
python3 checks/verify_exchange_obstruction.py --deep
python3 checks/enumerate_oneslot_spoofs.py --selftest
python3 checks/scan_twoslot_repair.py --selftest
```

Lesson: these results close several natural local constructions but do not
restrict all odd perfect numbers. The program was producing increasingly
precise facts about a neighboring formal system. It is now frozen absent a
transfer lemma.

## Prototype proof ledger

`checks/verify_branch_ledger.py` verifies the classical abundance argument that
no odd perfect number is divisible by `105`: split according to whether 5 is
the Euler prime, then exact minimal abundance already exceeds 2 in both cases.
It also finds `{3,5,7}` to be the only odd-prime triple with entries through 300
that this pure excess schema closes.

The prototype deliberately rejects asserted count leaves, but it does not yet
implement recursive forced cofactors, cyclotomic orders, pure rows, or child
archives. It should not be described as a complete repair for the audited
certificate release.

```bash
python3 checks/verify_branch_ledger.py
python3 checks/verify_branch_ledger.py --classify 300
```

## Round 7: representation tournament (2026-07-21)

The tournament required by the operating model was opened.
`reports/TOURNAMENT_R7.md` fixes one bottleneck — the valuation-balance
system `sum_i v_q(sigma(p_i^{e_i})) = e_q + [q=2]` for all primes `q`,
equivalent to `sigma(N) = 2N` — and represents it through eight mechanisms:
cyclotomic factor hypergraph (F1), divisibility-poset flow (F2),
valuation-balance LP duality (F3), r-adic sigma-dynamics (F4), norm/S-unit
formulation (F5), order-matrix combinatorics (F6), projective-count double
cover (F7), and a residue-shape constraint model (F8). Each entry states
its exact OPN transfer, target object, cheapest falsifier, and stopping
rule.

`checks/tournament_lab.py` is the shared lab: exact arithmetic via sympy,
self-tests covering the cyclotomic product identity, a
lifting-the-exponent valuation grid, even-perfect controls, tampering, and
both Descartes controls. The ledger localizes the Descartes spoof's
dishonesty exactly: surplus 2 at 19 and 1 at 61 against deficit 1 at the
composite pseudo-base 22021.

First structural pattern, verified on an exact grid in the self-test and
by a per-cyclotomic-factor feed census (725 feeds at `p<=120, e<=16`,
every feed checked against the closed LTE formula):

- non-Euler slots (even exponent, odd `e+1`) emit only odd-order
  cyclotomic feeds, so a Fermat prime `q` (with `q-1` a 2-power) receives
  no feed of order `> 1` from them; its valuation is paid only through
  the unit channel `p = 1 (mod q)`, `q | e_p + 1`, contributing exactly
  `v_q(e_p + 1)`, or by the Euler slot (where `ord_q(q0)` must be 1 or 2
  since `v_2(alpha+1) = 1`);
- the census matched the prediction exactly: 17 first acquires a feed at
  `e = 16` (only `(p,e) = (103,16)` for `p <= 120`), and 3, 5, 17 were
  fed only through the unit channel.

This identity is **Pomerance's lemma** (Pomerance, Acta Arith. 25 (1974);
stated with attribution as Lemmas 2.3–2.5 of Voight's OPN survey, and
used extensively by Nielsen). No novelty. Its programmatic value is as a
certificate row type for F3: it turns valuation demand at
3, 5, 17, 257, 65537 into weighted counts of support primes in residue
class `1 mod q`, which pure abundance certificates lack. The `v_2` row
was also confirmed to force the Euler shape on 2000/2000 random odd
factorization shapes.

An adversarial external review (Codex, 2026-07-22) audited the round and
its findings were adopted:

- the valuation-balance equivalence and the feeding derivation are
  correct, but the lemma is Pomerance's (above), and the tournament
  document's global "every transfer is exact" claim was wrong — F2/F4/F5
  are currently repackagings of F1, F6/F8 are one-way relaxations, and
  F3-style certificates are sound exclusions only;
- F7's even-perfect explanation ("the doubling comes from the point at
  infinity") was false: the doubling is multiplicative across factors
  (`M/2^{k-1} * 2^k/M = 2`), and the infinity piece is only `M` of the
  `N` boundary points; Singer's 1938 cyclic action is the only adjacent
  canonical structure found, and it does not preserve the big cell. F7 is
  parked; the construction slot passed to F5;
- the lab had real defects, all fixed with regression tests: an
  infinite loop at `v(q, 0)`, missing contracts in `lte_sigma_valuation`
  (`q=2` and composite `q` accepted, `q | p` raising instead of
  returning 0), `balance_ledger` silently producing wrong ledgers on
  repeated bases (e.g. `[(2,1),(2,1),(7,1)]` for 28), base 1, and
  nonpositive exponents, and a census that merged primitive with
  non-primitive contributions (e.g. `v_7(Phi_3(11))` vs
  `v_7(Phi_21(11))` inside `sigma(11^20)`) — the census is now
  per-cyclotomic-factor with three channels (primitive/unit/mixed);
- the lab's "exact" claim was softened honestly: sympy primality is
  deterministic below `2^64` and BPSW probable-prime above, so census
  results involving larger factors are BPSW-grade;
- the exact honest-Descartes deficit vector is pinned in the self-test:
  `{3: +1, 7: -1, 11: -2, 13: -1, 31: +1, 127: +1}`;
- the Goto–Ohno DOI suffix above was corrected (`02050-4`);
- baseline citations (Ochem–Rao 2012/2014, Nielsen 2015, Dittmer, Tóth,
  Heath-Brown `N < 4^{4^k}`) were independently verified as accurate;
- the bar for F3 is the certified factor-chain machinery of Ochem–Rao
  and Nielsen, which already combines forced factors, cyclotomic
  congruences, Fermat-prime valuation propagation, and abundance bounds;
  an F3 result counts only if it closes a class that machinery does not.

The review's attributions were then verified against the primary source
(Voight's PDF read directly, 2026-07-22): his Lemma 2.5 is the
Fermat-prime valuation formula and cites Pomerance's Acta Arith. 25
(1974) paper as reference [21]; his page-3 remark states the census
observation verbatim ("in the multiplicative group modulo such a prime,
no number can have an odd order"). One reviewer slip was corrected in
the process: the order/valuation dichotomy (his Lemma 2.3) is Nagell's,
from Nagell's 1951 textbook, not Pomerance's or Bang's — Bang/Birkhoff–
Vandiver is the separate primitive-divisor existence result (his Prop.
2.6). Voight's Props. 3.1/3.6 and Theorem 4.1 (`omega(N) = 8` implies
`5 | N`) already combine quantitative Pomerance-row feeder counting with
abundance bounds — this, with Ochem–Rao and Nielsen, is the concrete bar
any F3 certificate must clear.

Commands:

```bash
python3 checks/tournament_lab.py --selftest
python3 checks/tournament_lab.py --experiment feeds --pmax 120 --emax 16
python3 checks/tournament_lab.py --experiment euler
```

## Round 7, F3 session: complete-support closure engine (2026-07-22)

Two scope lemmas were recorded before implementation. For classes of the
form "the primes in S divide N" (support not otherwise constrained),
excess-side certificates cannot use Pomerance rows: the external-Euler
branch satisfies any Fermat-prime valuation demand with `eps` growing in
`alpha` at unbounded size but zero abundance cost, and any forced new
feeder prime may be arbitrarily large, making its abundance floor 1.
Consequently mixed rows close a divisibility-only class exactly when
pure excess already closes it (`{3,5,7}` remains the only such triple
with entries `<= 300`). Certificate work must target complete-support
or bounded-omega classes.

For complete supports the question is decidable by finite exact search:
if `sigma(N) = 2N` with support exactly S, Bang/Birkhoff–Vandiver forces
`e+1` (odd) for non-Euler slots, and the odd part of `alpha+1` for the
Euler slot, into `M(S) = {odd m : m | r-1 for some r in S}`, which is
finite; each finite exponent assignment is then checked by exact trial
division (support smoothness of every `sigma(t^e)` plus exact valuation
balance). `checks/f3_support_closure.py` implements this with an
even-perfect positive control, a tamper control, and a hand-verified
kill of `{3,5,13}` (Euler `5^1` dies at `sigma(13^2) = 3*61`; Euler
`5^5` dies at `sigma(5^5) = 2*3^2*7*31`).

Sweep: all 627 supports of odd primes `<= 31` with `2 <= |S| <= 5`
closed in under one second — 56 by Euler's theorem, 4 by the pure
structural kill `M(S) = {1}` (exactly the all-Fermat subsets of
`{3,5,17}`: no non-Euler exponent can exist at all), 567 by exhaustion,
zero survivors. Artifact: `results/f3_support_closure_31_5.json`.

Everything closed here is subsumed by Nielsen's `omega(N) >= 10`. The
durable value is the engine: a self-contained decision procedure whose
certificates rest only on Euler's theorem and Bang's theorem plus
exhibited integer arithmetic, and the kill-pattern taxonomy it yields.

The second rung landed the same day: `checks/f3_omega_closure.py`
attempts `omega(N) != k` by exact branch-and-close (excess floors with
Euler scenarios, deficiency caps bounding successive primes, complete-
support leaves, and an explicit stuck inventory where the cap exceeds 2
and the next prime is unbounded by abundance alone). A per-slot
admissible-exponent filter (slot smoothness is necessary independently
of other slots) removed an exponent-combination blowup: `omega = 5`
went from not finishing in 10 minutes on the laptop to 53 seconds on
the dragon host. Machine results: `omega in {2,3}` fully closed
(`{3,5,7}` dies by the excess floor — the classical 105 argument);
`omega = 4` closed except stuck families `{3,5,11,p}` and `{3,5,13,p}`;
`omega = 5` has 15,252 nodes, zero survivors, and 78 stuck branches,
every one containing `{3,5}` or `{3,7}`, with 48 of 78 in the single
family `{3,5,17,q}+1`, `q <= 251`. Artifacts: `results/f3_omega4.json`,
`results/f3_omega5.json`. Omega >= 4 closure is Dickson-era ground
truth, so these are calibration results, not new mathematics; the stuck
inventory is the engine's actual output — it locates, exactly, where
factor-chain valuation rules become necessary (the two sound rules
derived for the next rung are recorded in PROGRAM.md).

An `omega = 6` attempt with the abundance-only rules was killed after
15 minutes: it had accumulated over 6.7 GB of stuck states, confirming
that the stuck set explodes combinatorially once the running cap
crosses 2 early (nearly every extension of `{3,5,17,...}` is stuck).
The engine now caps stored stuck states and counts the rest. The
conclusion stands on its own: pushing `k` without factor-chain rules
is pointless; the chain rules recorded in PROGRAM.md are the
prerequisite for any further omega progress.

Compute practice from this session: long runs go to the dragon host
(24-core Linux; uv at `~/.cargo/bin/uv`; venv `~/odd-perfect/.venv`),
not the laptop. GPU is irrelevant to these workloads (exact bignum,
branchy search).

After an owner check-in, the omega ladder was stopped deliberately:
climbing it re-derives Chein/Hagis/Nielsen with weaker tools and had
become the literature's game rather than the program's. The retained
gains: the rejection engine, the difficulty map, the honest
falsification of F1 and F3 as novel representations (two days versus
the field's decades inside those coordinates), and the escape lemmas.
The live portfolio moved to: a barrier theorem for the abundance/
valuation/Pomerance row language (generalizing the escape lemmas into
a statement about what that method cannot close), a structural attack
on the open Descartes–Sorli class alpha = 1 (whose numerical shadow was
the old exp1 census), and symbolic sigma-closure template search on the
construction side. Details in PROGRAM.md.

```bash
python3 checks/f3_support_closure.py --selftest
python3 checks/f3_support_closure.py --sweep --pmax 31 --kmax 5
python3 checks/f3_support_closure.py --support 3,5,13
```

## Round 7 literature review for the pivot portfolio (2026-07-22)

Executed the literature-first gate for the three post-reset directions
via an external Codex review, with two load-bearing claims verified
directly in primary PDFs by this repository. Verdicts:

- **Barrier theorem: genuinely open as a formal theorem.** Nearest
  printed work: Voight Prop. 3.1 (residual Fermat-prime demand pushed
  into `v_q` of the special prime, used for a size lower bound, with
  Pomerance ancestry); BYU spoof paper Sec. 7 (theorems not using
  primality/positivity/coprimality apply to spoofs — a coarser
  semantic barrier); Nielsen 2015 Sec. 4 and Ochem–Rao's "roadblocks"
  (engineering limits, not impossibility theorems). No published
  formal certificate language with a characterization, and no phantom-
  model immunity construction, was found. Caveat recorded: absence
  claims rest on targeted search, not proof.
- **Sigma-closure templates: open niche after mandatory positioning.**
  Dandapat–Hunsucker–Pomerance 1975 (verified in the primary PDF)
  classify the 2-node closure (property S: `sigma(n) = p^a`,
  `sigma(p^a) = tn`): only 672 and even perfects; the question was
  Suryanarayana's, asking whether an OPN must satisfy
  `sigma(k^2) = p^a, sigma(p^a) = 2k^2` — answered no. Our source
  read also found their Theorem 2, missed by the review: for an OPN
  with `nu` non-Euler components, at least `nu + 1 - log2(nu + 1)`
  interact with another component — a 1975 closure-topology density
  theorem directly relevant to template enumeration. Yamada 2020
  (2-cycles, effective finiteness), Bennett–Levin 2015
  (`sigma(p^a) = q^b` is Nagell–Ljunggren-type, only `Omega(a+1) <= 3`
  known — edges are NOT classified), Dittmer 2014 and BYU 2022 (spoof
  enumeration by factorization, not topology). Open: directed closure-
  topology enumeration at length 3–4 with OPN parity/valuation imposed
  at topology level.
- **Alpha = 1 (Descartes–Frenicle–Sorli): planned first step already
  in print; direction demoted.** Dris 2017 (verified in the primary
  PDF): Lemmas 1.1/1.3 give `k=1` iff `sigma(n^2)/q | n^2` iff
  `D(n^2) | n^2`; Lemma 2.1 gives
  `gcd(n^2, sigma(n^2)) = D(n^2)/sigma(q^{k-1}) = sigma(N/q^k)/q^k`,
  from which the `q = sigma(m^2)/D(m^2)` identity is immediate.
  Chen–Chen 2012/2014 exclude many index shapes
  (`p, p^2, p^3, p^4, p1p2, p1^2p2`, and `p^{2u}` with composite
  `sigma(p^{2u})`); Starni 2018: `m^2 > q^gamma/2`,
  `gamma = max(omega(N)-1, alpha)`; Dris–San Diego 2020: mod 4/8
  tables; Hirakawa 2023: further Diophantine exclusions. Reopen only
  with a mechanism not reducible to index-shape exclusions. A 2025
  Euler-prime paper (Berdellima, DOI 10.4171/EM/566) must be read
  before fixed-q work.
- **Baseline refresh: our stance confirmed.** Frozen peer-reviewed:
  `10^1500`, `Omega >= 101`, `omega >= 10`, component `> 10^62`,
  largest prime `> 10^8`. The `10^2200`/`115` figures remain author-
  reported without a frozen artifact. Post-2015: Clayton–Hansen
  (arXiv:2303.11974) and Zelinsky (arXiv:1810.13063) improve
  Omega-omega linear relations only. Pomerance's anti-OPN heuristic is
  a private-communication heuristic, not a citable theorem. The
  certificate preprint arXiv:2607.04365 (audited by this repo) is not
  peer-reviewed and does not move the global baselines.

Full source list with links is in the review transcript; the papers to
read before writing barrier/template code are Pomerance 1974, Voight,
Nielsen 2007/2015, Ochem–Rao 2012/2014, Fletcher–Nielsen–Ochem, BYU
2022, DHP 1975, Yamada 2020, Bennett–Levin 2015, Dittmer 2014.

## Round 7 barrier construction: limit models and seed states (2026-07-22)

The barrier direction produced its first artifacts. The certificate
language L (support-membership hypotheses; excess, v_2, valuation, and
Pomerance rows with worst-case semantics; factor-chain membership
steps) and the model class of LIMIT MODELS — infinite formal odd
perfect objects with exact valuation balance at every prime, one Euler
slot, summable reciprocal support, and convergent abundance product
exactly 2 — are defined in `reports/BARRIER_L.md`. Every finite OPN is
a limit model and every L-rule is sound over limit models, so a limit
model containing S defeats every L-certificate for the class "S
divides N". Existence of a limit model is reduced to a finite SEED
STATE (balanced 2-adic books, deficits with promised feeder scales,
owed primes, abundance headroom exceeding a cascade budget), modulo
three cascade lemmas C1–C3 (steered extension via CRT/Dirichlet;
weight control with constant c; exact-hit greedy limit) which are
sketched, not refereed.

`checks/barrier_witness.py` verifies seed states exactly and verifies
that excess-closed classes admit none (consistency: {3,5,7} blocked =
the 105 exclusion). Verified seeds, each riding an explicit
cyclotomic identity:

- {3,5} and {3,5,13}: slots `5^1, 3^2, 13^2, 61^4`; the 61-slot feeds
  the Euler prime via `v_5(sigma(61^4)) = v_5(5) = 1`; abundance
  1.908205, headroom 0.04698, budget 0.03074.
- {3,5,11}: slots `5^1, 3^4, 11^4`; `sigma(3^4) = 121 = 11^2`
  (Phi_5(3)) feeds 11 twice and generates no 13.
- {3,5,17}: slots `5^1, 3^6, 17^2`; `sigma(3^6) = 1093` prime,
  `sigma(17^2) = 307` prime; 17 fed later through its unit channel.

Conditional on C1–C3: no certificate in L refutes 15 | N, 165 | N,
195 | N, or 255 | N. The {3,5,17} seed explains the omega-5 stuck
inventory's dominant family as linguistically unclosable rather than
under-resourced. Open obligations before any claim: referee-grade
C1–C3 (the risk is C2's finalization bookkeeping), a targeted
literature search for limit-model prior art (supernatural numbers and
similar), an audit that L really subsumes the divisibility-only
fragment of the standard machinery, and adversarial review.

```bash
python3 checks/barrier_witness.py --selftest
python3 checks/barrier_witness.py --witness-35
```

A second adversarial review (Codex, 2026-07-22) audited the barrier
construction. Adopted findings: the four seeds are independently
correct (exact abundances and certified log inequalities reproduced);
E and V2 rules are sound over limit models, but the Q family is not
yet formally enumerated and L is not yet a formal language; C1 is
plausible after two corrections (the non-primitive factor
`l = e_w + 1` in Phi-values; avoidance must protect ALL open slots,
not just finalized ones); C2 has four listed gaps (protected
avoidance, a scheduling invariant, quantitative control of cyclotomic
factor mass, two-sided charging — `c = 4` is underived); and C3 is
the decisive hole: density of bare root increments (essentially
Laatsch's greedy argument) does not give density or closure for
completed balanced cascade weights, so "closed under the greedy
limit" is the missing theorem. The conditional corollaries are NOT
theorems. Literature: Pollack already defines abundancy and
perfection on supernatural numbers (with an erratum showing
discontinuity of h there) — the broad infinite-object idea is prior
art; the exact-balance combination was not found in print. Coverage:
no published support-class exclusion outside L was found (Zelinsky
2023 Lemma 15 is a modern in-L 105 proof; Kanold/McDaniel/FNO use
extra structure); exponent-laden exclusions like 825 are outside
C(S). The checker's float comparison was replaced by an exact
rational certificate via `log x > 2(x-1)/(x+1)`; the {3,5,17} prose
now lists all three deficits.

## Round 7 C3 session: proof skeleton and executable construction (2026-07-22)

The C3 hole was attacked directly. The reformulation that dissolves
the completed-cascade objection: the construction is a seed-to-seed
algorithm — each round maps a verified seed state to a deeper one
with geometrically smaller gap, the limit model is the union, and no
cascade is ever "completed" at a finite stage. The skeleton's
components, all standard unconditional tools: exact rational gap
(`G = 2/h(state)`); greedy tuning into the fixed-ratio window
`(g/3, g/2)` with increments `< g/100` (no overshoot possible, no
short-interval prime theorems needed — only primes in `(x, 2x)`);
absorption mass control via `e_w = l - 1` with `l ~ w^K` prime
(spawned reciprocal mass `<= 1/(2K)`, two-sided charging of the
introduced exponent's book); steering analytics split into a FIXED
small modulus (Dirichlet/Siegel-Walfisz), reciprocal-summable large
congruence conditions (Brun-Titchmarsh), trivial dodging of protected
primes above the window, and Mertens positivity for roughness; FIFO
liveness with budgets `eps/2^k`. Four named verification points
remain open (BT bookkeeping near `x^{1-eps}`, feeder valuation
exactness, roughness uniformity, formal interleaving).

`checks/barrier_cascade.py` EXECUTES the round algorithm on the
verified `{3,5}` seed with exact books and the seed checker as
per-round invariant (run on dragon): 8 rounds, zero invariant
violations, log-gap 0.04698 -> 0.00730 in four rounds (factor ~0.55
per round, as designed), then a plateau at ~0.0068 caused by exactly
the regime the mass-control lemma addresses — owed primes in the low
thousands stay deferred because profitable absorption needs
exponents beyond the prototype's 1e18 factorization cap, and their
reserved budgets bind as the gap shrinks. The prototype also
motivated one checker correction: the "feeder scale beyond the
state" requirement in verify_seed was removed as mathematically
empty (freshness is the steering lemma's job; the budget charges c/X
regardless).

```bash
python3 checks/barrier_cascade.py --selftest   # ~2 min; run on dragon
```

## Round 7 barrier, third adversarial review and skeleton v2 (2026-07-22)

The third review (Codex) audited the C3 skeleton and prototype.
Verdicts adopted: C1 provable as sketched (the only lemma near
referee grade); C2 fatally incomplete as written — the Phi_l mass
estimate controls one generation only, the count bound should read
`t log(2l) <= log Phi_l(w)`, matching the released `c/w` budget needs
`K ~ w` (astronomical exponents, harmless for existence), and no
contraction across generations was proved; C3's seed-to-seed idea
sound but conditional on exactly that missing transition lemma. The
decisive analytic finding: v1's exponent-2 tuner is DEAD — its spawn
mass under any provable roughness is `~ g^theta`, `theta < 1`,
eventually dwarfing the gap; fixed-Y_0 Mertens cannot fix this and
growing Y_0 destroys the fixed-modulus analytics. The review also
proved the seed invariant alone does NOT give a balanced union
(indefinite deferral with growing promises passes every finite
check), found non-atomic trial rollback in the prototype (failed
trials silently raised scale promises; one candidate demonstrably
passed only because of a failed prior trial), found the
negative-scale hole in verify_seed, documented that greedy DECISIONS
were floats (invariant checks were exact), and observed empirically
that no owed prime was absorbed after round 2 and no tuner committed
after round 5. All code findings fixed with regression checks.

Response (skeleton v2, recorded in BARRIER_L.md, to be re-reviewed):
replace the exponent-2 tuner with a huge-exponent tuner `(r, l-1)`,
`l` prime `> r^r` — weight `~1/r` independent of `l`, every spawned
factor `= 1 mod l` hence `> r^r`, spawn mass `<= 1/(2r) = O(weight)`,
and protected-avoidance AUTOMATIC, eliminating roughness sieves,
Brun-Titchmarsh, and window analytics from tuning entirely (Bertrand
+ Dirichlet + CRT + LTE remain, plus one per-instance fixed-dimension
fundamental-lemma sieve for feeders, whose budgets are fixed at
promise time and decoupled from the gap). Scheduling by generation
snapshots per the review. The paper's first lemma is the review's
proposed budgeted finite extension lemma (children's total allowance
`< theta * eps`, added weight `< eps`), adopted verbatim as the
target statement. v2 is an architecture and lemma plan, not a proof;
the prototype cannot execute v2 (astronomical exponents), so v2
stands on the written mathematics alone until re-reviewed.

## Round 7 barrier: extension lemma written out (2026-07-22)

`reports/EXTENSION_LEMMA.md` carries the v2 mathematics at
near-referee grade: D1 (absorption: one slot `(w, l-1)`, weight
`< a(w)/2`, spawned allowance `< a(w)/2`, cleanness from Nagell's
classification since spawned factors are `1 mod l`); D2 (feeding:
order channel with the exact-valuation lift mod `p^2`, unit channel
for Fermat targets, one per-instance application of the quoted
Proposition S); T (tuning: Bertrand window `(1/(2u), 1/u]`, weight in
`(u, 2u)`, spawn allowance `< u^2`); B (allowance contraction 1/2 per
generation, generation-snapshot scheduling); U (union is a limit
model: exact balance from scheduled discharge, exact abundance 2 from
geometric gap decay, summability from finite total weight). The one
external ingredient is Proposition S — positive-proportion roughness
of fixed cyclotomic products at prime arguments in a fixed residue
class (weighted sieve + Bombieri-Vinogradov; citation to be pinned to
Richert/Halberstam-Richert/Greaves in the referee pass). The
document's Section 4 lists its own attack surface for the fourth
review; the allowance constant matches the seed checker's C_BUDGET=4.

## Round 7 barrier: fourth review adopted, extension lemma revised (2026-07-22)

The fourth review (Codex) audited EXTENSION_LEMMA.md line by line.
Verdicts: D1 sound modulo minor conventions; D2's congruence
mathematics correct (mod-p^2 Hensel lift, proper-subgroup avoidance)
but its parameter order circular (l entered the sieve modulus while
needing to be chosen after r); Proposition S not a verbatim
literature theorem ("positive proportion" overstated; the supported
form is sieve-order existence for irreducible cyclotomics at prime
arguments — Richert Thm 7, Irving arXiv:1410.3333, Franze–Kao for
reducible products); T's window (1/(2u), 1/u] false at the lower
endpoint (r = 101 counterexample); U's Pool < g/4 induction
numerically refuted (seeds satisfy only Pool < g; 0.65g for {3,5});
F3's lower bound false at E = 1 and its product form wrong; B
referee-ready conditionally. No counterexample to the intended
theorem; all defects structural and repairable.

All repairs applied same day: F3 restricted to E >= 2 with a proof;
D2 reordered (l chosen last, after the sieve produces r; the
l-conditions become conditions on l given r — only the prime
divisors of r^d - 1 are excluded — and the sieve modulus M_0 never
involves l), deficit algebra corrected; Proposition S replaced by
the supported specialization (d prime makes the small block a single
irreducible Phi_d in both channels); T's window shifted to
[1/(2u)+1, 1/u], which restores 1/(r-1) <= 2u, and the u_0(P)
growth problem addressed by a grid-placement clause (non-tuner slots
on a doubly-exponential global grid; O(log log Y) protected primes
per dyadic window); U rewritten with a bootstrap (discharge-only
rounds from Pool < g to Pool < g/8, finite by strictness of the
checker inequality) and a two-discharges-per-tune steady state with
explicit constants (Pool'' < g/32 + u^2 against g'/8 > 61g/1024).
The revision log and remaining attack surface are in the document's
Section 4 for the fifth review.

## Round 7 barrier: fifth review; direction parked (2026-07-22)

The fifth review audited revision 2's four-item attack surface:
items 1–2 repairable (Proposition S needs a properly stated
fixed-progression corollary of Irving's full sieve argument rather
than his Lemmas 2.2/3.1 alone — the mechanism is available and the
admissibility analysis was confirmed complete in substance; D2's
thresholds hold with slack once `log x >= 1/eta` is added), items
3–4 false as written (the grid clause does not control D1-installed
owed primes, which can cluster arbitrarily in one dyadic window; the
bootstrap cannot shrink an initially large gap, the two-generation
constant is 3g/32 not 3g/64, and Lemma T's factor-two weight window
needs a selection argument to land in the required subinterval).
No counterexample to the intended extension theorem was found in any
of the five reviews; what remains are four named constructive
obligations, recorded with the resume checklist in
EXTENSION_LEMMA.md's status header.

Owner decision: the barrier is PARKED here to prevent
meta-displacement. Net assets after the arc: the limit-model
concept and seed-state reduction (novel in combination per the
literature searches; Pollack's supernatural framework is the prior
art to cite); four exactly-verified seed states; the executable
cascade prototype; five rounds of adversarial review converging from
"architecture dead" to "four named constructive gaps"; and the
scope lemmas that redirected the program away from certificate
ladders. The live direction moves to F5 sigma-closure templates per
the standing timebox.

## Round 7 F5: three- and four-slot topology classification (2026-07-22)

The first F5 topology layer is complete. The scope is a **closed full
support** of three or four prime-power slots, not a short cycle embedded in
a larger support. Slot 0 is Euler. An edge `i -> j` carries the positive
integer valuation

```text
w_ij = v_{p_j}(sigma(p_i^a_i)),
```

and exact balance is imposed before primes are chosen:
`a_j = sum_i w_ij`; `a_0 = 1 mod 4`, every other `a_j` is positive even,
and the entire 2-adic row is one unit emitted by slot 0. Self-edges are
forbidden. Diophantine realization remains the separate system
`sigma(p_i^a_i) = 2^[i=0] product_j p_j^w_ij`.

An elementary sink-SCC argument supplies a topology condition that was
missing from the initial plan. If `C` is a sink SCC, exact balance gives

```text
sigma(M_C)/M_C = 2^epsilon / product_{j in C} p_j^r_j,
```

where `r_j` is external inflow. Since the ratio is greater than one, `C`
must contain the Euler slot and have zero external inflow. Any remaining
condensation DAG would have a non-Euler sink, a contradiction. Thus every
realized closed support is strongly connected.

Dandapat--Hunsucker--Pomerance Theorem 2 counts non-Euler components
incident to an edge inside the non-Euler induced graph. Its lower bound
`nu+1-floor(log_2(nu+1))` is 2 for both sizes here. Among rooted strongly
connected graphs, it removes exactly one graph: the bidirected star centered
at Euler. Conversely, every remaining support admits balanced topology
weights, completely parameterized target-column by target-column as positive
compositions of `4u+1` at Euler and positive even integers elsewhere.

Exact enumeration of all 64 and 4096 labelled loopless digraphs, quotienting
by permutations fixing Euler and checking orbit sums, gives:

```text
slots   labelled strong   after DHP   rooted strong   rooted after DHP
3       18                17          10              9
4       1606              1605        287             286
```

There are 2 edge-minimal three-slot kernels (the directed 3-cycle and a
bidirected path centered at a non-Euler vertex) and 11 edge-minimal
four-slot kernels (edge counts 4:1, 5:7, 6:3). The unique all-pure topology
at each size is the directed cycle. Its realization is a simultaneous chain
of Nagell--Ljunggren-type equations, not an even-perfect-style family already
reduced to primality. Bennett--Levin gives `Omega(a+1) <= 3` only for a pure
row whose target exponent is greater than one; it does not classify the
edges. No realization, OPN, or new universal OPN restriction is claimed.

Literature positioning was rechecked in the primary sources before code:
DHP 1975 Theorems 1--2 ([PDF](https://msp.org/pjm/1975/57-2/pjm-v57-n2-p07-p.pdf));
Yamada 2020, especially Theorem 1.4 and Corollary 1.5
([PDF](https://www.numdam.org/item/10.5802/jtnb.1121.pdf)); and
Bennett--Levin 2015 Theorem 1
([PDF](https://personal.math.ubc.ca/~bennett/BeLe-Mona-2015.pdf)). Dittmer
and the BYU spoof paper enumerate by factorization rather than directed
valuation topology. Full positioning and proofs are in
`reports/F5_TEMPLATES.md`.

Artifacts and commands:

```bash
python3 checks/verify_candidate.py --selftest
python3 checks/f5_topology_enum.py --selftest
python3 checks/f5_topology_enum.py --enumerate \
  --output results/f5_topologies_3_4.json
python3 checks/f3_support_closure.py --selftest
```

The census SHA-256 (over canonical compact JSON before the digest field) is
`c25f9672b83d1ae1c3dd3fd484d1734a0c0473db947fcfa24fbbeb98a0524454`.
This enumeration is only 4160 graph masks and was run locally; no heavy
compute was performed on the Mac. The initially proposed next step was to
apply cyclotomic/order constraints to the 13 edge-minimal kernels. That
proposal was retracted by the adversarial review immediately below.

## Round 7 F5: adversarial review adopted; direction stopped (2026-07-22)

An external Claude review independently reproduced the entire F5 census with
a different implementation (Tarjan SCCs and explicit rooted orbits). It
matched all labelled and rooted counts, edge and pure-row distributions,
orbit sums, 13 edge-minimal kernels, unique all-pure cycles, and the saved
digest. It also verified directly that the DHP interaction translates to
incidence in the induced non-Euler graph, that the sink-SCC proof is valid,
and that the Bennett--Levin and Yamada statements were scoped correctly.

The review nevertheless gave the strategically decisive verdict: the result
is an exact elementary repackaging with no leverage on actual OPNs, and the
13-kernel program must stop. Three corrections were adopted:

1. A realization of a closed 3--4-slot support is literally an OPN with
   `omega<=4`, already excluded by results far weaker than Nielsen's current
   `omega>=10`. Even a parameter-uniform elimination of every topology would
   reprove only a nineteenth-century-strength result.
2. Edge-minimal graph kernels do not reduce Diophantine realization. Adding
   an edge changes a row factorization and one or more exponent column sums;
   therefore non-realizability is not monotone under supergraph inclusion.
   Eliminating 13 kernels would leave the other 282 topologies untreated.
3. At `nu=2,3`, DHP Theorem 2 gives `N(m)>=2`, but `N(m)>0` already follows
   from the corollary to Theorem 1, and a single non-Euler edge has two
   endpoints. Theorem 2's density content first improves this at `nu>=4`.

The reusable residue is the sink-SCC lemma for the full object: the sigma
digraph of a hypothetical OPN is strongly connected, equivalently no proper
nonempty set of components has zero sigma outflow. No explicit prior statement
was found, but the argument is elementary and adjacent to classical factor
chains and DHP; no novelty claim is made.

The required literature-first gate was then run before any open-boundary
code. Its result does **not** justify an environment-slot enumerator:

- Brent--Cohen's factor-chain method already starts from postulated components
  and recursively sends prime factors of their sigma values into an unknown
  ambient support
  ([primary PDF](https://www.ams.org/mcom/1989-53-187/S0025-5718-1989-0968150-2/S0025-5718-1989-0968150-2.pdf)).
  Ochem--Rao explicitly use the same propagation and roadblock structure
  ([primary PDF](https://www.lirmm.fr/~ochem/opn/opn.pdf)).
- Chen--Chen 2012 exclude the cross-block index
  `sigma(N/q^alpha)/q^alpha` from several one- and two-prime shapes and give
  an effective bound when that index is bounded. This is directly adjacent
  to locally closed component blocks
  ([primary article](https://doi.org/10.1017/S0004972712000032)).
- Jeremy Rodgers's January 2026 unrefereed preprint independently defines the
  same weighted directed sigma graph and exact incoming valuation balance
  ([Zenodo DOI](https://doi.org/10.5281/zenodo.18446275)). It is prior art for
  the language only and is not used as authority for a theorem. A targeted
  text search found no sink/SCC/strong-connectivity statement there.

With external inflow, an internal target has only
`internal inflow <= exponent`; a generic environment node therefore makes
small motifs nearly unconstrained and simply repackages factor-chain state.
F5 is STOPPED, not automatically pivoted. It may reopen only for a proposed
quantitative cut/expansion invariant that is induced by every actual OPN,
survives arbitrary external flow, and beats the factor-chain and Chen--Chen
index machinery. The cheapest falsifier is a hand-built environmental
completion; no code until that fails. `PROGRAM.md` and
`reports/F5_TEMPLATES.md` were corrected accordingly.

## Failed or deprioritized directions

### Round 7 post-F5 representation checks (2026-07-22)

Two attempts to escape the closed 3--4 prime-power support box were stopped
at the literature/cheap-falsifier gate.

**Coprime support-block cycles.**  Let `A=q^alpha` be the Euler block and let
the remaining blocks be pairwise coprime squares.  A pure three-cycle has

```text
sigma(A) = 2B,   sigma(B) = C,   sigma(C) = A,
```

and a pure four-cycle inserts one further square block `D`.  Multiplicativity
makes the full product an OPN, while starting at `B` gives respectively a
`(3,2)`- or `(4,2)`-perfect number in the terminology of Cohen and te Riele.
This is an exact bridge and it avoids the `omega <= 4` objection because a
block may contain many prime-power components.

It is nevertheless already absorbed by the index literature.  If the
non-Euler part is `M^2`, then in either pure cycle

```text
sigma(M^2) / q^alpha
```

is the product of all square blocks after `B`, hence is itself a square.
Broughan, Delbourgo, and Zhou, Lemma 8, prove for an OPN that a square index at
the Euler prime forces `alpha=1`; their proof factors the Euler repunit into
two coprime factors and invokes Ljunggren's classification of square
repunits.  This is exactly the argument independently rediscovered in this
session.  With `alpha=1`, the three-cycle further gives

```text
sigma^2(B) = q = 2B - 1,
```

so `B` is an almost superperfect number and `q` is prime.  Fang's primary
paper already studies `sigma^2(n)=2n-1`, proving among other things that
`sigma(n)` is a square and that no such `n` is a prime power.  The surviving
subclass is open rather than a new reduction.  No block-cycle enumerator was
written.

Primary sources:

- Cohen--te Riele, *Iterating the sum-of-divisors function* (1996),
  [(m,k)-perfect framework](https://ir.cwi.nl/pub/10355/10355D.pdf).
- Broughan--Delbourgo--Zhou, *Improving the Chen and Chen Result for Odd
  Perfect Numbers* (2013), Lemma 8
  ([author PDF](https://kevinbroughan.nz/papers/chenchenformatted.pdf)).
- Fang, *On Almost Superperfect Numbers* (2008/09)
  ([journal PDF](https://www.fq.math.ca/Papers1/46_47-2/Fang.pdf)).

**Quadratic-residue edge labels.**  If `p^(2a)` is a non-Euler component and
an odd prime `q` divides `sigma(p^(2a))`, then `ord_q(p)` is odd, so `p` is a
quadratic residue modulo `q`.  Quadratic reciprocity therefore labels every
non-Euler sigma edge, but this does not yield a useful cut invariant.  The
small exact identities

```text
sigma(7^2)  = 3 * 19
sigma(3^4)  = 11^2
sigma(11^2) = 7 * 19
```

already exhibit the directed feedback cycle `7 -> 3 -> 11 -> 7` with all
three primes congruent to `3 mod 4`; the extra factors can flow to an unknown
environment.  Thus quadratic residuosity alone survives neither the cheapest
environmental completion test nor the requirement to beat classical
order-based factor chains.  No code was written.

### Round 7 pure-row rigidity (2026-07-22)

An external Claude proposal correctly noticed that Ljunggren's complete
square-repunit theorem applies to a special class of non-Euler sigma rows,
but its proposed proof of the all-pure exclusion had a gap at the Euler row:
the Euler equation is a twice-square repunit, not the square equation solved
by Ljunggren, and the suggested Zsigmondy sentence did not establish two
distinct odd factors.

The argument was repaired without using the Euler row.  In the full weighted
sigma graph, suppose non-Euler components `p^(2a)` and `q^(2b)` satisfy:

```text
the p row is pure with target q, and q has indegree one.
```

Purity and exact incoming balance then give

```text
sigma(p^(2a)) = q^(2b),
```

a square repunit.  Ljunggren's 1943 classification leaves only

```text
sigma(3^4) = 11^2.
```

The other Ljunggren solution has repunit length 4 and is incompatible with a
non-Euler source exponent.  The forced target immediately branches:

```text
sigma(11^2) = 7 * 19.
```

Both edge valuations are one.  Since 7 and 19 are non-Euler targets with
positive even exponents, each must receive at least one additional sigma
edge.  Thus a pure uniquely-fed non-Euler row forces the exact
`3^4 -> 11^2 -> {7,19}` fork-and-refill motif.

As a corollary, no OPN has all rows pure.  Under that hypothesis every vertex
has outdegree one; exact balance gives indegree one; and the sink-SCC lemma
makes the graph one directed cycle.  Nielsen's `omega(N)>=10` ensures an edge
with non-Euler source and target.  The forced target would be `11^2`, whose
row has two odd targets, a contradiction.  Equivalently, every OPN has some
component whose divisor sum has at least two distinct odd prime divisors.

The primary-source gate checked Ljunggren's original four-page scan, DHP
1975, Broughan--Delbourgo--Zhou 2013, Nielsen 2015, and all three Rodgers
2026 sigma-graph preprints.  BDZ use the same Ljunggren theorem at a square
Euler index, not at a uniquely-fed non-Euler row; the targeted search found
no statement of this graph corollary.  Because the deduction is short and
classical/folklore-adjacent, no literature novelty claim is made.  The result
does not open a census: with several suppliers, a target's even exponent does
not force an individual row valuation to be even, so the general open
Nagell--Ljunggren problem returns.

The referee-grade statement and audit are in
`reports/PURE_ROW_RIGIDITY.md`.  Exact regression controls are in
`checks/pure_row_rigidity.py`; their bounded repunit scan is explicitly a
control, not a proof of Ljunggren's theorem.

Reproduction:

```bash
python3 checks/verify_candidate.py --selftest
python3 checks/pure_row_rigidity.py --selftest
python3 checks/pure_row_rigidity.py --scan-limit 1000000000000
```

### Round 7 smooth-`Phi_3` proposal: stopped at the gate (2026-07-22)

The next adversarial proposal was to compute the complete set of primes `p`
for which `Phi_3(p)=p^2+p+1` is 150-smooth, then use that list as an alphabet
for exponent-two OPN components.  Its elementary arithmetic is correct:

```text
4 Phi_3(p) = (2p+1)^2 + 3,
```

every divisor `q != 3` is one modulo three, and the 3-adic valuation is at
most one.  Fixed-support finiteness follows from generalized
Ramanujan--Nagell/S-unit theory.

The primary-source gate changed the feasibility verdict.  Buchmann, Gyory,
Mignotte, and Tzanakis (1991), Section 1, already treat the exact `+3` form at
the strict bound below 31.  They reduce the four admissible odd primes
`3,7,13,19` to sixteen norm-minus-three recurrences and handle them
case-by-case.  Najman (2010) explicitly records the resulting complete
solution of `P(X^2+3)<31` and explains that the scalable Pell/Lucas/Lehmer
method used for `X^2+k` at larger bounds works only for
`k in {+/-1,+/-2,+/-4}`.  Thus `+3` is not the routine Stormer analogue
asserted in the proposal.

General exact algorithms exist but do not make the proposed run immediate.
Von Kanel--Matschke Algorithm 6.2 requires `3^|S|` Mordell--Weil bases for
`x^2+b=cy` with `y` an S-unit.  At `B=150` there are 16 admissible odd
support primes.  Exploiting `v_3(y)<=1` still leaves two fifteen-prime runs,
or `2*3^15=28,697,814` bases before the final filters.  Their published
database covers substantially smaller generalized Ramanujan--Nagell sets.
A newer public number-field S-unit repository remains in progress, has no
released solver, and warns that its existing tables may be incomplete because
of an upstream S-unit-group bug.  A finite factor scan would therefore find
examples without proving completeness.

The proposal also fails the program's transfer standard: an OPN receives a
restriction only after one assumes that an exponent-two component has a
`B`-smooth sigma row.  No theorem found in the gate forces such a row.  The
work is legitimate adjacent Diophantine mathematics, but a complete
`L(150)` would presently be a conditional alphabet, not an OPN obstruction.
No code or numerical search was opened.  The full audit and reopen conditions
are in `reports/SMOOTH_PHI3_GATE.md`.

### Round 7 excess-ledger proposal: stopped at the gate (2026-07-22)

The next proposal attached a global count to the weighted odd sigma graph.
If `E` is its number of distinct directed edges and edge weights are exact
sigma valuations, column balance gives the correct identity

```text
Omega(N) - E
  = sum_edges (weight-1)
  = sum_targets (exponent-indegree).
```

Since the graph is loopless, `E<=omega(N)(omega(N)-1)`.  Combining the frozen
bound `Omega(N)>=101` with hypothetical `omega(N)=10` therefore forces at
least 11 excess units.  The arithmetic refinement was corrected during the
audit: for `d=ord_q(p)>1` and `n=e_p+1`,

```text
v_q(sigma(p^e_p))-1
  = (v_q(p^d-1)-1) + v_q(n/d),
```

with `v_q(n)-1` when `d=1`.  Hence one edge can carry several units split
between a base-Wieferich term and exponent divisibility.  The proposal's
unique-supplier dichotomy is a valid local corollary of the same formula.

The primary-source gate found direct methodological absorption.  Nielsen
2007, Lemma 2 gives the valuation formula; Proposition 7 counts residual
copies of a target prime against supplier capacity; and Lemma 9/Proposition
10 isolate the Fermat-quotient square-divisibility branch.  Nielsen 2015 uses
the same high valuations and explicit Wieferich-pair searches in the proof
of `omega>=10`.  Hare 2005/06 already has factor-chain contradictions named
"excess of a given prime" and "excess of number of primes."  Ochem--Rao 2012
tracks exact multiplicity in the computation proving `Omega>=101`, and
Ochem--Rao 2014 obtains stronger coupled `Omega`--`omega` inequalities by
counting exponent classes and forced sigma feeds.

The notation `Omega-E` was not found verbatim, but its only new consequence
allows all 11 units to concentrate on a few small targets and forces neither
distinct rare pairs nor large components.  It therefore does not beat the
published machinery and is not the novel row required to reopen the omega
engine.  No validator or search was written.  Reopen only with a universal
anti-concentration or support-cost theorem per excess unit.  Full sources,
the exact identity, the corrected valuation split, and the motif check are in
`reports/EXCESS_LEDGER_GATE.md`.

### Round 8: three representation proposals, no survivor (2026-07-22)

The next representation round was completed without opening code.  Three
mechanisms were given exact OPN transfers and attacked by hand against the
`7 -> 3 -> 11 -> 7` motif and arbitrary external suppliers.

1. The **sparse sigma variety** writes every complete row as
   `1+x_i+...+x_i^e_i = 2^delta_i product_j x_j^w_ij`.  This is a genuine
   global algebraic representation, unlike another graph count.  Its
   Laplacian linearization has only the abundance compatibility
   `product h_i=2`; a local resultant is destroyed by environmental rows;
   and sparse-polynomial finiteness for one fixed exponent/valuation matrix
   is strategically subsumed by Dickson--Heath-Brown fixed-`omega`
   finiteness.  DHP and Yamada are the nearest sigma-system literature.  No
   uniform toric face or resultant obstruction for an infinite matrix family
   was found, so the direction is stopped before a solver or mixed-volume
   census.
2. The **squareclass/Hilbert code** has the exact global relation that the
   odd row squareclasses sum to the Euler-prime class.  Ljunggren adds that a
   non-Euler row has nontrivial squareclass except for
   `sigma(3^4)=11^2`.  After that local input, however, the code is merely
   valuation balance modulo two.  The three motif rows have squareclass core
   21, and external rows can cancel the odd parities at 3 and 7.  Quadratic
   reciprocity supplies no environment-stable cross-row term.
3. At the **largest support prime** `Q`, distinct suppliers are distinct
   residues below `Q`, so suppliers with orders in `D` number at most
   `sum_(d in D) phi(d)`.  This finite-field root-capacity bound is correct
   and survives arbitrary additional suppliers.  It is also classical
   order-counting weaker than Nielsen's residual supplier-capacity machinery.
   The motif is sharp: 7 and 11 are precisely the two roots of `Phi_3`
   modulo 19, both of order 3.

The toric formulation ranked first only as the least-absorbed representation;
it did not remain live after the primary-source gate.  The gate read
Heath-Brown 1994, DHP 1975, Yamada 2020, Nielsen 2007, Ljunggren 1943, and
Broughan--Delbourgo--Zhou 2013.  Targeted searches found no exact prior toric
OPN formulation, which supports at most a new-formulation description, not a
novel theorem or useful open edge.  Full statements, transfer audits,
falsifiers, sources, and reopen criteria are in
`reports/REPRESENTATION_R8.md`.

Exact local control (not a search): the three motif rows have valuation totals
`{3:1,19:2,11:2,7:1}` and squareclass core 21;
`ord_19(7)=ord_19(11)=3`; the roots of `Phi_3` modulo 19 are exactly 7 and 11.
No checker needed extension because no candidate object or new candidate
failure mode entered the verification pipeline.

### Round 9: maximal-prime reciprocal-supplier rigidity (2026-07-22)

A spanning-tree potential for the full weighted sigma Laplacian failed its
first hand gate: the Descartes positive spoof satisfies the complete formal
row-balance system, so a polynomial/Laplacian invariant without a primality
input cannot distinguish actual OPNs.  No code was opened for that proposal.

The replacement mechanism produced a universal theorem.  Let `R` be the
largest prime divisor of an OPN.  Bang--Zsigmondy plus sigma closure gives
`a_p+1<=R-1` for every component.  Consequently every incoming edge at `R`,
including one from the Euler component, has no exponent-multiplier valuation:

```text
v_R(sigma(p^a_p)) = v_R(p^d-1),   d=ord_R(p).
```

If two suppliers `p,q<R` are inverse modulo `R`, they have the same order
`d`, and `p*q=1+kR` with `1<=k<=R-2`.  Writing
`lambda_x=(x^d-1)/R (mod R)` gives the cross-row identity

```text
lambda_p + lambda_q = d*k (mod R) != 0.
```

Thus at most one member of the reciprocal pair has edge weight greater than
one.  In an exact-order `d` stratum with `s_d` suppliers and `t_d` complete
inverse pairs, their total supply satisfies

```text
V_d <= s_d(d-1)-t_d(d-2) <= d*phi(d)/2.
```

This is the program's first unconditional multi-row anti-concentration lemma.
It survives arbitrary external inflow and gives a strict saving whenever a
reciprocal pair is present.  It does not yet improve a numerical OPN bound,
because suppliers can spread among order strata or occupy only one endpoint
of each pair.

The primary-source gate read Pomerance 1974, Nielsen 2007/2015, Hare 2005/06,
and Ochem--Rao 2012/2014, and searched equivalent Fermat-quotient,
Wieferich-pair, power-residue, Teichmueller-lift, and reciprocal-residue
language.  Shparlinski confirms the underlying Fermat-quotient homomorphism
is classical.  The unrefereed Rodgers 2026 sigma-graph preprint isolates
Wieferich depth and supplier multiplicity at the maximal prime as an open
bridge, but does not pair inverse residues.  The exact OPN corollary was not
found; record it as plausibly new pending broader expert review, not as an
established priority claim.

The hostile motif passes exactly: `7*11=1+4*19`, both have order 3 modulo 19,
and their edge weights into 19 are both one.  The positive-Wieferich control
`R=11`, pair `(3,4)`, has weights 2 and 1.  The local checker exhausts all
nontrivial reciprocal pairs for odd primes through 200 in its self-test; this
is regression evidence only, not the proof.  Full proof, scope, literature,
and reopen criteria are in `reports/MAXIMAL_PRIME_RECIPROCITY.md`; exact
controls are in `checks/maximal_prime_reciprocity.py`.  Reopen computational
integration only when a live branch forces reciprocal suppliers or fills
more than half an order stratum.  Do not run a generic Wieferich census.

An independent hostile review then confirmed every theorem quantifier and
found three useful corrections.  First, the unrefereed Rodgers III preprint
already states `v_R(N)<=R-2`, overlapping the `p=R` specialization of the
uniform row-length lemma; its printed Zsigmondy proof needs the `a_R+1=2`
exception handled trivially, but the ceiling is correct.  Second, only the
Euler source can occupy an even-order stratum.  Third, two order-three
suppliers are automatically reciprocal and satisfy `R=p+q+1`, but this does
not activate the new bound: every exponent-two row already has
`sigma(p^2)<R^2`, so its edge into `R` has weight one individually.  The
resulting parity corollary is elementary root-capacity information already
stopped in round 8.

The same audit claimed that longer product-one relations were already dead,
citing the exact multiset

```text
3*9*9 = 1 + 2*11^2
```

has all three residues of exact order five with vanishing Fermat quotient.
This does prove that the binary carry argument does not extend naively to
tuples.  Because the example
uses a repeated composite residue, it is not a counterexample for three
distinct OPN supplier primes; a bounded exact control found no distinct
high-residue triple through target 700, but that is not a theorem.  Generic
pair forcing is quantitatively implausible, and the suggested exponent-two
target fails the elementary size gate.  Reciprocal rigidity is therefore
landed but dormant.  Reopen only with an OPN-specific theorem forcing a
reciprocal pair in a higher odd-order stratum, not by residue saturation or a
generic Wieferich census.

### Round 10: sparse simultaneous-row mechanisms stopped (2026-07-22)

Round 10 sought a coupling for a sparse collection of sigma rows, avoiding
the impossible requirement that a maximal-prime order stratum be densely
occupied.  Three different exact transfers were attacked before code.

The **prime Teichmueller slice** puts every high supplier prime `p<R` in the
kernel `Q_R(p)=0`.  If there are `h` such primes, their `h(h+1)/2` unordered
pair products are distinct elements below `R^2` in the `R-1` element kernel,
so

```text
h(h+1)/2 <= R-1.
```

This correct multi-row bound is the `O(sqrt(R))` Granville product argument.
Shparlinski 2013, Theorem 7 proves a stronger interval form for prime zeros of
the Fermat quotient.  At `R=653` the bound only gives `h<=35`, while the exact
OPN-shaped control has one high prime supplier.  The scale is strategically
useless and already known.

The **cyclotomic cofactor** proposal observes that a high row with no other
odd target solves `sigma(p^(n-1))=R^b`, `b>=2`.  Bennett--Levin implies the
necessary condition `Omega(n)<=3`; hence `Omega(n)>=4` forces the row to
branch.  This is precisely the previously audited Nagell--Ljunggren pure-row
restriction.  The motif `sigma(3^4)=11^2` and the prime high control with
minimal length 163 both lie in the allowed regime, and additional targets
from several rows can coincide.  No distinct support cost results.

The **primitive-order conflict graph** assigns each cyclotomic obligation
`(p,d)` a primitive target in the OPN support and forbids two labels `d,e`
from sharing a target when `lcm(d,e)>R-1`.  This gives a correct chromatic
lower bound for distinct primitive targets and survives arbitrary external
inflow.  The primary gate found its stronger exact form in the unrefereed
Rodgers II congruence-debt lemma:

```text
lcm(Debt(r)) | r-1.
```

Rodgers immediately records the same fatal limitation: repeated labels with
small prime support create no new lcm debt, so recycling is
multiplicity-blind.  Nielsen 2007 supplies the published order/primitive
lemmas, and Nielsen 2015 Theorem 2.6 goes further in its bounded branches by
computing that two sigma rows cannot share a large prime divisor.  A Simon
Davis 2000 research report is an additional priority warning for
cross-repunit primitive-factor collisions.

All three proposals are stopped and no code was written.  The durable lesson
is that a future mechanism must force diversity that the OPN cannot choose to
avoid—diverse row-length prime support, distinct cofactors, or another
canonical cross-row datum.  Merely representing prime residues, row
cofactors, or order labels reproduces known machinery.  Full transfers,
falsifiers, literature, and reopen criteria are in
`reports/SPARSE_ROW_R10.md`.

### Round 11: closure-complete row intersections opened pre-code (2026-07-22)

The DGG/Jacobian comparison changed the next proposal criterion. A candidate
representation must include the original problem's completion operations
before an obstruction is sought. For OPNs the persistent missing completion
is external sigma supply: another row can refill a target, cancel a
squareclass, or concentrate several obligations. This motivates the complete
weighted row-intersection hypergraph, in which every target prime is a
hyperedge containing all supplying rows with their exact valuations.

The first canonical mark/forget proposal was tested and stopped. If

```text
N = q^alpha*m^2,
A = sigma(m^2)/q^alpha,
B = sigma(q^alpha)/2,
```

then exact perfectness gives `A*B=m^2`. Thus `A` and `B` have the same
squarefree kernel `d`. Hirakawa's 2023 Diophantine theorem implies
`omega(d)>=2` when `alpha>1`: in that branch at least two primes occur oddly
in both the Euler-row quotient and the aggregate non-Euler quotient. This is
an exact global coupling and includes every environmental row.

It does **not** force two distinct non-Euler sources. The exact OPN-shaped
control

```text
sigma(5^5)/2 = 3^2*7*31,

sigma(67^20)
  = 3*7^3*31*43*175897*522061*511067593*52399044853
```

puts both squarefree bridge primes 7 and 31 to odd valuation in the single
non-Euler row `67^20`. This is a row-level falsifier, not an OPN or a partial
completion. It demonstrates the same concentration loophole which stopped
the squareclass code and excess ledger. The identities, primalities, and the
DGG finite certificate are checked by
`python3 checks/row_intersection_r11.py --selftest`.

The surviving round-11 direction is deliberately pre-code. Seek one
three-row or odd-set inequality for the complete row-intersection hypergraph,
derived from common cyclotomic divisors, resultants, or another joint
realizability condition. It must not be a sum of incoming balances or a
primitive-order conflict graph; Euler parity or exact balance must force its
activation; and it must survive both the `3^4,7^2,11^2,19` motif and the
`5^5,67^20` concentration control. Before any search, audit Nielsen's
common-divisor machinery, DHP interaction density, Chen--Chen index shapes,
Rodgers' congruence debt, Dris's Euler-block GCD identities, Hirakawa's
Diophantine result, and primary gcd/resultant literature for repunits.

No theorem has yet survived this gate and no search direction is open. A
successful next session proves a hand-stated nonlinear facet and excludes a
meaningful infinite structural class; a larger common-divisor census is not
progress. Full motivation, transfer, controls, and stop rule are in
`reports/ROW_INTERSECTION_R11.md`.

### Other earlier directions

- Raw quotient scanning: complete to a large bound but structurally sterile.
- One- and two-slot repair around Descartes: negative in the tested ranges and
  increasingly remote from actual OPN constraints.
- `S_6` brute completion: the final Diophantine windows dominate; more compute
  does not supply a transfer to OPNs.
- Global local-move classification: potentially attractive adjacent
  Diophantine mathematics, but not a direct OPN obstruction.
- Amicable and perfect-polynomial analogies: no concrete transfer lemma was
  found.
- Generic certificate-language engineering: valuable for auditing, but it
  should not displace discovery unless tied to a specific live branch.

## Main lesson

The verification discipline worked; the discovery strategy became too local
and too enumerative. The next phase keeps exact checkers but moves the search
up one level—from values inside inherited representations to the invention and
guided exploration of representations themselves. The live plan is in
`PROGRAM.md`.
