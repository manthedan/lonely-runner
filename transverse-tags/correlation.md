# Returning to the digits

[Discrete estimate](README.md#2-a-discrete-estimate) · [Compressed frequencies](levels.md)

## 1. Separation of real offsets

Use the retained sum (4) with phases aligned on the retained cells, of absolute value $`\gtrsim K`$. Apply [the formula (9)](levels.md#1-selecting-a-degree). On $`0\le u\le1`$ expand $`e(\Delta u)`$ in a Fourier series of period four after multiplying by a smooth cutoff supported in $`(-2,2)`$ equal to one on this interval. The coefficients $`c_r(\Delta)`$ on $`e(r u/4)`$ are $`\ll_a(1+|r|)^{-a}`$ for all $`a`$, uniformly for the bounded $`\Delta`$ here. Thus

```math
F(mx)=\sum_{r\in\mathbb Z}
c_r(\Delta)F\big((w+k)/p+r/(4Y)\big).
```

The coefficient has no dependence on $`j`$ or $`k`$. We may retain one translate $`F_0`$ and absorb coefficients into $`b_{z,p,m}`$, still bounded up to a constant, obtaining

```math
\left|\sum_{w}\sum_{(z,m)\to w}
\sum_{\substack{p\in\mathcal P\\p\nmid m}}
b_{z,p,m}\sum_{0\le j<p} a_{z,p,j}
F_0\big((w+(m j+I\bmod p))/p\big)\right|\gtrsim K. \tag{14}
```

This uses absolute summability of the suprema of the Fourier coefficients, with the bound on each divided out before choosing a term.

In particular, by the multiplicity $`\lesssim A`$ in (14) and [the degree bands (12)](levels.md#1-selecting-a-degree),

```math
\sum_{w,p,k}|F_0((w+k)/p)|\gtrsim K/A\asymp_* W D^2/\ell.
```

For each $`w`$, orthogonality in $`k`$ gives

```math
\sum_{p\in\mathcal P}\sum_{k\bmod p}|F_0((w+k)/p)|^2
  \le\frac{2D}{N^2}\sum_{v,v'\in V}
\#\{p\in\mathcal P:p\mid v-v'\}\lesssim D.
```

Each nonzero difference has boundedly many prime factors in the range and $`D\ll N`$. Thus Cauchy–Schwarz implies $`\ell\gtrsim D^{1/2}`$, so the degree is growing by a power.

## 2. The mean-zero estimate

For each fixed $`p,w`$ the function $`k\mapsto F_0((w+k)/p)`$ has mean zero by $`p\nmid v`$ on the list. Delete entries of magnitude above $`B_0/\ell`$ for a subpower $`B_0`$ chosen sufficiently large, and recenter the retained function. This costs a negligible fraction of the lower bound in (14). Indeed [the full-branch bound (13)](levels.md#3-using-all-branches) allows a diagonal choice making the deleted absolute sum, multiplied by $`A`$, negligible relative to the lower bound of (14), since $`A W D^2/\ell\asymp_*K`$. The centering costs at most the same, by the original mean zero and the permutation of all branches in (14). Denote the resulting function by $`g_{p,w}`$, of supremum norm $`\lesssim1/\ell`$. Center $`j\mapsto\overline{a_{z,p,j}}`$ as well, without changing the sum, obtaining $`f_{p,z}`$ of norm at most two.

There are $`\asymp_* W A\asymp_* (K/D^2)\ell`$ edges $`(z,m,w)`$ and $`\lesssim D`$ primes. The map on the digits in (14) is exactly $`j\mapsto mj+I`$. Consequently after multiplying $`g`$ by $`\ell`$ and normalizing these functions by at most subpower factors to norm at most one, we have

```math
\sum_{(z,m,w)}\sum_{p\nmid m}
|\langle \pi_p(H_e) f_{p,z},g_{p,w}\rangle|
\gtrsim D(K/D^2)\ell. \tag{15}
```

Here $`H_e`$ denotes that digit map, the sum uses $`p\in\mathcal P`$ and the functions now denote the normalized versions. The factor $`p`$ converting the branch sum to expectation is $`\asymp D`$.

## 3. Row hypotheses of the affine theorem

For a row $`z`$ let $`r_z`$ count the edges in (15) there. The sum of these counts from any $`J`$ rows is $`\lesssim P\sqrt{J W}`$ by (5) as in (8). Thus

```math
\sum_z r_z^2\lesssim P^2 W\asymp_*(K/D^2)\ell^2
```

by sorting and harmonic summation. We can drop rows with $`r_z`$ above a sufficiently large subpower multiple of $`\ell`$ in (15), paying at most half its lower bound.

Also drop rows with fewer than a sufficiently small subpower multiple of $`D^2`$ nonzero entries $`a_{z,p,j}`$. Indeed the norm of their centered $`f_{p,z}`$ is bounded by a constant times the square root of the fraction of supported digits at that prime, using a common normalization divisor at least one. Summing over $`p`$ at each such edge gives an arbitrarily small subpower multiple of $`D`$ by Cauchy–Schwarz. Use that the original edge count is $`\lesssim (K/D^2)\ell`$.

The remaining $`z`$ satisfy the assignment bound at scales $`X/D,K/D^2`$ by [compression (8)](../dense-completion/assignments.md#2-compression). Explicitly, each has $`\gtrsim D^2`$ original preimages counted with their multiplicities. A cover at denominator $`q`$ and width $`U`$ in units of $`D/X`$ lifts through all primes $`p`$ to denominators $`p q`$ and widths $`O(U)`$ in units of $`1/X`$, increasing costs by $`O(D^2)`$.
Thus (3) applies. Now use [Digit Graphs Theorem 1](../digit-graphs/README.md#1-the-result) with

```math
X'=X/D,\quad Y'=Y/D,\quad
K'=K/D^2,\quad R'=h\ell^2/D^2\asymp_* W
```

and the same $`P,D,\ell`$, decreasing $`\ell`$ to $`P`$ if needed by a subpower. We have $`K'/Y'=P^2/(ND)`$ saving a power and $`|m z-w-I|\ll1/Y'`$ as required. This contradicts (15) and proves [Lemma 2](README.md#2-a-discrete-estimate).
