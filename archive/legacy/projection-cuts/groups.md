# Independent prime groups and large cliques

[Main results and proof index](README.md)

Use the [setting of the two theorems](README.md). For a divisor $`G`$, write $`d_v=G/\gcd(G,v)`$. Separate the core $`C`$ of speeds divisible by $`G`$ and partition the others into groups $`V_i`$. Put

```math
D_i=\operatorname{lcm}_{v\in V_i} d_v.
```

Suppose the $`D_i`$ are pairwise coprime. In each group **separately**, elect the smallest speed at each center. Write $`m_i`$ for that group's mean retained count, so $`m_i\le2|V_i|/N`$.

## 1. A product lower bound

Suppose $`\omega=o(1)`$ on $`V\setminus C`$, as defined in [Theorem 1](README.md#1-the-projection-theorem). Then

```math
p_N(V)\ge p_N(C)\prod_i(1-m_i)_+-o(1). \tag{12}
```

The number of groups may grow arbitrarily. The same conclusion holds under the [small height](heights.md) or [least denominator](window.md) hypotheses for concentration on $`V\setminus C`$.

To see this first take a bounded number of groups. Write $`t=(x+j)/G`$ with $`x`$ uniform on $`[0,1)`$ and $`j`$ independently uniform modulo $`G`$. Each ordinary hit indicator at fixed $`x`$ depends on $`j`$ modulo $`d_v`$. An individual elected indicator need not do so. But election preserves the union, so avoidance in group $`i`$ is determined by $`j`$ modulo $`D_i`$. Conditional avoidance factors exactly by the Chinese remainder theorem, with a deterministic factor for the core.

For $`X_i`$ the elected count within $`V_i`$, the conditional probability of that group's avoidance is at least $`(1-\overline X_i(x))_+`$. Each such lower bound differs from $`(1-m_i)_+`$ by $`o(1)`$ in $`L^1`$ by concentration. The error in multiplying is at most the sum of the errors, giving (12). The argument also gives the corresponding lower bound up to $`o(1)`$ for all but $`o(1)`$ of the $`x`$, with the core indicator in place of $`p_N(C)`$.

For arbitrarily many groups fix $`0<\xi<1/2`$. Keep the groups of mean above $`\xi`$ unchanged, and pack the others successively into batches of mean sum between $`\xi`$ and $`2\xi`$, with at most one last smaller batch. There are $`O(1/\xi)`$ groups after merging since $`\sum m_i\le2`$. Elect again within each merged group. Its mean is at most the sum $`s`$ of its constituent means since at each center we keep just the widest available interval. The concentration hypotheses still hold for each merged group. We have

```math
1-s\le\prod_{i\ \mathrm{in\ batch}}(1-m_i)
  \le e^{-s}\le1-s+s^2/2.
```

The total error is at most $`\sum s^2/2\le 2\xi`$. Send $`N\to\infty`$ and then $`\xi\to0`$ to get (12). The same argument bounds the $`L^1`$ norm of the positive part of the deficit in the conditional assertion by $`o(1)`$.

For example with an empty core and three groups of size at most $`(1/3+o(1))N`$, we have $`p_N(V)\ge1/27-o(1)`$. If a set $`E`$ has to be deleted to obtain these hypotheses, subtract the mean elected within $`E`$ on the right, by a union bound. Thus in an almost cover such a deletion needs at least $`N/54-o(N)`$ speeds.

A pointwise assertion for every $`x`$ fails. Take $`G=p`$ a prime tending to infinity with $`p\le N/3`$, put $`M=Np`$, and use $`v_r=Mr+1`$ for $`0\le r<p`$ in one group. All $`d_v=p`$. At $`x=1/M`$, for each $`j`$ choose $`r\equiv-j\bmod p`$. Then

```math
\left\|v_r\frac{x+j}{p}\right\|=1/(Mp),
```

so conditional avoidance is zero.

## 2. Exposing common prime powers

If $`H\mid G`$, first reveal $`x`$ and $`j\bmod H`$, writing $`j=r+Hk`$ with $`0\le r<H`$. Then

```math
t=\frac{y+k}{G/H},\qquad y=(x+r)/H,\qquad
  \frac{G/H}{\gcd(G/H,v)}=\frac{d_v}{\gcd(d_v,H)}.
```

The last identity follows prime by prime. Here $`y`$ is uniform on $`[0,1)`$ and $`k`$ independently uniform modulo $`G/H`$. This allows (12) whenever the new nontrivial denominators give disjoint prime groups and meet the concentration hypotheses. The new deterministic core is precisely the group of multiples of $`G/H`$.

## 3. A clique in the denominator graph

Now suppose $`V`$ almost covers. Use the original election in all of $`V`$ to define $`\alpha_v`$, with **no** recomputation in groups. Suppose

```math
\min_{v\in V}d_v\longrightarrow\infty.
```

Then for the constant in [Theorem 2](README.md#2-simultaneous-restrictions-by-winning-mass), some prime power $`p^e\Vert G`$ satisfies

```math
\sum_{v\in V:\,p^e\nmid v}\alpha_v
  >(1/2+\delta/2)N. \tag{13}
```

Indeed otherwise apply Theorem 2 to all these prime powers with $`B=\max V`$. Choose admissible $`L_N<\min d_v`$ by taking factorials growing sufficiently slowly. Divisibility by $`G/\gcd(G,L_N)`$ is equivalent to $`d_v\mid L_N`$. Thus the surviving list would be empty and would have to almost cover, a contradiction.

Join two speeds when their denominators have a common prime divisor. The speeds in (13) form a clique because $`p`$ divides all their denominators. To make each connected component have original weight at most $`N/3`$, one has to delete weight greater than $`(1/6+\delta/2)N`$, where weight means the sum of $`\alpha_v`$. This also lower bounds the number deleted. The assumption on $`\min d_v`$ holds in particular under the distinct-denominator reciprocal condition of [the earlier theorem](../projected-hits/README.md), or if no speed is a multiple of $`G`$ and its least prime divisor tends to infinity.
