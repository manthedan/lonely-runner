# Divisibility profiles on a rectangle

[Main results and proof index](README.md)

[Incidence operator](incidence.md) · [Realization](realization.md)

## 1. Choosing the two sublists

Use the operator $`C`$ of [Incidence §3](incidence.md#3-removing-the-diagonal) and a common finite factor $`1_{m\widehat{\mathbb Z}}(l)`$, for a fixed $`m\ge1`$. On either side restrict to any sublist of $`W`$ retaining the original election. Use a common real test $`\Phi_i(wy,z)`$ within that side, with $`\Phi_i`$ bounded and supported on a bounded rectangle. We may start with rectangles of constant weights. Suppose the pairing is nonzero. Multiply one side by a scalar of modulus one so that the real part is positive.

Put mass $`1/N`$ at the profile $`(\min(\nu_p(w),a_p))_{p\in\mathcal P}`$ of each label on its respective side. Take limiting measures $`\mu,\mu'`$ on the compact metrizable product of these finite spaces. Use a common extraction for all cylinder restrictions. The pairing restricted to these cylinders has a bounded kernel $`K`$ in the two profiles, with respect to $`\mu\otimes\mu'`$. Indeed (16) of [Incidence](incidence.md#4-a-size-bound-in-the-original-variables) bounds its absolute value on every rectangular cylinder by a fixed constant times the product mass. Refining to common finite partitions therefore gives a functional bounded on $`L^1`$ simple functions in the two profiles. Density and duality give the kernel.

There are measurable parts of positive measure on both sides on which the pairing remains nonzero and has strictly positive row and column averages, uniformly bounded below. To see this, choose $`\delta>0`$ with $`\operatorname{Re}K\ge2\delta`$ on a positive-measure set. Approximate this set by finite unions of cylinder rectangles. This gives a rectangle of arbitrarily high relative density of the set. Delete rows and columns with more than a sufficiently small fixed proportion of exceptions. For high enough initial density, less than a quarter of either part is deleted. Thus up to null sets each remaining row has $`\operatorname{Re}K\ge 2\delta`$ on at least $`80\%`$ of the remaining column part and conversely. By making the proportion of exceptions sufficiently small in terms of the bound on the kernel, we also ensure row and column averages at least $`\delta`$.

Realize these measurable restrictions by sublists at finite size. Approximate each part in measure by cylinder sets, taking the approximation index to infinity slowly enough for convergence of masses on every fixed cylinder. This can be done so that the upper limiting symmetric-difference mass from any fixed approximation is at most its limiting error in measure, by imposing all pairwise cylinder comparisons at each finite stage of the diagonal choice. By (13) of [Incidence](incidence.md#2-an-abstract-hilbert-space), such errors change the associated vectors by at most a constant times the square root of the error. On a further extraction including these new sublists, the pairing on fixed cylinders is therefore exactly that of the restricted kernel. Continue to denote the resulting restricted measures by $`\mu,\mu'`$.

## 2. The typical exponent at a prime

For $`p\in\mathcal P`$ sufficiently large and $`1\le h\le a_p`$ we have $`p\nmid m`$ and $`v\in p^h\mathbb Z_p`$. Let $`E_{p,h}`$ be the orthogonal projection averaging (15) over shifts supported at $`p`$ in $`p^{-h}\mathbb Z_p`$. It preserves the vertical cutoff and commutes with $`C`$.

If $`f`$ is restricted to labels with $`\nu_p(w)<h`$, its local support in (12) lies in $`p^{1-h}\mathbb Z_p`$. Thus $`\|E_{p,h} f\|\le\|f\|/\sqrt p`$ by Cauchy–Schwarz in the index-$`p`$ inclusion of balls. If instead $`\nu_p(w)\ge h`$ on this test, with limiting mass $`\lambda`$, then

```math
\|(1-E_{p,h})f\|\ll\sqrt{\lambda/p}.
\tag{17}
```

Indeed omit numerators divisible by $`p`$ at a cost $`O(\sqrt{\lambda/p})`$ by (13) with this residue condition. At the remaining numerators the local winner mask for each label is constant on its shell. Writing $`a^{(p)}`$ for the local coordinate of $`a`$, in the variable $`p^{h-1}a^{(p)}`$ the local factor at a speed with $`j=\nu_p(w)+1-h`$ is proportional to $`h_j`$ of [Annuli §1](annuli.md#1-the-finite-block). At $`j\ge2`$ the projection acts identically. At $`j=1`$ its complement has norm $`p^{-1/2}`$ on $`h_1`$ by (9) there, and all these labels have this same local factor. The norm before taking the complement is $`O(\sqrt\lambda)`$ by (13). This proves (17) uniformly in the threshold and the valuations.

On a pair of sublists on opposite sides of divisibility by $`p^h`$, with masses $`\lambda_1,\lambda_2`$, we have consequently

```math
|\langle C f_R,f_L\rangle|
  \ll\sqrt{\lambda_1\lambda_2/p}.
\tag{18}
```

Use the two orthogonal projections $`E_{p,h},1-E_{p,h}`$ in the pairing and apply the preceding inequalities to the corresponding entries. The proof requires no disjointness of the two families of centers.

Uniformly in $`h`$ the divisibility bits on the two sublists tend in probability to a common bit, which can depend on $`p,h`$. Here are details. On the region where the two bits differ, the integral of $`|K|`$ tends to zero by (18). Indeed approximate the measurable phase $`\overline K/|K|`$, taken as zero where needed, in $`L^1(\mu\otimes\mu')`$ by a fixed rectangular cylinder step function. Use (18) on each of its finitely many rectangles intersected with the two possible bit discrepancies, and use boundedness of $`K`$ for the approximation error. Take the majority bit on the column side. Each row with the opposite bit has $`\operatorname{Re}K\ge2\delta`$ on at least $`30\%`$ of the column part where the bits differ. Hence the total mass of those rows tends to zero. Repeating with the sides reversed gives a common majority and the assertion.

Write $`q,q'`$ for the exceptional masses relative to this bit, in units of $`N`$. Use the lower bound on row averages on the exceptional rows, (18) against the majority columns, and the kernel bound on the exceptional columns to obtain

```math
q\ll\sqrt{q/p}+q q'.
```

This implies $`q=O(1/p)`$, since $`q'=o(1)`$. The column argument gives the same bound on $`q'`$. By (1) of [the theorem](README.md#1-theorem), the majority bit at the threshold $`a_p`$ is zero for all sufficiently large $`p\in\mathcal P`$. Let $`e_p`$ be the last threshold with majority one, counting zero as such a threshold. By using the bounds at $`e_p`$ and $`e_p+1`$ we have proved

```math
0\le e_p<a_p,\qquad
\mu\{\nu_p(w)\ne e_p\}+\mu'\{\nu_p(w)\ne e_p\}\ll1/p.
\tag{19}
```

The assertion about equality to $`e_p`$ is well-defined on the truncated profiles because $`e_p<a_p`$.

## 3. The real tests

We prove on these two fixed sublists that the pairing is unchanged on applying $`D_c`$ to both sides, for each $`c>0`$. By the last estimate of [Incidence §4](incidence.md#4-a-size-bound-in-the-original-variables), taking $`c\to\infty`$ will contradict the nonzero pairing.

Write

```math
\omega=y/z,\qquad s=\log|z|,\qquad \sigma=\operatorname{sgn}(z).
```

The real change of variables is unitary with multiplier $`|z|`$, since $`dy\,dz=|z|^2\,d\omega\,ds`$ on each sign. Use the unitary Fourier transform in $`s`$ with kernel $`e^{i\tau s}`$, so $`D_c`$ acts by $`e^{-i\tau\log c}`$. We need only prove the pairing is zero when the two real frequency supports are in disjoint compact intervals. Indeed the two input maps from the real test spaces to $`\mathcal L`$ are bounded by (13) integrated in the base. Vanishing on disjoint compact bands makes the compressed operator between the real spaces commute with spectral interval projections, by exhaustion and the null endpoints. Bounded step approximation gives the asserted invariance.

For this vanishing use in each position the dense family of tests

```math
|z|^{-1}\phi(w y/z)\,g(\log|z|)\,1_{\{\operatorname{sgn}(z)=\sigma\}}
1_{m\widehat{\mathbb Z}}(l),
\tag{20}
```

apart from the original sparse masks and the fixed sublists. Here $`\phi`$ is smooth of compact support, and the transform of $`g`$ is smooth and supported in the interior of the frequency interval. We can require

```math
\|g\|_{L^2(|s|>L)}+\|g'\|_{L^2(|s|>L)}
  \ll \exp(-c_1\sqrt L)
\tag{21}
```

for some $`c_1>0`$. For density convolve any smooth frequency test of smaller compact support with the approximate identities in [the earlier real reduction](../marked-completion/profiles.md#4-the-remaining-operator-assertion). Explicitly use a rescaling of the law of the sum of independent uniforms on $`[-j^{-2},j^{-2}]`$, $`j\ge1`$. Its transform has the required decay by bounding the first $`\lfloor\sqrt{|s|/2}\rfloor`$ factors by $`1/2`$. For the derivative split the independent sum into the odd and even indices. Each transform has the same form of decay and each derivative is bounded by the first absolute moment. This proves (21). We can treat the two signs separately, as $`C`$ commutes with the sign of $`z`$.
