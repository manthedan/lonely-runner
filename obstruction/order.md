# Ordering the speeds by changes in normalized height

[Main results and proof index](README.md)

Use the hypotheses of [Theorem 1](README.md#1-results). Start with any $`T_0\subseteq V`$ of size $`>.51N`$ and add the remaining speeds one at a time. At each step write

```math
T=\text{current list},\quad R=V\setminus T,\quad r=|R|,\quad
g=\gcd T,\quad B=\max T.
```

For $`w\in R`$ put

```math
d_w=\frac{g}{\gcd(g,w)},\qquad q(w)=d_w\max(1,w/B).
```

The first number is the denominator of $`w/g`$ in lowest terms. The second is the factor by which adjoining $`w`$ multiplies the normalized height $`B/g`$.

**Proposition.** One can order the additions so that, with $`q_i=q(w_i)`$ evaluated just before adjoining the $`i`$th speed,

```math
q_i\le2\cdot10^4N,\qquad \sum_i q_i\ll N\log N. \tag{1}
```

The first step gives a bound on two parameters of the same speed. We use this separately in [the return argument](angles.md). For the sum bound we refine how the speed is chosen.

## 1. One step

Whenever $`r>0`$ we have

```math
\sum_{w\in R}
\min\left(\frac1{d_w},\frac{2NB}{r d_w w}\right)
  \ge 1-\frac{2r}N. \tag{2}
```

Indeed, $`|T|=N-1-r`$, so the smaller-size hypothesis gives a time $`t_0`$ with $`\|vt_0\|\ge 1/(N-r)\ge1/N+r/N^2`$ for all $`v\in T`$. Set $`h=r/(2N^2)`$ and take

```math
t=t_0+J/g+x,
```

where $`J`$ is uniform modulo $`g`$ and $`x`$ is independent uniform in $`[-h/B,h/B]`$. The labels of $`T`$ still pass strictly at radius $`1/N`$, so some label in $`R`$ hits with certainty. Here a hit at speed $`w`$ means $`\|wt\|\le1/N`$.

At fixed $`x`$ each $`w`$ hits with probability at most $`2/N+1/d_w`$, using its uniform grid. As a function of $`w x`$, that probability has period $`1/d_w`$ and integral $`2/(Nd_w)`$ on one period. Average over the interval of length $`2wh/B`$. Full periods cost the mean $`2/N`$ and the last incomplete period has integral at most $`2/(Nd_w)`$. Hence the probability is also at most

```math
2/N+B/(N d_w w h).
```

The union bound proves (2). Since $`1-2r/N>.02`$, some $`w`$ has

```math
d_w\le50r,\qquad d_w w/B\le100N. \tag{3}
```

Both bounds concern the same label.

## 2. Choosing a speed

Put $`D=10^4 N`$, $`\alpha=10^{-3}`$, $`\tau=1/200`$. Let $`L`$ be the first positive integer with $`L!>D`$, so $`L\ll\log N/\log\log N`$ by using the largest half of the factors of $`(L-1)!`$. No product of $`L`$ distinct primes is at most $`D`$.

Call a speed in $`R`$ small if $`d_w\le D`$, and slow if $`w\le2B`$. Call $`w`$ large if $`d_w>D`$, and fast if $`w>2B`$. At least one of the following applies.

1. Some small slow speed has $`d_w=1`$.
2. Some prime $`p`$ satisfies

```math
\sum_{\substack{w\ {\mathrm{small,\ slow}}\\p\mid d_w}}
(2/N+1/d_w)>\alpha/L. \tag{4}
```

3. The small fast speeds satisfy

```math
\frac{2N}{r}\sum_{w\ {\mathrm{small,\ fast}}}\frac1{q(w)}
  >\tau. \tag{5}
```

Suppose all three fail. Use the time $`t=t_0+J/g+x`$ of §1. By the periodic averaging calculation there, choose $`x`$ so that over uniform $`J\bmod g`$ the sum of hit probabilities of small fast speeds is at most $`2/N`$ times their number plus $`\tau`$. All speeds of $`T`$ are safe. We will condition on avoidance of the small slow speeds. This uses the elementary conditioning argument of [the speed cutoff, §5](../speed-cutoff/README.md#5-simultaneous-lifting).

The coordinates of $`J`$ at the prime powers of $`g`$ are independent. A hit by a small slow $`w`$ has probability at most $`a_w=2/N+1/d_w`$ and depends only on the primes dividing $`d_w`$. Each $`a_w\le\alpha/L`$, since $`d_w>1`$ and (4) fails. For any family of the small slow events their simultaneous avoidance has positive probability, and after conditioning on it any remaining such event has probability at most $`2a_w`$.

Indeed induct on the number of avoidances. Positivity follows by imposing the last one using the preceding bound. For the next event first impose avoidances involving none of its primes. The event stays independent of these. Each remaining avoidance can increase the probability by a factor at most $`(1-2a_v)^{-1}`$ by induction, since fewer avoidances have been imposed. Their product is at most

```math
\exp\left(4\sum_v a_v\right)\le e^{4\alpha}<2
```

as there are at most $`L`$ primes of $`d_w`$. This proves both assertions.

In particular, a small fast event after all these avoidances costs at most $`e^{4\alpha}`$ times its original probability, by the same reasoning. For any large $`w`$ choose at most $`L`$ primes of $`d_w`$ such that the product $`h_*`$ of their full powers in $`d_w`$ exceeds $`D`$. Multiply full prime powers until the product first exceeds $`D`$. Before the last factor there are fewer than $`L`$ distinct primes. After imposing avoidances involving none of these primes, fix all outside coordinates. The increment $`wJ/g`$ is uniform on a translate of the grid of order $`h_*`$ by the Chinese remainder theorem. Its conditional hit probability is at most $`2/N+1/D`$. Average over the outside coordinates. Imposing the remaining avoidances once again costs a factor of at most $`e^{4\alpha}`$.

Summing over all small fast and all large speeds now costs at most

```math
e^{4\alpha}(2r/N+r/D+\tau)<1,
```

since $`r<.49N`$. A time with strict success exists, a contradiction. This proves the alternative.

Use the first applicable case.

* In case 1 choose the indicated speed, of cost $`q_i\le2`$.
* In case 2 choose any prime satisfying (4) and a speed of smallest denominator in that sum. Then $`q_i\le2D`$.
* In case 3 choose a small fast speed of smallest $`q(w)`$. By (5) and the bound $`r`$ on their number we have $`q_i\le2N/\tau`$.

This proves the individual bound in (1). It remains to sum the costs in cases 2 and 3.

## 3. Slow speeds and the prime sums

Index steps by their position in the ordering. Here we consider only case 2. At step $`i`$ let $`p_i`$ be the prime chosen in (4), $`C_i`$ the set in that sum, $`d_{w,i}`$ the current denominator of $`w`$ and $`d_i=\min_{w\in C_i}d_{w,i}`$. For

```math
a=\frac{\alpha}{(2\cdot10^4+1)L}
```

the bound $`2/N+1/d_{w,i}\le(2\cdot10^4+1)/d_{w,i}`$ gives

```math
\sum_{w\in C_i}1/d_{w,i}\ge a.
```

Choose weights

```math
0\le z_{iw}\le d_i/d_{w,i},\qquad
\sum_{w\in C_i} z_{iw}=a d_i. \tag{6}
```

Every time $`w`$ belongs to such a $`C_i`$, its denominator drops by at least a factor $`p_i`$ at this step, or the speed itself is removed. Indeed the new gcd is $`g/d_i`$, so the new denominator is $`d_{w,i}/\gcd(d_{w,i},d_i)`$ if $`w`$ remains. Denominators never increase at the intervening steps.

Set $`L_0=1+\lceil\log_2 D\rceil`$ and $`H=(100L_0)^2`$. Discard the weight $`z_{jw}`$ if there was an earlier step $`i`$ with

```math
w\in C_i,\qquad d_j\le d_i/H,\qquad p_j^2 d_j\le d_i. \tag{7}
```

Fix $`i`$ and a prime $`p`$. At most $`L_0`$ later steps $`j`$ choosing $`p`$ can involve a member of $`C_i`$. In fact all those members had denominators at most $`D`$ at step $`i`$, and each later choice of $`p`$ consumes at least one factor of $`p`$ from the common gcd. After $`L_0`$ choices none of the surviving members of $`C_i`$ has denominator divisible by $`p`$.

Thus by (6) the total weight discarded because of $`i`$ is at most

```math
a d_i L_0\sum_{p\ {\mathrm{prime}}}\frac1{\max(H,p^2)}
  \le \frac{2a d_i L_0}{\sqrt H}\le a d_i/2,
```

by summing over all positive integers and using an integral on the tail. At most half the total is lost, even allowing multiple counts.

Fix a speed $`w`$ occurring in at least one such sum. Choose $`i`$ with $`w\in C_i`$ attaining $`M=\max_{j:w\in C_j}d_j`$. The weights for $`w`$ before $`i`$ sum to at most one, since $`d_{w,i}\ge M`$ and each earlier appearance had at least twice the denominator of the next. From $`i`$ on, while $`d_{w,j}\ge M/H`$, the weights sum to $`O(1+\log H)`$. Indeed while $`d_{w,j}\ge M`$ one can sum $`M/d_{w,j}`$ geometrically, and the range from $`M`$ to $`M/H`$ has $`O(1+\log H)`$ appearances.

For any surviving weight after this range put $`x_j=\log(M/d_{w,j})>\log H`$. Then (7) did not hold with the chosen $`i`$, so

```math
p_j>\sqrt{M/d_j}\ge\sqrt{M/d_{w,j}}=e^{x_j/2}.
```

At the next such appearance the value of $`x`$ is therefore at least $`3x_j/2`$. Since $`x\le\log D`$, there are only $`O(\log\log N)`$ such appearances. Each weight is at most one. Summing first over $`w`$ and restoring the discarded weights gives

```math
\sum_{i\ {\mathrm{in\ case\ 2}}}q_i\le2\sum_i d_i
  \ll N L\log\log N\ll N\log N. \tag{8}
```

## 4. Fast speeds

Number just the case 3 steps by $`t=1,2,\ldots`$, writing $`q_t`$ for the chosen multiplier, $`r_t`$ for the number remaining just before that step, $`A_t`$ for its set of small fast speeds and $`q_t(w)`$ for the multiplier of a speed in $`A_t`$. By the choice of the minimum and (5),

```math
q_t\le\frac{2N}{\tau r_t}
\sum_{w\in A_t}\frac{q_t}{q_t(w)}. \tag{9}
```

Keep the strict upper records of $`2^{t/2}q_t`$, beginning at $`t=1`$. The sum of the $`q_t`$ at each record and up to but excluding the next record is less than four times the record's $`q_t`$, by geometric decay relative to it.

For a fixed $`w`$ and two records $`i<j`$ at which it contributes, $`q_j(w)\le2^{i-j}q_i(w)`$ since the largest retained speed more than doubles at each fast step and the denominator of $`w`$ never increases. By the record property,

```math
\frac{q_j}{q_j(w)}
  >2^{(j-i)/2}\frac{q_i}{q_i(w)}.
```

All these ratios are at most one, so their sum over the records is less than four. Let $`r(w)`$ be the number remaining just before $`w`$ is itself added, in any of the three cases. Each $`r_t`$ in (9) for this $`w`$ is at least $`r(w)`$. Summing (9) over records and then accounting for the intervening terms costs

```math
O\left(N\sum_{w\in V\setminus T_0}\frac1{r(w)}\right)
  = O(N\log N)
```

since the $`r(w)`$ are distinct positive integers at most $`N`$. Together with (8) and the trivial bound in case 1, this proves (1).
