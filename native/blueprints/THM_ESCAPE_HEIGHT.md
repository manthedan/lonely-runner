# Finite checking by a flag of phase spaces

[THM_ESCAPE_HEIGHT](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [hypotheses].** Let $`n\ge2`$. Assume LRC for fewer than $`n`$ speeds. Suppose $`v`$ has $`n`$ distinct positive integer coordinates, $`\gcd v=1`$ and $`L(v)\le 1/(n+1)`$. Then

```math
\|v\|_2\le \frac{n!(n+1)^{n-1}}{\sqrt{2^{n-1}(n-1)!}}.
\tag{1}
```

This includes equality cases. The bound gives an $`n^{(3/2+o(1))n}`$ finite search height for a first failure.

**Step 2 [weighted zonotope covering].** Let $`H\subset\mathbb R^m`$ be rational and $`r_H(I)`$ its projected dimension on coordinates $`I`$. If $`r_H(I)\ge\lambda|I|`$ for all $`I`$ and $`0<\lambda\le1`$, every translate of $`H`$ modulo one has a point with each coordinate at least $`\lambda/2`$ from integers.

Indeed take an integer basis of $`H^\perp\cap\mathbb Z^m`$ as rows of $`B`$, so $`H\bmod1`$ is the full torus kernel by primitivity. For the submatrix on $`I^c`$,

```math
\operatorname{rank} B-\operatorname{rank} B_{I^c}
  = |I|-r_H(I)\le(1-\lambda)|I|.
```

Use [Gao–Geroldinger–Wang–Zeng, Lemma 4.3](https://arxiv.org/pdf/2611.24775v5#page=8), equivalently [Lattice trace, degree zero](../../archive/legacy/lattice-trace/moments.md), with every length $`1-\lambda'`$ for $`0<\lambda'<\lambda`$. Translate to intervals centered at $`1/2`$, and take $`\lambda'\uparrow\lambda`$ by compactness. Rank zero for $`B`$ is immediate.

**Step 3 [1,2].** For every rational $`H`$ containing $`v`$ of codimension $`r\le n-2`$, some $`\tau\in H\bmod1`$ has $`\min_i\|\tau_i\|\ge1/(r+2)`$. If each class of proportional coordinate forms on $`H`$ has size at most $`(r+2)/2`$, use Step 2 with $`\lambda=2/(r+2)`$. Indeed every nonempty $`I`$ has rank $`s\ge1`$ since $`v_i>0`$, and for $`s\ge2`$,

```math
|I|\le r+s\le (r+2)s/2.
```


Otherwise take a whole class $`S`$ of size $`k>(r+2)/2`$. Since $`k\le r+1<n`$, smaller LRC gives a point $`tv`$ with clearance at least $`1/(k+1)`$ on $`S`$. Vary it in $`H`$ fixing those coordinates exactly. The subspace of variations projected on $`S^c`$ has dimension $`n-r-1`$ and codimension $`r+1-k`$ there. No complementary coordinate vanishes identically on it since the class was whole. Every nonempty subset of projected rank $`s`$ thus has size at most

```math
r+1-k+s\le(r+2-k)s\le(r+2)s/2.
```

Step 2 handles this translated complement at the desired clearance.

**Step 4 [3, THM_ESCAPE_PSD].** Begin at $`H=\mathbb R^n`$. At codimension $`r=0,\ldots,n-2`$, take $`\tau`$ from Step 3 and common

```math
h=\frac1{r+2}-\frac1{n+1}=\frac{n-r-1}{(r+2)(n+1)}.
```

Use [escape covariance](THM_ESCAPE_PSD.md) with $`\delta=1/(n+1)`$. The orthogonal projection $`P_H m`$ never vanishes since $`m\cdot\tau\ne0\bmod1`$. Its expected squared norm is at most $`(n-r-1)/(2h^2)`$ by tracing (1) of that lemma against $`P_H`$. Select such an $`m`$ with squared projected norm at most this large. Replace $`H`$ by $`H\cap m^\perp`$, retaining $`v`$.

**Step 5 [4].** The wedge of the $`n-1`$ selected integer rows has integer cofactor vector, a nonzero integer multiple of primitive $`v`$. Its squared norm is the product of the squared projected lengths by Gram–Schmidt. Thus

```math
\|v\|_2^2\le \prod_{r=0}^{n-2}\frac{(r+2)^2(n+1)^2}{2(n-r-1)},
```

as claimed. Since any counterexample may be divided by its gcd, testing through height (1) at each size through $`n`$ suffices for those sizes.
