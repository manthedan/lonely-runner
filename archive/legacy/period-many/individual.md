# Divisibility up to individual denominators

[Main results and proof index](README.md)

Use the absolute $`\kappa>0`$ from [simultaneous restrictions](../uniform-turnover/README.md#1-simultaneous-restrictions), and put $`b=1/2+\kappa`$. This chapter allows arbitrary speed heights.

## 1. Weighted losses on the initial rows

Let $`V`$ consist of at most $`N`$ distinct positive integers, and fix $`0<\epsilon<b`$. Suppose there is a family of conditions indexed by $`j`$. Each consists of a positive integer $`s_j`$ and a sublist $`U_j\subset V`$ with at most $`(b-\epsilon)N`$ speeds of $`V`$ outside $`U_j`$. Define

```math
d_j(v)=\frac{s_j}{\gcd(s_j,v)},\qquad
A_j=\frac1N\sum_{v\in U_j}\log d_j(v).
```

Thus $`d_j(v)`$ is the reduced denominator of $`v r_j`$ for any rational $`r_j`$ of denominator $`s_j`$.

**Lemma.** For each $`j`$ there is an integer $`s'_j\mid s_j`$ such that

```math
\frac{s_j}{s'_j}\le e^{A_j/\epsilon},
```

and each prime power dividing $`s'_j`$ has at most $`bN`$ nonmultiples in $`V`$.

Indeed for $`p^e\Vert s_j`$ take the largest $`0\le f\le e`$ for which $`p^f`$ has at most $`bN`$ nonmultiples in $`V`$. If $`f<e`$, more than $`\epsilon N`$ speeds of $`U_j`$ fail divisibility by $`p^{f+1}`$. Each contributes at least $`(e-f)\log p`$ to the $`p`$-part of $`\log d_j(v)`$. Multiply $`p^f`$ over these prime choices and sum the logarithmic bounds to prove the claim.

**Theorem.** Suppose $`V`$ almost covers. For every sequence $`L_N\to\infty`$, the sublist defined by the simultaneous conditions

```math
d_j(v)\le L_N e^{A_j/\epsilon}
  \quad\text{for every }j \tag{1}
```

still almost covers. One may also impose $`v\le R_N B`$ for arbitrary $`R_N\to\infty`$ if at most $`bN`$ speeds exceed $`B`$.

Take $`E=k!`$ with $`k\to\infty`$ slowly enough that $`E\le L_N`$. Apply the simultaneous result to all prime powers in the lemma, with admissible loss $`E`$. The surviving speeds are divisible by $`s'_j/\gcd(s'_j,E)`$ for every $`j`$, so each has $`d_j(v)\le(s_j/s'_j)E`$. This proves (1), including the optional cutoff.

There is a fixed-quantile version. Let $`g_*`$ be the largest divisor of at least $`\lfloor .51N\rfloor+1`$ speeds. For sufficiently small $`p_N(V)`$ and large $`N`$ one has, simultaneously,

```math
d_j(g_*)\ll e^{A_j/\epsilon}. \tag{2}
```

Indeed every $`s'_j`$ divides the lcm of all positive integers with at most $`bN`$ nonmultiples. This lcm divided by $`g_*`$ is bounded by the [uniform ratio estimate](../uniform-turnover/simultaneous.md#2-uniform-ratios), giving (2).

## 2. A separated group

Here is a useful consequence. Let $`s`$ be a positive integer, $`B>0`$, and

```math
D(v)=\max(s/\gcd(s,v),v/B).
```

Suppose $`Q\to\infty`$, $`\log Q=o(\log R)`$, and after deleting $`o(N)`$ speeds every $`D(v)`$ is either at most $`Q`$ or greater than $`R`$. If $`V`$ almost covers and there are at most $`(b-\epsilon)N`$ speeds on the latter side, then

```math
p_N(\{v:D(v)\le Q\})\longrightarrow0. \tag{3}
```

Apply (1) on the reduced list with $`U=\{v:D(v)\le Q\}`$. This gives an almost cover with $`s/\gcd(s,v)\le Q^{1+1/\epsilon}`$ and $`v\le Q^2 B`$, by taking both losses $`Q`$ and starting the speed condition at $`QB`$. Both bounds are below $`R`$ in their respective ratios, so only rows in $`U`$ remain.

In particular, the one-group conclusion in [the dominant group theorem](pruning.md) works with the slightly smaller allowance $`(b-\epsilon)N`$ even with arbitrarily many groups. After deleting $`o(N)`$ labels we may assume $`\operatorname{den}(vr_i)\le Q=N^{o(1)}`$ on every group, with $`Q\to\infty`$. If the allowance is counted before those deletions, the number outside the chosen group can only decrease. Take $`s=s_i`$, $`B=B_i`$ for that group. Every $`v`$ on a different group $`j`$ obeys

```math
\operatorname{lcm}(s_i,s_j)\le v D(v)Q.
```

If $`B_i\le B_j`$ the right side is at most $`B_i D(v)^2 Q`$, and otherwise it is at most $`B_jD(v)Q`$. Thus spacing forces $`D(v)>N^{1/3}`$ on all other groups, so (3) applies.
