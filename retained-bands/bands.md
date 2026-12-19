# Strict majorities in real and prime bands

[Main results and proof index](README.md)

## 1. One prime gap

Suppose $`R,S`$ are nonempty and $`p`$ is any prime, possibly varying with $`N`$. Write

```math
a=\max_{v\in R}\nu_p(v),\qquad b=\min_{w\in S}\nu_p(w)
```

and assume $`p^{b-a}\to\infty`$. If $`R\cup S`$ almost covers with its retained intervals and $`M(R)\le1+o(1)`$, then $`S`$ almost covers with its retained intervals.

Indeed, take $`c=a+\lceil(b-a)/2\rceil`$ and $`Q=p^c`$. Then

```math
p^{c-a}\to\infty,\qquad p^{b-c+1}\to\infty.
```

In [the divisor separation test (5)](comparison.md#2-two-useful-geometries) every denominator for $`R`$ is divisible by $`p^{c-a}`$. On $`S`$ approximate the masks by evaluating them with the valuation of each numerator at $`p`$ capped at $`b-c`$. All other gcd data are kept. Translation by $`1/Q`$ changes the numerator at $`w`$ by $`w/Q`$, divisible by $`p^{b-c}`$ and by the whole prime-to-$`p`$ part of $`w`$. Hence the approximating union is invariant under this translation. Its symmetric difference with the retained union has measure at most $`2p^{-(b-c+1)}`$, by summing all intervals with numerators divisible by $`p^{b-c+1}`$. The test therefore proves the assertion. The modified masks are used only to produce a periodic set close to the true miss set.

## 2. Median cuts

Use the [weighted medians](README.md) and either

```math
x_v=v/B,\qquad\text{or}\qquad x_v=p^{m_p-\nu_p(v)}.
```

The prime can vary arbitrarily. Each strict side of one has mass at most one. In either case a partition into a lower part $`S`$ and an upper part $`R`$ in $`x_v`$ with $`\min_{R}x_v/\max_{S}x_v\to\infty`$ allows the conclusion of [the comparison](comparison.md#2-two-useful-geometries) or §1 when $`M(R)\le1+o(1)`$. Empty parts cause no difficulty. The empty lower part would contradict the mass bound in the real separation proof.

Suppose a sequence with $`d(V)=o(1)`$ had, for some $`C_N\to\infty`$,

```math
M\{v:1/C_N\le x_v\le C_N\}\le1+o(1).
```

Choose integers $`j\to\infty`$ sufficiently slowly that $`j^j\le C_N`$. Of the disjoint strips

```math
[j^{-k-1},j^{-k}),\qquad 0\le k<j,
```

discard a least populated one in the $`x_v`$ variable, and do the same on the right with $`(j^k,j^{k+1}]`$. This discards $`o(N)`$ labels and at most $`o(1)`$ retained mass. In increasing order call the remaining parts $`L,H,J`$. The upper part $`J`$ has mass at most one and is separated from $`L\cup H`$ by a factor at least $`j`$. Thus $`L\cup H`$ almost covers with retained intervals. The middle part $`H`$ has mass at most $`1+o(1)`$ by assumption, so the same argument gives retained almost coverage on $`L`$. But $`M(L)\le1`$, a contradiction.

If [Theorem 1](README.md) failed, choose a sequence with $`C=N_0=i`$ and $`\epsilon=1/i`$ as $`i\to\infty`$, using a violating prime in the second case. The two cases above exclude every such sequence. This proves (1).
