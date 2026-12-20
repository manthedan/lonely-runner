# Finite checks

[Main results and proof index](README.md)

With Python 3.10 or later and assertions enabled run

~~~sh
python3 -IB check.py
~~~

The [script](check.py) uses integer arithmetic and exact fractions.

* It checks the passage to unit residues on 22,815 records, of which 1,110 share a prime between the two factors removed from the modulus.
* It checks 13,498 applications of Dirichlet approximation and the factorization, including 1,746 tests forcing the approximating integer to be nonzero, 9,608 with another difference in the window and one zero product.
* On 2,562 sums of two to four reciprocal terms it checks divisor cancellation, shifted Cauchy at 660 shifts and 41,862 charges to divisors for unequal sums.
* It counts solutions of 7,084 congruences and tests the lengths of 21,252 real intervals. It constructs 698 maps using four sums of three reciprocals and checks (13) before division by $`\eta`$ on 471,230 collisions. In 401,712 of these, a gcd removes part of the modulus.
* It tests the balance in (15) in 4,800 examples and the last grid calculation on 17,610 reduced steps.

The finite checks do not establish the asymptotic estimates.
