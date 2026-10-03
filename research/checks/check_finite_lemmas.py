"""Exact finite endpoint checks; these checks do not prove the asymptotic theorem."""
from collections import Counter
from fractions import Fraction
from math import isqrt, log, prod, sqrt
import json
from pathlib import Path


def root_floor(n, r):
    lo, hi = 0, n + 1
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if mid ** r <= n:
            lo = mid
        else:
            hi = mid
    return lo


def representations(block, r, cutoff):
    counts = Counter()
    for b in block:
        for m in range(root_floor(cutoff - b, r) + 1):
            counts[b + m ** r] += 1
    return counts


def pair_count(counts, threshold=2):
    return sum(v * (v - 1) // 2 for v in counts.values() if v >= threshold)


results = {"status": "finite checks only; no asymptotic certification"}
general_checks = 0
for r in range(2, 7):
    for h in range(1, 9):
        a = 7
        block = range(a + 1, a + 2 * h ** r + 1)
        # Count the stated representations directly without enumerating all n.
        for t in {h ** r + 1, 2 * h ** r}:
            for m in range(h + 1):
                assert a + t - m ** r in block
                general_checks += 1
        assert h ** r * (h + 1) * h // 2 >= Fraction(h ** (r + 2), 2)
results["general_block_endpoint_checks"] = general_checks

square_checks = []
for u in (2, 3, 5):
    k = 128 * u * u
    last = k * k // (64 * u * u)
    mass = 0
    for t in range(k, last + 1):
        low = isqrt(t - k)
        if low * low < t - k:
            low += 1
        high = isqrt(t - 1)
        count = high - low + 1
        assert count >= u
        # Square both sides to check count >= K/(8 sqrt(t)) exactly.
        assert 64 * t * count * count >= k * k
        mass += count * (count - 1) // 2
    lower = k * k / 256 * log(k / (64 * u * u))
    assert mass >= lower
    square_checks.append({"threshold": u, "K": k, "actual_selected_tail": mass,
                          "proved_lower_bound": lower})
results["square_interval_checks"] = square_checks

modular_checks = []
for primes in ((3,), (3, 5), (3, 5, 7)):
    q = prod(primes)
    residues = {m * m % q for m in range(q)}
    v = len(residues)
    assert v == prod((p + 1) // 2 for p in primes)
    # Larger K makes the finite lemma's M >= 2V hypothesis hold in tiny samples.
    k = (256 * v * v + q - 1) // q
    a = q * k
    cutoff = 3 * a
    m0 = isqrt(q * k) // 4
    assert m0 >= 2 * v
    roots = range(m0, 2 * m0)
    counts = Counter(a + q * t + m * m for t in range(k) for m in roots)
    assert max(counts) <= cutoff
    pair_formula = 0
    for m1 in roots:
        for m2 in range(m0, m1):
            delta = m1 * m1 - m2 * m2
            if delta % q == 0:
                steps = delta // q
                assert 4 * steps <= k
                pair_formula += k - steps
    actual = pair_count(counts)
    assert actual == pair_formula
    bound = Fraction(3 * k * m0 * m0, 16 * v)
    assert actual >= bound
    modular_checks.append({"q": q, "K": k, "M": m0, "V": v,
                           "actual_pairs": actual, "lower_bound": float(bound)})
results["modular_AP_checks"] = modular_checks

two_element_checks = []
for d in (3, 9, 15, 45, 105):
    cutoff = 1 + ((d + 1) // 2) ** 2
    actual = pair_count(representations((1, 1 + d), 2, cutoff))
    divisor_count = sum(d % t == 0 for t in range(1, d + 1))
    expected = (divisor_count + (isqrt(d) ** 2 == d)) // 2
    assert actual == expected
    two_element_checks.append({"difference": d, "pairs": actual})
results["zero_square_two_element_checks"] = two_element_checks
results["exponents"] = {
    str(r): str(Fraction(r - 1, r) * Fraction(r + 2, r)) for r in range(2, 9)
}
assert results["exponents"]["3"] == "10/9"

target = Path(__file__).resolve().with_name("finite_lemma_checks.json")
target.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(results, ensure_ascii=False, indent=2))
