# Concentration and interpolation

[Statement](README.md) · [Frequency comparison](comparison.md#3-returning-to-the-initial-pairing) · [Numerator weights](numerators.md)

## 1. Physical tests

We estimate (35) for $`a\le\lambda\le2a`$ uniformly. A useful cost scale is

```math
K_1=\exp(C\exp(10\epsilon B)),
```

for a sufficiently large fixed $`C`$. Any fixed power of $`K_1`$, even multiplied by $`\exp(O_K(e^{2\epsilon B}))`$, is $`R^{o(1)}`$ as $`B\to\infty`$.

Truncate each real factor $`b_0(s)`$ smoothly at $`|s|\le\exp(10\epsilon B)+1`$, leaving it unchanged up to one unit inside. By (24) and (25), with Cauchy over the initial pieces, the total cost in (35) is at most

```math
O_{f,g,K}(\exp(C_K e^{2\epsilon B}-c\exp(5\epsilon B)))
  =o(e^{-B}).
```

These bounds apply without frequency restrictions. As in [the physical tests for the telescope](../prime-telescope/early.md#1-physical-tests), separate the sparse and vertical real tests into factors bounded by one, supported in $`[-K_1,K_1]`$ and at total cost $`K_1^{O(1)}`$. Indeed before dilation the test as a function of the two errors $`X,z`$ is $`|z|^{-1}b_0(\log|z|)\phi(X/z)`$ on its chosen sign. Use a Fourier series in $`z`$ on that interval and two derivatives, bounded by fixed powers of $`K_1`$. Approximate sparse tests by step functions using the elected norm bound.

In a term for $`D\subseteq\mathcal E`$ put $`d=d_D`$ and let $`\mu_D`$ be the limiting mass per $`N`$ of the sublist for (10) before numerator restrictions. By (3)

```math
\sum_D\mu_D\le 2^{K e^{2\epsilon B}}. \tag{41}
```

Formula (10) includes $`d^{-1/2}`$. Thus the sparse window for the reduced labels in the second entry is at scale $`K_1`$, since the factor $`d`$ in the real argument cancels the dilation. The right sparse window and structural vertical window are at scale $`K_1 d`$, and the amplitude product is bounded by $`d^{-2}`$.

Replace $`A_\lambda f`$ by $`f_\lambda`$ as defined in [Numerators §1](numerators.md#1-the-local-action), keeping the truncation. By (38) the integrated error in numerator mass is $`O_K(R^{-1/2})`$. The [incidence estimate there](numerators.md#2-cost-in-the-incidence) now gives total cost

```math
O_K\left(K_1^{O(1)}R^{-1/2}\sum_D\mu_D\right)
  =o(e^{-B}).
```

Indeed at a base point the two sparse widths give $`O(K_1^2 d)`$ times the product of masses and the vertical width supplies another $`O(K_1 d)`$, canceling the $`d^{-2}`$ in the comparison.

## 2. A weighted sum of marks

Fix a **nonempty** $`D`$, so $`d>R`$. Write $`P=K_1d`$ and let $`r\ge3`$ be the horizontal dimension plus one. We abbreviate a finite type of a right sparse hit by $`s`$. It specifies the label data and numerator residues in (36), and may include separate bands of sparse real error. All tests at fixed type are finite residue tests on sublists. Use all types for the right enclosing count, retaining the election. Set

```math
\delta=1/(100r^2),\qquad
K_\lambda^{\mathrm{cap}}=\min(K_\lambda,d^\delta).
```

The error in this replacement in the pairing is at most $`K_1^{O(1)}e^{O(B)}\mu_D d^{-\delta}`$, by (39) and the physical estimate of §1. This uses the raw numerator law as a positive majorant of the retained numerator law at each label.

For an ordinary structural column $`i`$ on the layer let
$`\widetilde r_i`$ be its bit minus its conditional mean given $`\mathcal Z`$. In (14) of [the incidence definition](../marked-annuli/incidence.md#3-removing-the-diagonal), the centering of the bit may be replaced by this one. Indeed the conditional covariance before seeing the bit agrees with the conditional shared-center mean even given $`\mathcal Z`$, including all the finite residue restrictions. This is [the affine moment formula](../slope-colors/affine.md#1-statement). The single terms in that expansion now have zero expectation against $`\widetilde r_i`$, by [the marked single mean with residues](numerators.md#4-a-single-point-with-residues-on-a-plane). Thus we may integrate just the distinct-center term against this residual bit.

For each type take the sum

```math
R_s=\sum_i \widetilde r_i c_i
K_\lambda^{\mathrm{cap}}(s;\eta_i),
```

where $`|c_i|\le1`$ includes the two separated vertical tests, divisibility and $`H_D`$ on the structural column. All these coefficients are $`\mathcal Z`$-measurable. The sum runs over the layer in the horizontal box at integral numerators and vertical error of size at most $`P`$, excluding the zero column. Let $`T^*`$ be its enclosing unweighted count. If $`Y_s`$ counts distinct-center pairs between the right enclosing count of that type and the tested reduced labels with enclosing error window, our term is bounded by

```math
d^{-2}\mathbb E\sum_s |R_s|Y_s \tag{42}
```

apart from the already stated costs. The sparse real weights may be removed in absolute value after summing columns at each pair. For step functions this is a finite expansion, and the approximation of §1 suffices. All identities can first cap $`T^*`$ and exhaust the ordinary data since each fixed pair test has bounded conditional first moment there and $`\mathbb E T^*\ll P`$.

## 3. Concentration averaged over actual hits

Write $`Y_*=\sum_s Y_s`$. We have

```math
\mathbb E[Y_*\mid\mathcal Z]\ll K_1\mu_D P,
  \qquad \|Y_*\|_{5/4}\ll P^2. \tag{43}
```

The first bound is the unmarked distinct-center formula. For the second dominate the two enclosing lists separately by their counts of distinct centers, using a fresh election among the reduced labels if necessary. Each has $`L^{5/2}`$ norm $`O(P)`$ by [the finite sparse tail bound](../ratio-root/unequal.md#1-statement) as in [the broad interval calculation](../prime-broad/average.md#4-two-broad-lists), giving (43).

Use the good and bad frames of [the broad vertical interval estimate](../marked-profiles/broad.md#2-removing-short-vectors), with $`\xi=1/(16r^2)`$. On bad frames $`\mathbb E[T^*1_{\mathrm{bad}}]\ll P^{1-\xi}`$. Thus by (43) and $`|R_s|\le d^\delta T^*`$ their cost in (42) is at most $`K_1^{O(1)}\mu_D d^{\delta-\xi}`$. This saves a power since $`\delta<\xi`$.

On good frames $`T^*`$ is bounded by a fixed power of $`P`$. We claim

```math
\Pr\{\text{good frame and some occupied type }s
\text{ has } |R_s|>d^\delta P^{1-1/(4r)}\}
  \ll_A P^{-A} \tag{44}
```

for each fixed $`A>0`$. Occupancy means that the right enclosing count $`X_s`$ of that type is positive. We give the details as the number of possible types is very large.

Use [the parallel line partition](../marked-profiles/broad.md#3-parallel-lines-on-a-good-frame) after rescaling the frame. There are $`O(P^{(r-1)/r+r\xi})`$ lines, each with $`O(P^{1/r+\xi})`$ columns. Except on the possible line through zero these columns are on distinct rational lines in one rational plane of the extended frame. For each fixed type, on each such parallel line the summands of $`R_s/d^\delta`$ are bounded by one, centered and mutually independent conditionally on $`\mathcal Z`$ by the plane law. Their sum has conditional $`L^{2k}`$ norm $`O_k(P^{(1/r+\xi)/2})`$ for every positive integer $`k`$, by expansion. The same bound holds using conditional probability with density

```math
X_s/\mathbb E[X_s\mid\mathcal Z]
```

for positive denominator. Indeed the conditional mean of $`X_s`$ given $`\mathcal Z`$ and **all** the marks on this plane is still the same constant by [Numerators §4](numerators.md#4-a-single-point-with-residues-on-a-plane). This suffices for each line separately. Sum the norms by the triangle inequality under this one probability, using the trivial length bound for the exceptional line. The result is

```math
O_k(P^{1-1/(3r)})
```

by the indicated sizes and the choice of $`\xi`$. Therefore on good frames the conditional expectation of $`X_s`$ on the event in (44) for its own type is at most $`O_k(P^{-k/(6r)})\,\mathbb E[X_s\mid\mathcal Z]`$. This includes types of zero mean. Sum over types using $`\sum_s\mathbb E X_s\ll P`$ and choose $`k`$ large. Since a positive count is at least one this proves (44).

On (44) use the polynomial bound for $`T^*`$ and Hölder with (43), obtaining cost $`O(d^{-3})`$ in (42) by choosing $`A`$ sufficiently large. Elsewhere on good frames use the threshold in (44) and (43) directly. We get for some $`c>0`$ depending only on dimension a cost per nonempty $`D`$, including the cap error and bad frames, bounded by

```math
K_1^{O(1)}e^{O(B)}\mu_D d^{-c}+O(d^{-3}).
```

Sum by (41), $`d>R`$ and distinctness of the products $`d_D`$. The cost is $`o(e^{-B})`$, also after the separation of the real variables in §1.

## 4. Recovering the empty coefficient

We have reduced (35) to its empty term with $`f_\lambda`$. In that term restore the truncations and use $`g`$ in place of $`g^{(2B)}`$ by (9). These changes cost $`o(e^{-B})`$ by (40) and the same bound on the truncated tail with its extra $`L^2`$ decay, since the numerator calculation is independent of the scalar real factor. For

```math
F_B(t)=\langle C f_t,g\rangle
```

we have therefore proved

```math
\sup_{a\le t\le2a}|F_B(t)|\ll e^{-0.8 a B},
  \qquad
  \sup_{|t|\le8a}|F_B(t)|\ll e^{200a^2B}, \tag{45}
```

the second bound by (40). The function is analytic throughout this disk by the finite expansion of (36). Its value at zero is $`\langle C f,g\rangle`$, independent of $`B`$.

Interpolate at $`n=\lfloor aB/100\rfloor`$ equally spaced nodes including both endpoints of $`[a,2a]`$. At zero the sum of the absolute Lagrange coefficients is at most $`(4e)^{n-1}`$, by the spacing $`a/(n-1)`$ and the factorial bound $`(n-1)!\ge ((n-1)/e)^{n-1}`$. The error at zero is at most $`3^{-n}`$ times the second supremum in (45), by the Cauchy remainder on $`|t|=8a`$. Indeed each of the $`n`$ distance ratios is at most $`2a/(6a)`$. Both bounds tend to zero after (45), since $`a=10^{-7}`$. This proves (4).

Finally the [real dilation and size argument](../prime-moving/completion.md#4-two-column-marks-and-the-conclusion) implies (2) for the fixed intervals and bit selection, contradicting the discrepancy in [Reduction §1](reduction.md#1-starting-with-a-discrepancy). Namely (4) gives invariance of the pairing under simultaneous normalized real dilation, while its absolute value is bounded by a constant divided by the dilation factor on the physical rectangle tests. The single terms vanish with the centered bit by the marked first moment. The same cited argument gives the passage to arbitrary intervals and bounded weights, elections on finite layer sets and approximation by deleting a small proportion of the sparse list. This proves the theorem.
