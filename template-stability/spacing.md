# The spacing of the missing speeds in an exact cover

[Main results and proof index](README.md)

We give the size of the forced gap up to a factor $`\exp(O(\log^3 Y))`$, where $`Y`$ is the scaled distance defined below. The logarithm of the answer includes a contribution from primes up to $`\sqrt Y`$, even when the original inverse-residue interval starts near $`Y/2`$.

## 1. Statement

Suppose $`V`$ consists of $`n-1`$ distinct positive integers, the closed forbidden arcs of radius $`1/n`$ in phase cover the circle, and at most $`\alpha n`$ terms of $`g[1,n-1]`$ are missing from $`V`$. Here $`g`$ is any positive integer and $`\alpha`$ is a sufficiently small absolute constant. By the [replacement theorem](../bounded-height/replacement.md) the missing terms and their replacements are

```math
g q_i\longmapsto g k_i q_i,\qquad q_i=n-d_i,\qquad
1\le d_1<\cdots<d_r,\qquad k_i\ge2,\quad k_i d_i<n/2.
```

Write $`d_{r+1}=n`$, $`q_{r+1}=0`$. For each $`i\le r`$ set $`d=d_i`$, $`k=k_i`$, $`Y=kd`$, and

```math
\Pi(d,k)=\prod_{\substack{p\ \mathrm{prime}\\
p\le\sqrt Y\ \mathrm{or}\ d\le p<Y}}p.
```

**Theorem.** There is an absolute constant $`C`$ such that

```math
\log(d_{i+1}-d_i)
  \ge\log\gcd(q_i,q_{i+1})
  \ge\log\Pi(d_i,k_i)-C\log^3(2k_i d_i). \tag{1}
```

In fact the logarithmic loss is $`O(\log(2Y))`$ at $`i=r`$. Simultaneously for any finite sequence of multipliers $`k_i\ge2`$ there are examples with

```math
\log(d_{i+1}-d_i)\le\log\Pi(d_i,k_i)+\log d_i. \tag{2}
```

Thus the leading expression for the logarithmic gap is $`(1+o(1))(k-1)d`$, uniformly as $`Y\to\infty`$. For fixed $`k`$ the more precise expression is the sum of $`\log p`$ over primes in $`[d,kd)`$ plus $`(1+o(1))\sqrt{kd}`$. These simplifications use the prime number theorem. We prove (1) directly, with no further classification of the replacements.

## 2. Tests and their costs

Divide out $`g`$, which preserves exact coverage. By [template stability](README.md) we have $`r\le\log^* n+O(1)`$. In particular

```math
\max_i k_i d_i\le n^{1/4+o(1)}
```

as $`n\to\infty`$. Indeed (3) and (6) of the [replacement proof](../bounded-height/replacement.md) give $`k_i d_i\ll (r+n^{1/4})(1+\log n)`$, since all insertions are integral. We may assume $`n`$ is sufficiently large throughout, by increasing $`C`$ in (1).

Fix a hole $`q=n-d`$, $`Y=kd`$. At any integer $`d\le F<Y`$ coprime to $`q`$ let $`uF\equiv-1\bmod q`$. Test

```math
t=\frac uq+\frac{x}{qn},\qquad 1/k<x<d/F.
```

All surviving template speeds miss. Indeed if $`m<n`$ is one of them, write $`um\equiv-h\bmod q`$ with $`1\le h<q`$. Then $`hF\ge d`$ forces $`m\le hF`$ and hence $`h-mx/n>hq/n`$. The other side has $`q-h+mx/n\ge1`$.

A hit by $`w=k'(n-d')`$ would require

```math
k'(d-d')\equiv eF\bmod q,\qquad |wx-ne|\le q \tag{3}
```

for an integer $`0\le e\le k'`$. Both sides of the congruence are $`o(n)`$ by the uniform bound above, so it is equality. For $`e=0`$ we get $`d'=d`$ and then $`x\le1/k`$, impossible. Consequently

```math
d'<d,\qquad \gcd(k',F)>1. \tag{4}
```

For the latter assertion use $`0<d-d'<F`$. In particular $`d_1>1`$ by testing $`F=1`$ if necessary.

We use two consequences. First, for a fixed $`F`$ the length in $`x`$ obstructed by one such insertion is at most $`2q/w\le3/k'`$, since $`e`$ is determined. For each prime $`d<p<3d/2`$ coprime to $`q`$ the full interval $`(1/2,2/3)`$ has to be obstructed. A given earlier multiplier $`k'`$ pays at most $`3/d`$ over all these primes. Indeed if it has $`a\ge1`$ such prime factors, then $`a/k'\le a/d^a\le1/d`$. There are fewer than $`d`$ earlier holes, so at most $`18`$ such primes exist. In each range $`T\le d_i<1.05T`$ for sufficiently large $`T`$ there is therefore at most one hole. Two would both absorb all but $`18`$ primes of $`(1.1T,1.4T)`$ as divisors, and their difference is smaller than each prime. By the prime number theorem this is impossible. Thus

```math
i\ll\log(2d_i). \tag{5}
```

Second, for any fixed $`0<\epsilon<1/2`$,

```math
\#\{F\in[d,(1-\epsilon)Y): (F,q)=1\}
  \ll_\epsilon i. \tag{6}
```

Use $`1/k<x<(1+\epsilon)/k`$. For a fixed earlier insertion, $`0<e\le 1+k'(1+\epsilon)/k`$ by (3). Each $`e`$ gives at most one $`F`$ by equality there. Thus the total length paid by that insertion is at most

```math
(1+2k'/k)\min(3/k',1/k)\ll1/k.
```

Summing only over earlier holes proves (6).

## 3. Preliminary growth

We first prove

```math
\log d_{i+1}\gg k_i d_i \tag{7}
```

for all sufficiently large $`Y=k_i d_i`$. The last hole follows at once from (5), (6) and primes in $`(0.6Y,0.8Y)`$ dividing $`q_i`$ except for $`O(\log(2Y))`$ of them. For $`i<r`$ set $`D=d_{i+1}`$, $`Q=n-D`$.

As $`Y\to\infty`$ we must have $`D\to\infty`$. Otherwise pass to fixed $`D,d,i`$ and choose a prime $`D<p<2D`$ by Bertrand's postulate. By (6), $`p\mid q`$ eventually, since otherwise arbitrarily many powers of $`p`$ would qualify in (6). Hence no other $`n-d_j`$ for $`j\le i+1`$ is divisible by $`p`$. No $`k_j`$ with $`j<i`$ is divisible by $`p`$ either. For the first such $`j`$ we could test $`F=p`$, since $`d_j<p<k_jd_j`$ by $`d_j>1`$. This would contradict (4). Now test $`F=p`$ at $`D`$. Only the insertion at $`d`$ can obstruct $`1/2<x<D/p`$, and its cost of at most $`3/k`$ tends to zero.

We may thus assume $`Y<2D`$. Otherwise, by (5) and (6), the primes in $`(1.1D,1.4D)`$ divide both $`q`$ and $`Q`$ except for $`O(\log D)`$ primes, impossible.

We record the interpolation used twice below. For primes $`a<b<1.5a`$ and $`X>1`$, if

```math
\log X>\frac{(\log b)^2}{\log(b/a)},
```

then some product $`a^{l-j} b^j`$ lies in $`(X,1.5X)`$. Indeed $`l=\lfloor\log X/\log a\rfloor`$ gives $`a^l\le X<b^l`$, so use the first term exceeding $`X`$.

First put $`M=\exp(c\sqrt{\log Y})`$ with $`c>0`$ sufficiently small. Choose the three bands

```math
(M,1.01M),\quad(1.03M,1.04M),\quad(1.06M,1.07M).
```

For either modulus $`q,Q`$, two of the bands each have only $`O(\log(2Y))`$ primes not dividing it. Indeed, if two distinct bands have more, pair such survivors disjointly across the two bands. Interpolation applies to each pair with $`X=Y/2`$ at $`q`$ and $`X=D`$ at $`Q`$, since $`D>Y/2`$ and $`\log(b/a)`$ is bounded below. The products are distinct by unique factorization, contradicting (6) with $`\epsilon=1/5`$. Here (5) bounds the index of $`Q`$ by $`i+1\ll\log(2Y)`$ independently of $`D`$. One band must therefore contribute common prime divisors of total logarithm $`\gg M`$. Their product divides $`D-d`$, so

```math
\log D\gg\exp(c\sqrt{\log Y}).
```

Next take the two bands $`(0.60Y,0.61Y)`$ and $`(0.66Y,0.67Y)`$. For $`q`$ both have only $`O(\log(2Y))`$ surviving primes by (6). For $`Q`$ at least one does, by the same interpolation at $`X=D`$ since now $`\log D\gg(\log Y)^3`$. Thus common primes have total logarithm $`\gg Y`$, proving (7).

## 4. The cost of the prime set

By (7), $`k_j d_j\le d_{j+1}`$ except for indices with $`k_j d_j`$ bounded by an absolute constant. There are only boundedly many such indices, so

```math
\prod_{j\le i} k_j\ll Y. \tag{8}
```

Disregard primes dividing this product, at a logarithmic cost $`O(\log(2Y))`$.

First we prove

```math
\sum_{\substack{p\le Y\\p\mid q}}\log p
  \ge \log\Pi(d,k)-O(\log(2Y)). \tag{9}
```

For every prime $`p`$ with a power in $`[d,Y)`$, we have $`p\mid q`$ unless it was disregarded, by (4). This includes all $`p\in[d,Y)`$, those with $`\sqrt d\le p<\sqrt Y`$, and all $`p\le k`$ by taking their first power at least $`d`$. The possible endpoint $`p=\sqrt Y`$ costs at most $`\log Y`$.

We must still account for primes $`k<p<\sqrt d`$. For each except $`O(1)`$ small primes we can choose a distinct prime $`b`$ with

```math
\sqrt Y<b<d,\qquad d<pb<Y.
```

Indeed partition into bands $`t\le p<1.04t`$, starting at $`t=\max(k,T_0)`$ and multiplying by $`1.04`$, for a large absolute $`T_0`$. Choose partners in

```math
0.8Y/t<b<1.04\cdot0.8Y/t.
```

The ranges are disjoint and satisfy the inequalities since $`k\le t\le\sqrt d`$ and $`k\ge2`$. Each has enough primes, uniformly. Its lower endpoint is at least $`1.6t`$, so by the prime number theorem and monotonicity of $`x/\log x`$ its prime count exceeds that of the first band for large $`T_0`$.

For each pair either $`p`$ or its larger partner $`b`$ divides $`q`$, unless one was disregarded. Otherwise (4) fails at $`F=pb`$. This gives (9) since the partners are all outside the defining prime set, and lost pairs cost at most the sum of logs of the disregarded primes and an absolute constant.

If $`i=r`$, (9) proves (1). Otherwise use $`Q=n-D`$ as before. Among primes up to $`Y`$ that do not divide $`Q`$ and were not disregarded, no product of two prime powers can lie in $`[D,2D)`$ by (4), allowing zero exponents. In each geometric interval $`t\le p<1.25t`$, two such primes $`a<b`$ must therefore satisfy

```math
b-a\le b\log(b/a)\le \frac{b(\log b)^2}{\log D}
  \ll t\log^2(2Y)/Y,
```

using interpolation at $`X=D`$ and (7). Summing the resulting $`O(1+t\log^2(2Y)/Y)`$ integer bound over the bands up to $`Y`$ leaves $`O(\log^2(2Y))`$ primes in all. Their logarithmic cost together with (8) is $`O(\log^3(2Y))`$. Apply (9) to obtain (1).

## 5. Simultaneous examples

Take any finite nonempty sequence of integers $`k_i\ge2`$. Starting at any sufficiently large $`d_1`$ define

```math
d_{i+1}=d_i+\prod_{j\le i}\Pi(d_j,k_j),\qquad
n=d_{r+1}.
```

By the prime number theorem $`\Pi(d_i,k_i)>4 k_i d_i`$ uniformly, so $`r\le\alpha n`$ for large enough $`d_1`$. Replace $`q_i=n-d_i`$ by $`k_i q_i`$ in $`[1,n-1]`$. The new speeds are distinct since they lie in disjoint intervals $`(k_i n-n/2,k_i n)`$ for different multipliers. Also $`\Pi(d_i,k_i)\mid q_i`$ by summing the successive increments. Every hole is even, exceeds $`3n/4`$, and satisfies

```math
(F,q_i)>1\qquad (d_i\le F<k_i d_i)
```

by primality or a prime factor at most $`\sqrt{k_i d_i}`$.

If some $`t`$ missed the list, pigeonholing $`0,t,\ldots,(n-1)t`$ modulo one would give a hole $`q=n-d`$ with $`\|qt\|\le1/n`$. By reflecting $`t`$ if necessary write $`t=u/q+x/(nq)`$ with $`1/k<x\le1`$, since $`kq`$ misses. The numerator $`u`$ must be a unit because any smaller reduced denominator is still present. Let $`1\le F<q`$ represent $`-u^{-1}\bmod q`$. Since $`q`$ is even, $`F`$ is odd and remains. The miss forces $`xF<d`$, hence $`F<kd`$. Consequently $`F<d`$ by the coprimality restriction. But then $`q+F`$ is odd and remains too, and

```math
d<(q+F)/k<x(q+F)\le n
```

forces a hit. This contradiction proves coverage. The product of the preceding factors in the increment is at most $`d_i`$, giving (2).

## 6. The least order for one replacement

Fix integers $`d,k\ge2`$ and put $`Y=kd`$. For each $`n>d`$ set $`q=n-d`$ and suppose $`kq\ge n`$. Replace $`q`$ by $`kq`$ in $`[1,n-1]`$.

**Corollary.** Uniformly for all sufficiently large $`Y`$, the smallest $`n`$ giving an exact cover is

```math
n=d+\Pi(d,k).
```

In fact, for large $`Y`$ the smallest positive integer $`Q`$ meeting

```math
(Q,F)>1\qquad(d\le F<Y) \tag{10}
```

is $`\Pi(d,k)`$. The product itself works as in §5. Every prime with a power in that interval divides $`Q`$, and for other small primes we use the matching of §4. The endpoint $`p=\sqrt Y`$ for a prime $`p`$ forces $`d=k=p`$, so $`p`$ itself is in the interval. The matching applies to **all** remaining primes $`k<p<\sqrt d`$ once $`Y`$ is large. Indeed if these primes exist then $`k<\sqrt d`$, so $`d\to\infty`$. The finitely many such $`p<T_0`$ can be matched by continuing the geometric bands from $`T_0`$ down to $`k`$, or starting the bands at $`t=k`$ throughout. For bounded $`t<T_0`$, the partner intervals contain arbitrarily many primes by the prime number theorem. Thus every prime in the defining product either divides $`Q`$ or has a distinct larger prime outside the product dividing $`Q`$. This proves the asserted minimum.

The single replacement yields an exact cover at this order by §5. Conversely, along any sequence of covers with $`Y\to\infty`$ we must have $`n\to\infty`$. Otherwise fix $`n,d,q`$ and take $`k\to\infty`$. Without the insertion the remaining list misses an open interval. Indeed take a unit $`F`$ in $`[d,n)`$, an interval of $`q`$ consecutive integers, and use the time of §2 with $`0<x<d/F`$. If $`q\le n/2`$ take also $`x>1/2`$, possible since $`F<n`$. The nonmultiples of $`q`$ miss by the same calculation, and every remaining multiple $`m`$ has $`1/n<mx/(qn)<1-1/n`$. This also covers $`q=1`$, with the congruence taken modulo one. The individual closed intervals for $`kq`$ have lengths $`2/(nkq)\to0`$ and are separated, so cannot cover the open interval. This proves $`n\to\infty`$.

Now the replacement theorem applies automatically since there is one hole. Equation (4), with no earlier index possible, forces (10) for $`Q=q`$. Thus $`q\ge\Pi(d,k)`$ as claimed.

## 7. How large can the logarithmic loss be?

Even with two holes and both multipliers equal to two, the loss term in (1) cannot be $`o(\log^2 Y)`$. A more precise answer is given by the local concentration of primes. Put

```math
B(d)=\max_{|I|\le\log^2 d}
\sum_{\substack{p\in I\\ d\le p<2d}}\log p,
```

where $`I`$ ranges over intervals and $`p`$ over primes. By partitioning $`[d,2d)`$ into intervals of length at most $`\log^2 d`$, the prime number theorem gives $`B(d)\gg\log^2 d`$.

Take the maximum of

```math
\log\Pi(d,2)-\log(d_{i+1}-d_i)
```

over all covers in §1 with $`d_i=d`$ and $`k_i=2`$. The maximum exists for large $`d`$ by §5 and integrality of the gap. We claim it is

```math
\asymp B(d). \tag{11}
```

For the upper bound it suffices to treat $`i<r`$. Put $`Y=2d`$. Use the same estimates as in §4 and disregard primes in (8). Among the remaining primes of $`[d,2d)`$ not dividing $`Q`$, any two $`a<b`$ have ratio less than two. The interpolation in §3 then produces a product in $`(D,2D)`$ under the same logarithmic condition. Thus the entire set lies in an interval of length $`O(\log^2 d)`$ by the final estimate of §4. Its cost is $`O(B(d))`$. Among primes at most $`\sqrt{2d}`$, summing the estimate for the geometric bands only to this cutoff leaves $`O(\log d)`$ surviving primes, costing $`O(\log^2 d)`$.

For (9) we may choose the partners $`b`$ to divide $`Q`$. Indeed at most $`O(\log^2 d)`$ primes up to $`Y`$ do not divide $`Q`$, including the disregarded ones. Each partner band has a fixed proportional surplus of primes and its lower endpoint is $`\gg\sqrt d`$. This gives more than enough flexibility to avoid all these primes. Consequently (9) gives the required upper bound with only the two smaller costs just established.

For the converse choose a small absolute constant $`c>0`$. Divide an interval realizing $`B(d)`$ into at most $`1+1/c`$ subintervals of length at most $`c\log^2 d`$. For one of them the included primes of $`[d,2d)`$ have product $`T`$ with $`\log T\gg_c B(d)`$. Let $`a`$ be the least of these primes. Put

```math
U=\Pi(d,2)/T,\qquad D=d+zU
```

for an integer $`1\le z\le 2d`$. We can choose $`z`$ so that the fractional part of $`\log D/\log a`$ belongs to $`[1/3,2/3]`$. Indeed $`\log U\sim d`$ by the prime number theorem and $`\log T=O(\log^3 d)`$. The range in $`\log D`$ as $`z`$ varies has length at least $`\log a-o(1)`$, with successive differences at most $`\log 2`$.

No integer in $`[D,2D)`$ has all its prime factors among the primes of $`T`$. Otherwise it is a product of $`j\le\log(2D)/\log a`$ of them, with multiplicities. Its logarithm is between $`j\log a`$ and

```math
j\log a+j c\log^2 d/a\le j\log a+2c\log a
```

for large $`d`$, contrary to the choice of $`z`$ if $`c<1/10`$. Hence every such integer has a prime factor not dividing $`T`$.

Choose $`Q`$ divisible by all primes at most $`2D`$ not dividing $`T`$, and satisfying $`Q\equiv-(D-d)\bmod T`$. These requirements are compatible by the Chinese remainder theorem. Choose $`Q`$ sufficiently large and set $`n=Q+D`$. Then $`q=n-d`$ is divisible by both $`U`$ and $`T`$, hence by $`\Pi(d,2)`$. Both $`Q`$ and $`q`$ are even and exceed $`3n/4`$. Every $`F\in[d,2d)`$ shares a prime with $`q`$, and every $`F\in[D,2D)`$ shares a prime with $`Q`$. Thus replacing $`q,Q`$ by their doubles gives an exact cover by §5. Finally

```math
\log\Pi(d,2)-\log(D-d)=\log T-\log z\gg B(d)
```

as needed.
