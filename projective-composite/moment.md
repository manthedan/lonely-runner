# Proof of the moment bound

[Theorem and notation](README.md#1-statement) · [Identities](identities.md)

## 1. The two inductions

Prove (1) by induction on $`k`$, with order zero given by [the mass bound](identities.md#4-two-geometric-bounds). Fix $`k\ge1`$ and $`\eta>0`$. The induction hypothesis at lower order is available for every positive exponent loss. In estimates with $`J\to\infty`$ write $`\lesssim`$ to allow multiplication by $`J^{o(1)}`$, uniformly in $`T`$, the coefficients and any upper cutoff on $`J`$. Implied constants and errors may depend on $`k,\eta`$ and on a sufficiently small fixed $`\delta>0`$ chosen below.

For $`J_{\max}\ge1`$ let $`B_*`$ be the least constant at least one making (1) true with right side $`B_* J^\eta U_k(J,W)`$ for all $`1\le J\le J_{\max}`$ and all allowed data. This is finite by the order-zero estimate and $`|F|\le2`$. We will bound it independently of $`J_{\max}`$. When applying its defining inequality we keep this constant explicit.

## 2. Separating prime factors

Expand the moment as a sum over $`2k`$ moduli $`q_i\in[J,2J]`$. Conjugations in the last $`k`$ positions are absorbed into the functions. In each tuple write

```math
q_i=c_i n_i,\qquad b=\prod_{i=1}^{2k} c_i,
```

where $`c_i`$ is made up of the full powers at the primes also dividing another $`q_j`$. Thus the $`n_i`$ are pairwise coprime and prime to $`b`$. Every prime of $`b`$ has exponent at least two. In a range $`B\le b<2B`$ there are $`\lesssim\sqrt B`$ possible tuples of $`c_i`$. Indeed $`b`$ has the form $`a^2 d^3`$, so there are at most $`\sum_d\sqrt{2B/d^3}\ll\sqrt B`$ values. For each, use the divisor bound. All numbers in these factorizations are polynomially bounded in $`J`$.

Fix a possible tuple of $`c_i`$. Put $`J_i=\max(1,J/c_i)`$. The remaining $`n_i`$ are in $`[J_i,2J_i]`$, with the original range condition imposed, and are prime to $`b`$. To separate their supports, color primes independently and uniformly by the $`2k`$ positions. In each position $`i`$ allow only $`n_i`$ whose prime factors all have its color, and insert a factor $`(2k)^{\omega(n_i)}`$ where $`\omega`$ counts distinct primes. Averaging over colors keeps exactly the pairwise coprime tuples with coefficient one. The inserted factors have size $`\lesssim1`$ since $`\omega(n_i)=o(\log J)`$ by the divisor bound. We can estimate uniformly at each coloring.

Use normalized sums in each remaining coordinate with factors $`1/J_i`$. Restoring the original normalization for this tuple costs a factor

```math
\prod_i(J_i/J)\asymp_k 1/b. \tag{6}
```

All color factors and range restrictions may now be included in the functions $`f_{i,n}`$ on $`\mathcal P_{c_i n}`$, which remain primitive with magnitudes $`\lesssim1`$.

## 3. Large shared product

Suppose $`b\ge J^\delta`$. We keep the original lattice sum. At fixed $`c_i`$ and coloring it is a product of $`2k`$ normalized averages summed against the Gaussian off $`\ell`$. For the $`i`$-th average

```math
A_i(x)=J_i^{-1}\sum_n f_{i,n}(x)
```

we claim

```math
\sum_{x\notin\ell}G_T(x)|A_i(x)|^{2k}
  \lesssim B_* J_i^\eta c_i^k U_k(J,W). \tag{7}
```

Write $`c=c_i`$. The test vanishes off primitive vectors modulo $`c`$. Split the latter according to their direction $`u\in\mathcal P_c`$. This direction defines a sublattice of index $`c`$, consisting of pairs reducing into its cyclic submodule, including nonprimitive residues. Write its points as $`x=S_u y`$ for an integral basis matrix $`S_u`$ of determinant $`c`$ and $`y\in\mathbb Z^2`$. On the original direction we have

```math
f_{i,n}(x)=f_{i,n}(u,S_u y\bmod n)
```

using the Chinese remainder theorem for $`\mathcal P_c\times\mathcal P_n`$ and our zero extension in the second variable. Each right side as a function of $`y`$ is primitive modulo $`n`$ since $`(c,n)=1`$ and $`S_u`$ is invertible there. For the absolute moment we can use this formula and enlarge to the full sublattice.

Use the defining estimate for $`B_*`$ at length $`J_i\le J`$ and matrix $`T S_u`$. This bounds the enlarged sum except for a single shortest line for this sublattice. On the missing lines use only the points in the original directions. They belong to a union of at most $`|\mathcal P_c|\lesssim c`$ lines, excluding the original $`\ell`$, and each point is counted just once. Since $`|A_i|\lesssim1`$, [the estimate on a union of lines](identities.md#4-two-geometric-bounds) bounds their total cost by $`\lesssim\sqrt{c W}`$. Summing over directions now gives

```math
\sum_{x\notin\ell}G_T(x)|A_i(x)|^{2k}
  \lesssim c B_* J_i^\eta U_k(J_i,W/c)+\sqrt{c W}.
```

Here $`c U_k(J_i,W/c)\ll_k c^k U_k(J,W)`$ and $`\sqrt{J W}\le U_k(J,W)`$ by the geometric mean. This proves (7).

Apply Hölder to the $`2k`$ factors and use (7). The normalization (6) and the number of tuples from §2 give an upper bound for this whole dyadic band of

```math
\lesssim \frac{\sqrt B}{B}\,
B_* J^\eta B^{1/2-\eta/(2k)} U_k(J,W)
  = B^{-\eta/(2k)} B_* J^\eta U_k(J,W).
```

Consequently the total for $`b\ge J^\delta`$ is $`o(B_* J^\eta U_k(J,W))`$.

## 4. Small shared product and the Fourier identity

Take $`b<J^\delta`$, with $`\delta<1/4`$. We bound the contribution for fixed shared data and colors, still using the normalized averages. Set $`C=\operatorname{lcm}(c_1,\ldots,c_{2k})`$. For each tuple of the remaining $`n_i`$, put

```math
n=\prod_i n_i,\qquad
g(x)=\prod_i f_{i,n_i}(x).
```

The product is a function on $`\mathcal P_C\times\mathcal P_n`$, extended by zero, and is primitive in the second variable since the $`n_i`$ are pairwise coprime. Apply [the primitive decomposition](identities.md#1-finite-lines) in the first variable. For each $`r\mid C`$ this gives a primitive function $`g_r`$ on $`\mathcal P_{Q}`$, $`Q=r n`$, with $`|g_r|\lesssim1`$. The original restriction to primitive residues modulo $`C`$ is still needed. By inclusion-exclusion at its remaining primes,

```math
\sum_{x\notin\ell}G_T(x)g(x)=
  \sum_{r\mid C}\ \sum_{\substack{d\mid C\\(d,r)=1}}
\mu(d)\sum_{x\notin\ell}G_{d T}(x)g_r(x).
```

Indeed for the term with $`d`$ dividing both entries, rescale by $`d`$ and use homogeneity since $`(d,Q)=1`$.

Put

```math
V=W/d^2,\qquad Q_0=r\prod_i J_i=r J^{2k}/b,\qquad
T'=(V/Q_0)d T,\qquad W'=Q_0^2/V.
```

Here $`Q_0\le Q\le 2^{2k} Q_0`$ and $`J^{2k-\delta}\le Q_0\le J^{2k}`$. By [Gaussian summation](identities.md#3-gaussian-summation), the term for this $`r,d`$ is

```math
\frac VQ\sum_{x\notin\ell}G_{(V/Q)dT}(x)g_r(x)
  + O\big(J^{o(1)}(1+V/Q_0)\big).
```

After the normalized sums in the $`n_i`$, the error costs $`\lesssim U_k(J,W)`$. We estimate the main term next.

## 5. The dual estimate

Write $`t=\log(Q/Q_0)=\sum_i\log(n_i/J_i)`$. After extracting $`V/Q_0`$, the weight is $`e^{-t}G_{e^{-t}T'}(x)`$. Multiply by a smooth compactly supported cutoff equal to one on $`[0,2k\log 2]`$. By Fourier inversion the result has the form

```math
\int_{\mathbb R} b_x(\tau)
\prod_i(n_i/J_i)^{\mathrm i\tau}\,d\tau,
  \qquad
|b_x(\tau)|\ll_k (1+\tau^2)^{-1}G_{c_k T'}(x)
```

for a fixed $`c_k>0`$, by two integrations by parts and Gaussian decay of the differentiated weights.

Use also the explicit decomposition of $`g_r`$ from (2) in [Identities](identities.md#1-finite-lines). For each $`x`$, $`g_r(x)`$ is a linear combination of products

```math
\prod_i f_{i,n_i}(u\bmod c_i,x\bmod n_i)
  \qquad(u\in\mathcal P_C),
```

using zero in any factor with nonprimitive second argument. The coefficients depend on $`x,r,C`$, are independent of all $`n_i`$, and have sum of absolute values at most $`\tau(r)`$, since they come from signed conditional averages. For $`x`$ not primitive modulo $`r`$ take all coefficients zero.

Thus at fixed $`\tau`$ it suffices to sum over at most $`\lesssim C`$ choices of $`u`$. For each choice the normalized sums separate into $`2k`$ factors

```math
J_i^{-1}\sum_{n_i}
(n_i/J_i)^{\mathrm i\tau}
f_{i,n_i}(u\bmod c_i,x\bmod n_i).
```

Each is an average of primitive functions modulo $`n_i`$. Bound two of these factors trivially by $`\lesssim1`$. Apply Hölder with the lower-order estimate to the remaining $`2k-2`$ factors against $`G_{c_k T'}`$ off $`\ell`$.

For $`k=1`$ use the mass bound alone. For larger $`k`$, use the induction hypothesis with exponent loss $`\delta`$ and $`J^{1-\delta}\le J_i\le J`$. This gives, for each $`u,\tau`$, a bound on the Gaussian sum of the absolute product of

```math
\lesssim J^{k\delta}\left(W'/J^{k-1}+J^k\right).
```

All interchanges are justified by the finite sums, integrable frequency bound and Gaussian decay. Integrating over $`\tau`$, summing in $`u`$ and restoring the prefactor thus costs

```math
\lesssim J^{(k+1)\delta}\frac V{Q_0}
  \left(\frac{W'}{J^{k-1}}+J^k\right)
  = J^{(k+1)\delta}
  \left(\frac{Q_0}{J^{k-1}}+\frac{V J^k}{Q_0}\right)
  \le J^{(k+2)\delta} U_k(J,W).
```

## 6. Closing the induction

The choices $`r,d`$ cost subpowers. The total of the weights (6) over the small shared tuples is also $`\lesssim1`$ by §2. Taking $`\delta<\eta/(2k+4)`$, the small shared product contribution is $`o(J^\eta U_k(J,W))`$. Section 3 already controls the other terms with a vanishing factor times $`B_*`$. The estimates are uniform in $`J_{\max}`$. For $`J`$ above a fixed threshold the ratio defining $`B_*`$ is therefore at most $`B_*/2`$. Below that threshold the mass bound gives a constant depending only on $`k,\eta`$. Taking the supremum bounds $`B_*`$ independently of $`J_{\max}`$, completing the induction and proving (1).
