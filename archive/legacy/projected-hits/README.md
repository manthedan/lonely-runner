# Averaging winning intervals over a common divisor

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Consider a list of runners and a positive integer $`G`$. At times $`t`$ and $`t+j/G`$ the runners whose speeds are divisible by $`G`$ occupy the same positions. We give a condition under which the other runners have nearly constant mean hit count on each such set of times, with a vanishing mean square error. This works with one-sided intervals, with an election at coincident centers and after selecting arbitrary subsets of winners according to their speed and their reduced denominator.

## 1. Statement

Let $`N\to\infty`$. Use at most $`N`$ distinct positive integer speeds $`v\le N^C`$, and any positive integer $`G`$ with $`\tau(G)=N^{o(1)}`$, where $`\tau`$ counts positive divisors. In particular $`G`$ may also be bounded by any fixed power of $`N`$. Use uniform time $`t`$ modulo one. For each $`v`$ choose an interval $`I_v\subset[-R,R]`$, where $`R`$ is fixed, and a coefficient $`0\le c_v(n)\le1`$ depending on $`n\in\mathbb Z`$ only through $`\gcd(n,v)`$. Put

```math
X(t)=\sum_v\sum_{n\in\mathbb Z} c_v(n)
1_{\{N(vt-n)\in I_v\}},\qquad
\overline X(x)=\frac1G\sum_{j=0}^{G-1}X((x+j)/G).
```

Suppose at each rational center modulo one the sum of the coefficients there is at most one. For example choose the smallest speed giving the center, then allow further deletions or weights. The winning rule can use a larger original list. Indeed a center with reduced denominator $`q`$ is available to exactly the multiples of $`q`$.

**Theorem.** Write $`a_v/d_v=v/G`$ in lowest terms. Sum over the **distinct** denominators occurring in the list. If

```math
\sum_{d\in\{d_v\}} \frac1d=o(1), \tag{1}
```

then

```math
\|\overline X-\mathbb E X\|_{L^2(\mathbb R/\mathbb Z)}
  \longrightarrow0. \tag{2}
```

It suffices to impose (1) below $`\sqrt N`$. Above that cutoff the sum is at most $`\tau(G)/\sqrt N`$.

We allow $`I_{v,n}`$ to depend on $`\gcd(n,v)`$ as well as $`v`$, keeping $`I_{v,n}\subset[-R,R]`$. We prove this more general version throughout.

This gives a simultaneous test on many prime powers. For instance let $`G\le N^C`$ have all prime factors above $`\log N`$. Then (1) holds for any list of speeds not divisible by $`G`$. Indeed $`\sum_{p\mid G}1/p\ll_C1/\log\log N`$, so $`\sum_{1<d\mid G}1/d=o(1)`$ by the geometric series. We give [a more general choice of divisor](cuts.md).

## 2. Consequences for products

For any random variables $`F_N`$ measurable in $`Gt`$ modulo one and bounded in $`L^2`$, we obtain

```math
\mathbb E[X F_N]=(\mathbb E X)(\mathbb E F_N)+o(1) \tag{3}
```

by taking the conditional expectation and using Cauchy–Schwarz. In particular the estimate applies to events specified by any other speeds divisible by $`G`$.

**Three factors.** Suppose $`Y,Z\ge0`$ are measurable in $`Gt`$ modulo one with $`\|Y\|_2+\|Z\|_2=O(1)`$. A nonnegative score $`S`$ satisfying

```math
S\le XYZ,\qquad S\le C_0 X(Y+Z)
```

for fixed $`C_0`$ obeys

```math
\mathbb E S\le(\mathbb E X)\mathbb E[YZ]+o(1). \tag{4}
```

On $`Y+Z\le L`$ apply (3) to the truncated product. On the other set apply it to $`(Y+Z)1_{\{Y+Z>L\}}`$, whose mean is $`O(1/L)`$. Since $`\mathbb E X\le2R`$, we can then let $`L`$ tend to infinity. The same proof works with $`YZ`$ in the hypothesis and conclusion replaced by any variable measurable in $`Gt`$ and taking values in $`[0,YZ]`$. In particular, take the number of pairs at distinct centers if $`Y,Z`$ count hits and those pair decisions are measurable in $`Gt`$. This only needs bounded second moments, even if their tails are not uniformly small.

## 3. Proof map

* [Projecting the intervals](projection.md) gives the coefficient bound per reduced fraction. A label of denominator $`d`$ carries a factor $`1/d`$ and a new radius proportional to $`d`$. We add the weights at a common center using the election rule before averaging.
* [Weighted counts at reduced fractions](intervals.md) handles large denominators by smoothing and small denominators by approximating the odd part of an interval test by transforms of even functions. This allows arbitrarily slow convergence in (1).
* [Choosing cuts](cuts.md) treats the loss of prime powers that can arise from many small primes.

## 4. Finite checks

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_projection.py
```

The [projection check](check_projection.py) enumerates lifts of 142,527 projected numerator classes. It also verifies the common weight bound and equality across reduced numerators at 143,777 projected centers after election. These are finite examples of the identities in the proof.
