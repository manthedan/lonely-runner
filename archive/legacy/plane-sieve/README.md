# A projective square norm bound and a sieve for planes in three dimensions

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

We estimate how a weighted set of primitive integer triples in a box meets the planes through zero modulo many primes. In two dimensions the input is a projective large sieve with counting norms on both sides. A reduction from three dimensions uses one small integer normal through each point. A direction modulo a prime in too many of the resulting planes has a short representative. We bound the total contribution of these exceptional directions separately.

## 1. Results

Use primes $`P\le p<2P`$, $`P\ge2`$. Let $`\mathcal D_{p,k}=\mathbb P^{k-1}(\mathbb F_p)`$ be the set of directions of nonzero vectors in $`k`$ coordinates, that is, vectors identified up to a nonzero scalar. Write $`f_p(x)`$ for evaluation at the direction of the reduction of $`x`$ modulo $`p`$, with value zero for zero reduction. Use counting norms

```math
\|f_p\|_2^2=\sum_{v\in\mathcal D_{p,k}}|f_p(v)|^2.
```

Write $`\mathbb Z^k_{\mathrm{prim}}`$ for integer vectors whose coordinates have gcd one.

**Theorem 1.** Let the complex $`f_p`$ have mean zero on $`\mathcal D_{p,2}`$. For every real invertible two by two matrix $`T`$ put $`V=1/|\det T|`$. Uniformly in the shape and size of this ellipse,

```math
\sum_{\substack{x\in\mathbb Z^2_{\mathrm{prim}}\\ |Tx|\le1}}
  \left|\sum_p f_p(x)\right|^2
  \ll \left(P+\frac{V}{P}\right)\sum_p\|f_p\|_2^2. \tag{1}
```

Here $`|\cdot|`$ on vectors denotes Euclidean length. By the operator norm identity for the adjoint, this is equivalent to

```math
\sum_p\sum_{v\in\mathcal D_{p,2}}
  \left|\sum_{x\bmod p\in v} b(x)-\frac{1}{p+1}\sum_x b(x)\right|^2
  \ll (P+V/P)\sum_x |b(x)|^2,
```

for arbitrary weights on the primitive points in the ellipse. Indeed the subtraction is orthogonal projection away from constants for each prime. This strengthens the prime case of [the bounded test estimate](../theta-sieve/README.md#1-the-theorem). The latter also treats composite moduli.

Now take a box $`|x_i|\le A_i`$ in three dimensions with $`A_1\ge A_2\ge A_3>0`$ and $`W=A_1A_2A_3`$. Write $`\mathcal X`$ for its primitive points. Take arbitrary complex numbers $`|b(x)|\le1`$ there. At $`v\in\mathcal D_{p,3}`$ define

```math
Z_p(v)=\frac1W\sum_{x\in\mathcal X} b(x)
  \left(p1_{\{v\cdot x=0\bmod p\}}-1\right),\qquad
\Psi(z)=\min(|z|,|z|^2).
```

**Theorem 2.** Fix $`0<\kappa<1/1000`$. Suppose $`W\ge P^{2+100\kappa}`$ and $`A_3\ge P^{-\kappa}`$. Then

```math
\sum_p\frac1{p^2}\sum_{v\in\mathcal D_{p,3}}\Psi(Z_p(v))
  \ll_\kappa
P^{-\kappa/8}
  +1_{\{A_2 A_3<P^{1+5\kappa}\}}
  +P^{4\kappa}1_{\{A_3<P^\kappa\}}. \tag{2}
```

In particular, for any fixed $`\epsilon>0`$ there is a power saving if $`W\ge P^{2+\epsilon}`$, $`A_2 A_3\ge P^{1+\epsilon}`$ and $`A_3\ge P^\epsilon`$. This includes cubes with side parameter $`P^{2/3+\epsilon}`$. The normalization sums the averages over primes, with no division by their number. The linear part of $`\Psi`$ reduces the cost of a large discrepancy at a few planes.

## 2. Proof map

1. [The planar bound](planar.md) proves (1) by the negative dual term from Gaussian differentiation. The primitive-point count in one projective class is sufficient for all the error terms at prime moduli.
2. [The short normals](normals.md) give a bound for arbitrary projective tests in dimension three on boxes with $`A_1\le P^{1+5\kappa}`$. It uses the square norm of the tests and the first absolute moment on primitive points off the coordinate planes.
3. [The incidence calculation](incidence.md) proves (2). For $`A_1>P^{1+5\kappa}`$ it uses (1) twice, first on planes through the long axis and then on their directions.

## 3. Finite checks

With Python 3.10 or later and assertions enabled, run

```sh
python3 -IB check.py
```

The [checks](check.py) test the finite Fourier identity, the incidence operator on centered functions, the choice of short normals and the formulas on planes through an axis. The asymptotic estimates are proved in the text.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
