# Recovering more of the smooth part

[Main results and proof index](README.md)

The [odd calculation](odd.md#1-the-residual-products) gives information at individual prime factors, even without smoothness of the full coefficient. Let $`0<\gamma<\nu`$ and put $`|c|=c_s c_r`$ with $`c_s`$ the part at primes up to $`N^\gamma`$. On each edge choose a prime $`p\mid b`$ with $`[p]=\beta>0`$. Fix a positive integer $`k`$ such that

```math
\alpha+k(\beta+\gamma)<1+\nu. \tag{13}
```

Then the following hold on a further large family.

1. A divisor $`U\mid c_s`$ specified by $`x,z,|b|/p`$ can be taken with

```math
[c_s/U]\le
  \max\left(0,\frac{1-\alpha}{k}-\beta\right).
\tag{14}
```

2. If $`\beta>(1-\alpha)/k`$, then $`p`$ is specified by $`x,y,c_r`$.

In particular (14) gives full recovery of $`c_s`$ up to subpower lists when $`\beta=(1-\alpha)/k`$ and (13) holds. The estimate on intermediate values uses paths that change omissions.

**Proof.** Use the square deletion as in [Factors](factors.md#1-which-prime-factors-require-each-block). Split $`c_s`$ into finitely many coprime blocks of exponents at most $`\gamma'`$, for $`\gamma'>\gamma`$ still satisfying (13) and $`\gamma'<\nu`$. Allow a block equal to one so there is at least one such block. Treat $`c_r`$ as a separate block that is never omitted. Write $`I_s`$ for the indices of the smooth blocks.

Apply [Lemma 2](odd.md) with $`F=|b|/p`$, so $`B=p`$. Use the notation there and take common divisibility patterns. For each $`A\subseteq I_s`$ the residual exponent $`e_A`$ is either zero or $`\beta`$, with the zero case equivalent to specification of $`p`$ by $`x,y,d_A`$. As in (4), $`e`$ is nondecreasing and $`e_{A\cup A'}=\max(e_A,e_{A'})`$.

If $`e_j=0`$ on a singleton then $`S_j=r_j\le\gamma'<\nu`$. By (3) on repeated singletons we must have $`S_j=0`$, since otherwise the first term above one would be in $`(1,1+\nu)`$. If all singletons have $`e_j=0`$, multiplicativity of $`U_A`$ therefore gives $`[c_s/U_{I_s}]=0`$ and $`p`$ is specified by $`x,y,c_r`$.

Otherwise take a singleton $`j`$ with $`e_j=\beta`$. We have

```math
\alpha+k S_j\le\alpha+k(\beta+\gamma')<1+\nu,
```

so $`\alpha+kS_j\le1`$ by (3). In particular $`\beta\le(1-\alpha)/k`$. Start with $`k`$ copies of $`\{j\}`$. Enlarge the first to $`I_s`$ one block at a time, then the second, continuing until all $`k`$ omissions equal $`I_s`$. These chains are always decreasing. All their $`e`$ values are $`\beta`$, and at each step the quantity on the left of (3) increases by at most $`\gamma'<\nu`$ by additivity of $`r`$. Thus it never exceeds one, giving

```math
\alpha+k(\beta+[c_s/U_{I_s}])\le1.
```

This proves the two assertions. The convention of successive specifications handles any fixed finite collection of primes, exponents and integers $`k`$ simultaneously.
