# Joint marks and signed positions without elections

[Main results and proof index](README.md)

In [the three-list comparison](../angle-products/README.md#1-the-comparison) let the three lists, direction restriction, family $`\mathcal T`$ and sparsity assumption be unchanged. We remove all elections, meaning that any number of rows in the same direction may use a common center.

For each triple $`T`$ and each tuple

```math
e=(\gcd(m_i,k_i))_{i=1}^3
```

allow an arbitrary weight $`\psi_T(e)\in[0,1]`$ and intervals $`I_{i,T}(e)\subset[-K,K]`$. The numerator $`m_i`$ is the nearest integer to $`X_i\cdot t`$, with any fixed convention at ties.

**Theorem.** Keep the nonnegative measurable scores and the fixed cap $`K`$ on their sum at any time and any two fixed labels in specified positions. Suppose

```math
\mathrm{score}(T;t)\le
  \psi_T(e)\prod_i\mathbf1_{\{N(X_i\cdot t-m_i)\in I_{i,T}(e)\}}.
```

Then

```math
\sum_{T\in\mathcal T}\mathbb E_t\,\mathrm{score}(T;t)
  \le\frac1{N^3}\sum_{T\in\mathcal T}
\mathbb E_{\mathrm{ind}}\left[\psi_T(e)\prod_i|I_{i,T}(e)|\right]+o(1),
\tag{1}
```

where the last expectation takes independent uniform residues $`m_i\bmod k_i`$. In particular this covers raw hits with no conditioning on their centers.

## 1. Fourier estimate with a joint mark

The passage to dimension two in [the comparison §2](../angle-products/README.md#2-why-rational-coordinates-enter) applies. Indeed when a content is multiplied by $`b`$, the old gcd is obtained by taking the gcd of the new gcd with the old content, so all joint tests remain available. Use the stated split by sign, reflecting intervals where needed.

In dimension two let $`a`$ be the primitive integral normal of a triple and $`\ell=\sum_i a_i m_i`$. Use the notation $`H=\max_i|a_i|`$, $`L=H/N`$, $`G=\prod_{i<j}\gcd(a_i,a_j)`$ and $`W(G)=\exp(\sum_{p\mid G} p^{-1/2})`$. The sum at $`\ell=0`$ is $`o(1)`$ by [the same central reduction](../angle-products/angular-masks.md#1-integer-levels), dropping all mark conditions and keeping the full $`[-K,K]`$ and completion cap, as allowed by [the raw theorem](../central-unbounded/README.md#2-a-raw-estimate). Split the sign patterns instead of merging opposites throughout.

Partition $`[-K,K]^3`$ into a fixed fine rectangular mesh. For each triple and $`e`$, keep every cell meeting the prescribed box with weight $`\psi_T(e)`$, and set the weight zero elsewhere. This costs $`O_K(\text{mesh width})`$ in the total independent charge. Null cell boundaries are harmless. On each cell we now have one fixed box and a single joint weight $`f(e)`$.

As in [the level calculation](../angle-products/angular-masks.md#1-integer-levels), the unmarked probability at level $`\ell`$ for that box is $`w(\ell)/N^3`$, where $`w`$ has integral the box volume, support $`|s|\le3KL`$, supremum and total variation $`O_K(1/L)`$. Indeed in the formula there restrict the first two integrations to the specified intervals, and take the indicator that $`(-Ns-a_1y_1-a_2y_2)/a_3`$ lies in the specified third interval, where $`|a_3|=H`$. In particular the summed unmarked probability on $`\ell\ne0`$ is $`O_K(N^{-3})`$, even on the full box.

The normalized Fourier coefficient of $`f`$ on the product of residue groups depends only on the tuple of orders $`d=(d_i)`$ by invariance under units in each variable. Denote it by $`F(d)`$, zero if some $`d_i\nmid k_i`$. Then

```math
\sum_d |F(d)|^2\prod_i\varphi(d_i)\le1.
```

By [the conditional residue law and Ramanujan sum estimate](../angle-products/angular-masks.md#2-the-arithmetic-average), the conditional mean of $`f`$ on each level is

```math
\sum_{h\mid\operatorname{lcm}(k_i)} c_h(\ell) F(d(h)),
  \qquad d_i(h)=h/\gcd(h,a_i).
```

In fact the single congruence expansion tests $`f`$ against characters with exactly those coordinate orders. The $`h=1`$ term yields the independent charge in (1) on this cell with error $`O_K(1/L)`$ after scaling by $`N^3`$. Since $`\operatorname{lcm}_i d_i(h)=h`$, Cauchy and the displayed Parseval bound give error for the remaining terms on the nonzero levels at most

```math
O_K(L^{-1/10})
  \left(\sum_{h\ge1}
  \frac{\tau(h)^2 h^{1/5}}{\prod_i\varphi(d_i(h))}\right)^{1/2}
  \ll_K L^{-1/10} W(G)^{C_0}. \tag{2}
```

Indeed each prime power in $`h`$ occurs in full in at least one $`d_i(h)`$, in at least two if $`p\nmid G`$. Thus the local factor is at most $`1+O(p^{-4/5})`$ for $`p\mid G`$ and $`1+O(p^{-9/5})`$ otherwise.

Suppose now (1) fails by a positive constant along a subsequence. First fix a sufficiently fine mesh and then a sufficiently large $`C`$ in terms of that mesh. By (2) the scaled errors on all cells together are sufficiently small off the short triples

```math
H\le CN W(G)^C. \tag{3}
```

Hence there is a family of $`\gg N^3`$ short triples with

```math
\mathbb E_t\big[\mathrm{score}(T;t)
\mathbf1_{\ell\ne0}\big]\gg N^{-3} \tag{4}
```

on **each** triple, by the unmarked bound. Every further subfamily of size $`\gg N^3`$ must still contribute positive total mass on the nonzero levels.

## 2. A completion test

Fix any two nonparallel row labels. Use a common real lift of $`t`$, uniform on $`[0,B)^2`$ for an arbitrarily divisible integer $`B`$. Conditional on signed errors in these two positions, their numerators $`m_1,m_2`$ are independent uniform residues modulo $`B`$. Indeed their two linear forms are independent uniform on the torus of period $`B`$ by surjectivity. None of the scores or levels change under integral translations of $`t`$.

For integers $`u,v`$ not both zero, $`h\ge1`$, a nonzero integer $`j`$ of bounded absolute value, and $`D\to\infty`$, consider

```math
u m_1+v m_2-j=h\,d\,m_3 \tag{5}
```

for any integer $`m_3`$ and positive integer $`d\asymp D`$. Under the preceding law, taking $`B`$ a common multiple of all $`hd`$ considered, the probability of any such equality is $`o(1)/h`$ with uniform little-oh.

To see this, $`u m_1+v m_2`$ is uniform modulo $`B`$ on multiples of $`g=\gcd(u,v,B)`$. The residue $`j\bmod h`$ occurs only if $`\gcd(g,h)\mid j`$, hence with probability $`O(1/h)`$. Conditional on it, $`(u m_1+v m_2-j)/h\bmod B/h`$ is uniform in a residue class modulo $`g'=g/\gcd(g,h)`$.
Write this quotient as $`n`$. Its fixed gcd $`b`$ with $`g'`$ divides $`j`$, by $`g\mid hn+j`$. Now $`n/b`$ is uniform in a unit residue class modulo $`g'/b`$ within the group modulo $`B/(hb)`$. We may take $`B`$ divisible also by all $`hbd`$ for $`b\le|j|`$. If $`d\mid n`$, then $`d/\gcd(d,b)\mid n/b`$ and this last divisor is coprime to $`g'/b`$. All such divisibility tests have their ordinary joint frequencies by the Chinese remainder theorem. Their union has probability $`o(1)`$ by [the divisor-window estimate](../scale-mass/README.md), since $`b`$ is bounded. This proves the test.

Consequently, for any fixed first two labels, an aggregate list of $`O(H_*)`$ tests (5) with $`h\asymp H_*`$ costs only $`o(1)`$ conditionally. If every noncentral completion in a subfamily needs one of those tests, the sum of its expected noncentral scores for this pair is $`o(N^{-2})`$. Indeed the two hits cost $`O_K(N^{-2})`$ by independence and we use the completion cap on the union, irrespective of the number of possible labels per test. This reasoning also permits permuting the positions.

## 3. Triples spread over many directions

First suppose no single direction in any role carries $`\gg N^3`$ of the triples (4) on a subsequence. Discard rows of degree below a sufficiently small fixed multiple of $`N^2`$. This leaves a dense family on lists having uniformly $`o(N)`$ rows in each direction.

Apply [the inverse theorem](../angle-products/angular.md) to these short triples, as for [three separate lists](../angle-products/angular-line.md). We can keep $`\gg N^3`$ triples with all three rows in the common chart

```math
T X_i=q_i/z_i,\qquad q_i\in\mathbb Z^2,\quad
z_i\asymp D,\qquad \|Uq_i\|\le R,\qquad D R^2\ll N.
```

Indeed the proof in §6 there bounds the expected deviations of $`\log(z_i\|Uq_i\|^2)`$ and $`\log(\|Uq_i\|/z_i)`$ from common values by constants in each marginal of the surviving triple law. Keeping sufficiently large constant windows therefore keeps a positive fraction of the triples simultaneously. The ellipse and its double each contain $`O(R^2)`$ integral points. If $`D`$ is bounded, a fixed denominator in the sparse role has $`\gg N`$ rows and $`O(N)`$ possible sums, contradicting sparsity. Take $`D\to\infty`$.

Write $`A_i=\det(q_j,q_k)`$ cyclically, so $`|A_i|\le R^2`$ since $`|\det U|=1`$. On a noncentral triple hit,

```math
0\ne j=\sum_i A_i z_i m_i,\qquad
|j|\le(3K/N)\max_i|A_i z_i|\ll1.
```

Indeed the coefficient vector is an integer multiple of the primitive normal. It follows that some $`|A_i|\gg R^2`$. Partition by this choice, say $`i=3`$. For fixed first two rows each $`q_3`$ and $`j`$ now gives a test (5) with $`h=|A_3|`$, $`d=z_3`$, absorbing signs into $`m_3`$. There are $`O(R^2)`$ tests regardless of the number of possible denominators. By §2 the sum over this entire family is $`o(1)`$, contradicting (4).

## 4. Triples sharing a direction

It remains to handle $`\gg N^3`$ triples of (4) with a common third direction, after permuting roles. As in [the large-line count §1](../angle-products/angular-line.md#1-two-rational-coordinates) write

```math
X_1=(x_1,v_1),\quad X_2=(x_2,v_2),\quad X_3=(w,0),
  \qquad v_2/v_1=a/b,\quad S=|a x_1-b x_2|,\quad S/w=n/l,
```

in integral coordinates and fixed sign parts with positive $`v_1,v_2,w`$, reduced fractions, $`A\le\max(a,b)<2A`$ for dyadic $`A`$. Thus (3) implies

```math
\max(n,Al)\ll N W(nl)^C. \tag{6}
```

Keep only first pairs with $`\gg N`$ completions in our family, still retaining $`\gg N^3`$ triples. The bound $`|\mathcal S_A|\ll N/A`$ for the number of distinct $`S`$ and the saturation argument of [§§2–3 there](../angle-products/angular-line.md#2-a-ratio-estimate) use no election up to the point of obtaining a saturated band. More explicitly use (2) there only as an upper bound, and apply §3 through its penultimate paragraph. This gives a dyadic $`A`$ and two multiplicity bands each with $`O(A)`$ transverse values and $`O(N/A)`$ rows per value, supporting $`\gg N^2`$ retained pairs. Any fixed $`S`$ occurs for at most $`O(A^2 N/A)=O(AN)`$ pairs in those bands, by fixing both transverse values and $`x_2`$.

Put an edge between $`S,w`$ if this pair accounts for $`\gg AN`$ triples of the family in these bands, with a sufficiently small implied constant. There are $`O(N^2/A)`$ possible edges, so we keep $`\gg N^3`$ triples and $`\gg N^2/A`$ edges. By the same dyadic saturation and dense graph argument in §2 there, we retain $`\gg N^2/A`$ edges with

```math
S=z_1 r_1/s_1,\quad w=z_2 r_2/s_2,\qquad
r_i\asymp R_i,\quad s_i\asymp D_i,\quad R_1D_1\asymp N/A,\quad R_2 D_2\asymp N,
```

where the $`z_i`$ are fixed positive integers, the reduced ratio $`z_1/z_2=\alpha/\gamma`$ has bounded numerator and denominator, and

```math
n=\alpha r_1s_2,\quad l=\gamma r_2s_1,\qquad W(nl)\ll1.
```

Here one may apply that estimate directly to the retained graph since each edge satisfies (6) and the initial sizes and density have the same orders as in the saturation argument. In particular the bounded ratio coefficients come from the fixed-prime cost, before any use of the mask means. Equation (6) now implies $`R_1D_2\ll N`$ and $`R_2D_1\ll N/A`$, hence

```math
R_1\asymp R_2,\qquad D_2\asymp A D_1.
```

If $`D_2`$ is bounded, $`A`$ is bounded. Fixing one $`s_2`$ puts $`\gg N`$ third labels in a progression of length $`O(N)`$, forcing large energy. For the first two lists choose fixed transverse values supporting $`\gg N^2`$ pairs. They give only $`O(N)`$ signed differences $`a x_1-b x_2`$, forcing energy $`\gg N^3`$ on both lists by two Cauchy inequalities as at the end of the large-line count. This rules out any sparse role.

Finally take $`D_2\to\infty`$. On each noncentral hit in the retained family,

```math
0\ne j=\gamma r_2 s_1(a m_1-b m_2)
\pm\alpha r_1s_2 m_3,\qquad |j|\ll1,
```

by (6) and the bounded weight $`W(nl)`$. At fixed first pair the value $`S`$ and its representation are fixed. For each choice of $`r_2`$ and $`j`$ use (5) with $`h=\alpha r_1\asymp R_1`$ and $`d=s_2\asymp D_2`$. There are only $`O(R_2)=O(R_1)`$ tests. Again §2 contradicts (4), completing the proof.
