"""Finite identities for the comparison and normalization of denominator orders."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd, lcm, prod


def factors(number):
    counts = {}
    p = 2
    while p * p <= number:
        while number % p == 0:
            counts[p] = counts.get(p, 0) + 1
            number //= p
        p += 1
    if number > 1:
        counts[number] = 1
    return counts


def divisors(number):
    sides = [[p**e for e in range(a + 1)] for p, a in factors(number).items()]
    return sorted(prod(exponents) for exponents in product(*sides))


def selected_shifts():
    # Use arbitrary positive integral weights and probabilities 1 - 2^-weight.
    weights = {2: 1, 3: 2, 5: 3}
    total = conditioned = collisions = 0
    for gamma in [6, 12, 30, 60, 72, 120, 150, 180]:
        exponents = factors(gamma)
        tests = [(p, j) for p, a in exponents.items() for j in range(1, a + 1)]
        for dv, dw in product(divisors(gamma), repeat=2):
            v = gamma // dv
            w = gamma // dw
            fv, fw = factors(dv), factors(dw)
            ev = [(p, j) for p, j in tests if fw.get(p, 0) < j <= fv.get(p, 0)]
            probabilities = {p: 1 - Fraction(1, 2 ** weights[p]) for p in exponents}
            events = Counter()
            for flags in product([0, 1], repeat=len(tests)):
                selected = [
                    test for flag, test in zip(flags, tests, strict=True) if flag
                ]
                shift = lcm(*(p ** (exponents[p] - j + 1) for p, j in selected))
                rv = shift // gcd(shift, v)
                assert rv == dv // gcd(dv, gamma // shift)
                assert (w % shift == 0) == all(j > fw.get(p, 0) for p, j in selected)
                actual = sum(weights[p] * a for p, a in factors(rv).items())
                weight = sum(weights[p] for p, j in selected if j <= fv.get(p, 0))
                assert actual >= weight
                total += 1
                if actual > weight:
                    collisions += 1
                if w % shift:
                    continue
                probability = prod(
                    probabilities[p] if flag else 1 - probabilities[p]
                    for flag, (p, _) in zip(flags, tests, strict=True)
                )
                events[weight] += probability
            normalization = sum(events.values())
            expected = sum(weights[p] * probabilities[p] for p, _ in ev)
            variance = sum(
                weights[p] ** 2 * probabilities[p] * (1 - probabilities[p])
                for p, _ in ev
            )
            assert normalization == Fraction(
                1, 2 ** sum(weights[p] * a for p, a in fw.items())
            )
            assert (
                sum(k * mass for k, mass in events.items()) == normalization * expected
            )
            assert (
                sum((k - expected) ** 2 * mass for k, mass in events.items())
                == normalization * variance
            )
            conditioned += 1
    assert collisions
    return total, conditioned, collisions


def rounded_one_prime():
    n = 0
    for e in range(1, 41):
        for av, aw in product(range(e + 1), repeat=2):
            missed = 0
            for j in range(1, av + 1):
                threshold = j - j // 4
                shift = e - threshold + 1
                defect = max(0, shift - (e - av))
                assert defect >= 1 + j // 4
                assert (e - aw >= shift) == (aw < threshold)
                if aw >= threshold:
                    missed += 1
                n += 1
            assert 3 * missed <= 4 * aw
    return n


def numerator_moments():
    totals = moment_tests = 0
    for limit in range(1, 51):
        for cutoff in range(2, 31):
            primes = [p for p in range(2, cutoff + 1) if p in factors(p)]
            # Use arbitrary weights in [1,p) to keep the identities rational.
            weights = {p: Fraction(p + 1, 2) for p in primes}
            empirical = 0
            finite = infinite = Fraction(1)
            for p in primes:
                j, side = 1, Fraction(1)
                while p**j <= cutoff:
                    side += (weights[p] - 1) * weights[p] ** (j - 1) / p**j
                    j += 1
                finite *= side
                infinite *= 1 + (weights[p] - 1) / (p - weights[p])
            for m in range(1, limit + 1):
                empirical += prod(
                    weights[p] ** sum(p**j <= cutoff for j in range(1, a + 1))
                    for p, a in factors(m).items()
                    if p <= cutoff
                )
                totals += 1
            assert empirical <= limit * finite <= limit * infinite
            moment_tests += 1
    return totals, moment_tests


def local_gcd():
    count = 0
    for gamma in range(2, 45):
        labels = list(range(gamma + 1, gamma + 25))
        for start in range(6):
            selected = labels[start::2]
            den = {v: gamma // gcd(v, gamma) for v in selected}
            num = {v: v // gcd(v, gamma) for v in selected}
            common_order = lcm(*den.values())
            shared = gcd(gamma, *selected)
            assert shared * common_order == gamma
            for v in selected:
                assert v // shared == num[v] * (common_order // den[v])
                assert gcd(v // shared, gamma // shared) == common_order // den[v]
            for v, w in combinations(selected, 2):
                lhs = gcd(v // shared, w // shared)
                rhs = (
                    (common_order // den[v])
                    * (common_order // den[w])
                    * gcd(num[v], num[w])
                )
                assert rhs % lhs == 0
                count += 1
            for cutoff in [4, 13, 57]:

                def support(n, cutoff=cutoff):
                    return [
                        (p, i)
                        for p, a in factors(n).items()
                        for i in range(1, a + 1)
                        if p**i <= cutoff
                    ]

                incidence = Counter(atom for v in selected for atom in support(num[v]))
                pair_incidence = Counter(
                    atom
                    for v, w in product(selected, repeat=2)
                    for atom in support(gcd(num[v], num[w]))
                )
                assert pair_incidence == {
                    atom: weight**2 for atom, weight in incidence.items()
                }
    return count


if __name__ == "__main__":
    total, conditioned, collisions = selected_shifts()
    print(
        f"Selected shifts {total:,}, conditional laws {conditioned:,}, strict order bounds {collisions:,}."
    )
    print(f"Rounded power cuts {rounded_one_prime():,}.")
    totals, tests = numerator_moments()
    print(f"Prime products {tests:,}, individual integers {totals:,}.")
    print(f"Renormalized pairs {local_gcd():,}.")
