# F5 sigma-closure templates: three and four slots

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
and the Dandapat--Hunsucker--Pomerance (DHP) Theorem 2 interaction bound.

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
with another non-Euler component.  Their Theorem 2 gives

```text
N(m) >= nu + 1 - floor(log_2(nu+1)),
```

where `nu=n-1`.  The lower bound is 2 for both `n=3` and `n=4`.  Thus the
induced non-Euler graph must contain an edge.  A strongly connected rooted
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
four-slot kernels (one with 4 edges, seven with 5, and three with 6).  Every
admissible support contains one of these kernels.  The JSON records all of
them rather than relying on a drawing convention.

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
no odd perfect number has the two-block closure posed by Suryanarayana.  Their
Theorem 2 is the density input used above.  [Primary PDF](https://msp.org/pjm/1975/57-2/pjm-v57-n2-p07-p.pdf)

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

## Next realization test

Do not enlarge a prime search box.  The next structure-guided step is to take
the 13 edge-minimal kernels and apply cyclotomic/order constraints to their
pure rows first.  A useful next result would either eliminate a kernel for all
parameters, or turn one kernel into a finite list of explicit prime-value
conditions.  Any concrete assignment goes immediately through
`f3_support_closure.py` and then `verify_candidate.py`.
