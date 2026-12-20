# The part at large values

[Main results and proof index](README.md)

## 1. Comparison of subtractions

In a single role with $`D\ge H^\gamma`$ let $`Z_i^*`$ be the one center of maximum absolute Poisson mass as in [Cluster Heights, Corollary 4](../cluster-heights/fourier.md#1-the-deduction), and $`R_i^*=G_i-Z_i^*`$. Thus with real lifts the mass at $`z`$ is

```math
E_{i,z}=\frac{M_i}{N}
\sum_{v:\ vz\in\mathbb Z}
|c_i(v)\widehat\psi_i(M_i v(z-t))|,
```

using the sublist in question and $`\widehat\psi_i(s)=\int_{\mathbb R}\psi_i(u)e(-us)\,du`$. The signed sum at the chosen center uses the same formula without absolute values.

Every center with mass greater than $`H^{-\eta+o(1)}`$, with suitable common slack, is selected in [Centers §2](centers.md#2-the-subtraction). Indeed outside the offset range use rapid decay. Within that range the denominator must pass the threshold on the original list. Each selected central contribution differs from its signed Poisson sum at the corresponding lift by $`O(N^{-C})`$ for any fixed $`C`$. For each involved label the other vertical integers have distance at least $`1/2`$ in phase and $`M_i`$ grows by a power. There are polynomially many selected terms.

Let $`E_i`$ be the sum of the selected masses except a largest one. Then

```math
|Z_i-Z_i^*|=|R_i-R_i^*|\le E_i+O(H^{-\eta+o(1)}),\qquad
E_i\lesssim D,\quad
\int E_i^2\lesssim H^{4\eta}(D/N)^2. \tag{10}
```

If the maximizer is unselected, both its mass and the largest selected mass are at most the stated small error. The square of the remaining sum is at most the sum of the ordered products at different centers, since the sum of its diagonal terms is bounded by the omitted maximum times the remaining sum. Thus (8) applies. In particular

```math
\int E_i^3\lesssim H^{4\eta}(D^2/N)\,D/N.
```

## 2. High products

Take $`W_i=R_i`$ for every role or replace any one by $`W_i=Z_i`$. Write $`\Lambda=\max_i|W_i|`$. For each fixed $`b>0`$ there is a fixed $`c>0`$ such that

```math
\int_{\Lambda\ge H^b}\prod_i |W_i|
  \ll H^{-c}D/N. \tag{11}
```

When $`D\ge H^\gamma`$, the estimate holds first for the starred terms with their own maximum. Indeed apply [Cluster Heights, Corollary 4](../cluster-heights/fourier.md#1-the-deduction) including [the additional ranges](../low-directions/README.md#1-the-enlarged-range) with upper multiplier parameter $`D'=\max_i M_i\asymp_*D`$. If a level $`H^b`$ were to contribute $`\gtrsim D/N`$, we would have $`D'\gtrsim H^b`$ and may apply the result with minimum level $`H^{b/2}`$, decreasing the exponent further if needed. The table holds with $`h_i\lesssim N^\beta`$ and $`D'/H^{b/2}\lesssim N^\alpha`$. This forces (2), impossible.

To transfer, where any $`|W_i|\le 10 H^{-\eta/2}`$ use (8) on the other two. Else each factor is at most four times either $`|W_i^*|`$ or $`E_i`$ by (10). When all chosen factors are starred use the preceding estimate at a slightly lower level. For every product with at least one $`E_i`$, bound its full integral as follows.

* With at least two such errors use (10) and the supremum bound $`\lesssim D`$ on the third position.
* With one error and two starred residuals use Hölder with exponent three, since $`\int |R_j^*|^3\lesssim D/N`$ by [Cluster Heights (19)](../cluster-heights/fourier.md#2-uniform-moment-bounds).
* With one error, a starred residual and a starred center, use

```math
\int E_i |R_j^*Z_k^*|
  \le \left(\int E_i^2|R_j^*|\int |R_j^*||Z_k^*|^2\right)^{1/2}.
```

The first integral saves a power over $`D/N`$ by (10) and $`|R_j^*|\lesssim D`$. The second is $`\lesssim D/N`$ by (20) of the same reference.

These all save powers since $`H^{4\eta}D^2/N`$ does. This proves (11) in this range.

## 3. Short scales

If $`D<H^\gamma`$, all central terms vanish by definition. The only product for (11) is $`G_1G_2G_3`$. If it violates the bound along a sequence with no power saving, $`D\gtrsim H^b`$. Temporarily use the preceding subtraction with an auxiliary width exponent $`0<\eta'<\min(b/100,\gamma/100)`$, writing $`Z_i',R_i'`$ for the resulting factors. The preceding high estimate applies to their three residuals. Moreover

```math
\int |Z_i'|^2\lesssim H^{-\kappa/2}D/N
```

after decreasing $`\kappa`$ to at most $`1/10`$ initially. Indeed $`q\nu_{i,q}\lesssim h_i H^{-\kappa/2}`$ on every selected denominator. This is immediate below $`h_i H^{-\kappa/2}`$. Above that bound use (5) and $`q\le h_i D H^{\eta'}`$. Insert this gain into the diagonal square calculation in (8). The other terms of (8) already save more.

Every product involving one of these central sums has absolute integral $`\lesssim H^{\gamma-\kappa/4}D/N`$ by the square bounds and a supremum bound on the last factor. Use twice the larger of $`|Z_i'|,|R_i'|`$ at each position on the original high event. The maximum among the chosen terms is at least $`H^b/2`$. This proves (11) also at the short scales.
