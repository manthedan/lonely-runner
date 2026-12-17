# Divisors in short exponent intervals

[Main results and proof index](README.md)

Here is a uniform divisor estimate useful with the pair bound in [The raw surplus](central.md). Exponents use logarithms to base $`N`$. Only the elementary upper bound $`\pi(X)\ll X/\log X`$ and the usual Mertens estimate for the sum of reciprocal primes are needed.

**Lemma.** Fix $`0<\delta<C`$. Take $`N^\delta\le R\le N^C`$ and any interval $`I\subset[\delta,C]`$ of length $`o(1)`$. Among integers $`1\le d\le R`$ the proportion admitting a divisor $`s`$ with

```math
\log_N s\in I,\qquad d/s\ge N^\delta
```

is $`o(1)`$, uniformly over $`R`$ and the interval location.

**Proof.** Take $`d`$ uniformly up to $`\lfloor R\rfloor`$. For $`0<r<\delta`$ write

```math
U_r(d)=\sum_{p\le N^r} v_p(d)\log_N p,\qquad
V_r(d)=\sum_{N^r<p\le R}\mathbf1_{p\mid d}.
```

The expected value of $`U_r`$ is $`O(r)+o(1)`$ by summing $`\log_N p/(p-1)`$, using the elementary prime upper bound. For $`V_r`$ put $`M_r=\sum_{N^r<p\le R}1/p`$. Then $`\mathbb E V_r=M_r+O(1/\log R)`$ and $`\mathbb E(V_r)_2\le M_r^2`$ by the bound $`1/(pq)`$ for pairwise divisibility. Thus

```math
\operatorname{Var}(V_r)\le M_r+O((1+M_r)/\log R),\qquad
M_r\le\log(1/r)+O_C(1).
```

Fix small $`\eta<\delta`$ and then $`r<\eta`$ sufficiently small, both fixed as $`N\to\infty`$. Apart from probability

```math
O_C\left(\eta/\delta+r^{1/10}+1/\log(1/r)\right)+o(1)
```

we may assume

```math
U_\eta<\delta,\qquad U_r\le r^{9/10},\qquad V_r\le(11/10)\log(1/r),
```

and that no prime $`>N^r`$ divides $`d`$ twice. This uses Markov, Chebyshev, and $`\sum_{n>N^r}n^{-2}=o(1)`$.

For a witnessing divisor $`s`$ there is a prime $`p>N^\eta`$ dividing $`s`$ and a distinct prime $`q>N^\eta`$ dividing $`d/s`$. Write $`d=pqL`$. The part of $`s/p`$ on primes above $`N^r`$ is a divisor $`b`$ of $`L`$ with all prime factors above this bound. For each $`L`$ arising here the number of such $`b`$ is at most

```math
2^{(11/10)\log(1/r)}\le r^{-4/5}.
```

For each $`b`$ we must have $`\log_N p\in I-\log_N b+[-r^{9/10},0]`$. For large $`N`$ the interval has length at most $`2r^{9/10}`$. Uniformly in its location the sum of reciprocals of primes therein with $`N^\eta<p\le N^C`$ is $`O(r^{9/10}/\eta)+o(1)`$ by partial summation from the prime upper bound. There are at most $`O(R/(Lp\eta\log N))`$ choices of $`q>N^\eta`$ per $`L,p`$.

Sum over $`b,p,L`$, restricting $`L`$ to integers with the stated bound on admissible $`b`$. Since $`\sum_{L\le R}1/L=O_C(\log N)`$, the resulting proportion is $`O_C(r^{1/10}/\eta^2)+o(1)`$. Take $`N\to\infty`$, then $`r\downarrow0`$ and then $`\eta\downarrow0`$. This proves the lemma.

## A gap in each of two exponents

Work with the central triples and notation of [The raw surplus](central.md). The [modular path proposition](modular.md) allows us to delete $`o(N^2)`$ weight so that uniformly

```math
D\le N^{2+o(1)}h. \tag{1}
```

Indeed take its parameter $`\xi`$ to zero slowly. We will improve the exponent in (1) at a cost of a small fixed fraction of $`N^2`$. We may now work with $`D\le N^{3+o(1)}`$, independently of the initial polynomial height bound.

Fix one of the two pair positions containing the distinguished first label, say $`x,y`$. Write $`R=H(x,y)/N`$, $`u=\gcd(x,y)/G`$ and $`p=|c|/u`$. At every contributing individual hit we have

```math
1\le d=|k|p\le2R,\qquad
p\le h,\qquad |k|\le2D/(Nh).
```

For each fixed speed pair the total weight of its hits with $`d<R N^{-\theta}`$ is at most $`N^{-\theta}/2`$, by the last part of [The raw surplus §3](central.md#3-subtracting-the-baseline-once). Delete these hits with $`\theta\to0`$ sufficiently slowly that $`N^{-\theta}\to0`$, for both pair positions. This costs $`o(N^2)`$ and decreases triple weights if necessary. Since $`H(x,y)\le D\le N^{o(1)}H(x,y)`$, on all remaining central hits

```math
p=h N^{o(1)},\qquad |k|=\frac{D}{Nh}N^{o(1)}. \tag{2}
```

These estimates hold in both directions on the logarithmic scale. For the lower bounds use $`d\ge R N^{-\theta}`$ and the respective upper bounds on the complementary factors. In particular $`|c|\ge h N^{-o(1)}`$.

Put

```math
\alpha=\log_N h,\qquad \lambda=\log_N(D/(Nh)).
```

For each of the two pair positions and for each fixed $`\delta>0`$, assign to every pair of speeds a bounded number of intervals of lengths uniformly $`o(1)`$, with arbitrary locations depending on that pair. Among hits with $`\min(\alpha,\lambda)\ge\delta`$, the total weight with **either** $`\alpha`$ **or** $`\lambda`$ in the assigned intervals is $`o(N^2)`$. In fact apply the lemma with lower exponent $`\delta/2`$, upper exponent $`4`$ and upper limit $`2R`$. The witnessing divisor is $`p`$ or $`|k|`$ respectively, by (2), using intervals enlarged by a uniform $`o(1)`$ and intersected with $`[\delta/2,4]`$. At each pair a set of $`o(R)`$ possible $`d`$ costs only $`o(1)`$ weight by the hit bound. Sum over at most $`N^2`$ pairs. This use of a **constant** pair cap matters, since the lemma gives no power saving.

We extract two uniform consequences. Let $`c_0`$ be the absolute lower bound constant from [The raw surplus](central.md). First $`\alpha\le1+o(1)`$ and $`\lambda\le1+o(1)`$ by (1). Hence for a sufficiently small **absolute** $`\eta_*>0`$ the weight where

```math
D>N^{3-\eta_*}
```

is at most $`c_0 N^2/8`$ eventually. Indeed both exponents would have to be at least $`1-\eta_*-o(1)`$ since $`\log_N D=1+\alpha+\lambda`$. Apply the lemma with lower exponent $`1/2`$ and upper exponent $`4`$ in intervals about one. The uniform assertion for intervals of length $`o(1)`$ gives an arbitrarily small limiting upper bound for all sufficiently small fixed widths, by contradiction along a sequence of shrinking widths. All subpower errors in (2) need only tend to zero for the given sequence.

Second $`\alpha\ge\kappa/2-o(1)`$. With lower exponent $`\kappa/4`$ in the lemma we therefore obtain a fixed $`\eta(\kappa)>0`$ such that

```math
D>N^{2-\eta(\kappa)}h
```

carries at most $`c_0 N^2/8`$ weight eventually. This time use $`\lambda>1-\eta(\kappa)`$. Shrink both savings to be less than $`1/4`$ if necessary.

The triples outside the central class already satisfy both upper bounds for large $`N`$, since $`D\le N^2\log N`$ and $`h>N/4`$. Together with the $`o(N^2)`$ deletions this leaves at least $`c_0 N^2/2`$ weight. We have proved both savings on one and the same family.
