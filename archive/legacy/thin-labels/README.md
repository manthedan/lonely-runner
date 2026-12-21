# A restricted set of prime labels in a full lattice box

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

## 1. A graph estimate

Write $`[w]=\lim\log_N w`$ on subsequences. Use $`\lesssim,\gtrsim,\asymp_*`$ to allow factors $`N^{o(1)}`$. Consider the [graph of Active Lifts](../active-lifts/README.md#1-results).

**Theorem 1.** For every fixed $`\epsilon>0`$ there exists $`\delta>0`$ for which the following holds. Take

```math
P,h\ge1,\qquad [P]\le 3/8+\delta,\qquad [h]\le 1/4-\epsilon,\qquad
Y=Nh,\quad X=YP,\quad K=hP^2.
```

Take $`\asymp_*K`$ rows on the circle with spacing $`\gtrsim1/X`$. Assume the assignment bound with some fixed $`c_0>0`$. That is, for any finite family of pairs $`(d,U)`$ of positive integers $`d`$ and real $`U\ge1`$, at most

```math
\lesssim N^{-c_0}\left(K+\sum dU\right) \tag{1}
```

rows are covered by the arcs of radius $`U/X`$ about all fractions with denominators $`d`$ in this family, using the associated radii.

Choose $`\lesssim h\ell^2`$ bins in a partition of the circle into equal intervals of width $`\asymp_*1/Y`$, with $`1\le\ell\lesssim P`$. At each row $`x`$ suppose there are $`\gtrsim\ell`$ distinct integer labels $`p\asymp_*P`$ with $`p>0`$ and $`p x`$ in a chosen bin modulo one. Then $`\ell\lesssim1`$.

The range of $`P`$ crosses $`N^{3/8}`$ for this restricted range of $`h`$. The result leaves open the same improvement for $`[h]\ge1/4`$.

## 2. Proof guide

At high degree we use [Path Sections, Theorem 2](../path-sections/README.md#2-the-high-degree-case). At unequal degrees a four-step path provides an integral record $`(A,B,C)`$, with $`A`$ divisible by one of a restricted list of primes supplied by an endpoint. If such records fill the predicted volume of their three-dimensional box, many of them must use the same prime. We turn this into a short lattice vector with **exactly zero** first coordinate. It yields a rational approximation at the other endpoint.

* [Rational rows](rational.md) excludes these approximations at many original rows. It counts two labels at one bin and, in the reverse direction, two labels at one row. The two comparisons together allow the use of a tail estimate after removing the most populated center.
* [A zero coordinate](kernel.md) proves the short-vector assertion.
* [Graph reductions](ranges.md) gives the ranges and records the two graphs at unequal degrees.
* [Four-step arguments](paths.md) deals with few right vertices and excludes concentration of paths in planes.
* [Returning to the rows](return.md) finishes the proof of Theorem 1.

## 3. Finite checks

Run with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

The [diagnostic](check.py) uses exact arithmetic throughout. In two families with 6,380 rows and 6,464 occupied image bins it checks 48,640 pairs at rows and 36,256 pairs at bins. It counts 48,368 speed hits across the rows, with 20,588 left after removing a most populated center at each row. Enumeration of prime sections gives 81 of rank one, 186 of rank two and 363 of rank three. It tests 585 nonzero combinations in the rank-two sections, 1,080 projections with 48 reductions in denominator, and 3,776 records with four distinct labels. The exponent checks cover 2,379 instances of the tail comparisons and 65,400 mixed settings, including 9,840 equality cases for the lower bound on $`l+\theta`$. These checks illustrate finite parts of the arguments and do not establish the asymptotic claims.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
