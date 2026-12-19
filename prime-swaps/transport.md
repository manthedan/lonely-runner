# Moving an incidence by a rational ratio

[Theorem and notation](README.md) · [Averaging](averaging.md)

## 1. The comparison measure

It suffices to work with fixed bounded intervals $`I_1,I_2,J`$ in the two sparse positions and the column. Indeed upper and lower mesh approximations to the varying intervals split the tests into finitely many label selections. For the first list encode the selections by setting some masks identically zero without changing $`W`$. The gaps in the products of the means are bounded by a constant times the mesh size by the uniform single intensities. Positivity and a countable extraction give the reduction. Use $`f_w(a)`$ on $`W`$ and $`g_d(n)`$ on $`V`$ as the two masks, including the selections. Use $`v,l,r`$ for the speed, numerator and horizontal selection bit of a column. Write $`y_1,y_2,z`$ for the three real errors.

Given the ordinary and structured observations $`\mathcal Z`$ of the column presentation, put $`R=r-\mathbb E[r\mid\mathcal Z]`$ at each column. In any integral of one column against a physical pair of sparse hits in the limiting law, the part with $`\mathbb E[r\mid\mathcal Z]`$ can be computed by the unmarked conditional pair identity. Moreover, in such integrals we may use $`R=r-\bar r(x,u)`$, where $`\bar r`$ is the horizontal selection density at the normalized real and profinite horizontal position $`(x,u)`$. Indeed after removing the sparse pair conditionally, the remaining integrals are of single columns against their coordinate tests. Their mean with the bit included is given by $`\bar r`$, by the [column incidence law](../multiplier-exchange/incidence.md#2-incidence-and-the-mark). We use this latter definition of $`R`$ throughout. In particular $`R`$ is preserved on moving the time and retaining the same column index.

Write $`\mathcal I`$ for expectation of the sum over one column and one pair of sparse hits at distinct centers, with the indicated tests. Include the given horizontal box and $`m\mid l`$ throughout. Our discrepancy in (3) is $`\mathcal I`$ with these intervals, masks and the factor $`R`$. When this factor is removed and the column is unmarked, comparison is with the following product measure.

* On each sparse list use mass $`1/N`$ per label, independent uniform finite numerator, and Lebesgue measure in the real error. Impose the specified masks. Use the limit of these measures.
* The column has the ordinary single intensity $`dx\,du\,dz\,dl`$ with Haar probability measures in the finite coordinates, subject to the stated box and $`m\mid l`$.

This follows from the [affine conditional pair identities](../slope-colors/affine.md#1-statement). It holds with arbitrary label selections, finite numerator tests and fixed error intervals, including finite sums of products of such tests. We may include arbitrary bounded label weights by finite meshes and approximation. We will only integrate sparse pairs defined by admissible masks. Whenever these masks are discarded for a bound by the product measure, this happens **after** the use of the identities. The [overlap argument](averaging.md#1-simultaneous-comparison) will allow such a bound for a union of different masks. All estimates below are uniform in the finite collections after taking the limit in $`N`$, with further extractions as necessary.

## 2. The source weight

By (1) labels outside $`W_0`$ cost $`o(1)`$ in the discrepancy, by the comparison measure. At any eligible prime $`q`$ and given column put

```math
\tau_q=l/v\bmod q \quad(q\nmid v),\qquad
\tau_q=0\quad(q\mid v),\qquad
C_q=1_{\{n\equiv d\tau_q\bmod q\}}.
```

For each first label $`w\in W_0`$ first insert the weight

```math
\frac1H\sum_{j,p\in S_j}
H_j\alpha_{jp}(w)1_{\{p\nmid d\}}.
```

Without the last indicator this is identically one. To justify the indicator, for each $`j,p`$ put

```math
a_{jp}=\lim_N \frac1N\sum_{w\in W}\alpha_{jp}(w).
```

By the [two-high calculation](../marked-profiles/shifts.md#2-two-high-labels-and-a-unit-after-normalization), the part with $`p\mid d`$ in the discrepancy, using the first weight $`\alpha_{jp}`$ and omitting $`H_j/H`$, costs

```math
O_\theta(a_{jp}p^{-c}+p^{-3})
```

for some $`c>0`$. Indeed both positions now have speeds divisible by $`p`$, and a retained hit can be lost on at most one of the $`p`$ shifts by multiples of $`m/p`$ by monotonicity. These are exactly the requirements on the masks in that calculation. Nonunit marker speeds cost $`O(a_{jp}/p)`$, and the leading term in the [broad residual bound](../marked-profiles/broad.md#1-statement) keeps the product of the means. This also follows as in the [estimate on two positions divisible by one prime](../prime-families/transfer.md#1-initial-cuts), using level sets to include the weights bounded by $`1/\theta`$. The second term is uniform. Since $`\sum_{p\in S_j}a_{jp}\le1/\theta`$, summing with $`H_j/H`$ gives $`o(1)`$.

Now replace the inserted weight by

```math
\frac1H\sum_{j,p\in S_j}\alpha_{jp}(w)
1_{\{p\nmid d\}}\sum_{q\in S_j} C_q. \tag{7}
```

Under uniform second numerator before its mask, given both labels and the column, $`C_q`$ are independent indicators with means $`1/q`$. Thus the change has mean zero and variance at most $`1/(\theta^2 H)`$ by disjointness of the prime sets. Since $`|R|\le1`$, comparison and Cauchy–Schwarz give an error $`O_\theta(H^{-1/2})`$.

At a term $`(j,p,q)`$ require both $`p,q`$ to be units of the column speed. This costs $`o(1)`$ in total. Indeed the nonunit probabilities under the column intensity are at most $`1/p,1/q`$ by eligibility and the congruence $`C_q`$ still costs $`1/q`$ for every column.

## 3. The first mask

For a fixed $`j,p`$ the varied first label is $`w=p b`$. Put

```math
B_{jp}=\{w/p:w\in W_0,\ p\mid w\}.
```

We can use a mask $`\widetilde f_b`$ of period $`b`$ at $`p b`$. In the original mask replace the $`p`$ valuation of the numerator $`a`$ by its minimum with $`\nu_p(b)`$. This prescription uses that the mask depends only on the gcd with $`p b`$, and is decreasing under divisibility of that gcd. Indeed a unit modulo $`p b`$ acts invertibly on residues and the monotonicity inequality holds in both directions. The new mask is monotone and periodic as claimed. At the same numerator it dominates $`f_{pb}`$, and differs from it only if $`p\mid a`$.

On the list $`B_{jp}`$ these masks retain at most one label per center. If several labels $`b`$ give a center $`c=a/b`$, one integer translate $`c+i`$ realizes all their truncated gcds simultaneously at the numerators $`b(c+i)`$. If $`c`$ has denominator divisible by $`p`$ in lowest terms, use $`i=0`$. Otherwise choose $`i`$ so that $`c+i`$ is a $`p`$-adic unit. At other primes the change is by a multiple of $`b`$. The putative winners would now be original winners at the same center $`(c+i)/p`$, proving the assertion. It follows also on a single dilation $`qB_{jp}`$ with the unchanged masks. The list $`B_{jp}`$ is sparse since dilating it by $`p`$ gives a subset of $`W`$.

Use these new masks for the $`(j,p)`$ terms. By comparison before and after and inclusion at $`pb`$, the error is $`o(1)`$ in total, by an extra $`1/p`$ in addition to the $`1/q`$ from (7).

## 4. The exchange and the second mask

For $`p\ne q`$ put $`\rho=p/q`$. At a term of (7) with $`C_q=1`$ and the two unit conditions choose $`i_0`$ a multiple of $`m`$ with $`l\equiv v i_0\bmod q`$. Set

```math
\begin{aligned}
  t'&=\rho(t-i_0)+i_0, & l'&=\rho(l-vi_0)+vi_0,\\
  w'&=q b,             & a'&=a+(q-p)b i_0,\\
  && n'&=\rho(n-di_0)+di_0.
\end{aligned} \tag{8}
```

The numerators are integral and $`C_p'=1`$. The first mask $`\widetilde f_b`$ and the column conditions persist. Both sparse centers move by the affine time change, so distinct centers remain distinct. The first error is unchanged, the other two are multiplied by $`\rho`$. The inverse uses the same representative and the ratio $`q/p`$. For $`p=q`$ use the identity and keep $`C_p`$.

First impose the second mask at **both** numerators. For $`p\ne q`$ put $`n_0=(n-di_0)/q`$. The two masks are then $`g_d(q n_0)`$ and $`g_d(p n_0)`$.
Their intersection gives an admissible mask for the time $`(t-i_0)/q`$ with error interval $`I_2/q`$. Indeed each mask on $`n_0`$ is periodic modulo $`d`$, is monotone and is at most $`g_d(n_0)`$. The center in the original time is $`q n_0/d+i_0=n/d`$. The [rational affine identities](../slope-colors/affine.md#1-statement) therefore apply for each fixed representative. The same reasoning works in reverse. The comparison uses an independent uniform $`n_0`$ and interval length reduced by $`1/q`$ on the source side.

In fact $`p\nmid d`$ gives $`g_d(p n_0)=g_d(n_0)\ge g_d(q n_0)`$. Hence there is no loss on the source side in requiring the intersection. On the target side replacing it by the target mask alone costs at most a constant times $`\delta_q/p`$ in the second position, where

```math
\delta_q=\lim_N \frac1N\sum_{d\in V}
\mathbb E_n[g_d(n)-g_d(q n)].
```

Use the target analogue of the preceding comparison with interval length reduced by $`1/p`$. The total cost under the weights of (7) and either bounded ratio is at most

```math
\ll \frac1H\sum_{j,p\in S_j} a_{jp}
\sum_{q\in S_j}\frac{\delta_q}p
  \ll_\theta \frac1H\sum_{j,q\in S_j}\frac{\delta_q}q
  \ll_\theta H^{-1/2}.
```

The last inequality follows by Cauchy–Schwarz under a uniform second numerator. Indeed $`\delta_q/q`$ is the limit of the label average of $`g_d(n)(1/q-1_{\{q\mid n\}})`$, and the sum of the centered indicators has variance at most $`H`$.

## 5. Jacobian and passage to the limit

The normalized source integral with both masks equals $`q/p`$ times the normalized target integral with both masks. For $`p\ne q`$ sum over $`i_0=m j`$ with $`0\le j<p q`$. Require $`l\equiv v i_0\bmod q`$ before (8), equivalently $`l'\equiv v i_0\bmod p`$ afterward. Each source occurrence appears $`p`$ times, each target occurrence $`q`$ times.
Changing to another allowed representative at a source occurrence changes target time by an integer multiple of $`m`$ and preserves every condition, and conversely on the target. For a fixed representative integrate over a source period $`m q`$, which maps to a target interval of length $`m p`$. These are periods of all the respective integrands with the representative fixed. There is no extra factor in the normalized averages.

To justify the equality on limiting incidences, first use continuous horizontal coordinate tests in place of $`\bar r`$ or retain the bit itself. In the equality at finite size cap both full unmarked column counts by a fixed integer, evaluating the two conditions at their corresponding times. These additional conditions have the same periods. Under the caps the integrals pass to joint limiting laws by uniform integrability of the affine sparse products. Use a joint extraction with all finitely many affine copies for the collection. Both full counts are finite almost surely in the limit for all representatives. Removing the caps is therefore justified there by comparison to the integrable products with the unmarked column windows, as in the [transfer for a single prime](../prime-families/transfer.md#2-the-exact-transfer). Bounded approximation on the horizontal coordinates gives the equality also for $`\bar r`$.

For reference the resulting target expression, up to $`o(1)`$ in (3), uses the following data, now writing $`u`$ for the target first label, under $`\mathcal I`$, summed over $`j,p,q`$ as in (7).

```math
\begin{array}{ll}
  \text{first position}&
    u=q b,\ b\in B_{jp},\quad \widetilde f_b(a),\quad y_1\in I_1,\\
  \text{second position}&
    d\in V,\ p\nmid d,\quad g_d(n),\quad y_2\in(p/q) I_2,\\
  \text{column}&(p q,v)=1,\quad z\in(p/q)J,\\
  \text{weight}& H^{-1}\alpha_{jp}(p b)\,(q/p)\, C_p\, R.
\end{array} \tag{9}
```
