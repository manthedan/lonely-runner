# Keeping the original winner tests on a plane

[Main results and proof index](README.md)

We prove [Planes (3)](planes.md#1-data-and-conclusions). Keep all its notation, in particular the outer parameter P, step G, row denominator multiplier D, and primitive height H after multiplying the rows by D. Write $`f_v(m)`$ for the actual winner mask at v. It is a zero-one function decreasing under divisibility of the numerator gcd. The third position has mark one. We begin with fixed intervals in each role, allowing sublists. We can use a fixed smooth majorant in $`[0,1]`$ supported on a slightly larger interval in each position.

## 1. Smaller integer labels

If both winners are shifted, first restrict to $`\lambda\ge\delta`$ for a fixed $`\delta>0`$, where $`\lambda`$ is the shortest nonzero length in the linear lattice of the observed box. The upper limit of the cost tends to zero as $`\delta\downarrow0`$ by the Haar law and uniform integrability of the two-winner product by [Lifts](lifts.md). As in [Rational planes, transfer §2](../rational-planes/transfer.md#2-transfer-with-the-winner-masks), use a horizontal basis $`B_0`$ of determinant $`1/N`$ with its coordinates on the scales of the lengths, and use $`C=D C_1`$ for the integral structural matrix after clearing denominators. If $`T=[c_x\ c_y]`$ is the matrix of the two winner rows and $`m'`$ their two numerators, the central lattice uses the character

```math
j\longmapsto(m')^{\mathsf T}T^{-1}Cj\bmod1
```

and the error functional given by the same formula with $`m'`$ replaced by the two errors. Its shortest length $`\lambda_C`$ is at least $`\lambda`$, since each of its points is in the linear lattice. Use the majorant $`V_\delta^2`$ from [Plane kernels §3](plane-kernels.md#3-the-compact-cutoff). This weight depends only on the two winners, the presentation and their numerators and errors. In particular common multiplication of the rows and C does not change it.

If only one winner is shifted, omit both the cutoff and this weight. Use the shifted winner and the shifted raw selection first in the planar comparison.

Omit the central levels and make the cuts of [Planes §§2–3](planes.md#2-the-cuts). For a product of the three specified denominators $`d_v`$ take

```math
F=[d_x,d_y,d_z,G/J_0],\qquad Q=G/F,\qquad w_v=v/Q,
```

where $`J_0`$ divides all physical presentation coefficients as in Planes §1. The integer F is subpower, and $`w_v\le NP^{1+o(1)}`$. Every common integer shift of the numerators by the vector of $`w_v`$ preserves the central lattice and hence $`V_\delta^2`$. Indeed $`(w_x,w_y)T^{-1}C`$ is the original linear coefficient row divided by Q, an integer row. The errors and nonzero-level conditions are also invariant upon the corresponding common time shift.

In the notation of [Lifts §1](lifts.md#1-normalization) take $`L=\log P`$, $`\ell_0=\log L`$, $`z=L^{1-1/\sqrt{\ell_0}}`$ and $`k_p=\lceil2\log L/\log p\rceil`$. For every $`p\mid Q`$ with $`p\le z`$ we have $`p^{k_p}\mid w_v`$ since $`w_v`$ is a multiple of the normalized numerator $`a_v=v d_v/G`$. Remove the exceptional event of that section at negligible cost, using the cap at the winner pair and uniform integrability.

Use [the common division of the scores](lifts.md#6-fixed-denominators-in-an-arithmetic-comparison) at Q. Including $`G/J_0`$ in F preserves that argument by the last divisibility observation. Explicitly at $`Qt\bmod1`$ use the projected mark

```math
\bar f_v(m)=Q^{-1}\sum_{j\bmod Q} f_v(m+w_v j).
```

It is decreasing in $`(w_v,m)`$, takes values in $`[0,1]`$ and has the same mean on uniform residues modulo $`w_v`$ as the actual mark has modulo v. The averaged score after the cuts is at most $`1+o(1)`$ times the product of the two projected marks and the indicated geometric tests and majorant. The distinct-center condition ensures all pair displacements are nonzero and of magnitude $`P^{O(1)}`$ at these labels, as needed for that calculation.

The labels $`w_v`$ and the $`u_v`$ of Planes are proportional by the common factor $`Fg/D`$. Thus changing scalar time by this factor gives exactly the same errors and numerators. Use a sufficiently enlarged integral period in $`Qt`$ before the change to ensure an integral number of all periods needed on the new side. This is legitimate since the projected masks and all retained tests above are invariant under the common shifts. The cut on the normalized displacements in [Planes (4)](planes.md#2-the-cuts) uses the $`u_v`$. The sections marked by these projected masks will now be estimated in each product separately.

## 2. A small-modulus upper bound

Set $`Z=\exp(\ell_0^2)`$. For a decreasing zero-one mask f on gcds with $`w=w_v`$ write its divisor inversion as $`f(m)=\sum_{d\mid(w,m)}\lambda_d`$ and replace it by

```math
U_f(m)=\left(\sum_{\substack{d\mid(w,m)\\d\le Z}}
\lambda_d\right)^2.
```

This is an upper bound with equality when $`(w,m)\le Z`$. Indeed if $`f(m)=1`$, the mask equals one on all divisors of that gcd, making every term except $`d=1`$ vanish. Integrate this construction over the level sets of $`\bar f_v`$ in $`[0,1]`$. It gives $`U_v\ge\bar f_v`$ with the same equality property, a separated expansion with subpower total cost and moduli $`\le Z^2`$ per position. One may sum over all pairs of divisors through Z, since $`|\lambda_d|\le\tau(d)`$. Also

```math
U_v(m)\le \tau_{\le Z}((m,w_v))^4 \tag{1}
```

where the subscript counts divisors of magnitude at most Z.

Apply [Plane kernels](plane-kernels.md) to the product of these upper bounds, the smooth majorants and the compact weight when used. Use a squared absolute value of the approximant for the latter weight. The pointwise approximation error on the selected cells is power saving, also after the subpower sup bounds from (1). The raw mass there is subpower in both laws by the comparison with a fixed smooth majorant. All errors thus sum to $`o(1)`$ over the denominator products. The resulting upper bound uses [Planes (6)](planes.md#4-nonzero-levels), dropping all cell conditions except the subpower lower bounds on the normalized determinants. Use the actual $`V_\delta^2`$ here.

We can remove both replacements $`U_v`$ on this torus. At any fixed triple let $`\mathcal E`$ denote integration over all nonzero levels in a fixed bounded error box multiplied by $`N^3`$, using the uniform residue law on each level. For every positive integer d and position i,

```math
\mathcal E\,\mathbf 1_{d\mid m_i}\ll 1/d. \tag{2}
```

Indeed at level $`\ell`$ the probability of this condition is $`(s/d)\mathbf1_{s\mid\ell}`$ for $`s=(d,a_j,a_k)`$ by [the level congruence](../rational-planes/transfer.md#3-removing-the-square-and-comparing-with-the-high-model), with a the primitive relation. There are $`O(|a|/(Ns))`$ nonzero multiples in range and each section costs $`O(1/(N^2|a|))`$. In particular $`\mathcal E1=O(1)`$. Each fixed moment of the right side of (1) under $`\mathcal E`$ is at most $`(\log Z)^{O(1)}`$, with the exponent depending on the moment. This follows by expanding and applying (2) to the lcm, then using the Euler product through Z as in [Regularity §1](regular.md#1-typical-labels-and-pairs).

For $`\sigma=1/\ell_0`$, apart from $`O(NP^{-2})`$ labels in each product we have

```math
\mathcal E (m_i,w_v)^\sigma\ll\ell_0^{O(1)}.
```

To see this, by expansion in nonnegative prime-power increments the upper bound is a constant times $`\prod_{p\mid w_v}(1-p^{-1+\sigma})^{-1}`$. Through L use $`p^\sigma\le e`$ and the prime reciprocal sum. Up to $`P^{20}`$ use that $`w_v`$ has $`O(\log P)`$ prime divisors in this range outside the exceptions by [Regularity §1](regular.md#1-typical-labels-and-pairs). Each prime above L contributes $`O(1/L)`$ in the logarithm. Beyond $`P^{20}`$ require $`\sum_{p\mid w_v,\ p>P^{20}}p^{-1+\sigma}\le1`$. The sum of these sums over all integers through $`NP^2`$ is $`O(NP^2\sum_{n>P^{20}} n^{-2+\sigma})=O(NP^{-2})`$. We can omit the exceptional labels before transfer by the original cap and distinct-center probability.

Consequently $`\mathcal E\mathbf1_{(m_i,w_v)>Z}\ll\ell_0^{O(1)}/L`$. By Cauchy–Schwarz and the moment bounds for (1), both upper bounds may be replaced by their projected marks at cost $`o(1)`$ under $`\mathcal E`$ uniformly on the remaining triples. The actual label products are disjoint with total size $`O(N^3)`$, so the total error tends to zero.

## 3. Returning to the original marks

Use a common enlarged torus period incorporating the original moduli v as well. On each nonzero level the uniform vector of residues may be shifted by $`j(w_x,w_y,w_z)`$, for any integer j, since $`a\cdot w=0`$. This leaves errors unchanged, and preserves the compact weight as in §1. We claim that replacing the product of projected marks by the product of original marks costs at most $`o(1)`$ in the required upper bound.

First drop the torus events $`p^{k_p}\mid m_i`$ for $`p\le z`$, $`p\mid Q`$ at cost $`O(z/L^2)`$ under $`\mathcal E`$ by (2). Their union is invariant under the shifts. Off these events,

```math
\frac1Q\sum_{j\bmod Q}\prod_i f_{v_i}(m_i+w_i j)
\ \ge\ (1-o(1))\prod_i \bar f_{v_i}(m_i). \tag{3}
```

To verify this, expose the independent prime coordinates of j. For $`p\le z`$ dividing Q every local gcd is constant in that coordinate. At larger p fix all other coordinates. Each mark is then constant at its maximum except possibly on one residue class modulo p. If some maximum is zero the inequality at this prime is immediate. Otherwise divide by those maxima. The resulting marks have the form $`1-e_i`$ with $`0\le e_i\le1`$ and $`\mathbb E e_i\le1/p`$. Their common-coordinate product has expectation at least $`1-\sum\mathbb E e_i`$. This is at least $`1-O(1/p^2)`$ times the product of the three independent means, by expansion. Average one coordinate at a time, observing that monotonicity persists after averaging. The loss is $`1-o(1)`$ uniformly, by summing $`p^{-2}`$ above z. This proves (3), without any assumption on the number of primes in Q. Averaging the shifts on the torus proves the claim.

All changes in §§1–3 had additive errors tending to zero or a multiplicative $`1+o(1)`$ uniform on nonnegative sums. The last torus integral is bounded by a constant since the tests are bounded by one there and (2) holds with $`d=1`$. In particular the multiplicative changes also cost $`o(1)`$.

## 4. Evaluating the torus upper bound

If one winner is on the long axis, $`I=P^{o(1)}`$ by the cut in Planes §2. The lifted affine layer has a common subpower denominator for its first coordinates, and all shifted first coordinates in the three positions have subpower numerator and denominator. The axis winner list satisfies [Axis window (1)](axis-window.md#1-statement). Drop the remaining determinant cuts by positivity and apply [that calculation](axis-window.md) directly on the rational rows with the original marks, using the enlarged intervals. It gives (3) of Planes on letting the enlargements shrink. The torus periods in each denominator product are equivalent to the common rational-row periods by multiplication by D. Thus the full sum uses the original lists.

If both winners are shifted, retain the compact weight. Apply [the common high model](../rational-planes/high.md#1-the-model) and [the passage from the torus](../rational-planes/transfer.md#3-removing-the-square-and-comparing-with-the-high-model) with $`V_\delta^2`$ in place of $`V_\delta`$. We specify the checks when $`H_0`$ is smaller than every fixed positive power of N.

* All row sizes and denominators satisfy the $`N^{o(1)}`$ bounds of that argument relative to the box, with $`IJ=N^{1+o(1)}`$. A dependent pair of sparse rows is negligible in number by Planes §2. The starred labels are obtained by the common functional $`\Omega(\lfloor N^{10}\rfloor,\lfloor N^{10}\rfloor+1)`$, with $`\Omega`$ divisible by every required denominator and by $`v\,\operatorname{den}(b_v)`$ on the sparse roles. The original labels have polynomial size. Thus their masks have full expansions of $`N^{o(1)}`$ cost for the passage to this high model. The model keeps the exact original masks and their means. Starred additive coincidences give original ones by the kernel bound for the **starred** form. The same argument preserves absence of relations of the lifted presentation on fixed windows. Independent rows have starred pair heights at least $`N^{9-o(1)}`$. These are all the size and independence inputs to [the high-model identity (10)](../rational-planes/high.md#1-the-model), whose conditional argument concerns only the starred labels.
* The line quadrature from the torus to the high model is per triple, with error independent of the sizes of the original mask moduli. The approximation of $`V_\delta^2`$ may here use the ordinary $`N`$-scale version of [Compact §§2–3](../planar-moments/compact.md#2-a-weight-on-bases), as all determinant bounds and row costs are within its hypotheses. The compact weight depends only on the actual pair, unchanged on multiplying the rows by D together. As $`V_\delta^2\le\mathbf1_{\lambda_C>\delta/2}`$, [the two-cutoff comparison](../planar-moments/compact.md#4-returning-to-an-ordinary-compact-set) applies once to the full sum. Its small linear hits are estimated in the high model. The upper limit of the cost tends to zero as $`\delta\downarrow0`$.
* Include the internal starred election at negligible cost as in the high-model proof. Drop the restrictions except the ordinary compact cutoff, now bounding the third count by packing. Uniform integrability at the sparse pair and the limiting identity (10) there give the desired product upper bound, taking the limits first in N, then in $`\delta`$, then in the interval enlargements.

This proves the marked estimate at fixed intervals. For label-dependent intervals apply the result on a finite partition by endpoint meshes with enlarged intervals. Products of the corresponding means add, and the total change of each mean is bounded by a constant times the mesh. Send it to zero to finish.
