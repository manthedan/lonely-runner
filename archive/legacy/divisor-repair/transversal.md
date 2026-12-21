# A short list of bounded multiples

[Main results and proof index](README.md)

**Lemma.** For any integers $`D\ge2`$ and $`N\ge1`$, there exists a list $`U`$ of positive integers such that

```math
|U|\ll 1+N/\log D,\qquad
\forall \ 1\le q\le N\quad \exists\, 1\le b\le D:\quad bq\in U.
```

Here $`q,b`$ are positive integers and the implied constant is absolute. We may insist that $`U\subset[1,DN]`$. This order of magnitude is sharp uniformly in $`N,D`$.

## 1. Elementary counts

Use base two logarithms and write $`J=\log D`$. Two elementary bounds are

```math
\prod_{p<Y}(1-1/p)\asymp1/\log Y,\qquad
\sum_{Y\le p<Y^2}1/p\ll1
  \qquad(Y\ge2).
```

Indeed the upper bound for the product follows by expanding the reciprocal and retaining all positive integers below $`Y`$. For the lower bound, assign the positive integers supported on primes below $`Y`$ probabilities proportional to their reciprocals. The mean logarithm is $`\sum_{p<Y}(\log p)/(p-1)\ll\log Y`$ by counting prime divisors in $`\lceil Y\rceil!`$ and using $`\lfloor n/p\rfloor\ge n/(2p)`$ for $`p\le n`$. At least half the mass is then on integers up to a fixed power of $`Y`$, so the full sum of reciprocals is $`O(\log Y)`$. Comparing the products at $`Y`$ and $`Y^2`$ gives the other bound.

We use $`\sum_{p^a\le X}\log p\asymp X`$ and $`\#\{p\le X\}\asymp X/\log X`$ for $`X\ge2`$. For the first assertion the sum is the logarithm of $`\operatorname{lcm}(1,\ldots,\lfloor X\rfloor)`$. The quotient on doubling an integer $`n`$ divides $`\binom{2n}n`$, giving the upper bound by dyadic summation. Conversely $`\binom{2n}n`$ divides that least common multiple for $`X=2n`$ by the factorial valuation formula, giving the lower bound since $`\binom{2n}n\ge 4^n/(2n+1)`$. Terms of exponent at least two contribute $`O(\sqrt X\log X)`$. Counting smaller primes up to $`\sqrt X`$ trivially gives the second assertion.

For $`2\le V\le X`$ let $`f(m)`$ indicate integers with no prime factor below $`V`$. Then

```math
\begin{aligned}
  (\log X)\sum_{m\le X}f(m)
  &\le O(X)+\sum_{m\le X} f(m)\log m\\
  &= O(X)+\sum_{r\le X} f(r)
    \sum_{p\ge V,\ p^a\le X/r}\log p
    \ll X \sum_{r\le X}\frac{f(r)}r
    \ll X\frac{\log X}{\log V}.
\end{aligned}
```

The first error bounds $`\sum_{m\le X}\log(X/m)`$ by integration. The final estimate uses the Euler product on $`V\le p\le X`$. In particular we can use $`O(X/\log V)`$ as an upper bound for this count uniformly.

## 2. Two prime blocks

First take $`D\le N^2`$ and $`J`$ sufficiently large. Bounded $`J`$ only requires the original list itself. Put $`Y=J/(32\log J)`$ and $`Z=2^{J/8}`$. For $`p<Y`$ take the largest power $`p^{A_p}\le J^3`$. Let $`M`$ be the product of those powers. We have $`\log M\le3Y\log J<J/8`$. Include $`q`$ itself for every $`q\le N`$ divisible by some $`p^{A_p+1}`$ at these primes, costing $`O(NY/J^3)`$. All other $`q`$ can be written $`q=h r`$ with $`h\mid M`$ and $`r`$ free of prime factors below $`Y`$.

For $`t=\log Y,2\log Y,4\log Y,\ldots`$ with $`t<J/8`$, partition the primes in

```math
[2^t,\min(2^{2t},Z))
```

in increasing order into consecutive blocks of size $`\lfloor J/(8t)\rfloor`$, allowing a shorter last block. Let $`B`$ denote a block, $`p(B)`$ its first prime and $`m(B)`$ the product of its primes. Then

```math
m(B)\le2^{J/4},\qquad
\sum_{B\text{ at }t}\frac1{p(B)}\ll t/J.
```

In the sum the first block costs at most $`1/Y\ll t/J`$. Every subsequent first reciprocal is bounded by the mean reciprocal in the preceding full block, so the other terms satisfy the same bound by the prime sum.

## 3. The list and its size

From $`r`$ remove its first two prime factors below $`Z`$, counted with multiplicity, or all of them if fewer than two. Write $`r_0`$ for the result and include the integer

```math
M r_0 \prod_{i} m(B_i),
```

where $`B_i`$ is the block of the $`i`$th removed prime. If the blocks agree the product uses that block twice. The integer is divisible by $`q`$ and the ratio is bounded by $`M\,2^{J/2}<D`$.

In all counts below the upper endpoint for $`r_0`$ is at least $`N/Z^2\ge\sqrt N\ge Z`$, so the uniform bound of §1 applies.

With no removed prime, $`r_0`$ has no prime factor below $`Z`$, giving $`O(N/J)`$ possibilities. With one removed prime in a block at $`t`$, $`r_0\le N/p(B)`$ has the same restriction. This costs $`O(Nt/J^2)`$ over the blocks at $`t`$. With two removed primes at $`t_1\le t_2`$,

```math
r_0\le N/(p(B_1)p(B_2))
```

has no prime factor below $`2^{t_2}`$. The number of possibilities over the blocks is

```math
\ll \frac{N}{t_2}\frac{t_1}{J}\frac{t_2}{J}
  =\frac{N t_1}{J^2}
```

by §1. Sum first over $`t_1\le t_2`$ and then over $`t_2`$, using geometric series. The total is $`O(N/J)`$ as claimed.

If $`N^2<D<N^6`$, the construction for $`N^2`$ suffices with an absolute change of constant. For $`D\ge N^6`$ and $`N\ge2`$, take the list for $`N^2`$ and group its elements into blocks of size $`\lfloor J/(3\log N)\rfloor`$, allowing a shorter last block. Replace each block by the product of its members, at most $`D`$ since the original representatives were at most $`N^3`$. This preserves the required divisibility and gives $`O(1+N/J)`$ representatives. For $`N=1`$ use the singleton.

## 4. Sharpness

Clearly one representative is always necessary. Assume $`N`$ large. If $`D\ge N^c`$ for a sufficiently small fixed $`c>0`$, use the primes $`\sqrt N<q\le N`$. Each representative at most $`DN`$ covers at most $`2(1+J/\log N)`$ such primes, while their number is $`\gg N/\log N`$. This gives the lower bound $`\gg_c N/J`$.

For $`D<N^c`$ choose $`h\le N^{1/4}`$ with all prime factors in $`(D,N^{2c}]`$. We have

```math
\sum_h\frac1h\gg_c\frac{\log N}{J}.
```

Indeed without the size restriction the sum has this order by the Euler products of §1. Under weighting by reciprocals the mean logarithm is $`O(c\log N)`$ with an absolute constant by the same factorial estimate. Fix $`c`$ sufficiently small so the restriction retains at least half the mass. For each such $`h`$ there are $`\gg N/(h\log N)`$ primes $`\sqrt N<p\le N/h`$ by §1. All products $`q=hp`$ are distinct and their prime factors all exceed $`D`$. Two such $`q`$ need different representatives, since the part supported on primes above $`D`$ in $`bq`$ is exactly $`q`$ for $`b\le D`$. This completes the lower bound.

## 5. Narrow vertical windows

Return to frame notation with $`J`$ denoting the horizontal index. For fixed integers $`e\ge1,D\ge2`$ and fixed $`X>0`$ this allows the following additions to a list at scale $`N`$. To exclude all original columns with

```math
0<x\le X,\qquad e\mid J,\qquad |y|<1/D
```

at a missed time, include $`eU`$ with the upper bound $`\lfloor NX/e\rfloor`$ for $`q`$. For sufficiently large $`N`$ their cost is at most a constant times $`NX/(e\log D)`$ and their height is at most $`DNX`$. Indeed the label $`eq`$ represented by such a column has some $`beq`$ on this added list with $`1\le b\le D`$, giving a strict hit. As usual pass to limiting inputs with the open test $`0<x<X`$ and the clopen divisibility condition.

For example, for any fixed $`\eta>0`$, an arbitrarily small positive budget $`\epsilon N`$ suffices to exclude, simultaneously for all sufficiently large integers $`j`$, the regions

```math
0<x< \frac{j}{(\log j)^{1+\eta}},\qquad
|y|<2^{-j}.
```

Use dyadic $`K\le j<2K`$, $`D=2^K`$, $`X=2K/(\log K)^{1+\eta}`$ and $`e=1`$. The costs divided by $`N`$ are summable in those dyadic $`K`$. Take a slowly increasing finite exhaustion respecting any divergent height cutoff in units of $`N`$.
