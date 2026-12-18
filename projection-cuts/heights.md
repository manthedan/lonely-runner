# The height threshold and a counterexample

[Main results and proof index](README.md)

Write $`X`$ for an upper bound on the speeds on this page, and use $`Z`$ for the count called $`X(t)`$ in [Theorem 1](README.md#1-the-projection-theorem).

**Proposition.** Under the hypotheses on centers, weights and intervals in Theorem 1, write

```math
\Lambda=\frac{X\tau(G)^2}{NG}.
```

For $`0<\epsilon<1/2`$ we have

```math
\|\overline Z-\mathbb EZ\|_2
  \ll_{R,\epsilon}\min(1,\Lambda^{1/2-\epsilon}). \tag{9}
```

In particular if $`G\to\infty`$, concentration holds throughout $`X\le NG^{1-c}`$ for any fixed $`c>0`$, without assumptions on the reduced denominators.

**Example.** For any $`f(N)\to\infty`$ we can take $`G\to\infty`$, $`G\le f(N)`$, and lists of $`\asymp N`$ distinct speeds with

```math
X\le N f(N),\qquad X\le NG^{1+o(1)}
```

for which $`\operatorname{Var}\overline Z\gg1`$. All reduced denominators $`d_v`$ are primes with $`\min_v d_v\to\infty`$. Use ordinary intervals $`I=[-1,1]`$ and the smallest speed at each original center.

Thus the exponent one of $`G`$ in this comparison is sharp up to subpower factors. In particular $`X=O(N)`$ and $`G\to\infty`$ suffice, whereas allowing any unbounded factor tending to infinity in the height can already admit failure. This is an example about the projected count. It makes no almost-cover assertion.

## 1. Cutting at an original divisor

At a center $`n/v`$ write $`g=\gcd(v,G)`$, $`a=v/g`$, $`h=\gcd(n,a)`$. Its projection $`Gn/v`$ has reduced denominator $`q=a/h`$ since $`a`$ and $`G/g`$ are coprime.

Keep the centers with $`gh\le Y`$, for a real $`Y>0`$. This test depends only on $`v`$ and $`\gcd(n,v)`$. At a fixed projected center of denominator $`q`$, a given $`g\mid G`$ allows at most $`Y/g`$ speeds, since they have the form $`gqh`$ with $`h\le Y/g`$. Each supplies weight at most $`g/G`$ by [(6)](projection.md#1-repeated-centers). Thus the kept count has $`w\le \tau(G)Y/G`$.

The discarded centers, even before weighting, have normalized mass

```math
\begin{aligned}
  m&=\frac1N\sum_{v\in V}\frac1v
    \#\{0\le n<v:g\gcd(n,a)>Y\}\\
  &\le\frac1N\sum_{g\mid G}\sum_{h>Y/g}
    \frac1h\left\lfloor\frac{X}{gh}\right\rfloor
    \ll \frac{X\tau(G)}{NY}.
\end{aligned}
```

Indeed each $`h\mid a`$ divides a proportion $`1/h`$ of the possible $`n`$ and requires $`gh\mid v`$. The tail of $`\sum h^{-2}`$ gives the last estimate even when $`Y/g<1`$.

Bound these discarded rows before projection by enlarging the intervals to $`[-R,R]`$, keeping the original weights. This symmetric count has mean at most $`2Rm`$ and total weight at most one per center. Its radii $`R/(Nv)`$ are at most $`1/(2q')`$ for the original reduced denominators $`q'\mid v`$ when $`N\ge2R`$. By [(4)](scales.md#1-symmetric-intervals-and-triangles) its $`L^2`$ norm is $`O_R(\sqrt m)`$, since $`m\le1`$. Conditional averaging is a contraction. When $`N<2R`$ the same norm estimate follows from the mean and the pointwise bound $`2R+N`$ by counting integers. Applied to all centers this gives $`O_R(1)`$ in either case.

Only $`\Lambda<1`$ needs proof. Split into rows with $`Y<gh\le2Y`$ for dyadic $`Y`$. The weight and normalized mass in such a group satisfy

```math
w_Y\ll\min(1,\tau(G)Y/G),\qquad
M_Y\ll\min(1,X\tau(G)/(NY)).
```

Here $`w_Y`$ uses the cutoff at $`2Y`$, and the projected mass without interval lengths is at most the original normalized mass above $`Y`$, since the projection is an average and the row scales include the change of variables. Equivalently apply the projected formula with a common unit-length interval. Hence [the variance theorem (3)](scales.md) bounds the centered norm of this group by $`O_{R,\epsilon}((w_Y M_Y)^{1/2-\epsilon/2})`$. Between $`X\tau(G)/N`$ and $`G/\tau(G)`$ there are $`O(\log(2/\Lambda))`$ dyadic choices, each with $`w_YM_Y\ll\Lambda`$. Outside this range the bounds decrease geometrically on both sides. Summing and absorbing the logarithm proves (9).

In (9) take a single speed $`v=G`$ with $`G`$ prime and all centers retained on $`[-1,1]`$. Then $`\Lambda=4/N`$ and the projected count is the indicator of $`\|x\|\le1/N`$ for $`N>2`$. Its centered norm is comparable to $`\sqrt{\Lambda}`$.

## 2. Choosing the divisors

Let $`D`$ be large. Use disjoint prime sets

```math
\mathcal P=\{p:D^{0.1}\le p\le D^{0.2}\},\qquad
\mathcal D=\{d:D\le d\le D^2\},\qquad
s=\prod_{p\in\mathcal P}p,\qquad G=\prod_{d\in\mathcal D}d.
```

Call a prime central in its respective set if it lies in $`[D^{0.13},D^{0.17}]`$ or $`[D^{1.3},D^{1.7}]`$. Each whole set and each central subset has reciprocal sum bounded above and below by positive absolute constants, by the prime number theorem and partial summation. Also $`\log s=O(D^{0.2})`$ and $`\log G\sim D^2`$.

Take $`m=\lfloor c_0\log D\rfloor`$ for a sufficiently small absolute $`c_0>0`$. Form products

```math
r=nd,\qquad n=\prod_{p\in S}p,\quad S\subset\mathcal P,\quad
|S|=m,\quad d\in\mathcal D.
```

Call a product good if $`d`$ is central and $`S`$ contains $`\gg\log D`$ central primes whose pairwise ratios, larger over smaller, exceed two. We fix the positive constant in this definition as follows.

Give products probability proportional to $`1/r`$. Equivalently sample $`d`$ by reciprocal weight, independently sample $`m`$ primes with replacement from $`\mathcal P`$ by reciprocal weight, and condition on distinctness of the latter. Before conditioning, with probability $`1-o(1)`$ the number of central draws in $`\mathcal P`$ exceeds $`\rho m`$ for a fixed $`\rho>0`$. The expected number of pairs within a factor two is $`O(m^2/\log D)`$ since for any $`p\in\mathcal P`$,

```math
\sum_{p/2\le p'\le2p}\frac1{p'}\ll\frac1{\log D}
```

over primes. Choose $`c_0`$ so small that with probability at least $`3/4`$ there are fewer than $`\rho m/2`$ such pairs. Removing one member per pair gives the required separated primes with a fixed positive multiple of $`\log D`$ as threshold. Repeated draws have probability $`O(m^2D^{-0.1})=o(1)`$. This proves that a positive fraction by reciprocal weight is good.

By weighted averaging choose one dyadic range $`[T,2T)`$ with a positive fraction good. From now on take **all** products in that range, calling their set $`\mathcal R`$ and its size $`M`$.

## 3. One extra prime

For $`k`$ uniform modulo $`s`$ put

```math
\begin{aligned}
  P(k)&=\sum_{\substack{nd\in\mathcal R\\ n\mid k}}\frac1d,\\
  A(k)&=\Pr_{j\bmod G}\big(\exists r\in\mathcal R:r\mid k+sj\big).
\end{aligned}
```

These functions are periodic modulo $`s`$. We claim

```math
\mathbb E A(k)^2\gg M/T. \tag{10}
```

We have $`\mathbb E P=\sum_{r\in\mathcal R}1/r\asymp M/T`$. Weighting the law of $`k`$ by $`P(k)`$ is equivalent to picking $`nd`$ with probability proportional to $`1/(nd)`$, then taking $`k`$ uniform among multiples of $`n`$.

With probability bounded below in this experiment, $`nd`$ is good and exactly one more prime $`q`$ of $`\mathcal P`$ divides $`k`$, with $`q`$ central. Indeed, given $`nd`$, divisibility by the other primes is independent by the Chinese remainder theorem. The probability of this extra-prime condition is

```math
\prod_{p\in\mathcal P\setminus S}(1-1/p)
\sum_{\substack{q\in\mathcal P\setminus S\\q\ \mathrm{central}}}
  \frac{1}{q-1}\gg1,
```

since removing $`S`$ costs only $`O(mD^{-0.1})`$ in reciprocal sum.

On this event only $`m+1`$ choices of $`n'`$ are possible in the sum defining $`P(k)`$. Each allows primes $`d'`$ in $`[T/n',2T/n')\cap[D,D^2]`$, with reciprocal sum $`O(1/\log D)`$. Thus $`P(k)\ll1`$. For each of the separated central primes $`p`$ from the good product, take

```math
n'=nq/p.
```

The whole interval $`[T/n',2T/n')`$ is inside $`[D,D^2]`$, since $`d/2<T/n\le d`$ and $`p/q`$ is between $`D^{-0.04}`$ and $`D^{0.04}`$. These intervals are disjoint by separation. Each contains primes of reciprocal sum $`\gg1/\log D`$ by the prime number theorem. Consequently the distinct eligible $`d'`$ have reciprocal sum bounded below by a positive constant. Conditional on $`k`$, each such $`d'`$ gives a hit when $`d'\mid k+sj`$, since already $`n'\mid\gcd(k,s)`$. The tests in $`j`$ are independent. It follows that $`A(k)\gg1`$.

The set of $`k`$ with $`P(k)\ll1`$ and $`A(k)\gg1`$ therefore has probability bounded below in the weighted law. In the uniform law its probability is $`\gg\mathbb EP`$. This proves (10).

## 4. Embedding in a list of speeds

Take a sufficiently large absolute constant $`C`$ and

```math
U=\left\lfloor\frac{N}{CM}\right\rfloor,\qquad
\mathcal U=\{U<u\le2U:\gcd(u,sG)=1,\ \varphi(u)/u\ge1/10\}.
```

Take $`N`$ sufficiently large for each fixed $`D`$. Then $`|\mathcal U|\gg U`$ with an absolute constant. Indeed the limiting fraction coprime to $`sG`$ is bounded below absolutely by the reciprocal-sum bounds. Among them the limiting average of $`\sum_{p\mid u}1/p`$ over primes is

```math
\sum_{p\nmid sG}1/p^2\le\sum_{j\ge2}1/j^2<0.65.
```

For this limit use equidistribution on fixed residue classes, bounding the unconditioned tail past $`K`$ by $`\sum_{K<p\le2U}p^{-1}(1/p+1/U)`$. Markov's inequality and $`\varphi(u)/u\ge1-\sum_{p\mid u}1/p`$ give the claim.

Use all speeds

```math
v=\frac{usG}{r},\qquad
u\in\mathcal U,\quad r=nd\in\mathcal R.
```

They are distinct since the part supported away from $`sG`$ determines $`u`$. We have $`v/G=(us/n)/d`$ in lowest terms. There are $`\asymp N/C`$ speeds and at most $`N/C`$. We can take $`D\to\infty`$ sufficiently slowly with $`N`$ to satisfy the preceding estimates and $`2sG\le f(N)`$. In particular $`v\le 2NsG\le Nf(N)`$ and $`v\le NG^{1+o(1)}`$.

For each $`u`$ consider the projected centers

```math
z=\frac{k}{su},\qquad
0\le k<su,\qquad\gcd(k,u)=1.
```

Their reduced denominators are multiples of $`u`$. Any speed projecting a center there has its projected numerator parameter $`a_v`$ dividing $`su'`$ for its own $`u'`$, so $`u\mid u'`$ and hence $`u'=u`$. In particular the displayed centers are distinct across blocks.

At the lift $`(z+j)/G`$ a center of a speed in this block occurs precisely when

```math
r\mid k+suj.
```

The fraction of lifts with any such center is $`A(k)`$ since $`u`$ is a unit modulo $`G`$. At each such lift exactly one speed wins. Its interval after projection has radius

```math
G/(Nv)=r/(Nsu)\ge T/(Nsu).
```

Thus the sum of the projected rows at $`z`$ dominates a periodized indicator about $`z`$ of radius $`T/(Nsu)`$ and weight $`A(k)`$. Squaring the total count dominates the sum of the individual squares by nonnegativity. Since $`\gcd(s,u)=1`$, the contribution to this lower bound for the second moment from one block is at least

```math
\frac{2T}{Nsu}\,s\varphi(u)\,\mathbb E_{k\bmod s} A(k)^2
  \gg M/N
```

by (10). Summing gives $`\mathbb E\overline Z^2\gg1/C`$ with an absolute implicit constant, whereas $`\mathbb E\overline Z\le2/C`$. Fixing $`C`$ sufficiently large proves the variance assertion.

## 5. Varying the height above the threshold

There is flexibility in the exponent of $`D`$ used for the primes in $`\mathcal P`$. Given any fixed $`\eta>0`$, take $`\lambda=\min(1,\eta)`$ and multiply all four exponents $`0.1,0.2,0.13,0.17`$ by $`\lambda`$. The reciprocal sums still tend to the same constants. The bound for a factor-two range becomes $`O_\lambda(1/\log D)`$, so take $`c_0`$ sufficiently small in terms of $`\lambda`$. The range for $`p/q`$ in §3 only shrinks. All conclusions hold with constants now allowed to depend on $`\eta`$.

In particular with $`d_*=\min_v d_v`$ we can attain failure with

```math
X\le NG\exp(d_*^\eta)
```

since $`\log(2s)=O(D^{0.2\lambda})`$ and $`d_*\ge D`$. This complements the [thin-window bound](window.md) giving concentration for $`d_*\to\infty`$ and $`X\le NG\exp(d_*^{o(1)})`$.
