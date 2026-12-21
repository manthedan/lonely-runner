# A sieve for planes at squarefree moduli

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

We count incidences between primitive points of an integer box and planes modulo a varying squarefree integer. We use the part of the congruence with full additive conductor at that integer. An average with no division by the number of moduli saves a power under the size hypotheses below. We allow rather different side lengths. A change to sublattices of prime index reduces the proof to boxes of comparable volume, with a uniform bound on the longest side.

## 1. Results

For squarefree $`r`$ let $`\mathcal P_{r,k}`$ be the space of directions of primitive vectors in $`(\mathbb Z/r)^k`$ up to units. Here primitive means that no prime dividing $`r`$ divides all coordinates. By the Chinese remainder theorem this is the product of the projective spaces for $`p\mid r`$. At modulus one take a singleton. Write

```math
c_r(z)=\prod_{p\mid r}(p1_{\{p\mid z\}}-1),\qquad
\Psi(z)=\min(|z|,|z|^2).
```

The first formula is the Ramanujan sum, obtained by summing $`e^{2\pi i h z/r}`$ over units $`h\bmod r`$. Write $`\mathcal R(R,C)`$ for the squarefree integers in $`[R,2R)`$ with all prime factors greater than $`(\log(3R))^C`$.

**Theorem 1.** Fix $`0<\kappa<10^{-6}`$. There is $`C=C(\kappa)`$ such that the following holds as $`R\to\infty`$. Use a box in three dimensions with

```math
A_1\ge A_2\ge A_3\ge R^{-\kappa},\qquad
R^{2+500\kappa}\le W=A_1A_2A_3,\qquad
A_2 A_3\ge R^{1+500\kappa}.
```

Take arbitrary complex weights $`|b(x)|\le1`$ on the primitive integer points $`x`$ in $`|x_i|\le A_i`$, using gcd one over the integers. Then

```math
\begin{aligned}
  S&=\sum_{r\in\mathcal R(R,C)}\frac1{r^2}
    \sum_{v\in\mathcal P_{r,3}}
    \Psi\left(\frac1W\sum_x b(x)c_r(v\cdot x)\right)\\
  &\ll_{\kappa}
  \begin{cases}
    R^{-\kappa/2}&\text{if }A_3\ge R^{0.29},\\
    R^{0.51}&\text{otherwise}.
  \end{cases}
\end{aligned} \tag{1}
```

The second estimate is for use on exceptional lattice shapes. The [sieve at prime moduli](../plane-sieve/README.md) gives a stronger bound there when restricted to primes. In (1) the terms at a composite modulus involve a product of signed differences. Replacing that product by the difference for a single congruence modulo $`r`$ would introduce contributions from smaller conductors.

We use a second result in two dimensions. A function on $`\mathcal P_{r,2}`$ is primitive if its sum on each fiber of the reduction to $`\mathcal P_{r/p,2}`$ is zero, for every $`p\mid r`$. Use counting measure for norms on projective spaces.

**Theorem 2.** For each $`\eta>0`$ there is $`C=C(\eta)`$ such that for every real invertible two by two matrix $`T`$, $`V=1/|\det T|`$, every $`R\ge1`$ and primitive functions $`f_r`$,

```math
\sum_{\substack{x\in\mathbb Z^2_{\mathrm{prim}}\\|Tx|\le1}}
  \left|\sum_{r\in\mathcal R(R,C)} f_r(x)\right|^2
  \ll_\eta R^\eta (R+V/R)
\sum_{r\in\mathcal R(R,C)}\|f_r\|_2^2. \tag{2}
```

Evaluation on integer vectors here and below uses their directions, and vector length is Euclidean. Modulus one can be included at $`R=1`$. The estimate combines the counting norm from [the planar prime estimate](../plane-sieve/planar.md) with part of the modulus range of [the composite bound for uniformly bounded tests](../theta-sieve/README.md).

## 2. Proof guide

1. [The planar proof](planar.md) establishes (2). Restriction to one direction modulo a divisor preserves the total squared norm when summed over the directions. In the duality argument we charge common factors against the norms at multiples of those factors.
2. [Incidences](tests.md) expresses (1) through projective tests. In a plane we decompose the restricted tests by their new conductors. The smaller these conductors, the more of the original incidence matrix is averaged.
3. [Thinning the box](thinning.md) uses lattices of prime index. Most of the lattices through any given point away from zero have the required shape. The new moduli are kept coprime to the original ones.
4. [Short normals](normals.md) and [exceptional directions](deletion.md) complete the proof of (1). The cost of discarding a direction needs control even after averaging part of its coordinates over a projective line.

## 3. Finite checks

With Python 3.10 or later and assertions enabled, run

~~~sh
python3 -IB check.py
~~~

The [diagnostics](check.py) verify the incidence matrix and line averages at 22,117 pairs of local directions. They enumerate 4,274 frequencies of exact order, test 270 entries in conductor decompositions, and check 4,176 terms in the projection bound after deletion. They also test the conditional counts for the primal and dual constraints at 22,117 pairs and check 10,194 changes of variables on the long sides. The estimates for growing boxes and moduli require the arguments above.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
