# F5 sigma-closure templates: three and four slots

> **Status after adversarial review (2026-07-22): exact but strategically
> stopped.** An independent implementation reproduced every census count and
> the digest, and the DHP translation and sink-SCC proof survived review.
> However, closed three- and four-slot realizations are already excluded by
> much stronger classical results; edge-minimal kernels do not control
> realizations of their supergraphs; and DHP Theorem 2 adds no information at
> these sizes beyond the corollary to Theorem 1. Do not run a realization
> program on the 13 kernels. See “Adversarial correction and literature gate”
> below.

## Scope and outcome

This report classifies **closed full-support** sigma topologies with three or
four prime-power slots.  It does not classify a three- or four-cycle embedded
in a larger support: external valuation inflow would have to be represented by
additional edges and slots.

The topology classification is complete.  With the Euler slot distinguished,
there are

- 9 admissible three-slot directed supports; and
- 286 admissible four-slot directed supports,

up to relabeling the non-Euler slots.  Here “admissible” means that the support
passes all of the following before primes are chosen: no self-feed, exact
valuation balance, Euler parity, total 2-adic inflow one, strong connectivity,
and the Dandapat--Hunsucker--Pomerance (DHP) non-property-S corollary.

The exact artifact is `checks/f5_topology_enum.py`; the complete census,
including a canonical minimal valuation matrix and row equations for every
support, is `results/f5_topologies_3_4.json`.

This is an abstract-ledger classification, not a new restriction on odd
perfect numbers and not a claim of literature novelty.  No Diophantine
realization was found or asserted.  Indeed, a realization of a closed
three- or four-prime support would itself be an odd perfect number with
`omega <= 4`, already excluded much more strongly by the classical lower
bounds.  The value here is that the topology layer is now exact and separated
from the hard realization layer.

## Definition

Let the slots be `0,...,n-1`, with slot 0 distinguished as Euler.  A weighted
support is a loopless nonnegative integer matrix `W=(w_ij)`, where

```text
w_ij = v_{p_j}(sigma(p_i^a_i)).
```

An edge `i -> j` means exactly `w_ij > 0`.  Closure and exact valuation balance
give

```text
a_j = sum_i w_ij.                                      (B)
```

The topology-level Euler and 2-adic rows are

```text
a_0 = 1 (mod 4),        p_0 = 1 (mod 4),
a_j positive even       for j > 0,
v_2(sigma(p_0^a_0)) = 1,
v_2(sigma(p_j^a_j)) = 0 for j > 0.
```

The congruence on the Euler prime is retained as a color on slot 0; it becomes
an arithmetic condition only when a prime is chosen.  The exact row equation
left for realization is

```text
sigma(p_i^a_i) = 2^[i=0] * product_j p_j^w_ij.         (R_i)
```

Thus (B) is imposed before any integers are selected, while the equations
`(R_i)` are not silently treated as solved.

## Classification theorem

For `n` equal to 3 or 4, a rooted loopless directed support is admissible if
and only if it is strongly connected and is not the bidirected star centered
at the Euler vertex.  Every such support has the following complete family of
balanced positive valuation matrices:

- in the Euler target column, choose arbitrary positive edge weights with sum
  `4u_0+1`, where `4u_0+1 >= indegree(0)`;
- in every non-Euler target column `j`, choose arbitrary positive edge weights
  with sum `2u_j`, where `u_j >= 1` and
  `2u_j >= indegree(j)`; and
- set `a_j` equal to that column sum.

Conversely every topology-level balanced weighting is obtained this way.
This is a semilinear parameterization: free exponents are allowed rather than
cut off at an artificial bound.

### Proof

The parameterization is immediate from (B), one target column at a time.  A
positive composition of the required parity exists exactly when its sum is at
least the indegree.  Strong connectivity supplies positive indegree and
outdegree at every vertex.

Strong connectivity is forced by realization, not assumed for convenience.
Let `C` be a sink strongly connected component and put

```text
M_C = product_{j in C} p_j^a_j,
r_j = sum_{i not in C} w_ij.
```

Since no support edge leaves `C`, exact factorization and (B) give

```text
sigma(M_C) / M_C = 2^epsilon / product_{j in C} p_j^r_j,
```

where `epsilon=1` if `C` contains the Euler slot and is zero otherwise.  The
left side is greater than one.  Therefore `C` must contain the Euler slot;
and, because every `p_j` is odd, all `r_j` must be zero.  Hence `C` has no
incoming edge either.  If another component existed, the remaining finite
condensation DAG would have a sink without the Euler slot, a contradiction.

DHP define `N(m)` to count the non-Euler components incident to an interaction
with another non-Euler component.  Their Theorem 1 and its corollary show that
an OPN cannot have property S, equivalently `N(m)>0`. Since an edge has two
distinct endpoints, `N(m)=1` is impossible, so already `N(m)>=2`.

Their stronger Theorem 2 gives

```text
N(m) >= nu + 1 - floor(log_2(nu+1)),
```

where `nu=n-1`. The lower bound is also only 2 for both `n=3` and `n=4`, so
its density content is redundant here; it first improves on `N(m)>0` when
`nu>=4`. Thus the induced non-Euler graph must contain an edge. A strongly
connected rooted
digraph with no such edge can only have every pair `0,i` in both directions:
the unique bidirected Euler-centered star.  Conversely one non-Euler edge has
two non-Euler endpoints, so it meets the DHP bound at these two sizes.  This
proves the structural characterization.

Finally, exhaustive enumeration checks all `2^(n(n-1))` labelled loopless
supports and quotients by the `(n-1)!` permutations fixing the Euler slot.
Rooted orbit sizes sum back to the labelled count.  The checked counts are:

| slots | labelled strong | labelled after DHP | rooted strong | rooted after DHP |
|---:|---:|---:|---:|---:|
| 3 | 18 | 17 | 10 | 9 |
| 4 | 1606 | 1605 | 287 | 286 |

The edge distributions after quotienting are

```text
n=3: 3:1, 4:4, 5:3, 6:1
n=4: 4:1, 5:15, 6:54, 7:85, 8:74, 9:39, 10:14, 11:3, 12:1.
```

There are 2 edge-minimal three-slot kernels (one directed 3-cycle and one
bidirected path whose middle vertex is non-Euler) and 11 edge-minimal
four-slot kernels (one with 4 edges, seven with 5, and three with 6). Every
admissible support contains one of these kernels as a graph. This is only a
combinatorial compression: adding an edge changes row factorizations and
column sums, so non-realizability of a kernel does **not** imply
non-realizability of its supergraphs. The JSON records all kernels as census
data, not as a Diophantine reduction.

## Realization layer

The topology census does not make an edge equation primitive.  A row of
outdegree one has the form

```text
sigma(p^a) = q^b
```

for a non-Euler source (and has an extra factor 2 for the Euler source).
When `b>1`, the first equation is a Nagell--Ljunggren equation after choosing
a prime divisor of `b`.  Bennett--Levin prove only the necessary restriction
`Omega(a+1) <= 3`; they explicitly note that finiteness of all solutions is
beyond current technology.  When `b=1`, their perfect-power theorem does not
apply.  The enumerator therefore labels such rows `pure_rows` but never solves
them.

There is exactly one all-pure topology at each size: the directed `n`-cycle.
For a cyclic ordering its parametric equations are

```text
sigma(p_0^(4u_0+1)) = 2 p_1^(2u_1),
sigma(p_i^(2u_i))   = p_(i+1)^(2u_(i+1))  (1 <= i < n-1),
sigma(p_(n-1)^(2u_(n-1))) = p_0^(4u_0+1).
```

This is the closest odd analogue of the two-slot even-perfect pattern in the
census, but it is a simultaneous chain of unsolved exponential Diophantine
equations, not a family reduced to primality conditions.  The other supports
replace one or more pure-power equations with `S`-smooth repunit equations.

For any proposed concrete support and exponents, the existing exact
complete-support checker remains the cheapest falsifier.  It verifies every
slot's support closure and then the full valuation ledger; the general
candidate checker independently verifies primality and `sigma(N)=2N`.

## Position relative to the literature

Dandapat, Hunsucker, and Pomerance classify property S in their Theorem 1:
the only multiply perfect examples are 672 and the even perfect numbers, so
no odd perfect number has the two-block closure posed by Suryanarayana. That
corollary is sufficient for the three- and four-slot star exclusion; Theorem
2's stronger density bound is numerically redundant here.
[Primary PDF](https://msp.org/pjm/1975/57-2/pjm-v57-n2-p07-p.pdf)

Yamada studies the broader two-cycle system `sigma(N)=aM`, `sigma(M)=bN`.
His effective finiteness theorem has explicit fixed-support hypotheses; in
particular Theorem 1.4 fixes `a,b,k,k_0`, and Corollary 1.5 gives effective
finiteness for odd superperfect numbers of fixed support size.  It is not a
classification of the three- and four-slot directed supports above.
[Primary PDF](https://www.numdam.org/item/10.5802/jtnb.1121.pdf)

Bennett and Levin prove `Omega(n)<=3` for a solution of the
Nagell--Ljunggren equation, not a complete solution of the edge equations.
[Author PDF](https://personal.math.ubc.ca/~bennett/BeLe-Mona-2015.pdf)

Dittmer enumerates positive odd spoof factorizations by factor count, and the
BYU Computational Number Theory Group enumerates broader spoof
factorizations; neither is a topology-first valuation census.
[Dittmer DOI](https://doi.org/10.1090/S0025-5718-2013-02793-7) ·
[BYU author PDF](https://mathdept.byu.edu/~pace/Spoof_web.pdf)

## Reproduction

The computation is only 64 plus 4096 labelled graphs and is intentionally a
local lightweight check, not heavy compute.

```bash
python3 checks/verify_candidate.py --selftest
python3 checks/f5_topology_enum.py --selftest
python3 checks/f5_topology_enum.py --enumerate \
  --output results/f5_topologies_3_4.json
python3 checks/f3_support_closure.py --selftest
```

The census file stores a SHA-256 digest of its canonical JSON content before
the digest field is added.  The current digest is
`c25f9672b83d1ae1c3dd3fd484d1734a0c0473db947fcfa24fbbeb98a0524454`.

## Adversarial correction and literature gate

The post-commit adversarial review independently re-enumerated the graphs
using Tarjan SCCs and explicit rooted orbits and reproduced every count,
distribution, minimal-kernel statistic, and the census digest. It also
verified the DHP translation, the sink-SCC proof, and the Bennett--Levin and
Yamada citations. Its strategic verdict is nevertheless decisive:

1. A realized closed three- or four-slot support would be an OPN with at most
   four distinct prime factors, a class excluded since long before the modern
   `omega>=10` bound. Eliminating these templates cannot improve the OPN
   frontier.
2. The 13 edge-minimal kernels do not cover realization. Adding an edge
   changes the Diophantine equations, so impossibility does not propagate
   upward through the graph-containment order.
3. At `nu=2,3`, DHP Theorem 2 merely says `N(m)>=2`, which already follows
   from the Theorem 1 corollary plus the fact that one edge has two endpoints.

A targeted follow-up literature pass also blocks an automatic pivot to a
one-node “environment” model:

- Brent--Cohen and Ochem--Rao factor chains already propagate prime divisors
  of `sigma(p^a)` into an incompletely known ambient support; this is the
  operational open-boundary problem.
  [Brent--Cohen primary PDF](https://www.ams.org/mcom/1989-53-187/S0025-5718-1989-0968150-2/S0025-5718-1989-0968150-2.pdf) ·
  [Ochem--Rao primary PDF](https://www.lirmm.fr/~ochem/opn/opn.pdf)
- Chen--Chen exclude several low-complexity shapes for the cross-block index
  `sigma(N/q^alpha)/q^alpha`, directly adjacent to locally closed component
  sets.
  [Primary article](https://doi.org/10.1017/S0004972712000032)
- Rodgers's January 2026 unrefereed preprint independently defines the same
  weighted sigma graph and exact incoming valuation balance. It is cited only
  as priority for the language, not relied on for a theorem; the targeted read
  did not find the sink-SCC statement there.
  [Preprint record](https://doi.org/10.5281/zenodo.18446275)

The reusable mathematical residue is the sink-SCC lemma: the full sigma graph
of a hypothetical OPN is strongly connected, equivalently no proper nonempty
component set has zero sigma outflow. No explicit earlier statement was found
in the targeted search, but it is elementary and folklore-adjacent to factor
chains and DHP, so no novelty claim is made.

**F5 is stopped here.** Do not write an open-topology enumerator merely by
adding an environment slot: external inflow turns internal equalities into
weak inequalities and makes small motifs nearly unconstrained. Reopen F5 only
after proposing, and checking against the sources above, a quantitative
cut/expansion invariant that (i) is induced by every actual OPN, (ii) survives
arbitrary external valuation flow, and (iii) yields more than existing factor
chains or cross-block index exclusions. The cheapest falsifier should be a
hand construction showing the environment can satisfy the proposed rows;
code comes only after that test fails.
