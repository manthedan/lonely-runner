# Finite checks

[Main results and proof index](README.md)

Run [the exact tests](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

* The first test compares direct nested conditional sampling on binary cubes with the squared-norm identity (4). It checks the relative color lower bound in 712 examples, 660 of which give positive mass to unequal colors.
* The second enumerates 49,632 residue states with the two inserted primes 2 and 3. After the indicated gcd and unit tests, 38,880 remain, including 19,728 with both primes present on the first input. It checks both rank assertions on a fixed sublist for each target. The old higher-anchor denominator fails to divide the new one in 19,152 cases. In 15,216 cases the ordinary rank actually increases.
* The third tests the use of fixed representatives under the no-divisibility condition at two centers. It checks 29,528 choices at 2,974 agreements, and 8,630 higher-anchor extensions. It also finds 8,348 agreements on changing a disagreeing representative without enforcing that condition.
* The fourth partitions time into 18,151 open intervals of constant hit data over nine examples. It verifies the Cauchy inequality and the two-divisible bound for five prime tests per example, with 16 nonzero second moments on the event of at least two divisible centers. There are 6,318 interval-prime cases with one divisible center among at least three centers, and 1,502 with two or more divisible centers and at least one further center.

The recorded output illustrates the arithmetic of the proofs. The tests do not certify the limiting estimates.
