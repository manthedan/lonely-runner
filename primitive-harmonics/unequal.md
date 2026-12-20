# A smaller coefficient

[Main results and proof index](README.md)

## 1. The count

**Lemma 4.** For polynomially bounded lists as in (1), write

```math
|A|,|B|,|C|\quad\text{in nonincreasing order as}\quad
H_1,H_2,H_3.
```

Require $`ABC\ne0`$, $`[H_i]=\alpha_i`$, and $`[D_0]=1+\beta`$ uniformly, where

```math
0\le\alpha_3<\alpha_1<\beta,\qquad
\alpha_2+\alpha_3<1. \tag{19}
```

Then the total count is $`\le N^{2+\alpha_1-\delta}`$ for some fixed $`\delta>0`$. All multiples and both signs are allowed. This result does not require a row of the table.

Suppose otherwise. Keep $`\gtrsim N^2 H`$ records with $`H=N^{\alpha_1}`$ and the permutation fixed. Normalize as in [Grids §1](grids.md#1-normalization), keeping the assertion through the choice of scales but now with coefficient sizes $`M_i\asymp_*N^{\alpha_i}`$ and label sizes $`Y_i`$. We have $`\max Y_i\asymp_*N^{1+\beta}`$. At least two products $`Y_i M_i`$ have the same exponent as $`X=\max_i Y_i M_i`$ since the terms sum to zero. The $`Y_i`$ may even be smaller than $`N`$.

Use (6) with $`d=1`$ only, dropping the cutoff on the coefficient gcd. The resulting integral, averaged over weights and multiplied by $`N/H`$, is still $`\gtrsim1`$ by the assumed count. The weights select $`\gcd(v_1,v_2,v_3)=1`$ as before.

## 2. One central factor or none

For $`\alpha_i>0`$ use the single maximizing center decomposition $`G_i=R_i^*+Z_i^*`$ from [High §1](high.md#1-comparison-of-subtractions). At $`\alpha_i=0`$ put $`Z_i^*=0`$, $`R_i^*=G_i`$. We will use

```math
\begin{aligned}
  \int |G_i|^2+\int\sum_z E_{i,z}^2 &\lesssim M_i/N,\\
  \int|R_i^*|^3 &\lesssim M_i/N,\\
  \int |R_i^*||Z_j^*|^2 &\lesssim M_j/N
    \qquad(\alpha_i>0).
\end{aligned} \tag{20}
```

Here $`E_{i,z}=0`$ by convention in the case $`\alpha_i=0`$. These are [the uniform moment estimates](../cluster-heights/fourier.md#2-uniform-moment-bounds). We check the size assumptions when $`h_i=Y_i/N<1`$. Parseval for $`G_i`$ applies to the nonzero polynomial frequencies. The envelope square uses $`\sum_q q\nu_{i,q}^2\lesssim h_i`$ from $`q\nu_{i,q}\le h_i`$ and divisors, also true for these $`h_i`$.

The residual cube there uses only $`M_i`$ polynomial of positive exponent, the square and the raw tail at radius $`\lesssim1/M_i`$, including the distinct-center estimate below count two. These raw bounds are independent of label sizes. The mixed residue estimate uses a positive real slope $`v/(Y_j M_j)`$ of arbitrary size, followed by the same envelope square bound. Finally, when $`\alpha_i=0`$ the residual cube follows just by $`\sup|G_i|\lesssim1`$ and the square bound.

The integral of the absolute product of the three residuals therefore saves a power over $`H/N`$, by Hölder and the inequality $`\alpha_3<\alpha_1`$. For a single central factor, if one residual has positive multiplier exponent, label it $`j`$, let $`k`$ be the other and $`i`$ the central role. By Cauchy and Hölder,

```math
\int |Z_i^* R_j^* R_k^*|
  \le \left(\int |Z_i^*|^2 |R_j^*|
  \int |R_j^*| |R_k^*|^2\right)^{1/2}
  \lesssim\frac{M_i^{1/2}M_j^{1/6}M_k^{1/3}}N.
```

This again saves a power. If both residual exponents are zero, use the supremum on one residual and the square bounds on the other two positions, giving $`\lesssim\sqrt H/N`$.

## 3. Removing the dependence of the maximizer on the weights

It remains to estimate the three terms $`Z_i^* Z_j^* G_k`$ and the triple-central product, since the terms with at least two central positions together equal the sum of those three terms minus twice that product. We must average the weights to use the gcd condition. The identity of a maximizing center can depend on the weights.

Take $`0<\eta`$ sufficiently small that $`M_i\ge H^{10\eta}`$ for every $`\alpha_i>0`$, and $`H^{4\eta} M_2 M_3/N`$ saves a power. In the following comparison use real lifts on $`[0,1]`$.

Select the centers $`z=a/q`$ in lowest terms with

```math
M_i\nu_{i,q}\ge H^{-\eta},\qquad
|t-z|\le H^\eta/(Y_i M_i),
```

only in roles of positive multiplier exponent. Denote by $`J_{i,z}`$ the signed Poisson sum at that center if selected, and zero otherwise. Its envelope $`P_{i,z}`$ is $`E_{i,z}`$ if selected and zero otherwise. The estimates in [Centers §2](centers.md#2-the-subtraction) with scale $`M_i`$ in each role give

```math
\int\sum_{z\ne z'}P_{i,z}P_{j,z'}
  \lesssim H^{4\eta} M_i M_j/N^2,\qquad
\int\left(\sum_z P_{i,z}\right)^2\lesssim M_i/N. \tag{21}
```

Indeed the weighted arc cost is $`\lesssim H^{2\eta} M_i/N`$ in this role, since $`q\le h_i M_i H^\eta`$. The arcs have radius $`o(1)`$ also for $`Y_i=1`$. The diagonal square follows from (20). For $`[M_i]<1`$ the unequal contribution in the square is also $`\lesssim M_i/N`$, taking $`\eta`$ sufficiently small. For $`[M_i]\ge1`$ we can simply bound the unequal contribution by $`\lesssim 1`$. Indeed integrate the two envelopes using dyadic offset ranges in units of $`1/(Y_i M_i)`$ with rapid decay. Their weighted arc costs per role summed over these ranges are $`\lesssim \sum_q q\nu_{i,q}/Y_i\lesssim1`$ by $`q\le Y_i`$ when $`\nu_{i,q}>0`$. Every omitted center has mass $`\lesssim H^{-\eta}`$ by rapid decay or the threshold.

We may thus replace a maximizing term by zero when its center is unselected, at absolute integral cost $`\lesssim H^{-\eta} H/N`$ per product, by (20) and Cauchy on the other two factors. After that replacement, up to an additional absolute error bounded by

```math
3\sum_{z\ne z'} P_{i,z} P_{j,z'}+H^{-\eta+o(1)}\sum_z P_{j,z} +H^{-\eta+o(1)}\sum_z P_{i,z},
```

we may replace $`Z_i^* Z_j^*`$ by $`\sum_z J_{i,z} J_{j,z}`$. Indeed the chosen product itself, when present at unequal centers, is covered by this error. If the role $`i`$ maximizer is selected, each extra diagonal product at a center different from that maximizer is bounded by the product of that maximizer's mass and the corresponding mass at $`j`$. The symmetric argument applies if the extra center differs only from the selected maximizer at $`j`$.

If any maximizer is unselected, its small mass bounds the corresponding factor in every diagonal product, giving the last two terms. Multiply by $`G_k`$ and integrate. The first term costs $`\lesssim H^{4\eta} M_1 M_2 M_3/N^2`$ by (21) and $`\sup|G_k|\lesssim M_k`$. The last two cost $`\lesssim H^{-\eta} H/N`$ by (20)–(21).

For all three maximizing factors replace their product by $`\sum_z J_{1,z} J_{2,z} J_{3,z}`$ at the same integral cost. If the selected maximizers disagree, use two unequal factors and a supremum bound on the third. Each extra diagonal term can be charged to a differing selected maximizer as before, with the unused factor bounded by its supremum. For an unselected maximizer use its small bound and apply (21) to the product of the other two sums. This justifies both replacements with a power saving over $`H/N`$.

## 4. The diagonal

Now average the weights. Every surviving label triple has gcd one. The signed Poisson sums at a selected common center are linear in their label weights. Each contribution before the weight normalization is bounded by a rapidly decreasing envelope at scale $`1/(Y_i M_i)`$ of height $`\lesssim M_i`$. Since two products $`Y_i M_i`$ have the exponent of $`X`$, at least one of any two central positions has decay at scale $`\lesssim1/X`$.

For three central positions the denominator is one. For two and $`G_k`$, apply the Ramanujan sum calculation of [Centers §3](centers.md#3-terms-with-two-central-positions) at each of the subpower many denominators dividing both central labels. At each real offset the two center multipliers and arc decisions are independent of the reduced numerator, and summing over the integer translates unfolds the offset integral over the line. The remaining label is coprime to the denominator. Its total cost after the numerator sum is $`\lesssim M_k`$, including $`M_k\asymp_*1`$. Hence in either case the integral is bounded by

```math
\lesssim \frac{M_1 M_2 M_3}X
  \lesssim \frac H N\,\frac{N M_2}{\max_i Y_i},
```

using $`X\gtrsim M_3\max_iY_i`$. This saves a power by (19), proving Lemma 4.
