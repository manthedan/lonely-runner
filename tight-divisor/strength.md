# Quantitative transfer and simultaneous divisors

[Main results and proof index](README.md)

We retain the notation and coordinate changes of the [single divisor proof](proof.md). Call a sequence of positive integers $`L_N`$ admissible if every fixed positive integer divides $`L_N`$ eventually. The basic example is $`k_N!`$ for **any** positive integers $`k_N\to\infty`$. For $`g\ge1`$ write $`g:L=g/\gcd(g,L)`$.

## 1. Keeping the heavy mass

Take arbitrary lists $`|V|\le N`$ without assuming almost coverage. Given $`g`$, take admissible $`L_N`$ and put

```math
s=p_N(V\cap(g:L_N)\mathbb Z),\qquad
\beta=2|V\setminus g\mathbb Z|/N.
```

Then

```math
p_N(V)\ge s\min(1-\beta,e^{-\beta/s})-o(1), \tag{1}
```

using zero at $`s=0`$. We give the additional details since the same bookkeeping also controls the amount of mass at heavy centers.

Pass through §§1–6 of the single divisor proof using $`L_N`$ in place of $`i!`$, without the assumptions on $`p_N(V)`$ or $`\epsilon`$. For fixed $`J\ge2`$ take $`C=J`$, and choose $`\lambda=2^{-j}`$ with $`J\le j<2J`$ as below. Choose $`\sigma>0`$ so that $`3J 2^{2J}\sigma\le1/J`$. The good short rough group is now specified independently of the choice of $`j`$. We can choose $`j`$ with

```math
\int\lambda\,\#\{z:c_z(x)>\lambda\}\,dx\le4/J,
```

since the sum of all dyadic thresholds below $`c_z`$ is at most $`2c_z`$ and $`\int\Lambda\le2`$.

Write $`H(x)`$ for the sum of $`c_z(x)`$ at heavy centers in this group, and $`h=\int H`$. Then $`0\le h\le\beta`$ and the integral of $`Q_\lambda`$ for the group is at most its mass minus $`h`$ plus $`4/J`$. Hence the argument of §§5–6, retaining this improvement in (7), bounds the probability of $`A`$ and some outsider hit by

```math
(\beta-h)\Pr(A)+o(1). \tag{2}
```

Here and below $`J`$ may tend to infinity sufficiently slowly. Indeed for fixed $`J`$ the excess is $`O(1/J+2^{-J/4})+o_J(1)`$ by the choice of $`\sigma`$, so diagonal selection suffices. The same bound applies to any subset of $`A`$, since the conditional upper bounds on individual congruences remain valid **with the original weights** $`\Pr(A\mid u)`$. If restricting $`A`$ further just by a condition on $`x`$, one can replace $`A`$ throughout (2) by the restricted event, since every new $`u`$ determines $`x`$.

With $`R\le(1-1/J)^{-1}`$, each heavy test conditional on previous avoidances costs at most $`R/d`$ by §3, with $`d\ge P\to\infty`$. Thus for $`\Lambda\le J`$ the conditional probability of avoiding them all is at least $`\exp(-(1+o(1))H(x))`$. The complement of $`\Lambda\le J`$ has measure $`o(1)`$, and $`\int H\le2`$. We obtain

```math
\Pr(A)\ge \int_F e^{-H(x)}\,dx-o(1)
  \ge p\,e^{-h/p}-o(1),\qquad p=|F|\ge s,
```

by Jensen, with the same convention at zero. Combining with (2) gives

```math
p_N(V)\ge(1-\beta+h)\Pr(A)-o(1). \tag{3}
```

In (2) and (3) one may replace $`\beta`$ by the actual mass of the surviving outsiders after the cut and deletions, since this is the sum of the group masses. In particular if $`p_N(V)\to0`$ and $`s`$ stays bounded below by a positive constant, then $`h\le\beta-1+o(1)`$, even for $`\beta>1`$.

For (1) it suffices to consider $`\beta<1`$ and $`s>0`$. Use $`p\ge s`$ in the lower bound for $`\Pr(A)`$ by monotonicity. The logarithm of $`(1-\beta+h)e^{-h/s}`$ is concave in $`h`$ on $`[0,\beta]`$, so its minimum is attained at an endpoint. This gives (1).

**Adding a height cutoff.** Suppose $`W\subset V`$ consists of multiples of $`g`$ at most $`B`$. In (1) one may instead take

```math
s=p_N(\{v\in V:v\le R_N B,\ (g:L_N)\mid v\}),\qquad
\beta=2|V\setminus W|/N
```

for arbitrary $`R_N\to\infty`$. Indeed [the speed cutoff proof](../fixed-height/scales.md) gives a sublist $`V_0`$ containing $`W`$ below the indicated cutoff, with

```math
p_N(V)\ge (1-\beta_f)p_N(V_0)-o(1),
  \qquad \beta_f=2|V\setminus V_0|/N.
```

Keep the slow list of that proof. Its discarded band costs $`o(1)`$, and the remaining fast intervals cover at most a $`\beta_f`$ fraction of the slow avoidance set up to $`o(1)`$. Apply (1) on $`V_0`$ with outside mass at most $`\beta-\beta_f`$. Again it suffices to consider $`\beta<1,\ s>0`$. Each bound in the minimum increases with $`s`$ after multiplication by $`s`$. Also

```math
(1-\beta_f)(1-\beta+\beta_f)\ge1-\beta,
```

and $`(1-\beta_f)e^{-(\beta-\beta_f)/s}`$ is log-concave in $`\beta_f`$ so is at least the minimum of its endpoint values. This proves the claim.

## 2. Arbitrarily many divisors

Now suppose $`p_N(V)\to0`$. Fix $`\epsilon>0`$, and let $`\mathcal G`$ be any family of positive integers each with at most $`(1/2-\epsilon)N`$ nonmultiples in $`V`$. Put $`Q=\operatorname{lcm}\mathcal G`$, taking $`Q=1`$ for the empty family. This is finite for large $`N`$, by $`|V|\ge (1/2-o(1))N`$. If also at most $`(1/2-\epsilon)N`$ speeds exceed $`B`$, then

```math
p_N(\{v\in V:v\le R_N B,\ (Q:L_N)\mid v\})\to0. \tag{4}
```

To prove this, first restrict to $`v\le R_N B`$ by the speed cutoff above. This preserves almost coverage, and the outside counts in the hypothesis on $`\mathcal G`$ can only decrease. Choose $`k=k_N\to\infty`$ so slowly that $`(k!)^k\mid L_N`$. Set $`E=k!`$. The single divisor result permits any one cut with loss $`E`$ and outside count below $`(1/2-\epsilon')N`$ for any fixed $`\epsilon'>0`$. The same is true of any bounded number of successive such cuts, by padding with identity steps. We give the details of the [prime ordering argument](../fixed-height/simultaneous.md) with this choice of $`E`$.

Write $`Q_j=Q:E^j`$. First for each prime $`p\mid Q`$ consider the condition of being divisible by $`p^{\nu_p(Q_1)}`$. Whenever more than $`2N/9`$ current speeds fail one such condition, cut with $`g=p^{\nu_p(Q)}`$. This is permitted since some member of $`\mathcal G`$ is divisible by $`g`$. Every such cut removes more than $`2N/9`$ rows. Now every single-prime condition at any level $`j\ge1`$ fails on at most $`2N/9`$ current speeds.

For any ordering of the primes of $`Q`$ and a speed $`v`$, consider the first prime for which $`\nu_p(v)<\nu_p(Q_j)`$, including a value for no such prime. Its identity can change when going from $`j`$ to $`j+1`$ only by losing a prime $`p\le k`$. For each such $`p`$ the first level at which its condition holds is

```math
l_p=\left\lceil\frac{(\nu_p(Q)-\nu_p(v))_+}{\nu_p(E)}\right\rceil.
```

A change losing $`p`$ requires $`l_p`$ to be strictly larger than those of all preceding primes up to $`k`$. For a uniform random order the expected number of such strict records is at most $`1+\log k`$, since each prefix of size $`a`$ in the restricted order has probability at most $`1/a`$ of ending in a unique maximum. Average also over $`1\le j<k`$. There is an order and a $`j`$ for which the first failed prime changes on $`o(N)`$ original speeds. Thus in **every** prefix and on **every** sublist the number of failures of the prefix conditions at level $`j`$ differs from the number at level $`j+1`$ by at most $`o(N)`$.

If more than $`2N/9`$ current speeds fail at level $`j`$, take the first prefix exceeding this count. At most $`4N/9`$ fail in it. Cut with $`g`$ the part of $`Q_j`$ supported on that prefix. This removes at least $`2N/9-o(N)`$ speeds, by agreement between levels. Repeat until at most $`2N/9`$ current speeds fail at level $`j`$, and cut once with $`Q_j`$. The number of operations is bounded. The resulting list almost covers and consists of multiples of $`Q_{j+1}`$, hence of $`Q:L_N`$. This proves (4).

## 3. Bounded ratios at fixed quantiles

Let $`m=\lfloor .51N\rfloor+1`$. By [the common-start measure bound](../torus-lines/README.md#the-direction-that-almost-covers), for sufficiently large $`N`$, every list with $`p_N`$ sufficiently small has at least $`m`$ speeds. Put $`B_*`$ equal to the $`m`$-th smallest speed and let $`g_*`$ be the largest integer dividing at least $`m`$ speeds. Fix $`0<\epsilon\le .01`$. Take

```math
b=|V|-\lfloor(1/2-\epsilon)N\rfloor,\qquad
B_{\min}=\text{the }b\text{-th smallest speed},
```

and let $`Q`$ be the lcm of **all** integers dividing at least $`b`$ speeds. Then $`1\le b\le m`$ and $`g_*\mid Q`$. There are constants $`C_\epsilon,\eta_\epsilon>0`$ such that, for all sufficiently large $`N`$, when $`p_N(V)\le\eta_\epsilon`$,

```math
\boxed{\displaystyle \frac{B_*}{B_{\min}}\le C_\epsilon,\qquad
  \frac Q{g_*}\le C_\epsilon.} \tag{5}
```

Indeed a failure would give a sequence $`N\to\infty`$ with $`p_N(V)\to0`$ and the larger ratio tending to infinity. Choose integers $`k_N\to\infty`$ so slowly that $`k_N!`$ is smaller than that larger ratio. Use $`R_N=L_N=k_N!`$ and $`B=B_{\min}`$ in (4). The output almost covers so eventually has at least $`m`$ speeds. Consequently $`B_*\le R_N B_{\min}`$ and $`Q:L_N\le g_*`$, bounding **both** ratios by $`k_N!`$. This is impossible.

In particular every such divisor divides $`g_*\lfloor C_\epsilon\rfloor!`$. Also if $`V`$ is an almost cover and $`B_*/g_*\le A_N`$, then for every $`W_N\to\infty`$ there are sublists still almost covering of normalized height at most $`W_N A_N`$. In (4) use $`R_N=L_N=k_N!`$ with $`(k_N!)^2\le W_N`$, $`B=B_*`$ and $`\mathcal G=\{g_*\}`$. The same normalized height conclusion holds with $`B_*/g_*`$ replaced by $`B/g`$ whenever the two separate outside counts for $`B,g`$ are at most $`(1/2-\epsilon)N`$. The exceptional speeds in those two counts need not coincide.
