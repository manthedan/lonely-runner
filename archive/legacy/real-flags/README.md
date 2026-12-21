# Changes of real lattices at a pair of points

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

A pair of points stays together on projection at a prime dividing the difference of their finite labels. Such a prime can be very atypical for the original sample. We show that when one replaces it by a fresh prime of comparable size, the real lattices of recurring classes still undergo two ordinary changes of index. Both can be read at the starting sample.

## 1. Real frames

Use the [stationary process and ordered cosets](../residue-phases/README.md#1-setting-and-observations) on $`G=\mathbb R\times\mathbb A_f`$, with $`K=\widehat{\mathbb Z}`$. It has finite positive intensity including any extra marks, product factorial pairs, translation invariance and invariance under simultaneous positive rational dilations $`D_d`$. Use finitely many real cosets from [Real Hulls](../real-hulls/README.md#1-the-law). Restrict to fixed indices, ranks and lower rate bounds as there, on an event of positive probability. Neither point in the pair need belong to one of these cosets.

In a real factor of rank $`r`$ use the rational space $`U`$, physical coordinate $`L`$, quotient coordinate $`\bar v`$, real metric, local modules $`K_\ell`$ and rational lattice $`\Gamma`$ of that reference. Write $`X`$ for the sample. For $`h>0`$ use the **compensated lattice** $`\Lambda`$ of [the joint action](../joint-hulls/action.md#1-two-families-in-the-same-space). It consists of $`(Lv/h,\bar v)`$, $`v\in\Gamma`$, with the common scalar normalization giving covolume one. We identify its vectors with $`\Gamma`$, allowing isometries of the real quotient throughout.

For each prime $`p`$ there are two [partial data](local.md), a hyperplane $`\mathcal H_p`$ and a line $`\mathcal L_p`$ when defined, in $`\Gamma/p\Gamma=K_p/pK_p`$ by completion. They need not be complementary.

**Theorem 1.** Sample $`p\le P`$ with probability proportional to $`1/p`$, independently of the sample. With probability tending to one as $`P\to\infty`$, at the change $`(X,h)\mapsto (D_{1/p} X,h/p)`$, in all factors,

```math
pK_\ell(D_{1/p}X)= K_\ell(X)\quad(\ell\ne p),\qquad
pK_p(D_{1/p}X) \text{ is the preimage of }\mathcal H_p.
\tag{1}
```

The rational basis change in the compensated representatives thus has determinant of $`p`$-adic valuation one, using integral invertible finite representatives with positive real orientation. The reverse step $`D_p`$ enlarges by the direction $`\mathcal L_p`$ with probability tending to one.

## 2. Replacing one prime

Fix $`0<u<v<\infty`$. Use primes $`T\le p\le\exp((\log T)^2)`$, $`A=\sum_p1/p`$, and given $`p`$ sample a prime $`q\ne p`$ uniformly in $`[up,vp]`$, with probabilities $`a_{pq}`$. In each sample count ordered distinct points $`x,y`$ with real times in a fixed bounded interval and labels $`z_x,z_y\in K`$. For each pair and the indicated primes use weight

```math
\frac{a_{pq}}{A}1_{\{z_y-z_x\in pK\}}. \tag{2}
```

The pair test can be further restricted arbitrarily. Use $`t=q/p`$, $`j=z_x\bmod p`$, and the change

```math
X'=D_t(X-(0,j))+(0,j'),\qquad h'=th, \tag{3}
```

where $`j`$ is lifted in $`K`$ and $`j'\in K`$ is any translation.

**Theorem 2.** Outside an error of total expected weight $`o(1)`$ as $`T\to\infty`$, in all factors the source hyperplane at $`p`$, source line at $`q`$ and target hyperplane at $`q`$ are defined. For $`L_p`$ the preimage of $`\mathcal H_p`$ in $`\Lambda`$ one has

```math
\Lambda'=t^{1/r}
\{w/q:w\in L_p,\quad w\bmod q\Lambda\in\mathcal L_q\}. \tag{4}
```

Every $`v_0\in L_p`$ gives the target vector $`t^{1/r}v_0`$ with reduction in $`\mathcal H'_q`$. All choices of lifts and translations give the same lattice and hyperplane, with the usual almost sure convention for each fixed translation. The assertion is simultaneous for every width.

This is the [local rule for finite frames](../finite-neighbors/frames.md#1-the-frame-data), here in a pair average for the real frames.

## 3. Proof and checks

* [Local changes](local.md) proves Theorem 1 and records which changes preserve the data at one place.
* [Exchange](exchange.md) proves Theorem 2 by testing the fresh prime in each direction.
* [Observations](observations.md) gives a conditional first intensity for the real lattice data and explains how to include the directions in the base of the lattice action.
* [Finite checks](checks.md) tests the formulas and weights.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
