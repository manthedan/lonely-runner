"""Exact checks for the two sparse-upper-even results of Sprint 5.

Runs the sprint's own row and scalar checks (ordinary_rows.py) and the
independent reviewer's midpoint checks (midpoint_pairs.py), after an exact
bound for the reciprocal moment used by both proofs.
"""
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import oracle

import ordinary_rows
import midpoint_pairs


def moment():
    # E X = prod over odd primes of 1+1/(p(p-1)).  Through 500 exactly, then
    # the tail factor 500/499 (the remaining increments sum to at most 1/500).
    value = Fraction(1)
    for p in range(3, 500, 2):
        if all(p % d for d in range(3, p, 2) if d * d <= p):
            value *= 1 + Fraction(1, p * (p - 1))
    bound = value * Fraction(500, 499)
    if not (bound <= Fraction(1297973, 10**6) < Fraction(13, 10)):
        raise ArithmeticError(bound)
    print("reciprocal moment bound below 1297973/1000000 and 13/10: True")


def main():
    if oracle.dist_to_int(Fraction(1, 2)) != Fraction(1, 2):
        raise ArithmeticError("oracle")
    moment()
    ordinary_rows.main()
    midpoint_pairs.realizations()
    for n in (17, 22, 25, 32):
        midpoint_pairs.budget(n)
    midpoint_pairs.examples()
    print("Establishes: the mean bound 13/10 of blueprint Step 2; for n=3..90 the G, A and U")
    print("packings of ordinary.md Steps 4, 8, 9; both scalar inequalities (Steps 5, 10) exactly;")
    print("the midpoint encoding on 49,648 sets D and the charges on all assignments at n=17,22,25,32.")
    print("Does not establish: the o(n) and weak-limit arguments, the small odd orders, the g=0")
    print("orders or the final upper odd rows of ordinary.md Steps 2, 6, 11, or any statement for large n.")


if __name__ == "__main__":
    main()
