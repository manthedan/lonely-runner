# Finite checks

[Main results and proof index](README.md)

The [script](check.py) uses exact arithmetic, with a fixed seed for the sample of strips. These are checks of finite identities and sample inequalities. The proofs of the asymptotic estimates are separate.

1. For 2,197 ordered triples of labels, it compares the probability of keeping each triple with the contribution guaranteed by the second largest valuation at each prime. It uses all exponents up to the maximum valuation and collapses the remaining tail onto that endpoint.
2. It checks the modular reduction (7) for 10,773 primitive signed equations. This includes the interaction between $`d_b,d_y,u`$ and the subsequent cancellation of the common coefficient factor.
3. It counts lattice points in congruence strips of both ranks in (8) and (13), checks the determinant index and the count by area or one line, and compares 92,154 Ramanujan sums computed by divisor inversion with the totient formula.
4. It tests the exclusion of zero in the overlap count and the alignment of equal reduced fractions for 2,880 modulus and width settings.
5. It checks the inequalities used at rational arcs, in the projection to a smaller scale, and in the choice of path length for 104,448 settings. The exponents in (21) are compared in units of $`1/6400`$ on this grid.

Run the check with Python 3.11 or later.

~~~sh
python3 -IB check.py
~~~
