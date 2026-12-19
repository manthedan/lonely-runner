"""Finite CRT identities and prefix errors at all ordered speed pairs through 48."""

from collections import Counter
from math import gcd


def factors(number):
    result = []
    prime = 2
    while number > 1:
        degree = 0
        while number % prime == 0:
            number //= prime
            degree += 1
        if degree:
            result.append((prime, degree))
        prime += 1
    return result


def l1(law):
    return sum(map(abs, law.values()))


def differences(left, right):
    out = Counter(left)
    out.subtract(right)
    return {a: v for a, v in out.items() if v}


def tensor(left, right):
    return {
        (a * c, b * d): u * v
        for (a, b), u in left.items()
        for (c, d), v in right.items()
    }


def run(v, w):
    g = gcd(v, w)
    a, b = v // g, w // g
    length = g * a * b
    laws = [Counter() for _ in range(length)]
    independent = Counter()
    for m in range(v):
        for n in range(w):
            label = (gcd(m, v), gcd(n, w))
            laws[(a * n - b * m) % length][label] += 1
            independent[label] += 1

    # Work with g times the laws, so every local count is an integer.
    increments = {1: {(1, 1): 1}}
    checked = 0
    for p, e in factors(length):
        u, s = gcd(v, p**e), gcd(w, p**e)
        mass = gcd(u, s)
        marginal = [Counter() for _ in range(e + 1)]
        for m in range(u):
            for n in range(s):
                difference = (a * n - b * m) % (p**e)
                if difference == 0:
                    j = e
                elif difference == gcd(difference, p**e):
                    j = next(i for i in range(e) if p**i == difference)
                else:
                    continue
                marginal[j][gcd(m, u), gcd(n, s)] += 1
        assert all(law.total() == mass for law in marginal)
        local = {1: marginal[0]}
        for j in range(1, e + 1):
            delta = differences(marginal[j], marginal[j - 1])
            local[p**j] = delta
            assert l1(delta) <= 2 * mass
            if (a * b) % p:
                assert p * l1(delta) <= 8 * mass
            checked += 1
        increments = {
            d * f: tensor(q, t) for d, q in increments.items() for f, t in local.items()
        }

    restored = [Counter() for _ in range(length)]
    averaged = Counter()
    for d, q in increments.items():
        for x in range(0, length, d):
            restored[x].update(q)
        averaged.update({key: n * (length // d) for key, n in q.items()})
    assert restored == laws
    assert averaged == independent

    # Check all prefixes over one complete period. Multiplying by L
    # removes the denominators in the sum of absolute floor errors.
    prefix = Counter()
    norms = {d: l1(q) for d, q in increments.items()}
    for t in range(1, length + 1):
        current = laws[t % length]
        assert current == laws[-t]
        assert current.total() == g
        prefix.update(current)
        error = sum(abs(length * prefix[key] - t * n) for key, n in independent.items())
        ceiling = sum((length // d) * (t % d) * norm for d, norm in norms.items())
        assert error <= ceiling
    return checked, length


def main():
    pairs = local = prefixes = 0
    for v in range(1, 49):
        for w in range(1, 49):
            checked, length = run(v, w)
            pairs += 1
            local += checked
            prefixes += length
    print("ordered pairs", pairs)
    print("local differences", local)
    print("prefixes", prefixes)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("This audit requires assertions.")
    main()
