# Translated hits and an obstruction at every fixed power of the logarithm

**AI-assisted preprint for independent review, 17 December 2026.** Averaging the hits of integer speeds along an orbit need not make their union probability close to its mean. For every fixed $`A>0`$ we give examples in which each individual phase is far from every rational of denominator at most $`(\log N)^A`$, yet every probability distribution on the orbit gives a large average on a set of times of positive measure. We also prove a positive result. After merging centers, all the excess in the second moment of a long interval average can be attributed to overlaps at exactly aligned centers with small reduced speed ratios.

[Conditional divisibility](boolean.md) · [The speed construction](obstruction.md) · [Short heights](short.md) · [A progression of multiples](grid.md) · [Global correlation estimates](combine.md)

## 1. The counterexample

Use the circle $`\mathbb T=\mathbb R/\mathbb Z`$ with normalized length, and let $`\|x\|`$ denote distance to the nearest integer. At speed $`v`$ a hit at $`t`$ means $`\|vt\|\le1/N`$. For a set $`V`$ of at most $`N`$ distinct positive integer speeds write

```math
U_{V,\vartheta,\sigma}(t)
  =\Pr_{j\sim\sigma}\big(\exists v\in V:\ \|v(t+j\vartheta)\|\le1/N\big),
```

where $`\sigma`$ is any probability law on the integers. Always $`\int U_{V,\vartheta,\sigma}\le2|V|/N`$.

**Theorem 1.** Fix $`A,\nu>0`$ and any sufficiently small fixed $`\gamma>0`$ depending on $`A`$. Put $`X=(\log N)^A`$. For all sufficiently large $`N`$ there are $`V\subset[1,N^{1+\nu}]`$ with $`|V|\le\gamma N/8`$ and a rational angle $`\vartheta`$ such that

```math
|v\vartheta-a/b|>X/N\qquad
(v\in V,\ 1\le b\le X,\ a\in\mathbb Z)
```

and, for every $`\sigma`$,

```math
\left|\{t:U_{V,\vartheta,\sigma}(t)\ge\gamma/2\}\right|
  \gg_{A,\nu,\gamma}1.
```

This also holds at radius $`1/(2N)`$. It survives small perturbations of the angle for bounded shift ranges and deletion of $`o(N)`$ speeds with a slight change to the conclusion, as detailed in [the construction](obstruction.md#3-stability-and-arithmetic-sparsity).

Write $`h(v,w)=\max(v,w)/\gcd(v,w)`$. In this example the number of ordered pairs with $`h(v,w)\le CN`$ is $`o(N^2)`$ for every fixed $`C`$. Its additive energy, the number of solutions in $`V^4`$ to $`v_1+v_2=v_3+v_4`$, is $`o(N^3)`$.

The proof begins with [a finite divisibility experiment](boolean.md). Take a uniform integer modulo a common multiple of the integers under test and a second modulus $`L`$. The conditional chance $`f`$ of divisibility by any of some distinct integers $`h\in[T,2T)`$, given the residue modulo $`L`$, can satisfy

```math
\mathbb E f^2\gg \sum_h 1/h
```

even when every $`h/\gcd(h,L)`$ tends uniformly to infinity. The idea is to use products of $`r`$ primes from a first pool together with a fixed number from a second pool. When the given residue is divisible by $`r+1`$ primes from the first pool, deleting any one of them gives a possible product of $`r`$ primes. These choices make many different second-pool divisibility events available within one dyadic interval. The speed construction repeats the experiment at many rational centers and bounds their multiplicity by a second moment.

## 2. Which pairs can cause the excess?

In an arbitrary list $`V`$ keep only the longest interval at every common rational center, assigning it to its least speed. Write $`I_v`$ for the indicator of a retained hit at $`v`$ and $`\mu_v=\int I_v`$. Take $`H=\lfloor H^*\rfloor\to\infty`$ and $`Y\to\infty`$, with

```math
|v\vartheta-a/q|>Y/(NH^*)\qquad
(v\in V,\ 1\le q\le Y,\ a\in\mathbb Z).
```

Choose $`m,m'`$ independently and uniformly among integers in $`[0,H)`$ in a fixed class modulo a fixed $`d\ge1`$. With $`j=m'-m`$ put

```math
B_{vw}=\mathbb E_j\int I_v(t)I_w(t+j\vartheta)\,dt.
```

For $`j\ne0`$ call a pair of lifted hit centers $`u/v,u'/w`$ aligned if

```math
u'/w-u/v=jr,\qquad
\max(v,w)|\vartheta-r|\le N^{-1+1/20},\qquad
\max(\operatorname{den}(vr),\operatorname{den}(wr))\le N^{1/20}
```

for some rational $`r`$, with positive reduced denominators. Use real lifts at the given times. Write $`B^\circ_{vw}`$ for the same expression omitting aligned pairs of centers and keeping the full $`j=0`$ term.

**Theorem 2.** For every fixed $`\eta>0`$,

```math
\sum_{h(v,w)\ge\eta N}(B_{vw}-\mu_v\mu_w)_+=o(1).
```

This holds with no speed bound or upper bound on $`H`$. If in addition $`V\subset[1,N^C]`$ for fixed $`C`$ and $`H=N^{o(1)}`$, then

```math
\sum_{v,w}(B^\circ_{vw}-\mu_v\mu_w)_+=o(1).
```

The [proof](combine.md) works more generally with masks nonincreasing under divisibility of the numerator gcd, with total weight at most one per center. It includes [a uniform small-height bound](short.md) and [a correlation estimate on any short progression of multiples](grid.md), allowing masks inherited from other speeds.

The variance of $`\mathbb E_m\sum_v I_v(t+m\vartheta)`$ is $`\sum_{v,w}(B_{vw}-\mu_v\mu_w)`$. Thus for every fixed $`\eta>0`$ it is at most

```math
\sum_{h(v,w)<\eta N}(B_{vw}-B^\circ_{vw})+o(1).
```

For the examples of Theorem 1 take any $`H\to\infty`$ with $`H=N^{o(1)}`$, and $`Y=X`$. The variance is bounded below by a positive constant because the average of the count dominates the average union function and has mean at most $`\gamma/4`$. The aligned overlaps at heights below $`\eta N`$ therefore contribute a positive amount, even though these label pairs have density tending to zero.

## 3. Scope and checks

The motivation is the estimate for distant phases in [Approximate common periods](../common-periods/transfer.md#3-what-is-required-of-the-far-rows). Theorem 1 rules out a universal majorant of the type used there at the smaller scales considered here, even for modulus one. The original result requires much faster growth. The examples have total interval length at most $`\gamma/4`$, so they are far from almost covering. For almost covers, [the fixed-grid theorem](../period-grid/README.md) does reach a sufficiently large fixed power of the logarithm. Its [frequency estimate](../period-grid/far.md) is used with an exponent tending to infinity before the [passage to a fixed exponent](../period-grid/grid.md). The Lonely Runner conjecture remains open.

The two scripts use Python 3 and exact arithmetic.

```sh
python3 check_boolean.py
python3 check_grid.py
```

[The divisibility checks](check_boolean.py) use small prime pools and compare the conditional probabilities with direct enumeration and the shifted speed tests. The examples include 396 candidate products in 35 dyadic shells across eight runs. [The determinant checks](check_grid.py) verify 27,512 determinant fibers and 1,784 local valuation kernels. These finite checks illustrate the formulas. The asymptotic arguments are independent of their ranges.
