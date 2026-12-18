# What prime connectivity and pair heights leave open

[Main results and proof index](README.md)

This example distinguishes the [clique condition](groups.md#3-a-clique-in-the-denominator-graph) and a pairwise height bound from the conclusions that use almost coverage. Compare [the common grid from returns](../return-pairs/README.md) and [a positive proportion on a longer grid](../positive-grid/README.md).

**Proposition.** Fix $`B>1`$ and $`0<c<1`$. For infinitely many $`N`$ there is a list of $`N`$ distinct positive integers of polynomial height and a squarefree $`G`$ with the following properties, for a fixed $`\eta>0`$ depending on $`B,c`$.

* Every pair has $`\max(v,w)/\gcd(v,w)\le N^{B-\eta}`$, but any grid $`g[1,N^{B+\eta}]`$ contains $`o(N)`$ speeds, uniformly in the positive integer $`g`$.
* All $`\alpha_v=1-o(1)`$. For every prime dividing $`G`$ at least $`cN`$ speeds fail divisibility, and the denominator graph for $`G`$ is complete. Even the reciprocal sum over **all** nontrivial divisors of $`G`$ tends to zero.
* We can arrange that the ordinary hit count converges in law to a Poisson variable of mean two. In particular $`p_N(V)\to e^{-2}`$.

Thus even a bound at $`B=2.702`$ on **every** pair, together with these prime incidences, does not give a positive proportion on a grid of that exponent by itself.

## 1. Incidences

Take a fixed prime $`r\ge3`$ so large that $`1-1/r>c`$. Use the one-dimensional subspaces of $`\mathbb F_r^m`$ as points, and kernels of nonzero linear forms, up to scalar, as hyperplanes. For

```math
k=(r^m-1)/(r-1)
```

there are $`k`$ of each. A hyperplane has $`(r^{m-1}-1)/(r-1)=k/r+O(1)`$ points and two distinct hyperplanes intersect in $`k/r^2+O(1)`$ points. The same counts hold after interchanging the two types, by duality or by counting the forms vanishing on a point or pair.

Write $`a=(1+B)/2>1`$. Choose $`b>0`$ with

```math
B-a<b<\frac{B-a}{1-1/r}.
```

Take $`N`$ a multiple of $`k`$ with $`\log N\sim 2k\log k/(rb)`$ as $`m\to\infty`$. Assign distinct primes $`p_x\in[k^2,2k^2]`$ to the points, using the prime number theorem. Put

```math
G=\prod_x p_x=N^{rb+o(1)},\qquad
A_H=\prod_{x\in H}p_x=N^{b+o(1)}.
```

For each hyperplane $`H`$ take $`N/k`$ speeds $`v=A_H u_v`$ with globally distinct primes $`u_v\in[N^a,2N^a]`$. A lost center at $`v`$ requires its numerator to be divisible by $`u_v`$ since no other speed has that prime. This proves the assertion on $`\alpha_v`$. Each point is omitted by a fraction $`1-1/r+o(1)`$ of the hyperplanes, and any two hyperplanes omit a common point. Also

```math
\sum_{d\mid G,\ d>1}d^{-1}
  =\prod_x(1+1/p_x)-1\ll1/k.
```

The speed exponent is $`a+b>B`$. Every pair shares a divisor of exponent at least $`b/r+o(1)`$, so its reduced height exponent is at most $`a+b(1-1/r)+o(1)<B`$. Fix $`\eta>0`$ smaller than both strict margins.

If a positive fraction $`\epsilon`$ of speeds were multiples of some $`g`$, their hyperplanes would number at least $`\epsilon k`$. Their defining forms span dimension at least $`m-O_\epsilon(1)`$, by the count of projective points in a space of that dimension. Their common kernel therefore has $`O_\epsilon(1)`$ points. No private prime divides the whole sublist, so $`g\le(2k^2)^{O_\epsilon(1)}=N^{o(1)}`$. All the quotients exceed $`N^{B+\eta}`$ for large $`N`$, proving the grid assertion.

## 2. Avoidance

Give each speed a disjoint pool of $`\lfloor\log N\rfloor`$ candidate primes $`u_v`$ in the indicated interval, possible since $`a>1`$. Choose independently and uniformly from these pools. For fixed $`t`$ let $`b_v(t)`$ be the probability of a hit. Then

```math
\int\sum_v b_v(t)\,dt=2,\qquad
\int\sum_v b_v(t)^2\,dt\ll 1/\log N+1/N.
```

Indeed the diagonal terms from two choices at the same speed contribute $`2/\lfloor\log N\rfloor`$ after summing. For distinct primes $`u,u'`$ in a pool write $`x=A_H t`$. Conditional on $`ux`$ modulo one, $`u'x`$ is uniform on a shifted grid of mesh $`1/u`$, so the pair has hit probability at most $`(2/N)(2/N+1/u)`$.

For distinct labels, the two speeds for any choices from their pools have reduced pair coordinates both at least $`N^a`$ by the private primes. The same conditioning gives joint hit probability $`4/N^2+O(N^{-1-a})`$ for this pair. Thus

```math
\int\left(\sum_v b_v-2\right)^2=o(1)
```

by expanding, using the preceding diagonal calculation and $`a>1`$.

Given $`t`$, the count is a sum of independent Bernoulli variables. Its law is within $`O(\sum_v b_v^2)`$ in total variation of a Poisson law of mean $`\sum_v b_v`$, by comparing one summand at a time with a Poisson variable of the same mean. The one-variable error is $`O(b_v^2)`$ by the exponential series. Poisson laws at two different means have total variation distance at most the difference of the means, by adding an independent Poisson variable. Hence after averaging over time and choices the count tends in law to a Poisson variable of mean two.

For each fixed $`j`$ the measure of times with count $`j`$ changes by at most $`4/N`$ when a single choice changes. Consequently its variance over the choices is at most $`16/N`$, by revealing the independent choices successively and summing the squared bounds on the martingale differences. Some deterministic choice has the sum of squared deviations from the expectations for $`0\le j\le\sqrt N`$ at most $`16(\sqrt N+1)/N`$. These choices prove the asserted convergence.
