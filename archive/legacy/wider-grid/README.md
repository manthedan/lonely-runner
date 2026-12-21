# More than $`0.76N`$ speeds for almost coverage on a grid of length $`4N`$

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Let $`A_N`$ be sets of at most $`N`$ distinct positive integers. Use uniform time $`\theta`$ modulo one and distance to the nearest integer. Assume

```math
|A_N\setminus[1,4N]|=o(N),\qquad
\Pr_\theta(\exists j\in A_N:\|j\theta\|\le1/N)\longrightarrow1.
```

Common positive integral dilations preserve this probability.

**Theorem.** We have

```math
\liminf_N\frac{|A_N|}{N}>\frac{19}{25}.
```

The argument uses no assumption on the distribution of the labels in residue classes. The [height-four stability theorem](../rough-grid/README.md) takes extra hypotheses on 63 classes. We use its unrestricted [sampling theorem](../rough-grid/transfer.md#1-the-test) only. We will need lower bounds on the number of selected multiples of each prime even after sieving by larger primes. These come from the sampling theorem and a finite calculation. We will also [average its shifted tests](diagonal.md) and [count hits close to reduced fractions](horizontal.md). The proof uses the circle, finite residue classes and the progression input from the sampling theorem.

## 1. A finite family of multiples

Dropping the outlying labels changes hit probability by $`o(1)`$ by the union bound. Keep the notation $`A_N`$ for the remaining list. For $`0<s<1`$ put

```math
n=\lfloor 4/s\rfloor,\qquad
c(s)=\min\left(n,\left\lfloor\frac{s n}{1-s}\right\rfloor\right).
```

For all but $`o(N)`$ of the integers $`1\le j<N`$ we have

```math
m j\in A_N\quad\text{for some }1\le m\le c(j/N). \tag{1}
```

In the sampling theorem take $`C=4`$ and shift $`u=1`$. Its progression cutoff can tend to infinity sufficiently slowly since the missed probability tends to zero. Summing over all classes and exhausting $`(0,1)`$ makes all but $`o(N)`$ indices good. For each such $`j`$, put $`s=j/N`$ and take $`t`$ positive just below $`(1-s)/n`$. For every $`1\le m\le n`$, we have $`0<mt<1-s`$. Thus $`|mt+\ell|\le s`$ for an integer $`\ell`$ requires $`\ell=0`$. Taking $`t`$ sufficiently close to its endpoint gives $`\lfloor s/t\rfloor=\lfloor sn/(1-s)\rfloor`$, proving (1).

We have $`4\le c(s)\le7`$ except at $`s=1/2`$. For $`s<1/2`$ use $`4-s<sn\le4`$, and above $`1/2`$ use $`c(s)=n`$. In particular $`c(s)=4`$ below $`1/5`$.

For $`1/48<u<1`$, use all integers $`d`$ with $`d u<1`$ and all prime factors in $`\{2,3,5,7\}`$, including $`d=1`$. Form a list of sets

```math
E_d(u)=\{d,2d,\ldots,c(d u)d\}.
```

Let $`b(u)`$ be the least size of a set meeting all of them. The finite estimate is

```math
\frac{8}{35}\int_{1/48}^1 b(u)\,du
  =\frac{3833}{9450}>\delta,\qquad \delta=\frac25. \tag{2}
```

[The first checker](check_divisor_pressure.py) uses the 29 allowed $`d\le48`$. It splits the interval at all $`1/d`$, $`4/(nd)`$ and $`m/((m+n)d)`$ for $`4\le n\le20`$, $`4\le m\le8`$. Where $`du\ge1/5`$ the last two kinds of cuts include every change of the floors affecting the minimum, and where $`du<1/5`$ the cutoff is constant. Thus midpoint evaluation suffices on each of the 437 open cells. For any nonempty list of sets choose its last set. Take one plus the minimum, over the elements of this set, of the cost for the list obtained by deleting all sets hit by that element. This recursion is exact since at least one such element must be used. The cost of the empty list is zero.

## 2. The mass lost by avoiding a prime

For any fixed prime $`p`$ and finite set $`S`$ of primes **larger than seven** with $`p\notin S`$ we claim

```math
\liminf_N\frac1N\#\{w\in A_N:p\mid w,\ q\nmid w\text{ for all }q\in S\}
\ \ge\ \frac\delta p\prod_{q\in S}(1-1/q). \tag{3}
```

Use integers $`r`$ coprime to $`210\prod_{q\in S}q`$ with $`u=p r/N`$ in $`(1/48,1)`$. Apply (1) to all $`j=p r d`$ indexed by the sets in §1. Discard the finitely many endpoints in $`u`$ and at most $`o(N)`$ exceptional $`r`$ for which (1) fails at one of these indices. For each surviving $`r`$, at least $`b(u)`$ distinct labels $`p r D`$ are present with $`D`$ supported on the four small primes. They all satisfy the required divisibility conditions and cannot be shared between distinct $`r`$, since $`r`$ is the part of the label divided by $`p`$ supported away from $`2,3,5,7`$. On each cell the density of allowed $`r`$ is

```math
\frac{\varphi(210)}{210}\prod_{q\in S}(1-1/q)
  =\frac8{35}\prod_{q\in S}(1-1/q).
```

Count, divide by $`N`$ and take the limit using (2).

Pass to a subsequence attaining the lower limit $`\rho`$ of $`|A_N|/N`$. Suppose

```math
\rho\le R=19/25.
```

Fix any prime cutoff $`P\ge293`$. For each integer $`j`$ coprime to six put

```math
H_P(j)=\prod_{\substack{p\le P\\p\mid j}}(1-1/p),\qquad
e=e(j)=1_{\{5\mid j\}}+1_{\{7\mid j\}},\qquad
\lambda_0=\lambda_1=1,\quad\lambda_2=7/6.
```

Here and below $`p`$ runs over primes. We have, uniformly for these $`j`$ at fixed $`P`$,

```math
\frac1N\#\{w\in A_N:\gcd(w,j)=1\}
  \le R-\delta+\lambda_e\delta H_P(j)+o(1). \tag{4}
```

Indeed take the primes up to $`P`$ dividing $`j`$, leaving out seven if both five and seven occur. For each remaining $`p`$ use (3) with $`S`$ the larger remaining primes. All these larger primes exceed seven. The sets in (3) are disjoint by the choice of the largest common prime, and every label they contain has nontrivial gcd with $`j`$. The lower bounds sum to $`\delta(1-\lambda_e H_P(j))`$ by telescoping. This proves (4), with only finitely many choices for the list at fixed $`P`$.

## 3. A finite array of selection counts

Use $`L=188`$ and $`B=4L=752`$. For each $`d\mid72`$, let $`\pi_d`$ be the fraction of residues $`i`$ modulo 72 with $`\gcd(i,72)=d`$. Pass to a further subsequence on which the following finitely many limits exist.

```math
X_{i,d}=\lim_N \frac{L}{N\pi_d}\#
  \left\{w\in A_N: \frac iL<\frac wN<\frac{i+1}L,\ \gcd(w,72)=d\right\},
  \qquad 0\le i<B.
```

Comparison with the full grid gives $`0\le X_{i,d}\le1`$. Also

```math
\sum_{i,d}\pi_d X_{i,d}=L\rho,\qquad
Y_{a,m,d}=\frac1m\sum_{am\le i<\min((a+1)m,B)}X_{i,d}.
```

The second expression defines the values for use in the following tests. Take an empty sum as zero. The finitely many endpoints have no effect.

* [Diagonal rows](diagonal.md) use the shifted sampling theorem with both signs of the integer offset allowed. They test labels near multiples $`m j`$ where $`a/L<j/N<(a+1)/L`$ lies below one.
* [Horizontal rows](horizontal.md) use (4) with reduced fractions of denominator $`j`$ where $`b/L<j/N<(b+1)/L`$ lies between one and two. For them (4) gives a lower bound for $`Y_{b,1,1}+Y_{b,2,2}+Y_{b,3,3}`$.

## 4. The certificate

In the [price list](prices_four.txt) a line $`a,u,v,h_2,h_3,w`$ with $`a>0`$ specifies [a diagonal row](diagonal.md) at $`t=u/v`$ and the stated two projective directions. A line $`0,b,0,0,0,w`$ specifies [a horizontal row](horizontal.md). Give each line weight $`w/10^7`$. Let $`D`$ be the weighted sum of the right sides and $`\Lambda_{j,d}`$ the total resulting coefficient of $`X_{j,d}`$. The [second checker](check_fourheight.py) verifies all conditions and gives

```math
D\ge143.607355,\qquad
\sum_{j,d}(\Lambda_{j,d}-\pi_d)_+<.057596.
```

There are 2299 diagonal rows and 103 horizontal rows. Since $`0\le X_{j,d}\le1`$, this yields

```math
L\rho\ge D-\sum_{j,d}(\Lambda_{j,d}-\pi_d)_+>143.54>LR.
```

This contradicts $`\rho\le R`$ and proves the theorem.

The prices were found numerically. Both checks use integer and rational arithmetic only. Run with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_divisor_pressure.py
python3 -IB check_fourheight.py
```
