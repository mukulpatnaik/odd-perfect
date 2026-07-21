# Seed constraint and provenance registry

This registry records exact published statements and the evidence class of each
entry.  `omega(N)` counts distinct prime factors and `Omega(N)` counts prime
factors with multiplicity.

## Published odd-perfect constraints

### Ochem--Rao (2012)

- **SOURCED.** For every odd perfect number `N`, `N > 10^1500`. Theorem 1,
  printed p. 1870.
- **SOURCED.** For every odd perfect number `N`, `Omega(N) >= 101`. Theorem 2,
  printed p. 1873.
- **SOURCED.** For every odd perfect number `N`, its largest component (prime
  power in its factorization) exceeds `10^62`. Theorem 3, printed p. 1874.
- Proof type: **hybrid**. The arguments combine mathematical branch rules and
  exact inequalities with a C++/GMP factor-chain computation. The paper's
  Figure 2 reports, respectively, 22,514,255; 447,019,005; and 6,574,758
  branchings for Theorems 1--3.
- Source: Pascal Ochem and Michael Rao, "Odd perfect numbers are greater than
  `10^1500`," *Mathematics of Computation* 81 (2012), 1869--1877.
  DOI: [10.1090/S0025-5718-2012-02563-4](https://doi.org/10.1090/S0025-5718-2012-02563-4).
  [Author-hosted paper](https://www.lirmm.fr/~ochem/opn/opn.pdf).

### Nielsen (2015)

- **SOURCED.** For every odd perfect number `N`, `omega(N) >= 10`;
  equivalently, there is no odd perfect number with fewer than ten distinct
  prime factors. Theorem 3.8, printed p. 2563.
- Proof type: **hybrid**. The theoretical bounds feed an exhaustive program;
  the paper reports just over thirty million cases and just over one day on one
  core for the final rerun, in addition to the earlier computation supporting
  Theorem 2.6.
- Source: Pace P. Nielsen, "Odd perfect numbers, Diophantine equations, and
  upper bounds," *Mathematics of Computation* 84 (2015), 2549--2567.
  DOI: [10.1090/S0025-5718-2015-02941-X](https://doi.org/10.1090/S0025-5718-2015-02941-X).
  [Author-hosted paper](https://mathdept.byu.edu/~pace/BestBound_web.pdf).

### Goto--Ohno (2008)

- **SOURCED.** For every odd perfect number `n`, if `P_n` is its largest prime
  factor, then `P_n > 10^8`. Theorem 1.1, printed p. 1859.
- Proof type: **hybrid**. Handwritten cyclotomic and factor-chain reductions
  are combined with exhaustive programs. The authors' expanded source reports
  about 25,800 CPU-hours and includes the programs and detailed tables.
- Source: Takeshi Goto and Yasuo Ohno, "Odd perfect numbers have a prime factor
  exceeding `10^8`," *Mathematics of Computation* 77 (2008), 1859--1868.
  DOI: [10.1090/S0025-5718-08-02050-9](https://doi.org/10.1090/S0025-5718-08-02050-9).
  [Author-hosted expanded paper and programs](https://www.ma.noda.tus.ac.jp/u/tg/perfect/perfect.pdf).

### Ochem--Rao (2014)

- **SOURCED.** For every odd perfect number `N`,
  `Omega(N) >= 2*omega(N) + 51`. Theorem 2, printed p. 2435.
- Proof type: **hybrid**. Theorem 1 is handwritten; the paper explicitly says
  Theorem 2 is proved in Section 4 via computation using the authors' earlier
  factor-chain method.
- Source: Pascal Ochem and Michael Rao, "On the number of prime factors of an
  odd perfect number," *Mathematics of Computation* 83 (2014), 2435--2439.
  DOI: [10.1090/S0025-5718-2013-02776-7](https://doi.org/10.1090/S0025-5718-2013-02776-7).
  [Author-hosted paper](https://www.lirmm.fr/~ochem/opn/opnf.pdf).

## Adjacent computational records

### Battiato--Borho (1988)

- **SOURCED.** There exist odd amicable pairs `(A,B)` with `3` dividing
  neither member. Section 2 and Tables 1--2, printed pp. 634--635, exhibit
  fifteen such pairs. This result has no theorem or corollary number.
- Proof type: **computational construction**. The paper gives factorizations
  and decimal expansions and describes a constructive search ending in
  primality tests; the displayed pairs can be checked directly.
- Source: S. Battiato and W. Borho, "Are there odd amicable numbers not
  divisible by three?" *Mathematics of Computation* 50 (1988), 633--637.
  DOI: [10.1090/S0025-5718-1988-0929559-5](https://doi.org/10.1090/S0025-5718-1988-0929559-5).
  [Publisher paper](https://www.ams.org/mcom/1988-50-182/S0025-5718-1988-0929559-5/S0025-5718-1988-0929559-5.pdf).
- **CHECKED:** `(12285,14595)` is an odd amicable pair with both divisor sums
  equal to `26880`, and `gcd(12285,14595)=105`. Re-run
  `python3 checks/verify_amicable_example.py`. The large shared core is a scope
  warning against treating this example as a lightly relaxed fixed point.

### Dittmer (2014) and Descartes (1638)

- **SOURCED.** Every spoof odd perfect number with fewer than seven
  quasi-prime factors is the Descartes factorization
  `3^2 * 7^2 * 11^2 * 13^2 * 22021`. Theorem 6.1, printed p. 2580.
- Proof type: **hybrid**. Lemmas justify a finite enumeration; the final proof
  invokes the exhaustive algorithm for one through six quasi-prime factors.
- Source: Samuel J. Dittmer, "Spoof odd perfect numbers," *Mathematics of
  Computation* 83 (2014), 2575--2582.
  DOI: [10.1090/S0025-5718-2013-02793-7](https://doi.org/10.1090/S0025-5718-2013-02793-7).
  [Publisher paper](https://www.ams.org/journals/mcom/2014-83-289/S0025-5718-2013-02793-7/S0025-5718-2013-02793-7.pdf).
- **SOURCED.** Descartes wrote to Mersenne on 15 November 1638 that, if 22021
  were prime, multiplying it by `9018009 = (3*7*11*13)^2` would give the
  perfect number 198585576189. Exact reference: Rene Descartes to Marin
  Mersenne, letter CXLIX, 15 November 1638, in *Oeuvres de Descartes*, ed.
  Charles Adam and Paul Tannery, vol. II (Paris: Leopold Cerf, 1898),
  pp. 429--430. This seventeenth-century letter has no DOI.
  [Edition text and scan index](https://fr.wikisource.org/wiki/%C5%92uvres_de_Descartes/%C3%89dition_Adam_et_Tannery/Tome_2/Texte_entier).

### Scope of later spoof families

- **SOURCED.** There are multiple infinite families of nontrivial odd spoof
  perfect factorizations in the generalized integer-base sense. These families
  necessarily use an increasing number of bases. Theorem 6.2 also proves that,
  for each fixed number of bases, there are only finitely many nontrivial odd
  primitive spoof perfect factorizations.
- **SOURCED scope warning.** These are not infinite families of positive
  exponent-one Descartes quotients. The definition permits negative bases,
  repeated bases, and bases that are not relatively prime; the paper explicitly
  leaves open whether infinitely many primitive odd examples exist without the
  base `1`, without its base-adjoining construction, and with pairwise coprime
  bases. Therefore the published infinite-family result does not supply the
  proposed Mersenne-style one-primality-slot reduction.
- **SOURCED** (read from the author-hosted version in R4; page numbers are that
  version's):
  - Definition 1.1 (p. 2): a factorization is `n = prod x_i^{a_i}` with
    `x_i` any integers and `a_i >= 1`; `sigma-tilde` multiplies the formal
    geometric sums; spoof perfect means `sigma-tilde(n) = 2n`. Repeated,
    negative, and non-coprime bases are all permitted; factorizations with a
    base `0` or `-1` are called trivial.
  - Proposition 4.1 (p. 6): in any odd spoof perfect factorization exactly one
    exponent is odd, and its base `x` and exponent `a` satisfy
    `x == a == 1 (mod 4)` (the Eulerian base and exponent).
  - Proposition 4.2 (p. 6): any positive odd spoof perfect factorization with
    `k` bases satisfies `n < 2^(2^(2k))`; Corollary 4.3 concludes finiteness at
    each fixed number of bases. The paper attributes to Dittmer the fact that
    `1^1` and Descartes's example are the only positive odd spoof perfect
    factorizations with fewer than seven bases (p. 6).
  - Equation (6.1) (p. 8): the base-expansion identity
    `sigma-tilde_{-1}(x^a) = sigma-tilde_{-1}(x^{a+1} * (-(1+x+...+x^{a+1}))^1)`;
    raising the Eulerian exponent by one forces adjoining the negative base
    `-(1 + x + ... + x^{a+1})`. Applied to Descartes's Eulerian factor this
    gives the printed example `3^2 7^2 11^2 13^2 22021^2 (-484946463)^1`
    (p. 2), reproduced exactly by `checks/verify_growth_obstruction.py`.
  - Section 6 (p. 11): twenty-one nontrivial odd primitive spoof perfect
    factorizations with fewer than seven bases in total; the partial `k = 7`
    search found one further odd example and no new positive examples.
  - Section 7 open question (p. 13): whether infinitely many nontrivial odd
    primitive spoof perfect factorizations exist that avoid base `1`, avoid
    the (6.1) construction, and have pairwise relatively prime bases.
- Source: BYU Computational Number Theory Group, "Odd, spoof perfect
  factorizations," *Journal of Number Theory* 234 (2022), 31--47, especially
  Definition 1.1, Theorem 6.2, and the open questions in Section 7.
  DOI: [10.1016/j.jnt.2021.07.028](https://doi.org/10.1016/j.jnt.2021.07.028).
  [Author-hosted paper](https://mathdept.byu.edu/~pace/Spoof_web.pdf).

### Positive one-slot spoof census baseline

- **SOURCED.** Toth defines `S` by `2n/sigma(n) - 1 = 1/x` for a positive
  integer `x`; prime `x` makes `nx` perfect and odd composite `x` makes it a
  positive one-slot spoof. His exhaustive Mathematica computation reports no
  odd spoof other than Descartes for `n <= 10^12` and states Theorem 1: any
  other such spoof has its non-pseudo-prime component greater than `10^12`.
- Proof type: **computational** and not independently reproduced here. The R3
  census is narrower in shape (`n=m^2`) but extends that square subdomain to
  `m <= 10^9`, i.e. `n <= 10^18`.
- Source: Laszlo Toth, "On the Density of Spoof Odd Perfect Numbers,"
  *Computational Methods in Science and Technology* 27(1) (2021), 25--28.
  DOI: [10.12921/cmst.2021.0000005](https://doi.org/10.12921/cmst.2021.0000005).
  [Paper](https://cmst.eu/wp-content/uploads/files/10.12921_cmst.2021.0000005_TOTH.pdf).

### Perfect polynomials over `F_2[T]`

- **SOURCED.** Canaday's conjecture says that there is no nontrivial odd
  perfect polynomial over `F_2[T]`. An odd perfect polynomial would be a square;
  it would have at least five distinct irreducible factors and at least twelve
  factors counted with multiplicity. A complete computation excludes degree at
  most 200 (Theorems 1.2 and 1.3).
- **SOURCED status through 2022; UNVERIFIED current-to-2026 status.** A 2022
  primary paper still treats discovery of further perfect polynomials as open.
  This repository did not establish that no resolution appeared after that
  paper, so the phrase "still open" in 2026 must retain the latter label.
- Sources: U. Caner Cengiz, Paul Pollack, and Enrique Trevino, "Counting
  perfect polynomials," *Finite Fields and Their Applications* 47 (2017),
  242--255, DOI
  [10.1016/j.ffa.2017.05.006](https://doi.org/10.1016/j.ffa.2017.05.006),
  [author copy](https://www.pollack-math.net/OddPerfectPolynomials-revised.pdf);
  and Luis H. Gallardo and Olivier Rahavandrainy, "Admissible family for binary
  perfect polynomials," arXiv:2202.08126 (2022),
  [preprint](https://arxiv.org/abs/2202.08126).

## Author-page-only bounds

- **UNVERIFIED.** The mathematical claims `N > 10^2200` and `Omega(N) >= 115`
  have not been upgraded here. Ochem's current project page reports them as
  later computations, but links the 2012 paper only for `10^1500` and `101`.
  [Primary author project page](https://www.lirmm.fr/~ochem/opn/).
- **UNVERIFIED.** The stronger statement that these two computations "remain
  unpublished" is not established by the available primary records. Ochem's
  publication page, current through 2025, lists only the 2012 and 2014
  odd-perfect papers, but one author's list cannot prove non-publication.
- To upgrade either mathematical bound, the audit needs a frozen, hashed
  release containing: the exact generator source and revision; target
  parameters and forbidden-prime configuration; the complete proof tree for
  `10^2200` or `Omega >= 115`; the exact factor database used; proof-grade
  primality/factor certificates; compiler, GMP, and machine-independent build
  instructions; and an independent verifier that checks branch coverage,
  every factor claim, and every terminal inequality. The currently linked
  public tree is for `N > 10^540`, while the old downloadable release is for
  the published `10^1500`, `101`, and `10^62` results; neither is the claimed
  stronger certificate.
