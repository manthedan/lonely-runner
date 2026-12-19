# Large individual defects do not give a flat projection

[Main results and proof index](README.md)

The common divisor $`D`$ in [the arithmetic estimate](adic-frequency.md) cannot simply be replaced by the smallest of the individual defects $`Q/(Q,v)`$. Here is an obstruction even for lists with no linear-size piece on a linear grid.

For a large integer budget $`N`$ and at most $`N`$ distinct positive integer speeds let $`X`$ count hits $`\|vt\|\le1/N`$, keeping just the widest arc at each center. There are examples with $`N\to\infty`$ and a squarefree integer $`Q`$ such that

* all defects $`Q/(Q,v)`$ are primes tending uniformly to infinity, and the least prime dividing $`Q`$ tends to infinity,
* the largest speed is at most twice the smallest, $`|V|\gg N`$, and for every fixed $`J`$ only $`o(N^2)`$ ordered pairs have $`\max(v,w)/(v,w)\le JN`$,
* nevertheless for $`Y(y)=\mathbb E[X(t)\mid Qt=y]`$ we have $`\int|Y-\mathbb E X|\gg1`$.

In particular a first-moment estimate uniform over all events depending only on $`Qt`$ is false with just the lower bound on individual defects. The example does not claim almost coverage or address the more specific event of missing a prescribed list of multiples.

## 1. A family of divisors

Use a large even integer $`m`$, put $`U=2^m`$, $`k=m/2`$, and take $`m`$ bands of primes

```math
\mathcal P_i=\{p\text{ prime}:2^{m+3i}\le p<2^{m+3i+1}\},
  \qquad 0\le i<m.
```

Write $`\mathcal P`$ for their union. Each band has sum of prime reciprocals $`\asymp1/m`$, by the prime number theorem. Take all integers $`c`$ obtained by selecting one prime from each of $`k`$ distinct bands. Let $`S`$ be their total reciprocal sum. Then

```math
0<S\le \frac{1}{k!}\left(\sum_{p\in\mathcal P}1/p\right)^k=o(1).
```

Choose a bin $`U^j\le c<U^{j+1}`$ maximizing its reciprocal sum $`W`$. There are $`O(m)`$ possible bins since $`U^k\le c<U^{4k}`$, so $`W\gg S/m`$. Call this the central bin. Let $`\mathcal C`$ retain all the $`c`$ in the seven bins

```math
U^{j-3}\le c<U^{j+4}.
```

Their total reciprocal sum lies in $`[W,7W]`$.

Put $`D_0=U^{j+10}`$. For each $`c\in\mathcal C`$ let $`\mathcal B_c`$ consist of all primes $`b`$ in $`[D_0/c,2D_0/c)`$. These primes lie above $`U^6`$ and below $`2U^{13}`$, disjoint from $`\mathcal P`$. Uniformly in $`c`$,

```math
|\mathcal B_c|\asymp D_0/(m c),
  \qquad \sum_{b\in\mathcal B_c}1/b\asymp 1/m.
```

Write $`M=\prod_{p\in\mathcal P}p`$ and let $`Q`$ be the product of all distinct primes in the union of the $`\mathcal B_c`$. Take speeds

```math
v=\frac{M Q}{c b},\qquad c\in\mathcal C,\quad b\in\mathcal B_c.
```

These are distinct by unique factorization and have the claimed defects $`b`$. They lie between $`MQ/(2D_0)`$ and $`MQ/D_0`$, and their count is

```math
n\asymp D_0 W/m\longrightarrow\infty.
\tag{1}
```

Even one nonempty $`\mathcal B_c`$ grows without bound. We will take $`N=A n`$ for a sufficiently large fixed positive integer $`A`$.

In the original family of all $`c`$ with weights proportional to $`1/c`$, conditioning on the chosen bands leaves independent prime choices with reciprocal weights. Thus each individual prime occurs with probability $`O(m/U)`$. Restriction to $`\mathcal C`$ costs a factor $`O(m)`$, and choosing the $`c`$ through a uniform speed changes that bound by at most an absolute factor by (1). Given $`c`$, each $`b`$ occurs with probability $`O(m/U^6)`$. Hence two independent speed choices have coprime denominators $`cb,c'b'`$ except with probability $`O(k m^2/U+m/U^6)`$. On these coprime pairs the reduced height is at least $`D_0`$, with $`D_0/N\to\infty`$ by (1). This proves the pair assertion.

## 2. A positive proportion of lifts at the same center

For $`x`$ uniform modulo $`M`$, call it good if the primes of $`\mathcal P`$ dividing $`x`$ are exactly the $`k`$ primes of some $`c`$ in the central bin and one additional prime $`p`$ from an unused band. For any fixed such $`c`$, this occurs with that witness with probability at least a constant times $`1/c`$. Indeed, condition on $`c\mid x`$. The remaining divisibilities are independent by CRT. The sum of prime reciprocals in the unused bands is bounded below by a positive constant and the product of $`1-1/p'`$ over all remaining primes $`p'`$ is bounded below as well. A good $`x`$ admits at most $`k+1`$ such witnesses. Therefore

```math
\#\{x\bmod M:x\text{ good}\}\gg M W/m.
\tag{2}
```

At such an $`x`$, fix one witness $`c,p`$. For every $`s\mid c`$ prime, the integer $`c_s=cp/s`$ divides $`x`$ and belongs to $`\mathcal C`$, since $`U^{-3}<p/s<U^3`$ and the replacement uses a fresh band. The $`k`$ intervals for $`\mathcal B_{c_s}`$ are pairwise disjoint, since the chosen primes $`s`$ are from different bands and the ratios between them in decreasing order exceed two. The total reciprocal sum of their primes is $`\gg k/m\gg1`$.

At the projected center $`x/M`$ the $`Q`$ possible lifts are

```math
\frac{x+h M}{M Q},\qquad 0\le h<Q.
```

Since $`(M,Q)=1`$, a fraction at least some absolute $`\varepsilon>0`$ have $`b\mid x+hM`$ for at least one of the preceding primes $`b`$. This follows by CRT and $`\prod(1-1/b)\le\exp(-\sum1/b)`$. If $`b\in\mathcal B_{c_s}`$ then also $`c_s b\mid x+hM`$, so this lift is an actual center. The width retained there is at least $`2D_0/(NM Q)`$.

## 3. The intervals retain the bias

For each good $`x`$, throughout the arc of radius $`D_0/(NM)`$ about $`x/M`$, the contribution to $`Y`$ of its lifted centers is at least $`\varepsilon`$. This radius tends to zero since $`\log D_0=O(m^2)`$ while $`\log M\gg U`$. The centers from different $`x`$ are disjoint as sets, so these contributions add, even where projected arcs intersect. Choose $`A>4/\varepsilon`$, making $`\mathbb E X\le 2n/N<\varepsilon/2`$. On the union of the arcs we have $`Y-\mathbb E X\ge Y/2`$. Hence (1) and (2) imply

```math
\int(Y-\mathbb E X)_+ \gg
\varepsilon\,\frac{M W}{m}\frac{D_0}{N M}
  \gg \frac{\varepsilon}{A}.
```

All constants here are fixed. This proves the obstruction.

## 4. Height and additive energy

The examples allow either additional requirement along a sequence of budgets.

1. $`\max v\le N T_N`$ for any prescribed $`T_N\to\infty`$.
2. For any fixed $`C>1`$, $`\max v\le N^C`$ with reduced pair height at least $`N^{C-o(1)}`$ on all but $`o(N^2)`$ pairs.

One can impose additive energy $`o(N^3)`$ in either version.

Let $`h`$ be arbitrarily large relative to the preceding parameters. Use copies of the family with multipliers $`r`$ in a set $`\mathcal R`$ of size $`\asymp h`$ lying in $`[H,1.1H]`$. Require $`(r,MQ)=1`$ and $`\varphi(r)/r\gg1`$. Use all speeds $`rv`$ and the new budget $`N=A n|\mathcal R|`$ with the same $`A`$ as before. Speeds are distinct by coprimality. Defects do not change. The ratio of largest to smallest speed is at most $`2.2`$, and can be made at most two throughout by using the interval $`[D_0/c,1.8D_0/c)`$ in §1, with only constant changes.

For each $`r`$ use the projected centers $`x/(Mr)`$ with $`x`$ good modulo $`M`$ and $`(x,r)=1`$. There are $`\gg MrW/m`$ choices by CRT. The reduced denominator is $`r`$ times a divisor of $`M`$, so these projected centers are distinct even between copies. A fraction at least $`\varepsilon`$ of the lifts are actual centers as in §2, now of radius at least $`D_0/(NMQr)`$. In the full election every such actual center has at least this radius. The same integration over the arcs of radius $`D_0/(NMr)`$ gives a lower bound

```math
\gg \varepsilon\,|\mathcal R|\,D_0 W/(N m)
  \gg\varepsilon/A
```

for the positive discrepancy.

For version 1 take $`H=h`$ and use a positive fraction of all integers in $`[h,1.1h]`$. Such a choice exists uniformly. The fraction coprime to $`MQ`$ in a period is at least an absolute constant since its primes all lie in $`[U,2U^{13}]`$ and have bounded reciprocal sum. Take $`h`$ sufficiently large relative to $`MQ`$. The average $`\sum_{p\mid r}1/p`$ on the interval is uniformly bounded by counting multiples through $`1.1h`$. Discard a sufficiently small constant fraction by Markov to ensure the totient bound on the remaining choices. Since the new $`\max v/N`$ is bounded in terms of $`m`$ alone, choose $`h`$ large enough to satisfy the claimed height condition.

The reduced height on a copied pair $`rv,r'w`$ is at least $`h\,\max(v,w)/((r,r')(v,w))`$. The proportion of multiplier pairs with $`(r,r')>T`$ is $`O(1/T)`$ by summing the squared counts of multiples. Thus the original pair condition passes by fixing large $`T`$ and then letting it grow.

For additive energy, let $`1_E`$ denote an indicator and use discrete convolution on the integers. Each integer sum from $`v\mathcal R`$ and $`w\mathcal R`$ occurs at most $`1+O(h/H(v,w))`$ times, where $`H(v,w)=\max(v,w)/(v,w)`$. This follows by solving the two-variable linear equation. Hence the square root of the additive energy is bounded above by

```math
\sum_{v,w}\|1_{v\mathcal R}*1_{w\mathcal R}\|_2
  \ll n^2 h + h^{3/2}\sum_{v,w} H(v,w)^{-1/2}.
```

The second sum is $`o(n^{3/2})`$. Indeed [the weighted reduced-ratio bound](frequency.md#2-a-weighted-reduced-ratio-bound) at $`\beta=3/4`$ gives a bounded mean for $`(n/H(v,w))^{3/4}`$ on the original pairs, while $`n/H(v,w)\to0`$ in probability. Take $`h/n\to\infty`$ to conclude.

For version 2 take $`H=h^C D_0/(2MQ)`$ and choose $`h`$ primes at random without replacement in $`[H,1.1H]`$, with $`h`$ sufficiently large that all exceed $`MQ`$ and $`\log(nMQ)=o(\log h)`$. The count of available primes is $`J\gg H/\log H=h^{C+o(1)}`$, so this is possible. The new maximum is at most $`N^C`$ and all cross-copy pairs have height at least $`H=N^{C-o(1)}`$ by prime coprimality.

To ensure small additive energy, fix four original speeds. Solutions with at most two distinct multipliers number $`O(h^2)`$. A solution with three or four distinct multipliers has at least one occurring once, determined by all the others. For $`j=3,4`$ there are thus $`O(J^{j-1})`$ possible such assignments before sampling, with retention probability $`\le(h/J)^j`$ each. Consequently the expected energy is

```math
O(n^4(h^2+h^4/J))=o(N^3)
```

since $`C>1`$ and $`n=h^{o(1)}`$. Choose a favorable sample.
