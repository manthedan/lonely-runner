# Mixing rational grids against bounded tests

**AI-assisted preprint for independent review, 17 December 2026.** [Repository index](../../../README.md)

Take at most $`N`$ distinct positive integer speeds $`v`$ of **arbitrary size**. On the time circle put intervals of radius $`1/(Nv)`$ about the centers $`j/v`$. At each common center keep the widest interval and let $`Z(t)`$ count the kept intervals containing $`t`$. Let $`L_0,L_1,\ldots,L_k`$ be any pairwise nonparallel nonzero integral linear forms on a torus, with $`k`$ fixed. Each form is read modulo one. Then

```math
\boxed{\displaystyle
  \int\left(Z(L_0(x))-\int Z\right)
  \prod_{i=1}^k B_i(L_i(x))\,dx=o(1)}
  \tag{1}
```

for arbitrary measurable tests $`|B_i|\le1`$. The error is uniform in the speeds, tests, torus dimension and all coefficients of the forms, as $`N\to\infty`$.

For instance, if uniform $`x,y`$ give the phases $`x,x+y,x+2y,x+3y`$, the count at $`x`$ has its usual mean against any product of three tests on the other phases, up to $`o(1)`$. These tests may themselves be events involving other runner configurations or several shifts of their respective phases.

## 1. A consequence for many runners on a torus

Take at most $`N`$ nonzero integral forms, each forbidding an arbitrary arc of length $`2/N`$ in its phase. Their number, coefficients and ambient dimension may vary with $`N`$. A direction is a line of proportional forms. Orient each direction, reversing signs of the phases as needed, and write its rows as positive integer multiples $`vL_i`$ of one primitive form. Order the directions by decreasing number of rows. Write $`p`$ for the probability of avoiding all the arcs, and $`p_i`$ for the probability using only direction $`i`$, with a missing direction assigned probability one.

Assume for every $`\epsilon>0`$ there is a fixed $`J`$ such that the first $`J`$ directions contain all but $`\epsilon N`$ rows for all large $`N`$. Suppose the multipliers within each direction are distinct. Then for arbitrary translations and heights

```math
p\to0\quad\Longrightarrow\quad
\min(p_1,p_2)\to0.
```

In fact repetitions on the first two directions are unrestricted, and a [condition on large multiplicities](translated.md#4-repeated-multipliers) suffices on the rest. This complements the [torus theorem for aligned groups](../torus-lines/README.md), which includes families with many small directions.

There is also a product bound. For distinct multipliers, if after division by a common factor separately within each direction its multipliers are at most $`N^C`$ for fixed $`C`$, then

```math
p\ge p_1p_2\prod_{i\ge3}(1-m_i)-o(1)
  \ge e^{-2}p_1p_2-o(1),
  \qquad m_i=2\#\{\text{rows on direction }i\}/N.
```

The [proof](translated.md) gives this estimate under a weaker condition excluding large families of reciprocal divisors, without assuming almost coverage. An appreciable family of reciprocal divisors forces a fixed loss to overlap for every choice of its translations. The volume lemma then rules out this obstruction in an almost cover unless one direction already almost covers.

## 2. Scope of mixing

* The [height-free theorem](heights.md) allows weights bounded by one in absolute value that depend on a fixed number of translated numerator gcds. The intervals at speed $`v`$ may be any common subinterval of $`[-C/(Nv),C/(Nv)]`$ translated to each center, for a fixed $`C`$. We require bounded second moment of the count with absolute weights, automatic for the widest intervals by the [weighted variance estimate](../fixed-height/scales.md). A bounded number of sublists can be translated separately.
* If $`v\le N^C`$ with $`C`$ fixed, the [polynomial-height version](mixing.md) permits a different arbitrary translation on every row. For one gcd weight per row this version only needs the second moment bound on the signed count itself.
* In both cases $`Z`$ may be replaced by its average over all inverse images of the map $`t\mapsto st`$ on the circle, for any positive integer $`s`$.
* The [upper estimate for a bounded minorant](translated.md#1-the-only-exceptional-lists-for-an-upper-bound) used for the application needs no moment assumption on the raw translated count.

One cannot simultaneously allow completely unrelated translations and unlimited height in (1). For a counterexample take $`D=\operatorname{lcm}(N,\ldots,2N-1)`$ and $`v_d=D/d`$ for $`N\le d<2N`$. Translate each grid by $`r_d/D`$ for an integer $`r_d`$ and use radius $`1/(8Nv_d)`$, counting all intervals. All centers lie on the $`D`$ grid. Writing $`e(t)=\exp(2\pi i t)`$, we have

```math
\int Z(t)e(-Dt)\,dt
  =\sum_{d=N}^{2N-1}\frac{\sin(\pi d/(4N))}{\pi d}
  \gg1.
```

Use $`L_0=x`$, $`L_1=x+y`$, $`L_2=y`$ and the tests $`e(-Dt),e(Dt)`$. The product realizes the indicated character and has mean zero. There are choices of the translations with bounded second moment. Indeed take the $`r_d`$ independently uniform modulo $`d`$. At fixed $`t`$ each row can hit only at the nearest $`D`$-grid point, since its radius is less than $`1/(4D)`$. It hits with probability at most $`1/d`$. Thus $`\mathbb E Z(t)^2\le2`$ over the translations. Integrating and selecting an outcome gives the assertion.

## 3. Proof map

1. [Nilsequence inputs](inputs.md) records the single-variable polynomial orbit results of Green and Tao and the inverse theorem of Manners for prime cyclic groups. It verifies metric conventions, polynomial lifts and the finite covers used to freeze rational factors.
2. [Grid sampling](sampling.md) compares averages of a nilsequence on narrow intervals round a rational grid with its full average. For grids of polynomially bounded denominator only a subpower number of denominators can be exceptional, uniformly for all offsets and lengths in the stated range.
3. [The mixing argument](mixing.md) approximates bounded tests on an arbitrarily fine prime mesh by nilsequences. The generalized von Neumann estimate controls approximation errors, and the sampling comparison treats the remaining product.
4. [Gcd masks](residues.md) proves that conditioning a numerator weight on divisibility by bounded prime powers suffices for testing against a bounded-complexity nilsequence, independently of the size of its modulus.
5. [Removing the height bound](heights.md) uses new step windows for arbitrarily large denominators. The only sizable exceptional families are reciprocal divisors. At common centers their intervals occupy vanishing measure by an ordinary divisor-window estimate.
6. [Arbitrary translations](translated.md) obtains a separate overlap estimate for the exceptional families by exposing all but selected large primes. It proves the application to directions.

The number of bounded tests in (1) is fixed. The estimates do not establish mixing against an unrestricted growing product.

## 4. Finite checks

Run the [Python script](check_grids.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_grids.py
```

It checks 448 pairs of cube vertices, 4,802 conditional residue averages, 23,400 step substitutions, 4,641 polynomial range comparisons and 6,528 conditional group probabilities. The orbit and inverse theorems are cited inputs and the limiting estimates are proved in the text.
