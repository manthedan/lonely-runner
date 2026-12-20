# Concentration on few digits

[Result](README.md) · [The digit](place.md) · [Coincidences](collisions.md)

## 1. A test for the singular part

By [the phase decomposition](../prime-layers/README.md#1-setting-and-result) write the conditional law given $`z`$ as

```math
\nu_z=\alpha_z m_{\mathrm{Haar}}+\sigma_z,
```

where $`\sigma_z`$ is singular already in its finite marginal. Under [the change (3)](place.md#2-the-digit-at-a-pair) the map on phases is affine with linear part $`q/p`$ and carries $`\sigma_z`$ to $`\sigma_{z'}`$ by [conditional transport](../prime-layers/phase.md#2-finite-coordinates). All choices of primes and prescribed residues here form a countable family.

Fix $`\eta>0`$. At every target choose a trigonometric polynomial $`f_{z'}`$ with

```math
0\le f_{z'}\le1,\qquad
\int f_{z'}\,dm_{\mathrm{Haar}}\le\eta,\qquad
\int(1-f_{z'})\,d\sigma_{z'}\le\eta. \tag{11}
```

This follows from singularity, regularity and uniform approximation by characters on the compact phase group. For instance first take continuous tests to a smaller tolerance and shrink their ranges slightly into $`(0,1)`$ before approximation. Use the first successful polynomial in a countable family with rational real and imaginary coefficients in the chosen basis, taking real polynomials by conjugate symmetry. This makes the choice measurable.

By target marginal control, at arbitrarily small limiting cost we may require at most $`n`$ nonzero frequencies, all satisfying [the row bounds (9)](collisions.md#2-multiplicity) with $`m,B`$ fixed. Take $`n,B`$ large and $`m`$ a sufficiently large factorial. All coefficients are bounded in absolute value by one. Impose the conditions of Lemma 3 as well, with these choices. Total limiting mass discarded can be taken at most $`\eta`$.

## 2. A conditional Parseval bound

For a parameter $`D\ge1`$, keep the following set of digit values in $`\mathbb F_l`$ at successful choices of (4):

```math
A_p(z)=\{y:\sigma_z(\gamma_p(x_l)=y)\ge1/(D\log p)\}.
```

There are at most $`D\log p`$ such values. Let $`\rho`$ be the restriction of $`\sigma_z`$ to the other digits. On failure of (4) put $`\rho=\sigma_z`$. This measure depends on $`z,p,D`$, independently of the target choice.

Fix $`z,i,p`$, then choose any residue $`b_q`$ for each $`q`$. Use only retained targets, i.e. those passing the conditions in §1. Assume at least one is retained. For each such target take any one of the nonzero character terms in (11), omitting targets with no such term. Up to a constant of modulus one, its pullback is of the form

```math
g(x)e(k\gamma_p(x_l)/l),\qquad
g(x)=e(d x_\infty)\psi(x_f),
```

by [(10)](collisions.md#2-multiplicity). The possible functions $`g`$ have a uniform net of size $`C(\delta)`$ at any fixed tolerance $`\delta>0`$ in the supremum norm. Indeed the rows are in a fixed box in source basis coordinates, the real variables range over a fixed unit box in those coordinates, and there are only $`m^r`$ possible low characters. Use net members bounded by one.

For each net member $`g_0`$, Parseval gives

```math
\begin{aligned}
  \sum_{k\in\mathbb F_l}
    \left|\int g_0(x)e(k\gamma_p(x_l)/l)\,d\rho(x)\right|^2
  &=l\sum_{y\in\mathbb F_l}
    \left|\int_{\gamma_p(x_l)=y}g_0\,d\rho\right|^2\\
  &\le \frac{l}{D\log p}.
\end{aligned} \tag{12}
```

By Lemma 3 each $`k`$ occurs boundedly often. Summing (12) over the net and using Cauchy–Schwarz, the average over all $`m_i-1`$ choices of $`q`$ of the absolute integral of the chosen term is

```math
\le\delta+C'(\delta)\sqrt{\frac{l}{(m_i-1)D\log p}}
  \le\delta+C''(\delta)/\sqrt D, \tag{13}
```

using zero for omitted terms and unretained targets. The constants may depend on the fixed cuts in §1. The last bound uses $`l\le 2p`$ and $`m_i\gg P/\log P`$.

On each retained target the integral of the pulled back polynomial against $`\rho`$ is at least $`\rho(1)-\eta`$ by (11) since $`\rho\le\sigma_z`$. Its constant term costs at most $`\eta`$. Thus if $`\theta`$ is the fraction of unretained targets we get

```math
\rho(1)\le \theta+2\eta+
  n(\delta+C''(\delta)/\sqrt D).
```

This holds also when no target is retained. Average over the residues, then over the weighted source, using that $`q`$ conditional on the source, $`i,p`$ is uniform in the remaining block. The integral of $`\theta`$ has upper limit at most $`\eta`$. Total weighted mass is bounded independently of $`J`$ on the fixed window. First take $`\eta`$ small, then $`\delta`$ small for the resulting $`n`$, then $`D`$ large. We obtain

```math
\lim_{D\to\infty}\limsup_{J\to\infty}
\mathbb E_{i,p}\int_{|s|\le R}p\,1_{\{a\in pK\}}
\rho(1)\,d\nu(z)=0. \tag{14}
```

## 3. The information in a digit

Under the Haar part of $`\nu_z`$ the digit is uniform since the finite representative is Haar on $`K_f`$. On that part the probability of a value $`y`$ with $`\nu_z(\gamma_p=y)>L/l`$ therefore costs at most $`1/L`$. The probability at a sampled digit is at least $`\alpha_z/l`$, and the Haar part with $`\alpha_z<1/L`$ has mass at most $`1/L`$.

Under $`\sigma_z`$, (14) gives probability at the sampled value at least $`1/(D\log p)`$ for the full conditional law, apart from arbitrarily small weighted mass for sufficiently large $`D,J`$. Thus the normalized information in [Theorem 1](README.md#1-theorem) tends to zero on this part and to one on the Haar part in weighted measure. The same holds in $`L^1`$. Indeed for information above $`t>1`$ the conditional probability is at most $`l^{1-t}`$ by counting digit values. This gives uniform integrability.
