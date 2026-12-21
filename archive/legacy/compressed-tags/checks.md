# Finite checks

[Main results and proof index](README.md)

Run [the checker](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

* For 90,480 lift tests the script counts the covered branches at a denominator, including 26,144 successful branches. It groups the successful tests into 3,439 families with fixed original row and gcd. There are 13,908 covered lifts counting separately in each family. In 1,995 families the number covered exceeds that gcd. This tests the use of random thinning in [Lemma 2](short.md#4-replicating-all-branches). The comparison with the exact coverage probability uses integer powers.
* The digit test compares 133,760 branch identities in 10,880 permutations, half of the permutations with negative multipliers. The orthogonality test reduces the cyclic polynomial of the digit sum for each prime and ordered pair of labels. In 57,624 tests the result is nonzero 5,990 times, including 588 diagonal cases. These computations include labels divisible by the prime.
* Rational arithmetic checks the graph parameter inequalities for 301 high-degree and 1,949 complementary cases. On a separate mesh of exponents the final angular comparison gives 16,170 cases with $`b\le 2d`$, 48,252 further cases with $`3a<1+d`$, and 1,728 using the small-prime conditions.

The replay records the counts. The asymptotic bounds use the proofs.
