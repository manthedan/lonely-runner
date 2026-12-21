# Primitive congruences at arbitrary pair heights

[Main results and proof index](README.md)

Use $`O(N)`$ arbitrary positive integer speeds, with no size bound. Time is uniform modulo one. We use hits $`|xt-n_x|\le K/N`$ at fixed $`K>0`$ and take **different** centers at each pair used. The results are for raw hits before any elections.

## 1. Uniform upper bound

Fix $`y<z`$ and write $`y=gA,z=gB`$, $`\gcd(A,B)=1`$, $`R=B/N`$. Let

```math
d=B n_y-A n_z,\qquad 0<|d|\le 2K R.
```

Choose integers $`u,v`$ with $`Bu-Av=1`$. Then

```math
(n_y,n_z)=(u,v)d+(A,B)l,\qquad l\in\mathbb Z.
```

After sampling time on $`[0,J]`$ for an arbitrary positive integer $`J`$, the pairs above each $`d`$ occur equally often for $`l`$ modulo $`Jg`$. Indeed $`t\mapsto t+1/g`$ cycles the possibilities, each with an available interval of length at most $`2K/(Nz)`$. Periodic translated portions at the ends may be joined. Thus for any nonnegative test on $`d,l`$ read with $`l`$ modulo $`J`$ the joint integral on these pair hits, multiplied by $`N^2`$, is at most

```math
\frac{2K}R\sum_{0<|d|\le 2K R}
\mathbb E_{l\bmod J} F(d,l). \tag{1}
```

In particular the total mass on the right is uniformly bounded.

For $`m\mid J`$ and integers $`b,c`$ with $`\gcd(b,c,m)=1`$, put

```math
X=b n_y+c n_z=\pi d+\tau l,\qquad
\pi=b u+c v,\quad \tau=b A+c B.
```

Then $`\gcd(\pi,\tau,m)=1`$. Put $`q=\gcd(\tau,m)`$. The test $`m\mid X`$ requires $`q\mid d`$, and given that condition it has probability $`q/m`$ over $`l`$. As there are at most $`4KR/q`$ possible **nonzero** $`d`$ divisible by $`q`$, its mass in (1) is at most

```math
8K^2/m. \tag{2}
```

This also bounds a simultaneous condition of one primitive linear form per prime power of $`m`$, by CRT. When using the bound on a periodic score, extend the score periodically and work on the longer interval. Necessary congruences must hold for the true numerators of every lift, as happens for the central scores below.

## 2. A fixed slope and the vector bound

In three positions consider nonnegative periodic scores $`W`$ supported on hits at three distinct centers and

```math
\sum_i a_i x_i=\sum_i a_i n_{x_i}=0
```

for one primitive relation $`a`$ per triple, with all three coefficients nonzero. Let the score sums over all completions at fixed pairs of labels be bounded by one pointwise. Put $`w=N^2\mathbb E W`$.

At fixed $`y,z`$ and fixed slope $`a_y/a_z=b/c`$ reduced, primitivity implies

```math
|a_x|\mid b n_y+c n_z.
```

By (2) the total weight with this slope and $`m\mid a_x`$ is at most $`8K^2/m`$. A single triple therefore has weight at most $`8K^2/h`$ for $`h=\max|a_i|`$, by taking the largest coefficient opposite.

Suppose some subfamily admits nonzero rational vectors $`V_i`$ assigned individually to each label in its role, with $`\sum_i a_i V_i=0`$ on all its triples. At each prime write

```math
s_i(p)=\min_j \nu_p((V_i)_j),\quad
k_i(p)=(\min_{l\ne i}s_l(p)-s_i(p))_+,\qquad
C_i=|a_i|\prod_p p^{-k_i(p)}.
```

The argument of [Pair congruences, §2](../rescaled-triples/congruences.md#2-vector-identities) gives $`C_i`$ integral and

```math
\sum_{x:\ m\mid C_x}w(x,y,z)\le8K^2/m. \tag{3}
```

Indeed for $`p^a\Vert m`$ and $`s=\min(s_y(p),s_z(p))`$ the vector $`p^{-s}(V_y n_z-V_z n_y)`$ vanishes modulo $`p^a`$. This follows by multiplying by either $`a_y`$ or $`a_z`$, one of which is a unit at $`p`$, then using the two equations to replace that product by $`\pm a_x p^{-s}`$ times the corresponding vector difference involving $`x`$. The latter difference before scaling has minimum valuation at least $`\min(s,s_x(p))`$. Choose one coordinate giving a primitive congruence determined by $`y,z`$ alone and use (2). This does not require the actual numerator pairs to be close to uniform modulo $`m`$.

## 3. A divisor window at a fixed slope

Let $`U\to\infty`$ and $`b,c`$ be coprime with $`|b|,|c|\le \exp(2U)`$ and $`\tau\ne0`$. These may vary with each ordered pair $`y,z`$. Uniformly outside $`o(N^2)`$ exceptional pairs we have

```math
\text{mass in (1) with a divisor }s\mid X,\quad
|\log s-U|\le U^{1/5}\qquad =o(1), \tag{4}
```

taking $`J`$ divisible by all the tested moduli. The estimate includes $`X=0`$. The exception count and upper bound both use only a lower bound on the varying $`U`$, tending to infinity. In particular this gives the same estimate on the total weight at a pair for a fixed slope with $`|\log |a_x|-U|\le U^{1/5}`$. Here $`\tau=0`$ is impossible since it would give $`a_y y+a_z z=0`$ and hence $`a_x x=0`$.

Here are details adapting [the divisor estimate](../local-coordinates/window.md). Under (1) the integrated log of the part of $`X`$ on primes up to $`\exp(L)`$ is $`O_K(L)`$ for $`L\ge2`$ when each exponent is truncated at the first power above $`\exp(3U)`$. This follows by (2) from $`\sum_{p\le e^L}\log p/(p-1)\ll L`$. We can therefore assume the part on primes up to $`\exp(U^{1/2})`$ has logarithm at most $`U^{.53}`$, and the part up to $`\exp(U^{.98})`$ has logarithm at most $`U/4`$, losing $`o(1)`$ by Markov. Also exclude any squared prime divisor above $`\exp(U^{1/2})`$ through $`\exp(2U)`$, at negligible cost by (2).

Write $`\mathcal P`$ for the primes from $`\exp(U^{1/2})`$ (excluded) up to $`\exp(2U)`$ and call them selected when they divide $`X`$. The mass with more than $`.58\log U`$ selections is $`o(1)`$. Indeed expand the moment of $`1.16`$ to the power the number selected, using the simultaneous form of (2). This is

```math
O_K\Big(\exp\big(.16\sum_{p\in\mathcal P}1/p\big)\Big)
  \ll_K U^{.08},
```

and $`.58\log 1.16>.08`$. If a witnessing divisor exists, some subset of the selected primes has sum of logarithms in

```math
[U-U^{1/5}-U^{.53},U+U^{1/5}].
```

Suppose first $`\log R\le U^4`$. Conditional on $`d`$, selections with $`p\nmid\tau`$ are independent Bernoulli variables of means $`1/p`$, while among all others selection is equivalent to $`p\mid d`$ and is determined by $`d`$ (take $`b,c`$ coprime). When $`\log R<U/2`$, the total log of the latter selected primes is at most $`\log|d|\le U/2+O_K(1)`$. Hence at least one of the subset primes above $`\exp(U^{.98})`$ has $`p\nmid \tau`$.

When $`U/2\le\log R\le U^4`$, the same conclusion holds after excluding $`o(1)`$ mass off $`o(N^2)`$ exceptional pairs. Indeed use [the reduced-form estimate](scale.md#1-large-primes-of-a-reduced-linear-form) at the dyadic scale $`R_0\le R<2R_0`$, with exponent $`6`$. Its prime threshold $`(\log R_0)^2`$ is below $`\exp(U^{1/2})`$ eventually, and $`|b|,|c|\le R_0^6`$. Off the simultaneous exceptions, the sum of $`1/p`$ over $`p\in\mathcal P`$ dividing $`\tau`$ is at most $`(\log R_0)^{-1/2}`$.
Thus by (2) we may exclude all such selections. The exception counts are summable on dyadic scales starting at half the exponential of half the minimum $`U`$.

In both cases charge the remaining event to a prime $`p>\exp(U^{.98})`$ in the subset with $`p\nmid\tau`$. For each proposed $`p`$, conditional on $`d`$, realize the other selections by a fresh full sample ignoring $`p`$. The independent selection price is $`1/p`$. It suffices that the fresh sample has size at most $`.58\log U+1`$ and that some subset of that sample gives the required sum on adding $`\log p`$. There are at most $`2U^{.58\log 2}`$ subsets. For each, $`\log p`$ is restricted to an interval of length at most $`2U^{.53}`$ above $`U^{.98}`$. The sum of $`1/p`$ there is $`O(U^{-.45})`$ by the elementary prime upper bound and partial summation. Thus summing first over $`p`$ gives $`o(1)`$ uniformly in $`d`$.

Finally, for $`\log R>U^4`$ the entire selection pattern on $`\mathcal P`$ can be replaced in (1) by independent Bernoulli variables of means $`1/p`$ times the total mass, at cost $`o(1)`$. In fact the mass of joint selections indexed by any subfamily of product $`m`$ differs from total mass divided by $`m`$ by $`O_K(1/R)`$, by counting the nonzero $`d`$ divisible by $`\gcd(\tau,m)`$ as in §1. Truncate inclusion-exclusion at $`\lfloor U\rfloor`$ as in [the divisor estimate](../local-coordinates/window.md). There are $`\exp(O(U^2))`$ tested subfamilies with multiplicity and the Bonferroni errors tend to zero by (2), since $`\sum_{p\in\mathcal P}1/p=O(\log U)`$. Apply the same charge to a subset prime above $`\exp(U^{.98})`$, now with no exclusion on $`\tau`$. This proves (4).
