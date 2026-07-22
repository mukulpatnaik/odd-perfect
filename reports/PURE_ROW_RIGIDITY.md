# Pure-row rigidity in the sigma graph

## Outcome

There is a correct universal restriction on every hypothetical odd perfect
number:

> Some prime-power component has a divisor sum with at least two distinct odd
> prime divisors.

The useful local statement is sharper.  A pure non-Euler row feeding a
uniquely supplied non-Euler target is forced to be

```text
3^4 -> 11^2 -> {7, 19}.
```

Moreover, the edges from `11^2` to 7 and 19 both have valuation one, so Euler
parity forces each of 7 and 19 to receive another sigma edge.  This is an exact
fork-and-refill motif induced inside every actual OPN satisfying the two local
degree hypotheses.

The result is modest.  It forbids the all-pure regime but does not bound how
many pure rows can occur when targets have several suppliers.  A targeted
literature search did not find this exact graph corollary in print, but the
proof is a short combination of classical results and no novelty claim is
made.

## Definitions

Write a hypothetical odd perfect number in Eulerian form

```text
N = pi^alpha * product_i p_i^(2a_i),
pi = alpha = 1 (mod 4).
```

Its directed sigma graph has one vertex for every prime-power component and
an edge `p -> q` when

```text
q | sigma(p^e).
```

The edge weight is `v_q(sigma(p^e))`.  Exact perfectness gives the incoming
balance

```text
e_q = sum_p v_q(sigma(p^e_p)).
```

A row is **pure** if its divisor sum has exactly one distinct odd prime
divisor.  Thus a non-Euler pure row has `sigma(p^(2a)) = q^c`; the Euler row
has the additional factor 2.  There are no self-edges because
`sigma(p^e) = 1 (mod p)`.  Every row has at least one odd target: a
non-Euler divisor sum is odd and greater than one, while the Euler row is
greater than two and supplies the unique factor 2 in `sigma(N)=2N`.

## Forced-branch theorem

**Theorem.**  Let `p^(2a)` and `q^(2b)` be non-Euler components of an odd
perfect number.  Suppose the row at `p` is pure with target `q`, and suppose
`q` has indegree one in the full sigma graph.  Then

```text
p^(2a) = 3^4,       q^(2b) = 11^2.
```

Consequently

```text
sigma(11^2) = 7 * 19,
```

so 7 and 19 are non-Euler prime divisors of `N`, both edges have weight one,
and each target has at least one further incoming edge.

**Proof.**  Purity gives `sigma(p^(2a)) = q^c`.  Since `q` has no other
incoming row, exact valuation balance gives `c = 2b`.  Hence

```text
(p^(2a+1) - 1)/(p - 1) = (q^b)^2.                 (1)
```

Ljunggren's theorem says that the only integer solutions to

```text
(x^n - 1)/(x - 1) = y^2,    |x| > 1, n > 2, y > 0,
```

are `(x,n,y)=(7,4,20)` and `(3,5,11)`.  Here `n=2a+1` is odd, so the first
solution is impossible.  Equation (1) therefore has `p=3`, `2a+1=5`, and
`q^b=11`.  Since `q` is prime, `q=11` and `b=1`.  Finally,
`sigma(11^2)=133=7*19`.  Both valuations are one.  The exponents of the
non-Euler components at 7 and 19 are positive and even, so their incoming
valuation totals cannot consist only of those single units.  Each has another
supplier.  This proves the theorem.

## All-pure corollary

**Corollary.**  No odd perfect number has every row pure.  Equivalently, for
every odd perfect number there is a component `p^e || N` such that
`sigma(p^e)` has at least two distinct odd prime divisors.

**Proof.**  If every row were pure, every vertex would have outdegree one.
Every vertex has positive indegree by exact valuation balance.  Since the
finite graph has as many edges as vertices, every indegree is also one.

The full sigma graph of an OPN is strongly connected.  For completeness,
take a sink strongly connected component `C` and let `M_C` be the product of
its prime-power components.  If `C` omits the Euler component, no factor 2 is
emitted inside `C`, and exact balance gives `sigma(M_C)/M_C <= 1`, contrary
to `sigma(M_C)>M_C`.  If `C` contains the Euler component, any external
inflow would give `sigma(M_C)/M_C = 2/R <= 2/3`, again impossible.  Hence it
has no external inflow.  It also has no outflow by construction, so if any
component remained outside `C`, the remaining condensation DAG would have a
sink omitting Euler, which was already shown impossible.  Thus the graph is
one directed cycle.

Nielsen proved that an OPN has at least ten distinct prime factors.  In a
cycle of that length with only one Euler vertex, some edge has both source
and target non-Euler.  Apply the theorem to this edge: its target must be
`11^2`, whose row has the two odd targets 7 and 19.  That contradicts the
assumption that every row is pure.

Only the existence of at least three components is needed in the last
paragraph; the modern lower bound is cited because it is the project's
standing verified baseline.

## Audit of Claude's proposed proof

Claude's conclusion was right, but its Euler-row step was not established.
For an Euler source the row equation has the form

```text
(x^n - 1)/(x - 1) = 2y^2,
```

which is not Ljunggren's square-repunit equation.  The proposed Zsigmondy
sentence did not prove that this row has two distinct odd prime divisors.
The repaired proof never uses the Euler row: exact indegree converts one
non-Euler row into a square repunit, and the forced `11^2` target immediately
branches.

This also clarifies the scope of Bennett--Levin.  General pure rows remain
Nagell--Ljunggren equations and are not solved primitives.  The result here
uses only the completely solved square case forced by a uniquely supplied
non-Euler target.

## Literature position

- Ljunggren's original 1943 paper states the complete square-repunit
  classification used above.  The four-page primary scan is
  [here](https://msleziak.com/temp/Ljunggren.pdf).
- Dandapat--Hunsucker--Pomerance 1975 classify the two-block property S and
  prove a density theorem for interactions among non-Euler components.  Their
  statements do not give the pure-row corollary above
  ([primary PDF](https://msp.org/pjm/1975/57-2/pjm-v57-n2-p07-p.pdf)).
- Broughan--Delbourgo--Zhou 2013, Lemmas 3 and 8, quote the same Ljunggren
  theorem but apply it to a square cross-block index at the Euler component,
  forcing `alpha=1`.  That is a different use
  ([author PDF](https://kevinbroughan.nz/papers/chenchenformatted.pdf)).
- Nielsen's `omega(N)>=10` result is in *Odd perfect numbers, Diophantine
  equations, and upper bounds*
  ([primary PDF](https://www.ams.org/mcom/2015-84-295/S0025-5718-2015-02941-X/S0025-5718-2015-02941-X.pdf)).
- A targeted text search of all three January--February 2026 Rodgers
  sigma-graph preprints found no use of Ljunggren and no pure-row exclusion.
  The first record is [here](https://doi.org/10.5281/zenodo.18446275).  Those
  unrefereed preprints are checked only for priority, not used as authority.

This was a targeted gate, not an exhaustive historical search.  The theorem
should be described as a verified classical corollary unless a fuller review
establishes novelty.

## Exact controls and stopping rule

Run:

```bash
python3 checks/verify_candidate.py --selftest
python3 checks/pure_row_rigidity.py --selftest
python3 checks/pure_row_rigidity.py --scan-limit 1000000000000
```

The checker verifies the exceptional motif exactly and enumerates all square
repunits up to the stated value as a regression control.  The bounded scan is
not a proof of Ljunggren's theorem and says so in its output.

Do not turn this into a larger pure-row census.  With several incoming rows,
the target exponent no longer forces an individual row valuation to be even,
and the general Nagell--Ljunggren problem returns.  Reopen only with a new
capacity bound on multiple suppliers that improves existing factor-chain or
DHP machinery.
