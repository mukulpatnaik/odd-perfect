#!/usr/bin/env python3
"""Candidate checker for the odd-perfect project.

Verifies the claim: "this factored integer is an odd perfect number".

Candidate format (canonical): a JSON list of [base, exponent] pairs with
strictly increasing integer bases and positive integer exponents, e.g.

    [[3, 2], [7, 2], [11, 2], [13, 2], [22021, 1]]

The represented integer is N = product(base ** exponent).

Checks, each mapped to a numbered claim:

  C1 (canonical form): the input is a non-empty list of [int, int] pairs,
     bases strictly increasing, exponents >= 1, no booleans, no other types.
  C2 (odd, positive): every base is an odd integer >= 3, so N is odd and > 1.
  C3 (primality gate): every base passes sympy.isprime. NOTE on trust level:
     sympy.isprime is deterministic for inputs below 2**64 and BPSW-based
     (no known counterexample, but not proof-grade) above. Bases >= 2**64
     are therefore reported as PROVISIONAL; the acceptance ladder requires
     independent proof-grade certificates for them before any claim advances.
  C4 (exact divisor sum): sigma(N) is computed exactly from the factorization
     as product over components of (p**(a+1) - 1) // (p - 1). The self-tests
     cross-check this against a separate implementation in the same SymPy
     dependency; this is not an independent software trust base.
  C5 (perfection): sigma(N) == 2 * N.

Verdict codes: MALFORMED (C1), NOT_ODD (C2), NOT_PRIME (C3),
INCONSISTENT_N (optional expected-N mismatch), NOT_PERFECT (C5), PROVISIONAL
(C3 passed only at probable-prime strength), RESOURCE_LIMIT (not a mathematical
verdict), OK.

The command-line interface treats invalid JSON and unreadable input as
MALFORMED. JSON integer tokens longer than JSON_INTEGER_DIGIT_LIMIT receive
RESOURCE_LIMIT rather than being misclassified as malformed. The verifier
otherwise assumes operator-controlled research artifacts and makes no
availability guarantee for adversarially large, valid exponents.

Usage:
  python3 verify_candidate.py candidate.json      # file with JSON candidate
  echo '[[3,2],[7,2]]' | python3 verify_candidate.py -
  python3 verify_candidate.py --selftest

Exit status 0 iff the candidate verifies (or all self-tests pass).
"""

import json
import sys

import sympy

PROOF_GRADE_LIMIT = 2**64  # sympy.isprime is deterministic below this bound
JSON_INTEGER_DIGIT_LIMIT = 4300


class CandidateResourceLimit(ValueError):
    pass


def sigma_from_factorization(pairs):
    """Exact sigma(N) from [[p, a], ...] via the geometric-sum formula (C4)."""
    total = 1
    for p, a in pairs:
        total *= (p ** (a + 1) - 1) // (p - 1)
    return total


def n_from_factorization(pairs):
    total = 1
    for p, a in pairs:
        total *= p ** a
    return total


def _is_plain_int(x):
    return isinstance(x, int) and not isinstance(x, bool)


def parse_candidate_json(raw):
    """Return (parsed, candidate, code, detail) without leaking parser errors."""

    def bounded_int(token):
        digits = token.lstrip("-")
        if len(digits) > JSON_INTEGER_DIGIT_LIMIT:
            raise CandidateResourceLimit(
                f"JSON integer has {len(digits)} digits; limit is {JSON_INTEGER_DIGIT_LIMIT}"
            )
        return int(token)

    try:
        return True, json.loads(raw, parse_int=bounded_int), "", ""
    except CandidateResourceLimit as exc:
        return False, None, "RESOURCE_LIMIT", str(exc)
    except (json.JSONDecodeError, UnicodeDecodeError, ValueError) as exc:
        return False, None, "MALFORMED", f"invalid JSON candidate: {exc}"


def _provisional_note(provisional):
    return (
        f"PROVISIONAL primality (>= 2**64, BPSW only) for {provisional}: "
        "proof-grade certificates required before this claim advances"
    )


def _perfect_verdict(provisional):
    if provisional:
        return False, "PROVISIONAL", f"sigma(N) == 2N; {_provisional_note(provisional)}"
    return True, "OK", "sigma(N) == 2N with all bases prime"


def verify(candidate, expected_n=None):
    """Return (ok, code, detail). See module docstring for codes C1-C5."""
    # C1: canonical form.
    if not isinstance(candidate, list) or len(candidate) == 0:
        return False, "MALFORMED", "candidate must be a non-empty list of pairs"
    pairs = []
    for i, item in enumerate(candidate):
        if not isinstance(item, list) or len(item) != 2:
            return False, "MALFORMED", f"entry {i} is not a [base, exponent] pair"
        p, a = item
        if not _is_plain_int(p) or not _is_plain_int(a):
            return False, "MALFORMED", f"entry {i} has non-integer (or boolean) parts"
        if a < 1:
            return False, "MALFORMED", f"entry {i} has exponent {a} < 1"
        pairs.append((p, a))
    bases = [p for p, _ in pairs]
    if any(b2 <= b1 for b1, b2 in zip(bases, bases[1:])):
        return False, "MALFORMED", "bases must be strictly increasing (no duplicates)"

    # C2: odd and positive.
    for p, _ in pairs:
        if p < 3 or p % 2 == 0:
            return False, "NOT_ODD", f"base {p} is not an odd integer >= 3"

    # C3: primality gate.
    provisional = []
    for p, _ in pairs:
        if not sympy.isprime(p):
            return False, "NOT_PRIME", f"base {p} fails the primality gate"
        if p >= PROOF_GRADE_LIMIT:
            provisional.append(p)

    n = n_from_factorization(pairs)
    if expected_n is not None and n != expected_n:
        return False, "INCONSISTENT_N", f"factorization represents {n}, not {expected_n}"

    # C4 + C5: exact perfection test.
    s = sigma_from_factorization(pairs)
    if s != 2 * n:
        detail = f"sigma(N) = {s} != {2 * n} = 2N"
        if provisional:
            detail += f"; {_provisional_note(provisional)}"
        return False, "NOT_PERFECT", detail

    return _perfect_verdict(provisional)


# --------------------------------------------------------------------------
# Self-tests. Each test states the claim it exercises.
# --------------------------------------------------------------------------

DESCARTES_SPOOF = [[3, 2], [7, 2], [11, 2], [13, 2], [22021, 1]]
DESCARTES_HONEST = [[3, 2], [7, 2], [11, 2], [13, 2], [19, 2], [61, 1]]


def selftest():
    failures = []

    def expect(name, candidate, code, expected_n=None):
        ok, got, detail = verify(candidate, expected_n=expected_n)
        if got != code:
            failures.append(f"{name}: expected {code}, got {got} ({detail})")

    # C1 negative tests: malformed encodings.
    expect("not-a-list", 12, "MALFORMED")
    expect("empty", [], "MALFORMED")
    expect("tuple-outer", ((3, 2), (5, 1)), "MALFORMED")
    expect("tuple-inner", [(3, 2), [5, 1]], "MALFORMED")
    expect("bad-arity", [[3, 2, 1]], "MALFORMED")
    expect("string-base", [["3", 2]], "MALFORMED")
    expect("float-exponent", [[3, 2.0]], "MALFORMED")
    expect("bool-base", [[True, 2]], "MALFORMED")
    expect("bool-exponent", [[3, True]], "MALFORMED")
    expect("zero-exponent", [[3, 0]], "MALFORMED")
    expect("negative-exponent", [[3, -2]], "MALFORMED")
    expect("duplicate-base", [[3, 2], [3, 1]], "MALFORMED")
    expect("unsorted-bases", [[7, 2], [3, 2]], "MALFORMED")

    # C2 negative tests: non-odd or out-of-range bases.
    expect("even-base", [[2, 4], [31, 1]], "NOT_ODD")  # 496: even perfect control
    expect("base-one", [[1, 2], [3, 2]], "NOT_ODD")
    expect("negative-base", [[-3, 2], [7, 2]], "NOT_ODD")

    # C3 negative tests: composite bases, including pseudoprime-flavored ones.
    expect("descartes-spoof-form", DESCARTES_SPOOF, "NOT_PRIME")  # 22021 = 19^2 * 61
    expect("carmichael-base", [[3, 2], [561, 1]], "NOT_PRIME")  # 561 = 3*11*17
    expect("semiprime-base", [[3, 2], [(10**9 + 7) * (10**9 + 9), 1]], "NOT_PRIME")

    # C3 boundary: probable-prime strength must be visible even if a later gate
    # fails, and can never produce an accepting perfect verdict.
    large_probable_prime = 18446744073709551629
    ok, code, detail = verify([[large_probable_prime, 1]])
    if ok or code != "NOT_PERFECT" or "PROVISIONAL primality" not in detail:
        failures.append("large-base-reporting: missing PROVISIONAL status")
    ok, code, _ = _perfect_verdict([large_probable_prime])
    if ok or code != "PROVISIONAL":
        failures.append("large-base-acceptance: provisional primality produced acceptance")

    # Expected-N consistency.
    expect("inconsistent-n", [[3, 1], [5, 1]], "INCONSISTENT_N", expected_n=16)

    # C5 negative test: Descartes honest form passes C1-C4, fails perfection,
    # with exact values pinned during the original checker review.
    ok, code, detail = verify(DESCARTES_HONEST)
    if code != "NOT_PERFECT":
        failures.append(f"descartes-honest-form: expected NOT_PERFECT, got {code}")
    d_n = n_from_factorization(DESCARTES_HONEST)
    d_s = sigma_from_factorization(DESCARTES_HONEST)
    if d_n != 198585576189 or d_s != 426027470778 or 2 * d_n != 397171152378:
        failures.append("descartes-honest-form: regression numbers changed")

    # Exact exponent-one quotient regression for the spoof construction.
    m_pairs = [[3, 1], [7, 1], [11, 1], [13, 1]]
    m = n_from_factorization(m_pairs)
    sigma_m2 = sigma_from_factorization([[p, 2] for p, _ in m_pairs])
    denominator = 2 * m * m - sigma_m2
    if m != 3003 or sigma_m2 != 18035199 or denominator != 819:
        failures.append("descartes-quotient: m, sigma(m^2), or denominator changed")
    elif sigma_m2 % denominator != 0 or sigma_m2 // denominator != 22021:
        failures.append("descartes-quotient: expected exact quotient 22021")

    # Command-line representation failures must be controlled verdicts.
    for name, raw, expected_code in [
        ("invalid-json", "not-json", "MALFORMED"),
        ("oversized-decimal-token", "[[3," + "9" * 5000 + "]]", "RESOURCE_LIMIT"),
    ]:
        parsed, _, got, _ = parse_candidate_json(raw)
        if parsed or got != expected_code:
            failures.append(f"{name}: expected {expected_code}, got {got}")

    # C4 positive control: exact sigma logic agrees with sympy on the even
    # perfect number 496 (the perfection identity itself, on a legal-even input
    # to the internal function only).
    if sigma_from_factorization([(2, 4), (31, 1)]) != 992:
        failures.append("sigma-496: expected 992")

    # C4 cross-check: second-implementation agreement on deterministic
    # pseudo-random odd factored integers; each must reach and fail exactly
    # the perfection check (proving gates C1-C3 pass well-formed input).
    odd_primes = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41]
    state = 1234567891
    for trial in range(50):
        pairs, used = [], set()
        state = (state * 48271) % (2**31 - 1)
        for j in range((state % 4) + 1):
            state = (state * 48271) % (2**31 - 1)
            p = odd_primes[state % len(odd_primes)]
            if p in used:
                continue
            used.add(p)
            state = (state * 48271) % (2**31 - 1)
            pairs.append([p, (state % 3) + 1])
        pairs.sort()
        if not pairs:
            continue
        n = n_from_factorization(pairs)
        if sigma_from_factorization(pairs) != sympy.divisor_sigma(n):
            failures.append(f"sigma-crosscheck: mismatch at {pairs}")
        ok, code, _ = verify(pairs)
        if sympy.divisor_sigma(n) != 2 * n and code != "NOT_PERFECT":
            failures.append(f"gate-flow: {pairs} stopped at {code}, not NOT_PERFECT")

    if failures:
        print("SELFTEST FAIL")
        for f in failures:
            print(" -", f)
        return 1
    print("SELFTEST OK: all negative, control, and cross-check tests passed")
    return 0


def main(argv):
    if len(argv) == 2 and argv[1] == "--selftest":
        return selftest()
    if len(argv) != 2:
        print(__doc__)
        return 2
    try:
        raw = sys.stdin.read() if argv[1] == "-" else open(argv[1], encoding="utf-8").read()
    except (OSError, UnicodeError) as exc:
        print(f"MALFORMED: cannot read candidate: {exc}")
        return 1
    parsed, candidate, code, detail = parse_candidate_json(raw)
    if not parsed:
        print(f"{code}: {detail}")
        return 1
    ok, code, detail = verify(candidate)
    print(f"{code}: {detail}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
