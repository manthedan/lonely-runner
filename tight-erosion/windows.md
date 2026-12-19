# A compact set in hidden space

[Results](README.md) · [Pair law](pairs.md)

## 1. Local shapes

Keep [the selected tuple](pairs.md#1-selecting-cosets) and use its first coset. At each place $`v`$ take the marginal $`\mu_{1,v}`$ and the frequency set

```math
A_v=\{\xi: |\widehat\mu_{1,v}(\xi)|>1/2\}.
```

Use the [local character conventions](../prime-rank/selection.md#3-preserving-the-joint-distribution). This set is bounded and contains an open neighborhood of zero by absolute continuity and Fourier decay. At infinity put

```math
K_\infty=\{z: |\xi\cdot z|\le1\ \text{for all }\xi\in A_\infty\}.
```

It is a compact symmetric convex body with nonempty interior in dimension $`r-1`$, understood as the singleton in dimension zero. At a finite place $`p`$ put

```math
K_p=\{z:\chi_\xi(z)=1\ \text{for all }\xi\in A_p\}.
```

This is a compact open subgroup containing an open lattice and contained in a bounded ball. These choices are equivariant under invertible linear transformations and unchanged by translations of the input laws. They are measurable using a countable dense family of frequencies at each place, since the defining tests are continuous and $`A_v`$ is open.

In each component,

```math
K_p=\mathbb Z_p^r
  \quad\text{for all sufficiently large }p.
```

Indeed the marginal law at $`p`$ converges in total variation to uniform measure on $`\mathbb Z_p^r`$ in the chosen rational coordinates. This follows by $`L^1`$ approximation of $`f_1`$ by functions depending on finitely many local places times the indicator of the integral tail. The stated equality follows since the absolute Fourier transform of the uniform measure is one on $`\mathbb Z_p^r`$ and zero outside. Thus

```math
K_f=\prod_p K_p,\quad K=K_\infty\times K_f,
  \quad V=|K|\in(0,\infty) \tag{4}
```

define a compact open finite module, a compact product in $`H`$ and its volume.

## 2. Dimension one is impossible

Suppose $`r=1`$. Use the test on the two locations that $`y'_p-y_p\in pK_p`$ for at least one prime in a given finite set. This is intrinsic and locally constant on the observed coordinates. By increasing unions followed by decreasing intersections we may use the test that this occurs for infinitely many primes in [the pair law (3)](pairs.md#2-finite-sets-of-places).

For two independent locations it occurs almost surely. Indeed their difference has a density for Haar measure on $`H`$. At rank one, on any fixed integral tail of the finite adèles the events of divisibility by $`p`$ have independent probabilities $`1/p`$ for product Haar probability. They therefore occur infinitely often by Borel–Cantelli. Exhaust by integral tails and low-coordinate compact sets, and use §1.

On the actual points the difference is $`\iota(v)`$ for a nonzero $`v\in U`$. Its rational coordinate in dimension one is a nonzero rational number, hence a unit at all but finitely many primes. The pair law is contradicted on any bounded interval of positive gaps of positive length. Every positive tight class has occupied cosets of positive rate, so countable exhaustion of both marking thresholds proves Theorem 1.

## 3. The absolute volume

The volume $`V`$ in (4) may be used as a component statistic in the pair law. Although the absolute volume at one place changes under a local transformation, we can recover $`V`$ from invariant quantities.

For $`n\ge1`$ put

```math
B_n=n^{-1}K_\infty\times n! K_f,\qquad
a_n=n^{-(r-1)}(n!)^{-r}.
```

Then $`|B_n|=a_n V`$ by the real and finite volume factors. The statistic

```math
b_n=\iint 1_{y'-y\in B_n}\,\mu_1(dy)\,\mu_1(dy')
```

is measurable in the countable field of observations described [after (3)](pairs.md#3-determining-the-constants). Indeed impose finitely many local conditions and take the decreasing limit. Each statistic with finitely many conditions uses just the corresponding marginals and local bodies. We have

```math
\lim_{n\to\infty} b_n/a_n=V I_1,
  \qquad I_1=\int_H f_1^2\,dy>0. \tag{5}
```

This is continuity of translations in $`L^2(H)`$, since $`B_n`$ shrink to zero and $`b_n/|B_n|`$ is the average over $`z\in B_n`$ of $`\int_H f_1(y)f_1(y+z)\,dy`$. By (2) and (5) we have the required recovery.
