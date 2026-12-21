# LEM_CHART_SPECTRUM

[LEM_CHART_SPECTRUM](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses OBJ_BALANCED_CHART, THM_ADELIC_ATLAS].** On the real ordinary lattice of [Atlas](THM_ADELIC_ATLAS.md) Step 3 we construct a bounded continuous observable $`F`$. Its frequencies at a grid step $`g`$ are exactly computed on the circle before passage to the limit. The nonzero frequencies lie among $`g\ell`$ with

```math
|\ell|=u h,\qquad N<u,h<2N,\quad u,h\in\mathbb Z. \tag{1}
```

Write $`c_{\ell,N}`$ for the Fourier coefficient at $`g\ell`$. After normalization to a probability by their sum, the masses $`|c_{\ell,N}|^2`$ have a limit on $`K=\widehat{\mathbb Z}`$. For **every** finite set of primes $`\mathcal P`$, let $`L=\sum_{p\in\mathcal P}1/p`$ and $`\omega=\sum_{p\in\mathcal P}1_{p\mid\ell}`$. The limiting law satisfies

```math
\mathbb E(\omega-2L)^2\ll L. \tag{2}
```

The mean is $`2L+O(1)`$. In particular this law is singular to Haar probability. The test uses only the ordinary lattice, independent of the horizontal selection.

2. **Step 2 [uses 1].** Use Fourier convention $`e^{-2\pi i x\xi}`$. Put

```math
\psi(x)=1_{1<x<2}(x-1)^2(2-x)^2,\qquad
\widehat\phi(\xi)=|\xi|\psi(|\xi|),\qquad
w(x,y)=(1+x\partial_x+y\partial_y)\psi(x)\phi(y),
```

with the operator applied to the product. Write $`\Theta_w(\Lambda)=\sum_{z\in\Lambda}w(z)`$ on unimodular lattices. The vertical transform of $`w`$ is

```math
V(x,\xi)=x\psi'(x)\widehat\phi(\xi)
  -\psi(x)\xi\widehat\phi'(\xi). \tag{3}
```

Both $`w`$ and its vertical derivative are $`O((1+|y|)^{-2})`$ by integration by parts, since the compactly supported transforms are continuous piecewise polynomials. The same bound holds on the smooth horizontal pieces for the horizontal derivative. The full Fourier transform, after a quarter turn, has the same bounds and is supported on $`1\le|x|\le2`$ in the rotated coordinates. Indeed the Fourier transform takes the radial operator in dimension two to its negative. All these lattice sums converge absolutely and locally uniformly by counting in bounded width strips on a compact lattice patch. Poisson summation is valid by periodization and absolute convergence of the Fourier series.

3. **Step 3 [uses 2].** In fact $`F=\Theta_w`$ is globally bounded. Let a shortest primitive vector $`e`$ have length $`r`$. On its line the sum equals the sum minus the corresponding integral, because $`w(te)`$ is the derivative of $`t\psi(te_1)\phi(te_2)`$ and has integral zero. Its total variation as a function of $`t`$ is bounded independently of $`e`$ by the derivative bounds in Step 2 along unit directions. This bounds the sum by comparing unit intervals. Other lines have distance at least $`1/r`$ from zero. For small $`r`$ and in dyadic strips $`|x|\le2,\ |y|\le Y`$ with points off that line, we have $`Y\gg1/r`$. The rectangle contains $`e`$ and has rank two, so has $`O(Y)`$ points by triangulation with each lattice triangle of area at least $`1/2`$. Thus off-line contributions sum to $`O(r)`$. The rest is compact.

   The transform is not zero. For $`\Lambda=\operatorname{diag}(a,1/a)\mathbb Z^2`$ with $`1<a<2`$, summing at the single contributing horizontal value by (3) gives $`-2a^2\psi(a)^2`$.

4. **Step 4 [uses 2,3].** Apply (3) on the finite lattice

```math
\Lambda_N(t)=\{(u/N,N(gut+n)):u,n\in\mathbb Z\}.
```

Summation in $`n`$ gives

```math
F_N(t)=F(\Lambda_N(t))=\sum_{\ell}c_{\ell,N}e^{2\pi i g\ell t},
  \qquad c_{\ell,N}=\frac1N\sum_{\substack{u>0,\ h\in\mathbb Z\\uh=\ell}}
V(u/N,h/N). \tag{4}
```

Thus the coefficients are real and even, with (1), mean zero and maximum at most $`N^{-1+o(1)}`$ by the divisor bound. Ordinary frame convergence gives
$`\sum |c_{\ell,N}|^2\to \mathbb E F^2>0`$
and zero Haar mean. Every fixed additive character of $`K`$ has converging integrals against these squared weights, by testing $`F_N`$ against a translate by $`b/g`$, $`b`$ rational. This uses the finite shear action in [Chart Joinings](LEM_CHART_JOININGS.md) Step 1. It proves the convergence on $`K`$.

5. **Step 5 [uses 4].** For each prime $`p`$, let $`T_p`$ denote the average over the $`p+1`$ sublattices of index $`p`$, rescaled by $`1/\sqrt p`$. Let $`C_p`$ use instead index $`p^2`$ with cyclic quotient, rescaled by $`1/p`$. On a real-lattice observable define

```math
B_p=\frac1p I+\frac{p-1}{p} C_p
  =\frac1{p^2}I+\left(1-\frac1{p^2}\right) T_p^2. \tag{5}
```

Indeed in two consecutive index-$`p`$ choices the lattice $`p\Lambda`$ occurs $`p+1`$ times and each cyclic case once.

   In the limiting squared law, the probability of divisibility by the squarefree product over a finite prime set $`S`$ is

```math
\frac{\mathbb E[F\cdot(\prod_{p\in S} B_p)F]}{\mathbb E F^2}. \tag{6}
```

To see this, independently average the shifts $`b=j_p/p`$ in Step 4, $`0\le j_p<p`$, adding them to test simultaneous divisibility. At any $`p`$ with nonzero $`j_p`$ the finite shear has elementary divisors $`p^{-1},p`$ over $`\mathbb Z_p`$, since its determinant is one and its largest denominator is $`p`$. Given the ordinary real frame, its finite part at each prime is independent Haar in $`SL_2(\mathbb Z_p)`$. Therefore the condition that a rational column be integral after the shear selects locally $`p^{-1}`$ times a uniform cyclic-index-$`p^2`$ sublattice in the original coordinates. Indeed the local determinant-one group acts transitively on primitive rows modulo $`p^2`$ specifying the kernel. Other shifts are integral at $`p`$ and leave this test unchanged. At different primes the choices are independent. The Chinese remainder theorem combines the kernels, giving exactly consecutive cyclic operations at the selected primes. For example, restrictions of a new primitive row modulo $`p^2`$ to any earlier unscaled lattice of index prime to $`p`$ are again uniform in a basis there. This proves (6).

6. **Step 6 [uses 2,5].** On the transforms use the notation

```math
\eta_r F(\Lambda)=r\sum_{z\in\Lambda} w(rz).
```

These rescalings compose by multiplying the arguments $`r`$ on the **test functions**. Counting sublattices through a vector gives

```math
T_p F=\frac{\sqrt p}{p+1}(\eta_{\sqrt p}+\eta_{1/\sqrt p})F,
  \qquad
B_p F=\frac1{p^2}F+
  \frac{p-1}{p(p+1)}(2I+\eta_p+\eta_{1/p})F. \tag{7}
```

Indeed a vector is in one of the index-$`p`$ sublattices if primitive modulo $`p`$, and in all of them if divisible by $`p`$. The same formulas apply to every rescaled test.

   Uniformly for $`r>0`$,

```math
|\mathbb E[F\,\eta_r F]|\ll \min(r,1/r). \tag{8}
```

For $`r\ge1`$, boundedness of $`F`$ and the ordinary first moment for $`|w(r\cdot)|`$ suffice. The needed first-moment upper bound by the planar integral follows directly by averaging on $`\Lambda_N`$, summing in $`n`$ then taking the horizontal Riemann sum and applying Fatou in the limit. For $`r<1`$, Poisson summation changes $`\eta_r F`$ to the transform with multiplier $`1/r`$ of the rotated Fourier test, since a unimodular plane lattice has dual equal to its quarter turn. Step 2 allows exactly the same first-moment estimate. Neither test has a term at zero.

7. **Step 7 [uses 5,6].** Write $`B_p=b_p I+d_p(\eta_p+\eta_{1/p})`$ in (7), so $`b_p=2/p+O(p^{-2})`$ and $`d_p=O(1/p)`$. By (8) the actual single probability differs from $`b_p`$ by $`O(p^{-2})`$. For distinct $`p<q`$, expanding the joint probability and subtracting the product of the two singles cancels both scalar and linear terms. The covariance is

```math
O\left(\frac1{pq}\left(\frac pq+\frac1{pq}\right)\right)
  =O(1/q^2)
```

by (8) on the four rescalings and on the single terms. Their sum is $`O(L)`$, proving (2), including small $`L`$ by the single-prime bounds. Along nested prime sets with $`L`$ growing at least quadratically in the sequence index, $`\omega/L\to2`$ almost surely by Chebyshev and summability. For Haar probability the independent divisibility indicators instead give limit one. This proves singularity.
