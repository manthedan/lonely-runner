# Using the fixed divisors to make new groups

[Main results and proof index](README.md)

Work on the family from [the factor estimates](factors.md#4-passing-to-the-entropy-estimate). We have original weight at least $`N^2 B^{-51}`$, with $`B=\log T`$, and

```math
a_i=D_i A_i,\qquad 1\le |A_i|\le\exp(T^{.15}),\qquad
D_i\le h\le D_i\exp(T^{.15}).
```

Each $`D_i`$ is a function of the original label in that position.

## 1. A lower bound on the optimizing scores

We first show we may keep

```math
q_{x_i}\ge(1-\theta)\log h-T^{.3}
\tag{5}
```

in all three positions, with negligible loss. Fix any pair $`x_1,x_2`$ and divide the edges by the three values $`A_i`$. This leaves at most $`8\exp(3T^{.15})`$ choices, each determining the new common center

```math
s=D_3 x_3=-(A_1D_1x_1+A_2D_2x_2)/A_3.
```

Here $`D_1\le h\le D_1\exp(T^{.15})`$. The set $`S`$ of third speeds failing (5) for this choice satisfies

```math
q_v<(1-\theta)(\log D_1+T^{.15})-T^{.3},\qquad
F(s/v)=\log D_3\le\log D_1+T^{.15}.
```

Moreover $`s/v=D_3\le H_*`$, so [the group move (1)](classes.md#1-groups-and-ratios) applies.
It yields $`|S|\le D_1\exp(1+T^{.15}-T^{.3})`$. Each such speed costs at most $`1/D_1`$, so summing over the choices, pairs and roles proves (5) off $`o(N^2 B^{-100})`$ weight.

## 2. Comparing group sizes and coefficients

In this section write $`M=m_i`$ for a group size and $`b/d`$ for a label there. The elementary count $`\#\{b/d:F(b/d)\le l\}\le2e^l`$ shows that $`F\ge\log M-T^{.3}`$ except for a fraction $`2\exp(-T^{.3})`$ per group. Each speed costs at most $`N`$ total weight. Consequently (5) gives, writing $`P=(\log(M/h))_+`$,

```math
(\log(h/M))_+\ll T^{.3},\qquad
F-\log M\le 2\cdot10^{-8}P+2T^{.3}.
\tag{6}
```

The implicit constant is absolute since $`\theta`$ is fixed.

Fix the group, with center vector $`X_I`$. Let $`\mathcal S`$ consist of $`\mathcal P`$ and the primes at most $`Z`$ dividing $`|(X_I)_1|`$. By [the prime support bounds](factors.md#1-prime-supports), this set has at most $`T^{202}`$ elements if the group still participates. Write $`b_{\mathcal S}`$ for the factor supported there. For each remaining edge

```math
b/b_{\mathcal S}\mid D_i. \tag{7}
```

Indeed $`b,d`$ are coprime. At any prime outside $`\mathcal S`$ dividing $`b`$, the first vector coordinate is a unit before multiplying by $`d/(b Q_I)`$, using also the common-prime deletion above $`Z`$. Thus its denominator after multiplication contains the full prime power in $`b`$.

For every integer $`0\le j\le T^2`$ put $`E=2\cdot10^{-8}(j+1)+2T^{.3}`$. For labels with $`F\le\log M+E`$ we may impose

```math
\log d\le E+T^{.3},\qquad
\log b_{\mathcal S}\le2000(E+T^{.3}). \tag{8}
```

Indeed $`b\le Me^E/d^2`$, so the large $`d`$ exclusion costs $`O(M e^{-T^{.3}})`$ labels. For fixed $`d`$, use the divisor estimate for the interval of possible $`b`$ with $`\sigma=1/1000`$. The average of $`b_{\mathcal S}^\sigma`$ is at most

```math
\prod_{p\in\mathcal S}(1-p^{-1+\sigma})^{-1}
  \le\exp(O(T^{.202})),
```

by using the smallest $`T^{202}`$ integers above one. Markov and summation over $`d`$ give a cost $`O(M e^{-T^{.3}})`$ again. We may sum these exclusions over all the indicated $`j`$, groups and positions with negligible loss.

Use $`j=\lfloor P\rfloor`$, allowed by [the initial size restrictions](classes.md#2-finding-the-scale). Equations (6)–(8) apply. Since $`h\ge D_i`$, they give

```math
P\le T^{.3}+2\log d+\log b_{\mathcal S}
  \le 2003(E+T^{.3}).
```

The coefficient of $`P`$ on the right is at most $`2003\cdot 2\cdot10^{-8}<1/2`$. Thus $`P=O(T^{.3})`$.

## 3. The contradiction

We have proved for all three roles that

```math
|\log(b_i/h)|+\log d_i+\log (b_i)_{\mathcal S}=O(T^{.3}).
```

Indeed use the bounds for $`F,\log d`$ and $`|\log(M/h)|`$ above. By (7) and $`D_i\mid a_i`$, the denominator of $`\rho_i=a_i d_i/b_i`$ in lowest terms divides $`(b_i)_{\mathcal S}`$. Its absolute value is at most $`h d_i/b_i`$, so $`\log H(\rho_i)=O(T^{.3})`$. In particular every adjusted ratio $`\beta_i`$ has height at most $`\exp(O(T^{.3}))`$.

But we restricted in [the scale selection](classes.md#2-finding-the-scale) to a family where each prescribed adjusted ratio at the second and third groups has weight at most $`e^{-T}m_2m_3`$. There are only $`\exp(O(T^{.3}))`$ possible ratios left. Summing over them and group pairs gives weight at most $`N^2\exp(-T+O(T^{.3}))`$, contradicting the retained mass $`\gg N^2B^{-51}`$.
