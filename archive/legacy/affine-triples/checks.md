# Exact arithmetic checks

[Statement and proof index](README.md)

Run with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check_cuts.py
python3 -IB check_returns.py
~~~

* [The first checker](check_cuts.py) uses four finite sets of integers at eleven primes. It tests the visible-child congruence and divisibility in 12,243 triple and prime cases, including 3,206 divisible coefficients. It records a proper large ball in the case where all balls are either small or large. At 303 fixed pairs it checks the divisor budgets for sample weights and the collision estimate on their rational ratios.
* [The second checker](check_returns.py) integrates over rational breakpoints in a period at widths $`1/4`$ and $`1/7`$. It tests 21,488 divisibility conditions on pairs, including 3,252 with a positive measure of hits and divisor above the reduced pair height divided by $`N`$. It then checks the coefficient change for 4,296 auxiliary vectors, including 576 cases where reduction of a divisor gives a proper nontrivial factor.

The checks test finite steps of the proofs. The limiting estimates and covering implications, where applicable, require separate arguments.
