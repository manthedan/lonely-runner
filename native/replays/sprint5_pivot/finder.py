#!/usr/bin/env python3
"""Strict rational witnesses near 2[1,n]. See blueprint.md for the input promise."""
from argparse import ArgumentParser
from array import array
import sys
from typing import NamedTuple


CUTOFF = 1 << 22


class Witness(NamedTuple):
    b: int
    q: int
    pivot: int
    rank: int


def _zeros(limit):
    # Compact integer tables where possible. Keep an arbitrary-width fallback.
    for code in ("I", "Q"):
        if limit.bit_length() <= 8 * array(code).itemsize:
            return array(code, [0]) * (limit + 1)
    return [0] * (limit + 1)


def _sieve(limit):
    """Euler sieve for least prime factors and totients up to limit >= 1."""
    least = _zeros(limit)
    phi = _zeros(limit)
    phi[1] = 1
    primes = []
    for x in range(2, limit + 1):
        if not least[x]:
            least[x] = x
            phi[x] = x - 1
            primes.append(x)
        for p in primes:
            u = x * p
            if u > limit:
                break
            least[u] = p
            if p == least[x]:
                phi[u] = phi[x] * p
                break
            phi[u] = phi[x] * (p - 1)
    return least, phi


def _choose(holes, phi):
    """Largest maximizing label, independently of input order. Exclude n first."""
    y = 0
    for x in holes:
        a, b = phi[x] * y, phi[y] * x
        if a > b or (a == b and x > y):
            y = x
    return y


def _units(y, least):
    """Unit flags modulo 2y up to y. For a general residue fold about y."""
    unit = bytearray(y + 1)
    unit[1] = 1
    for x in range(2, y + 1):
        p = least[x]
        unit[x] = unit[x // p] and (2 * y) % p != 0
    return unit


def _fold(x, modulus):
    r = x % modulus
    return min(r, modulus - r)


def _inverse(x, q):
    """Extended Euclid. Remainders are congruent to a*x and b*x modulo q."""
    u, v, a, b = q, x % q, 0, 1
    while v:
        k, r = divmod(u, v)
        u, v, a, b = v, r, b, (a - k * b) % q
    if u != 1:
        raise ArithmeticError("nonunit at winning index")
    return a


def _search(n, y, outsiders, least):
    """Try the chosen pivot. Exhaustion is possible outside the theorem's domain."""
    modulus = 2 * y
    unit = _units(y, least)
    rank = 0
    if 16 * y > 15 * n:
        # Scan one representative of each pair of inverse numerators up to sign.
        blocked = bytearray(y + 1)
        for w in outsiders:
            blocked[_fold(w, modulus)] = 1
        for z in range(1, y):
            if unit[z]:
                rank += 1
                if not blocked[z]:
                    return Witness(_inverse(z, modulus), modulus, y, rank)
    else:
        first = n + y + 1
        last = (127 * n - 1) // 64
        blocked = bytearray(max(0, last - first + 1))
        for w in outsiders:
            for a in (w, abs(w - modulus), w + modulus):
                q = a if a % 2 else a // 2
                if first <= q <= last:
                    blocked[q - first] = 1
        for q in range(first, last + 1):
            if unit[_fold(q, modulus)]:
                rank += 1
                if not blocked[q - first]:
                    return Witness(_inverse(modulus, q), q, y, rank)
    return None


def _solve(n, holes, outsiders):
    m = len(holes)
    if len(outsiders) >= m:
        raise ValueError("more than n-1 speeds")
    if m * CUTOFF > n:
        raise ValueError("more than n/2^22 holes")
    interior = [x for x in holes if x != n]
    if not interior:
        return None
    least, phi = _sieve(max(interior))
    y = _choose(interior, phi)
    del phi
    winner = _search(n, y, outsiders, least)
    if winner is None:
        raise ArithmeticError("search exhausted on an admissible input")
    return winner


def _height(n):
    if type(n) is not int or n < CUTOFF:
        raise ValueError("n must be an integer >= 2^22")
    return 9 * n // 4


def _in_grid(v, n):
    return v <= 2 * n and v % 2 == 0


def _distinct(values, limit):
    seen = bytearray(limit + 1)
    for x in values:
        if type(x) is not int or not 1 <= x <= limit:
            raise ValueError(f"expected integers from 1 through {limit}")
        if seen[x]:
            raise ValueError(f"duplicate value {x}")
        seen[x] = 1
        yield x


def find(n, speeds):
    """Read distinct speeds once. Return Witness or None for exactly 2[1,n-1]."""
    height = _height(n)
    present = bytearray(n + 1)
    outsiders = []
    for v in _distinct(speeds, height):
        if _in_grid(v, n):
            present[v // 2] = 1
        else:
            outsiders.append(v)
    holes = [x for x in range(1, n + 1) if not present[x]]
    return _solve(n, holes, outsiders)


def find_sparse(n, holes, outsiders=()):
    """Equivalent input. Remove 2y for each hole y from 2[1,n], then add outsiders."""
    height = _height(n)
    holes = list(_distinct(holes, n))
    outsiders = list(_distinct(outsiders, height))
    if any(_in_grid(v, n) for v in outsiders):
        raise ValueError("an outsider belongs to 2[1,n]")
    return _solve(n, holes, outsiders)


def main():
    parser = ArgumentParser(description=(
        "Find a reduced strict witness for speeds through floor(9n/4), size <= n-1, "
        "at most n/2^22 doubled-grid holes. Read whitespace-separated speeds from "
        "stdin unless --holes is given. Output b q pivot rank or EXCEPTION."))
    parser.add_argument("n", type=int, help="total runner parameter, including stationary")
    parser.add_argument("--holes", action="extend", type=int, nargs="+", metavar="Y",
                        help="indices to delete from 2[1,n], including n if 2n is absent")
    parser.add_argument("--outsiders", action="extend", type=int, nargs="+", metavar="W",
                        help="speeds outside 2[1,n] to add with --holes")
    args = parser.parse_args()
    try:
        if args.holes is None:
            if args.outsiders is not None:
                parser.error("--outsiders requires --holes")
            result = find(args.n, (int(x) for line in sys.stdin for x in line.split()))
        else:
            result = find_sparse(args.n, args.holes, args.outsiders or ())
    except ValueError as error:
        parser.error(str(error))
    if result is None:
        print("EXCEPTION")
    else:
        print(*result)


if __name__ == "__main__":
    main()
