# A sharper error for long intervals

[Main results and proof index](README.md)

For this argument use only [the weighted estimate (13)](powers.md), together with finite Fourier orthogonality. This chapter gives an independent route to the unshifted main term and improves the large-interval part of [the lattice estimate](intervals.md).

Let $`p`$ be prime, $`I`$ any interval of $`H`$ consecutive residues modulo $`p`$ with $`1\le H<p`$, and $`\alpha`$ a complex function on $`\mathbb F_p^*`$ supported on at most $`M`$ residues, with $`1\le M\le p-1`$. Write $`m=\log_p M`$, $`h=\log_p H`$, and

```math
\Delta_*(m,h)=\Delta(m,\min(h,1-h))
```

with $`\Delta`$ as in [the counting theorem](powers.md). Write $`S=\sum_{u\ne0}\alpha(u)`$ and

```math
V_I(\alpha)=\sum_{z\in\mathbb F_p}
  \left|\sum_{u\ne0}\alpha(u)1_I(z/u)-\frac Hp S\right|^2.
```

**Theorem 3.** For $`I=[1,H]`$ of any length, and for every translated interval of length $`H\ge\sqrt p`$,

```math
V_I(\alpha)\le H p^{\Delta_*(m,h)+o(1)}\|\alpha\|_2^2. \tag{1}
```

Thus if $`\mathcal M\subseteq\mathbb F_p^*`$ has size $`M`$, the number $`J(I,\mathcal M)`$ of solutions of $`au\equiv bv\pmod p`$ with $`a,b\in I`$ and $`u,v\in\mathcal M`$ satisfies

```math
0\le J(I,\mathcal M)-\frac{H^2M^2}p
  \le HM p^{\Delta_*(m,h)+o(1)}. \tag{2}
```

All residues, including zero, are counted. On the units the variance with its own mean satisfies the same upper bound, and the complementary length can be used as in [the interval estimates, §3](intervals.md).

## 1. Fourier coefficients on a band

If $`H\le\sqrt p`$ and $`I=[1,H]`$, the full second moment is bounded by [the short-interval estimate (14)](powers.md), so (1) follows directly. Assume $`H\ge\sqrt p`$. For any translate, put

```math
\widehat I(r)=\sum_{a\in I}\exp(-2\pi i r a/p).
```

The additive transform of $`z\mapsto 1_I(z/u)`$ equals $`\widehat I(ru)`$. The constant term is removed in the variance. Parseval's identity, obtained by summing the geometric series over $`r\bmod p`$, gives

```math
V_I(\alpha)=\frac1p\sum_{r\ne0}
  \left|\sum_{u\ne0}\alpha(u)\widehat I(ru)\right|^2. \tag{3}
```

Write $`a`$ for the least absolute residue of $`ru`$. Both $`r,u`$ are nonzero. By the geometric sum over the interval and $`|\sin(\pi a/p)|\ge 2|a|/p`$,

```math
|\widehat I(ru)|\le\min(H,p/(2|a|)).
```

Consider the two signs separately. Use a first band $`1\le |a|\le T_0=\lceil p/H\rceil`$ and then bands $`T/2<|a|\le T`$ with successive doubled upper bounds $`T`$, stopping as soon as $`T\ge(p-1)/2`$. Only frequencies with $`|a|\le(p-1)/2`$ occur. The upper bounds are less than $`p`$ for all sufficiently large primes, and $`|\widehat I(ru)|\le 2p/T`$ in every band, including the first.

Define $`\beta(u^{-1})=|\alpha(u)|`$. For fixed $`r`$, the terms of one sign $`\sigma\in\{-1,1\}`$ and one band in the inner sum of (3) have total absolute value at most

```math
\frac{2p}{T}\,(T_{[1,T]}\beta)(\sigma r),
  \qquad (T_{[1,T]}\beta)(z)=\sum_{b=1}^T\beta(z/b).
```

Indeed, $`ru=\sigma b`$ is equivalent to $`\sigma r=b u^{-1}`$. The inversion preserves support size and $`\ell^2`$ norm.

## 2. Returning to a short interval

Write $`t=\log_p T`$. With the factor $`1/p`$ in (3) included, [the weighted estimate (13)](powers.md) bounds the squared norm of this band by

```math
\frac{4p}{T^2}\|T_{[1,T]}\beta\|_2^2
  \le p^{o(1)}\left(M+\frac pT p^{\Delta(m,t)}\right)\|\alpha\|_2^2.
```

The two terms fit the same bound. Since $`t\ge1-h`$ and $`\Delta`$ is $`1`$-Lipschitz in the second variable,

```math
1-t+\Delta(m,t)\le h+\Delta(m,1-h).
```

Also $`1-h\le1/2`$, so [inequality (4)](powers.md) gives $`\Delta(m,1-h)\ge m-h`$. Summing the $`O(\log p)`$ norms by the triangle inequality proves (1). Taking $`\alpha=1_{\mathcal M}`$ proves (2).

In particular if $`M\le p^{K/(2K+1)}`$ and $`(p/H)^K M\le p`$ for a fixed positive integer $`K`$, then $`\Delta(m,1-h)=0`$ by [the exponent calculation](powers.md). For $`H\ge\sqrt p`$ the error in (2) is then at most $`HM p^{o(1)}`$ for every translate.
