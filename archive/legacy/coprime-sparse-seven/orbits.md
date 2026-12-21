# The middle half outside a small arithmetic exception

We use the hypotheses and notation of [the singleton proof](singletons.md), the trimmed rows $`U_t`$ and the full table of [real lift bounds](lifts.md). The finite check is [orbits.cpp](orbits.cpp). Compile with

```bash
c++ -std=c++17 -O2 orbits.cpp -o orbits
./orbits
```

## 1. Claim

Recall the character

```math
\theta(j,x)=(j-\chi(x))/7\bmod1,\qquad r(x)=\sum_{p\mid(x,h)}1/p.
```

For every occupied point of the original set we prove

```math
\|\theta(j,x)\|\ge1/4
\quad\text{if}\quad
r(x)\le\begin{cases}.087&j=0,\\ .110&j\ne0.\end{cases} \tag{1}
```

In particular, outside the closed middle half the density of points of $`A`$, relative to the full group, is less than $`.00471`$. Indeed [the tail check](single.py) gives

```math
\Pr(r(x)>.087)<.0185,\qquad \Pr(r(x)>.110)<.0072.
```

For rows of size at most three, count the first probability once and the second twice. Add at most $`4d_4`$ to the mean size for the remaining rows. Thus the outside density is at most

```math
(.0185+2\cdot.0072+4d_4)/7<.00471. \tag{2}
```

These claims also hold eventually under the sequential hypotheses, applied to the set with primitive triples removed. As in [Section 7 of the singleton proof](singletons.md#7-sequential-interpretation), the probability bounds have strict margins after allowing the vanishing contribution from primes two modulo three.

## 2. Paths with a prescribed phase

Fix a marker $`j\in B_x`$ contradicting (1). Negate if necessary so that $`s=7\theta(j,x)\in[0,7/4)`$, choosing the indicated representative. Work on $`\mathbf R/7\mathbf Z`$, with $`\phi(t)=-\chi(t)`$. Translation by $`x`$ advances the phase $`\phi`$ by $`s-j`$. Its distribution for uniform $`t\in H`$ is uniform on a grid of order $`l=\operatorname{ord}\chi`$.

We will use the features

```math
C_0(U)=1_{\{0\in U\}},\qquad K_i(U)=|U\cap\{0,i,-i\}|\qquad(i=1,2,3)
```

and $`R(U)`$ from [the lift bounds](lifts.md#2-the-rows). At phase $`v`$, a row $`U`$ is **allowed** if $`U\subseteq\{0\}`$ or if

```math
1+A(U)\le (v+i(U))\bmod 7\le 6-w(U)-A(-U). \tag{3}
```

Use the representative in $`[0,7)`$. This is exactly (4) of the lift bounds for rows on $`S`$. Call a position exceptional if $`U_t`$ contains a nonzero label but $`t\notin S`$. Such positions have density less than $`.034`$ by the same estimates, and only they can violate (3).

Take any nonnegative price vector $`\lambda`$ of length six. At phase $`v`$ give row $`U`$ score

```math
|U|-\lambda\cdot\big(C_0(U),R(U),1_{\{\text{not allowed}\}},K_1(U),K_2(U),K_3(U)\big). \tag{4}
```

The mean score of the actual trimmed rows is strictly greater than

```math
2.332-\lambda\cdot b,\quad
b=(.492,.668,.034,1.106,1.106,1.106) \tag{5}
```

if $`C>1/5`$, by the row bounds. If $`C\le1/5`$, use $`.201`$ in the first coordinate and take the last three prices zero.

For a positive integer $`d`$ consider the path of rows over $`t,t+x,\ldots,t+(d-1)x`$. If $`\gcd(t,x,h)=1`$, consecutive rows $`U,V`$ must satisfy

```math
\text{no }i\in U\text{ has } i+j\in V
\text{ unless }i=j=0. \tag{6}
```

This holds even when the marker is an entry lost from its own row during trimming. On paths with $`\gcd(t,x,h)>1`$ drop the transition rule. The probability of the latter event is at most $`r(x)`$, hence at most $`\gamma=.087`$ for $`j=0`$ and $`\gamma=.110`$ otherwise.

## 3. Checking all grids

For $`l\le350`$ use the actual grid, initial phase and phase increment. All prime divisors of $`l`$ are at least thirteen and one modulo three, also eventually in the sequential setting. The checker includes $`l=1`$.

For $`l>350`$ use a grid of order $`q=2100`$. Round $`s`$ to the nearest multiple $`s'`$ of $`7/q`$. We have $`0\le s'\le7/4`$ and $`|s'-s|\le7/(2q)`$. Couple the true initial phase $`v`$ to a uniform phase $`v'`$ of this new grid so that

```math
\operatorname{dist}\left(v+\frac{d-1}2(s-s'),v'\right)
  \le\frac7{2l}+\frac7{2q}.
```

Indeed the shifted variable on the left is uniform on a rotated grid of order $`l`$. Couple both grids by rounding a shared uniform point of the circle. Equivalently, after drawing $`t`$ draw uniformly in the corresponding cell of the first grid and then round to the second.

At each step $`0\le i<d`$, the true phase $`v+i(s-j)`$ is then within

```math
\frac7{700}+\frac{7(d+1)}{4q}
```

of $`v'+i(s'-j)`$ on the circle. Widen both ends of (3) by this amount, rounding the two terms up separately to hundredths. These widened intervals remain inside $`[0,7)`$. With the new phases every originally allowed row still passes the test. Hence (5) continues to be a lower bound for the expected average score on the actual path with these scoring rules.

On either test grid of order $`q'`$, write $`a`$ for the index of the initial phase and $`k`$ for the index of the phase increment. Test every $`k`$ satisfying

```math
(j+7k/q')\bmod7\in[0,7/4),
```

also including the upper endpoint on the large grid. Let $`P(a)`$ be the maximum total score of a path of length $`d`$ obeying (6), with phases $`7(a+ik)/q'`$. Write $`Q(a)`$ for the unrestricted maximum. The latter is the sum of the individual maxima. By uniformity of the initial phase, the expected average score on the actual path is at most

```math
\frac1{dq'}\sum_{a=0}^{q'-1}P(a)
  +\frac{\gamma}d\max_a(Q(a)-P(a)). \tag{7}
```

This needs no independence between arithmetic exceptions and phases.

The [checker](orbits.cpp) proves that (7) is less than $`2.332-\lambda\cdot b`$ for some price vector in each case. It uses $`d=10`$ except when $`C>1/5`$ and $`j=0,4`$, where it uses $`d=48,16`$, respectively. The function `prices` lists the vectors in hundredths. To compute $`P(a)`$, start with all scores zero. At each step and for each proposed last row, add its score to the largest previous score over all allowed predecessors. The empty predecessor is always available. Thus the initial step is unrestricted. Caching these vectors after subtracting the current maximum does not affect the recurrence. All decisions use integers. The row order is increasing binary mask as in [the lift calculation](lifts.md#3-a-minimum-over-markers).

This contradiction proves (1).
