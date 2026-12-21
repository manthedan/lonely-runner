# Comparing the individual scales

[Main results and proof index](README.md)

In [§2 of the statement](README.md#2-the-remaining-scale) assume everything up to (2), omitting (2). Suppose the second formula of (1) fails for the limiting linear lattice at level one, common interval $`[-1,1]`$ and election within $`V`$. Keep this election throughout all selections in this chapter. The integer period one suffices here. Put

```math
Y=\frac{M}{N\gamma}\to\infty,\qquad
  \frac{v}{\gamma}=\frac{a_v}{d_v}\quad\text{in lowest terms},\qquad
L_v=\log(Yd_v).
```

Thus $`a_v\asymp N e^{L_v}`$, with constants depending on $`C`$. The main point of this chapter is to retain a failure with

```math
H\le Yd_v\le H^D \tag{1}
```

for some $`H\to\infty`$ and a fixed $`D\ge1`$. Initially the $`L_v`$ may have unbounded ratios.

## 1. Discrepancy and prime sums

For $`U,T\subset V`$ write $`\mathcal C(U,T)`$ for the integral against a fixed centered compact test of the linear lattice of the ordered winning pair count on $`U,T`$ with common interval $`[-1,1]`$. Here the test has its Haar mean subtracted and has norm at most one after scaling. Choose a real such test with $`|\mathcal C(V,V)|\ge c>0`$ on a subsequence. This is possible by [the unconditional pair formula](../conditional-pairs/moments.md#2-the-one-line-estimate), [uniform integrability](../cluster-pairs/README.md#1-the-theorems) and the failure in the limit. By the [distinct-center bound](../progressions/coincidence.md),

```math
|\mathcal C(U,T)|\le4|U||T|/N^2. \tag{2}
```

In particular deleting $`o(N)`$ labels costs $`o(1)`$.

Write $`\sigma(n)=\sum_{p\mid n}\log p/(p-1)`$, and use subscripts to restrict this sum. Letters $`p`$ in sums and products denote primes. For uniform $`n`$ in any initial interval of positive integers and $`L`$ sufficiently large,

```math
\mathbb E\exp\big(L\sigma_{p>L^2}(n)\big)\ll1. \tag{3}
```

Indeed the joint probability for divisibility by any set of primes is bounded by the product of their reciprocals. Expand the exponential as a product of $`1`$ plus nonnegative multiples of prime indicators. The logarithm of the resulting bound is

```math
\le\sum_{p>L^2}\frac{\exp(L\log p/(p-1))-1}{p}
  \ll L\sum_{j>L^2}\frac{\log j}{j^2}\ll1.
```

The complementary prime sum is $`O(\log L)`$ deterministically by the [elementary prime estimates](../grid-pairs/entropy.md#elementary-prime-estimates-and-fourier-decay).

On a bin $`k-1<L_v\le k`$, $`k`$ integral, there are at most $`e^k`$ possible $`d_v`$ and $`a_v\le C N e^k`$. The pair $`a_v,d_v`$ determines the label. By (3) with $`L=k`$, at most $`O_C(Ne^{-2k})`$ labels have $`\sigma_{p>k^2}(a_v)>4`$. Sum the bins starting with $`k\ge\log Y`$. We may thus impose

```math
\sigma(a_v)\ll\log L_v \tag{4}
```

uniformly.

## 2. Flat projections with varying orders

At each fixed real $`q\ge1`$ let $`I_v`$ indicate an elected hit of phase radius $`1/(qN)`$ and let $`J`$ indicate a nonzero point of $`\mathcal L(t)`$ in a fixed ball of radius $`R`$. For $`s\mid\gamma`$ put

```math
c_v=\frac{v}{(s,v)}=a_v\frac{\gamma/s}{(d_v,\gamma/s)},\qquad
r_v=\frac{s}{(s,v)}=\frac{d_v}{(d_v,\gamma/s)},\qquad
F_U=\sum_{v\in U} I_v.
```

Write $`P_s`$ for conditional expectation given $`st\bmod1`$. Suppose on $`U`$, uniformly,

```math
r_v\to\infty,\qquad \sigma(c_v)=o(\log r_v).
```

Then

```math
\|P_sF_U-\mathbb EF_U\|_2=o_q(1), \tag{5}
```

where $`o_q(1)`$ tends to zero as $`N\to\infty`$ at fixed $`q`$.

We give the change to the [projection estimate](../slope-standard/projection.md#1-flatness-from-the-reduced-numerators). For a uniform numerator $`m\bmod v`$, $`\mathbb E\log(m,c_v)\le\sigma(c_v)`$ by summing prime powers. Delete entries with $`(m,c_v)>r_v^{\eta_N}`$ where $`\eta_N\downarrow0`$ slowly. The cost in retained mass is $`o(1)`$ by Markov, and by [the combined estimate (3)](../wide-grids/projection.md#2-the-combined-estimate) their centered projection has norm $`o_q(1)`$, since the weights at each original center sum to at most one. The added cutoff depends only on the numerator gcd with $`v`$.

At a projected center of reduced denominator $`h`$, the remaining entries have $`c_v=h(m,c_v)`$ and $`c_v/r_v=v/s`$. Consequently their smallest and largest orders there satisfy

```math
r_{\max}\le C^2 r_{\min} r_{\max}^{\eta_N}.
```

Thus $`\log(r_{\max}/r_{\min})=o(\log r_{\min})`$ uniformly. By the [lift formula and bound (2)](../wide-grids/projection.md#1-two-bounds-for-the-projected-weights), at each such center the total projected weight is bounded by the probability that one of its orders divides a uniform residue modulo $`s`$. This is $`o(1)`$ uniformly by [the thin divisor window](../projection-cuts/window.md#1-probability-of-a-divisor-in-a-thin-window), since all the orders divide $`s`$. Another application of the combined estimate proves (5).

We also use the [single-power inequalities (4) and (5)](../slope-orders/orders.md#1-a-projection-and-a-new-election). For $`\delta=|U|/N`$ and $`r_v>1`$ on $`U`$ they give

```math
\mathbb E\left[J\sum_{v\in U}\sum_{w\in V:\ s\mid w} I_vI_w\right]
  \ll_{R,d}\delta(q^{-3}+o_q(1))+\|P_s F_U-\mathbb E F_U\|_2. \tag{6}
```

If a specified integer $`r`$ divides every $`r_v`$ on $`U`$, the last term is

```math
\ll(\delta/r)^{1/2}+\delta^{3/4}r^{-1/4}. \tag{7}
```

These estimates are uniform over all choices at each fixed $`q`$. In particular (6) uses the enlarged election on the multiples of $`s`$.

## 3. Widely separated ranges

We claim that for any two groups $`U,T\subset V`$,

```math
\frac{\min_{v\in U} L_v}{\max_{w\in T} L_w}\to\infty
  \quad\Longrightarrow\quad
\mathcal C(U,T)=o(1). \tag{8}
```

Take the groups nonempty. Put $`\log W=\max_{w\in T}L_w`$, so $`W\ge Y`$. Then $`\log d_v=(1-o(1))L_v`$ uniformly on $`U`$. By [the prime argument for a rectangle](../slope-orders/README.md#2-a-bound-for-one-linear-factor) it suffices to show

```math
\limsup_{q\to\infty}\limsup_N
q^2\mathbb E\left[J\sum_{v\in U,w\in T} I_v I_w\right]=0
\tag{9}
```

for each fixed $`R`$. A ball can be enlarged by a fixed factor to include the product window there. The groups are disjoint eventually.

Fix $`0<\theta<1`$. First consider the labels $`v\in U`$ with at least $`L_v/3`$ of $`\log d_v`$ on primes $`p>W^\theta`$. Choose $`s\mid\gamma`$ at random as follows. Include all of the $`p`$-part of $`\gamma`$ at primes $`p>W`$. For $`W^\theta<p\le W`$ and $`1\le a\le\nu_p(\gamma)`$, include $`p^{\nu_p(\gamma)-a+1}`$ independently with probability $`1-\exp(-\log p/\log W)`$. Take the least common multiple of the included numbers, or one for the empty set. At primes through $`W^\theta`$ include nothing.

For any $`w\in T`$ the event $`s\mid w`$ has probability at least $`e^{-1}`$, since $`d_w\le W`$ and this event requires just the omissions at $`a\le\nu_p(d_w)`$. Conditional on this event, count the included tests with $`a\le\nu_p(d_v)`$, giving each weight $`\log p`$, and add all of $`\log d_v`$ above $`W`$. The sum is at most $`\log r_v`$. Indeed at a given prime the earliest included test among these forces at least as many powers in $`r_v`$ as their number. The omitted tests forced by $`w`$ have total weight at most $`\log W`$. Thus the conditional expected sum is at least $`(1-e^{-\theta})(L_v/3-\log W)`$ and its variance is at most $`L_v\log W`$ by independence. In particular with probability $`1-o(1)`$ for each fixed $`\theta`$ under that condition,

```math
\log r_v\ge(1-e^{-\theta})L_v/6.
```

For each realization take the first labels satisfying this bound. On them $`\sigma(c_v)\le\sigma(a_v)+O(\log W)=o(\log r_v)`$ by (4), since $`s`$ contains the full large prime parts above $`W`$. Apply (5) and (6) on this set and average over $`s`$. By nonnegativity and the probability bound, these pairs cost $`O_{R,d}(q^{-3})`$ in upper limit in $`N`$ before multiplication by $`q^2`$, with constant independent of $`\theta`$.

For the other first labels use $`p\le W^\theta`$ and $`1\le a\le\nu_p(\gamma)`$, with

```math
t_a=a-\lfloor a/4\rfloor,\qquad
s_{p,a}=p^{\nu_p(\gamma)-t_a+1},\qquad
r_{p,a}=p^{1+\lfloor a/4\rfloor}.
```

When $`p^a\mid d_v`$ one has $`r_{p,a}\mid r_v`$ at $`s=s_{p,a}`$. A partner $`w`$ is a multiple of $`s`$ exactly when $`\nu_p(d_w)<t_a`$. Give each such test weight $`\log p/L_v`$ at the first label. The sum of these weights counting a given pair is at least $`1/3`$ eventually. In fact the available first-label powers have weight at least $`1/2`$ and those forbidden by $`w`$ have weight at most $`4\log d_w/(3L_v)=o(1)`$.

To sum (6)–(7) with these weights, integrate over $`0<x\le\log p/\log W`$ using the first labels in this case with $`p^a\mid d_v`$ and $`x\le\log p/L_v`$. For the resulting normalized cardinalities $`\delta`$ we have

```math
\sum_{p,a}\int\delta\,dx\le1,\qquad
\sum_{p,a}\int\frac{dx}{r_{p,a}}\ll\theta+1/\log W.
```

The first bound sums the weights within $`d_v`$, and the second uses $`\sum_{p\le z}(\log p)/p\ll\log(2z)`$, summing the powers geometrically at each prime. Thus Hölder in (7) and the first estimate in (6) give an upper limit in $`N`$ for the unscaled expectation of these pairs of

```math
O_{R,d}(q^{-3}+\theta^{1/2}+\theta^{1/4}).
```

Let $`\theta\downarrow0`$ at fixed $`q`$, then $`q\to\infty`$. This proves (9) and hence (8).

## 4. One comparable group

Sort the list by $`L_v`$ and divide into $`J_0`$ consecutive blocks of nearly equal cardinalities, with $`J_0`$ a sufficiently large fixed integer. By (2) the list has size bounded below by a positive multiple of $`N`$. On a subsequence all ratios between block endpoints have limits in $`[0,\infty]`$. Call a block wide if the ratio of its largest to smallest $`L_v`$ tends to infinity.

A pair of blocks with a wide block strictly between them has discrepancy $`o(1)`$ by (8). Among the remaining block pairs those with at least one wide member number $`O(J_0)`$. Indeed a narrow block can be paired only with its nearest wide block on each side if the other block is wide, and two wide blocks must be equal or neighbors among the wide blocks. By (2) the total absolute cost of these pairs is $`O(1/J_0)`$. Other pairs for which the lower endpoint of the later block divided by the upper endpoint of the earlier one tends to infinity again have discrepancy $`o(1)`$.

Choosing $`J_0`$ large compared with $`1/c`$, there must therefore be two blocks, possibly the same, with discrepancy bounded away from zero and with bounded ratio of largest to smallest $`L_v`$ on their union. For distinct blocks $`\mathcal C(U,T)`$ is half the difference between $`\mathcal C(U\cup T,U\cup T)`$ and the sum of their self terms by symmetry. Choose the union or a block with absolute self discrepancy bounded below. Taking $`H`$ equal to the smallest $`e^{L_v}`$ on it proves (1).
