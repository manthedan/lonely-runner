# Cancellation after fixing the short relations

[Main results and proof index](README.md)

Use [the frame formula](frames.md) under the auxiliary phase law in each factor. As in [the decomposition into nilmanifold tests and residuals](../ray-colors/colors.md#2-approximation-on-the-box), start with a continuous compact chart weight and bounded functions of finitely many horizontal index forms $`Tu`$. Combine terms on the same rational line in each factor. The layer indices are fixed on each chart. All arguments use a fixed number of forms, but this number can be arbitrarily large. We verify the two properties of that decomposition under the new phase law.

## 1. Single forms

Use the same decomposition $`f_N=g_N+r_N`$ on the original integer index box, with its measure of mass $`1/N`$ per site. For fixed approximations $`g_{N,j}`$ from the cited decomposition the errors $`g_N-g_{N,j}`$ tend to zero there in $`L^2`$ in the order $`N\to\infty`$, then $`j\to\infty`$. These errors also tend to zero in $`L^2`$ on any compact frame chart with a bounded continuous cutoff. Indeed take the good matrices for the relevant fixed nonzero column $`u`$. For prescribed $`Tu`$ use [the one-value bound](geometry.md#3-one-prescribed-value), then sum over $`O(P^D)`$ choices of $`W`$ and use the prefactor in (3) of [the frame formula](frames.md#2-the-unfolding). The contribution at any one value is $`O(1/N)`$ with constants depending on the goodness parameters. The omitted mass tends to zero with the exceptional proportion by [the mass comparison](frames.md#4-the-mass-of-the-exceptional-matrices), since the functions are bounded. This proves the assertion. In factors without prescribed relations use [the original decomposition](../ray-colors/colors.md#2-approximation-on-the-box) directly.

The other property needed is cancellation on an isolated rational line. Suppose the distinguished function is a residual $`r_N`$ in the indicated decomposition. After a fixed rational change of chart its argument can be $`Tu/b_0`$ for an integral nonzero $`u`$ and a positive integer $`b_0`$, and the other fixed color columns in this factor are nonproportional to $`u`$. The distinguished argument is integral wherever it is evaluated, by imposing fixed congruences. The other functions are arbitrary and bounded, including conjugates. Contributions from other factors can be separated by uniform approximation of compact frame weights by finite sums of products, since the auxiliary phases are independent across factors. We show that the expectation of every such test tends to zero.

## 2. The affine sum

Apply the sieve and restriction to good matrices as in [Frames §§3–4](frames.md#3-sieving-the-matrices). Use all the finitely many tests of [the transverse estimates](geometry.md) needed for the translations below. Keep the exceptional proportion fixed for now and fix the sieve cutoff. At each good primitive $`W`$ fix also a residue class of $`T`$ at a common fixed modulus $`l`$. Insert any further congruences to clear denominators there.

It suffices to prove, uniformly on these choices,

```math
\frac1{H_N}\sum_{T\in\mathcal T} a(T)\,r_N(Tu/b_0)
\prod_{\nu=1}^j f_{\nu,N}(Tv_\nu)=o(1),
  \qquad H_N=N^{k-s}/P^d. \tag{1}
```

Here $`\mathcal T`$ is the affine class $`JW=Z`$ in that residue class, and the $`v_\nu`$ are integral columns nonproportional to $`u`$. Denominators on other forms have been incorporated into the functions $`f_{\nu,N}`$. Take all functions bounded by one by rescaling. The weight $`a(T)`$ is a uniformly continuous function of $`BT`$ on a fixed compact range, with a common modulus of continuity, extended by zero outside a fixed box. The weights from (2) of the frame formula satisfy this uniformly in $`\Omega`$ and $`Z_*`$. By splitting into four parts we can take $`0\le a\le1`$. The normalized mass of this weight is bounded by [the counting bound](geometry.md#3-one-prescribed-value), also after increasing its box by any fixed factor.

When necessary add dummy constant factors on columns nonproportional to $`u`$ to ensure $`j\ge2`$. For each $`\nu`$ use [the translation lemma](geometry.md#2-translations-preserving-a-second-column) with $`v=v_\nu`$ and an arbitrary fixed small $`\rho>0`$. Average over $`h_\nu`$ uniform in

```math
\mathcal H_\nu=\{h\in g_\nu\mathbb Z^d:
|h_i|\le\rho L_i\},
```

where $`g_\nu`$ is bounded independently of $`N,\rho`$. Each chosen lift $`D_{\nu,h_\nu}`$ translates $`\mathcal T`$ onto itself. This changes $`a(T)`$ by at most $`\omega(\rho)`$, tending to zero with $`\rho`$, by the side-length bounds. The argument $`Tu/b_0`$ changes by exactly $`h_\nu`$, and $`Tv_\nu`$ does not change. Apply this to the $`\nu`$-th factor in turn. At each step the weight can be returned to $`a(T)`$ at total normalized cost $`O(\omega(\rho))`$. All constants may depend on the fixed goodness parameters and the number of forms. The enlarged box needed for these weight replacements is fixed independently of $`\rho`$.

After translating at step $`\nu`$, all remaining copies of $`f_{\nu,N}`$ from earlier steps have arguments independent of the new $`h_\nu`$. Apply Cauchy–Schwarz to the weighted sum over $`T`$ and all earlier shift variables, dropping these copies, and expand the square of the inner average with two independent copies $`h_\nu^0,h_\nu^1`$. The other factors now occur with both translations, conjugated in the second copy. Repeating on all forms, the $`2^j`$-th power of the left side of (1) in absolute value is bounded by

```math
\frac{C}{H_N}\sum_{T\in\mathcal T}a(T)\,\Phi(Tu/b_0)
  +O(\omega(\rho)),
```

where $`\mathcal C`$ means complex conjugation and

```math
\Phi(x)=
  \mathbb E_{h_1^0,h_1^1,\ldots,h_j^0,h_j^1}
\prod_{\alpha\in\{0,1\}^j}
\mathcal C^{|\alpha|}r_N\left(x+\sum_{\nu=1}^j h_\nu^{\alpha_\nu}\right).
\tag{2}
```

Only the increments on the distinguished argument enter this formula. In particular the lifts need not be additive. For every $`x`$ the quantity $`\Phi(x)`$ is nonnegative by taking the last pair of independent averages as a squared modulus. The one-value bound now bounds the first term by

```math
\frac{C'}N
\sum_{|x_i|\le C''L_i}\Phi(x).
```

## 3. Reduction to ordinary Gowers norms

Use the [linear mixed-radix encoding](../ray-colors/colors.md#3-cancellation-on-a-line) into a prime field of order $`p_*\asymp N`$, injective on a box containing all possible $`x`$, the increments, the support of $`r_N`$ and all the argument sums in (2). Denote by $`R_N`$ the corresponding extension of $`r_N`$ by zero. By the cited decomposition and cyclic inverse theorem, $`\|R_N\|_{U^j}=o(1)`$ for every fixed $`j\ge2`$. The encoded sets $`\mathcal H_\nu`$ have densities bounded below at each fixed $`\rho`$, uniformly in $`W`$, since the $`g_\nu`$ are bounded.

View (2) on this field and enlarge the sum over $`x`$ to the whole field by the same pointwise nonnegativity. With $`x`$ uniform, translate its base by $`\sum_\nu h_\nu^0`$ to obtain a cube average with independent increments $`h_\nu^1-h_\nu^0`$. Each increment has density relative to uniform measure given by the convolution of a normalized set indicator and its reflection. Its Fourier coefficients are nonnegative and have sum the reciprocal set density by Parseval. Expand these densities. For any fixed choice of additive characters on the increments, transfer a character to a pair of cube vertices by writing the increment as the difference of their arguments. This gives an ordinary multilinear Gowers cube, each function being $`R_N`$ times a linear phase. Each such function has the same $`U^j`$ norm as $`R_N`$ since $`j\ge2`$. The Gowers Cauchy–Schwarz inequality bounds the average by $`\|R_N\|_{U^j}^{2^j}`$. Summing the absolute Fourier coefficients costs a constant depending on $`\rho`$ and the fixed goodness parameters. This proves a bound tending to zero for each fixed $`\rho`$, uniformly in all the stated choices.

Take $`\rho`$ to zero after $`N\to\infty`$ to prove (1). The number of residue classes is fixed during these limits, and the normalization in the frame formula cancels $`H_N`$ and the $`O(P^D)`$ choices for $`W`$. Finally increase the sieve cutoff and then decrease the exceptional proportion to zero. This proves cancellation on the isolated line.

The same argument applies to the fixed rational transformations of [the common source charts](../ray-colors/frames.md#4-forms-on-the-index-matrices). All the matrix transformations used on the left preserve horizontal indices, and those on the right use fixed rational columns on a sufficiently fine ordinary principal cover. Continuous frame cutoffs with compact support suffice. Where required, further restrictions with Haar-null boundaries or a large compact source cutoff are justified by the ordinary limit of [Frames §1](frames.md#1-uncolored-limit-and-comparison-law) and boundedness of the tests.
