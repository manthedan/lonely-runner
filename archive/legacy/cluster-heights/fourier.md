# Subtracting a center in a smooth sum

[Main results and proof index](README.md)

## 1. The deduction

Let $`N^\epsilon\le M_i\le N^C`$, $`1\le h_i\le N^C`$, $`Y_i=N h_i`$ and $`V_i\subset[Y_i/2,Y_i]\cap\mathbb Z`$ with $`|V_i|\le N`$. Consider sums

```math
G_i(t)=\frac1N\sum_{v\in V_i} c_{i,v}
\sum_{m\in\mathbb Z}\psi_i(m/M_i)e(mv t),\qquad
e(x)=\exp(2\pi i x).
```

Take complex $`|c_{i,v}|\lesssim1`$, smooth tests of common compact support away from zero, with each fixed derivative bounded by a subpower. Use $`\widehat\psi(\xi)=\int\psi(u)e(-u\xi)\,du`$. Poisson summation assigns to each hit $`(v,n)`$ at center $`z=n/v`$ the value

```math
\frac{M_i}N c_{i,v}\widehat\psi_i\big(M_i(n-v t)\big).
```

Let $`Z_i`$ be the sum of these values at a single center maximizing the sum of their absolute values, using any measurable rule to break ties. Put $`R_i=G_i-Z_i`$. Such a maximum exists by absolute summability. Choose $`Z_i=0`$ for an empty list. One may work on $`t\in[0,1)`$ throughout.

**Corollary 4.** Take three such roles. Use $`B,D`$ with $`N^\epsilon\le B\le D\le N^C`$ and $`M_i\le D`$. Let $`U_i=R_i`$ for each $`i`$, or replace just $`U_3`$ by $`Z_3`$. Require the table in [Theorem 1](README.md#1-the-result) at $`(h_i,D/B)`$ for the residual roles. For a central third role only $`h_3\le N^C`$ is needed. Write $`\rho_i=|V_i|/N`$, $`\rho=\max_i\rho_i`$. Suppose $`\rho>0`$ and

```math
\int_{\max_i|U_i|\ge B}|U_1 U_2 U_3|\,dt
\gtrsim \rho D/N. \tag{16}
```

Then $`\rho_i\asymp_*1`$ and $`M_i\asymp_*D`$ for all three roles. For some $`B\lesssim A\le D`$, the residual roles satisfy (2) and (3) with the label and properness conclusions of Theorem 1 at the common scale $`M=D`$ and level $`A`$. If $`U_3=Z_3`$, the stronger [Proposition 3](axis.md) conclusions hold with $`L=D/A`$.

This extends the [high-level cubic argument](../cluster-planes/residual.md#2-products-of-three-residuals) and [one central factor argument](../axial-counts/products.md) using a different subtraction. No disjointness of neighborhoods of centers is needed.

## 2. Uniform moment bounds

Suppress the index on one list. Write $`E_z(t)`$ for the sum of the absolute values at $`z`$. We have

```math
|Z|\le\max_z E_z,\qquad
|R|\le\sum_{z\ne z_0} E_z\quad\text{for every }z_0.
\tag{17}
```

For $`z=a/q`$ in lowest terms, writing $`\nu_q=N^{-1}\#\{v\in V:q\mid v\}`$, rapid decay gives

```math
E_z(t)\lesssim M\nu_q (1+YM|t-z|)^{-k}
```

for every fixed $`k`$. Thus

```math
\int |Z|^2\le\int\sum_z E_z^2
  \lesssim \frac M{Nh}\sum_q q\nu_q^2
  \lesssim \rho_i M/N
```

since $`q\nu_q\le h`$ and $`\sum_q\nu_q\lesssim \rho_i`$ by divisors. The integrals for the fractions with fixed $`q`$ use all their integer translates of each residue. Parseval and the divisor bound on frequency multiplicity give the same estimate for $`G`$ and hence for $`R`$.

For every fixed $`\gamma>0`$ and $`U\ge N^\gamma`$ we have

```math
\Pr\{|R|\ge U\}\lesssim \rho_i^2 M/(NU^3). \tag{18}
```

Indeed take a sufficiently large subpower $`B_0\ge1`$ such that all terms with $`|v t-n|>B_0/M`$ contribute $`o(1)`$ even in absolute sum. This follows by taking each fixed positive exponent first for $`B_0`$ and a sufficiently large fixed decay order, then sending the exponent slowly to zero. By (17) the remaining count after any one center deletion is at least $`\gtrsim UN/M`$ on the indicated event. The raw mean for these hits is $`\mu=2\rho_i N B_0/M`$, smaller by a power. Use the [raw cubic tail](../raw-center-tail/tail.md#1-statement), with threshold a sufficiently small subpower multiple of $`UN/M`$, whenever this threshold is at least two.

If the threshold is below two, still there must be hits at two distinct centers. This event has probability $`\lesssim\mu^2`$. Indeed at each pair of labels $`v,w`$ count nonzero differences of centers on the grid of denominator $`\operatorname{lcm}(v,w)`$ with multiplicity $`\gcd(v,w)`$. The distance cutoff $`O(B_0/(Y M))`$ and the overlap length of this same order bound the total per pair by $`O((B_0/M)^2)`$. This suffices since $`UN/M\lesssim1`$ in this case.

Dyadic summation and the square estimate below $`N^\gamma`$, with $`\gamma`$ arbitrarily small, give

```math
\int |R_i|^3\lesssim\rho_i M_i/N,\qquad
\int_{|R_i|\ge N^\gamma}|R_i|^3\lesssim\rho_i^2 M_i/N. \tag{19}
```

For any two roles,

```math
\int |R_i| |Z_j|^2
  \lesssim \rho_i\rho_j M_j/N. \tag{20}
```

Use $`|Z_j|^2\le\sum_z E_{j,z}^2`$ and (17) excluding that same $`z`$ in $`R_i`$. This is the [nonzero residue estimate](../wiener-cubics/mixed.md#2-a-residue-sum-with-the-origin-removed) over the whole line in the offset. To give details, write $`t=z+u/(Y_j M_j)`$ with $`z=a/q`$ reduced. For a fixed label $`v\in V_i`$ let $`r=q/(q,v)`$, $`\lambda=v/(Y_j M_j)`$ and $`D_*=\max(M_i^{-1},\lambda)`$. For the remaining terms $`v z-n\ne0`$, relax $`a`$ to all residues. The differences run over $`l/r`$ for nonzero integers $`l`$, with multiplicity at most $`q/r`$.

For each difference, as in that estimate,

```math
\int_{\mathbb R}(1+|u|)^{-4}
M_i(1+M_i|l/r+\lambda u|)^{-6}du
  \ll D_*^{-1}(1+|l|/(rD_*))^{-2}.
```

To see this, multiply by the squared parenthesis on the right and use
$`1+|l|/(rD_*)\le(1+|u|)(1+M_i|l/r+\lambda u|)`$, then integrate either remaining factor. Summing over $`l\ne0`$ costs $`O(r)`$ by integration, hence $`O(q)`$ including the multiplicity. Summing over labels with the $`1/N`$ normalization and using the same estimate of $`\sum_q q\nu_{j,q}^2`$ as above proves (20).

## 3. Matching scales

Take dyadic absolute values $`A_i`$ of $`U_i`$ on a set of measure $`p`$ giving

```math
p A_1 A_2 A_3\gtrsim\rho D/N,\qquad
\max_i A_i\gg B.
```

All quantities are polynomially bounded above, the target on the right is at least $`N^{-2}`$ and negligible tiny values can be discarded. By (19) for all residual roles and (20) if there is a central role, all $`A_i`$ are comparable up to subpowers. Indeed in the three-residual case apply (19) at the maximum. In the central case (20) gives $`A_3\lesssim \min(A_1,A_2)`$ and then use (19) at the larger residual.

The high part of (19) now gives $`\rho_i^2 M_i\gtrsim \rho D`$ in each residual role. Hence $`\rho\asymp_*1`$ and $`\rho_i\asymp_*1`$, $`M_i\asymp_*D`$ in all the roles by (19) and (20).

Take $`A=\min(D,\max_i A_i)`$, still comparable to all levels by the trivial upper bounds. Then $`p\gtrsim D/(NA^3)`$. Use a common subpower $`B_0\ge1`$ to discard the absolute contributions outside $`|v t-n|\le B_0/D`$ in all roles, possible since $`M_i\asymp_*D`$. By (17) at least $`\gtrsim NA/D`$ hits remain after any one center deletion in each residual role. In the central role, if present, a single center must carry $`\gtrsim NA/D`$ hits.

Apply Theorem 1 and, if needed, Proposition 3 with $`M=D/B_0`$, level $`A/B_0`$, decreasing the lower exponent to $`\epsilon/2`$. The required measure changes by a subpower and the length $`D/A\lesssim D/B`$ lies in range. All table entries permit subpower upper losses, as seen from the limiting exponent tests in [Samples §2](samples.md#2-one-large-fourier-value) and the strict margins in the other estimates. This proves the corollary.
