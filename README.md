# Odd perfect numbers

An integer `n` is perfect when the sum-of-divisors function satisfies
`sigma(n) = 2n`. This project studies whether an odd perfect number exists.

## Goal

The primary goal is either:

- an odd perfect number given in completely factored form; or
- a rigorous obstruction that narrows the possible factorizations of an odd
  perfect number.

A candidate witness must be accompanied by a checker that:

1. validates the factorization and the primality of every stated factor;
2. confirms that the represented integer is positive and odd; and
3. computes
   `sigma(n) = product((p^(a + 1) - 1) / (p - 1))`
   and verifies `sigma(n) = 2n` exactly.

No odd perfect number has been found here.  The repository now contains one
modest universal restriction: a hypothetical OPN cannot have every
prime-power divisor sum supported on a single odd prime.  This is a short
corollary of Ljunggren's square-repunit theorem; a targeted search did not
find the graph formulation in print, but no literature-novelty claim is made.
The remaining completed work consists of reproducible audits, bounded
censuses, and structural results about nearby spoof factorizations.  Most of
those experiments now serve mainly as negative guidance.

## Strategy

The live program is structure-first synthesis:

- search over compact representations, factor-chain topologies, and global
  constructions rather than consecutive integers;
- let models propose many unconventional structures and use exact computation
  to reject them cheaply;
- require positivity, primality, and coprimality to enter early enough that a
  spoof identity cannot masquerade as progress; and
- keep verification ruthless while writing mathematical arguments in normal
  prose, without mandatory status labels.

Large scans are justified only when they adjudicate a specific structural
hypothesis. The spoof/local-move program is frozen unless a precise transfer
back to actual odd perfect numbers is supplied.

## Repository map

- `PROGRAM.md` is the live research strategy, current state, and next-session
  handoff.
- `HISTORY.md` records the literature baseline, completed experiments, failed
  directions, lessons, and reproduction commands.
- `checks/` contains the candidate checker and reproducible audit scripts.
- `results/` contains saved computational artifacts.
- `reports/` contains specialized external-facing reports.

## Start here

```bash
python3 checks/verify_candidate.py --selftest
```

Then read `PROGRAM.md`. The standing project instructions and permanent
motivation are in `AGENTS.md` (and imported by `CLAUDE.md`).
