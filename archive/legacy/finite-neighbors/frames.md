# Physical lines and short vectors

[Results](README.md) · [Counting lines](lines.md)

## 1. The frame data

The proof of [Theorem 1](README.md#1-conditional-gaps) needs the following conditions. The data are measurable in $`(\mathcal I_F,h)`$, up to real isometries which play no role. For each $`i`$ there is a lattice $`\Lambda_i`$ and for each prime $`p`$ a splitting of $`\Lambda_i/p\Lambda_i`$ into a line $`\mathcal L_{i,p}`$ and a complementary hyperplane $`\mathcal H_{i,p}`$.

* Under $`\mathbb E_h^E`$ for almost every $`h`$, the lattices in uniform orthogonal frames are independent Haar unimodular lattices. Given them, the splittings are independent over all $`i,p`$ and uniform in each factor.
* Let $`L_{i,p}`$ be the preimage in $`\Lambda_i`$ of $`\mathcal H_{i,p}`$. It has index $`p`$. For distinct primes $`p,q`$ and $`t=q/p`$, the target lattice in (1) is isometric to

```math
t^{1/r_i}\{w/q:w\in L_{i,p},\
w\bmod q\Lambda_i\in\mathcal L_{i,q}\}. \tag{3}
```

  Each $`v\in L_{i,p}`$ gives the target vector $`t^{1/r_i}v`$. Its reduction modulo $`q`$ lies in the target hyperplane $`\mathcal H'_{i,q}`$.

These hold in [Finite Frames](../finite-frames/README.md#1-a-product-law), using [centered windows](../finite-frames/windows.md#2-simultaneous-short-vectors). The line is the physical summand and the hyperplane the kernel of the physical form $`\lambda`$ modulo $`p`$.

Indeed, in the [old coordinates](../finite-siegel/lattices.md#2-physical-restrictions) the new physical form is $`t\lambda`$, while finite hidden coordinates must still be integral. Thus a rational vector $`x`$ must be integral away from $`q`$ and have $`p`$-divisible physical form at $`p`$. At $`q`$ the physical coordinate may have a single denominator $`q`$, with no such denominator in the hidden coordinates. Writing $`x=w/q`$ gives exactly the set inside (3). The covolume changes by $`1/t`$ before normalization, giving the prefactor there. For an old vector $`x=v\in L_{i,p}`$, the new physical form is divisible by $`q`$ as claimed.

## 2. Counting all short vectors

Write $`M_\delta=\#\{v\in\Lambda:0<|v|<\delta\}`$ for a Haar unimodular lattice of rank $`r\ge2`$. For $`0<\delta<1/4`$ we use

```math
\mathbb EM_\delta\asymp_r\delta^r,\qquad
\mathbb E[M_\delta 1_{\{M_\delta>L\}}]
  \ll_r \delta^r(L^{1-r}+\delta^r) \qquad(L\ge2). \tag{4}
```

In particular $`\Pr(M_\delta>0)\asymp_r\delta^r`$ for small $`\delta`$, by taking $`L`$ large and then $`\delta`$ small.

Here are details from Haar measure. The mean counting measure of **primitive** vectors is a positive finite constant times Lebesgue measure. Indeed the space of a lattice with one distinguished primitive vector is the quotient of $`SL_r(\mathbb R)`$ by the integral stabilizer of the first basis vector. This follows by extending a primitive vector to an integral basis. Summing over primitive vectors lifts Haar measure to the invariant measure on this quotient.

The real stabilizer modulo the integral one has finite volume. It is a torus bundle over the unimodular lattice space in rank $`r-1`$, since the stabilizer is $`SL_{r-1}(\mathbb R)\ltimes\mathbb R^{r-1}`$ with the corresponding integer subgroup. Integrating its invariant probability on each fiber against Lebesgue measure in the nonzero vector variable gives an invariant locally finite measure there. Uniqueness up to scale proves the assertion and identifies the conditional law given a primitive vector $`v`$. In particular the orthogonal projection of the lattice onto $`v^\perp`$ is Haar of covolume $`1/|v|`$ by the stabilizer action and the determinant formula. Summing over positive multiples of primitive vectors costs a factor $`\sum_{k\ge1}k^{-r}`$, proving the first bound in (4).

Given a distinguished primitive $`v`$ of length below $`\delta`$, any noncollinear short vector gives a nonzero projected vector of length below $`\delta`$. This is impossible in rank two. In larger rank it has conditional probability $`O_r(\delta^{r-1}|v|)`$ by the first bound in dimension $`r-1`$ and scaling. Sum over primitive $`v`$ and their multiples shorter than $`\delta`$. The contribution to $`\mathbb EM_\delta`$ when the short vectors span dimension greater than one is $`O_r(\delta^{2r})`$. On one line, $`M_\delta>L`$ requires a primitive vector shorter than $`2\delta/L`$. The contribution is at most a constant times

```math
\int_{|v|<2\delta/L}(\delta/|v|)\,dv
  \ll_r \delta^r L^{1-r}.
```

This proves (4). For a tuple of frames we may insert indicators of the other short-vector events on the left in either estimate, multiplying the right side by $`O(\prod_{j\ne i}\delta_j^{r_j})`$ for the other factors.
