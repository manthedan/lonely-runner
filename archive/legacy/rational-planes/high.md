# A common model with large pair heights

[Main results and proof index](README.md)

Here we prove the mixed identity in an auxiliary model for [Theorem 2](README.md#3-mixed-estimate). The auxiliary speeds may have a common scale much larger than any power of $`N`$. All estimates on numbers of divisors in this argument will concern either the original labels or polynomially bounded quotients.

## 1. The model

Write $`L=\lfloor N^{10}\rfloor`$ and $`n^*=(L,L+1)`$. Use the same horizontal indices and layers for the structural presentation $`C_1j+C_2k`$ of the theorem. Choose a positive integer $`\Omega`$ divisible by the denominators of its matrix entries and by

```math
v\operatorname{den}(b_v)\qquad(v\in W).
```

Use the speed form $`\Omega n^*`$ on every row. In particular the sparse starred speeds are $`v^*=\Omega n^* b_v`$, nonzero integral multiples, possibly negative, of $`v`$. At each such speed keep the original mask $`f_v(m)`$ for the numerator. It is a decreasing zero-one function in divisibility of $`\gcd(v,m)`$ and so also a decreasing function of $`\gcd(|v^*|,m)`$. It has the same mean $`\omega_v`$ on the starred numerators. There is no choice of a containing list at the starred labels in this definition.

A bounded rational row with denominator $`N^{o(1)}`$ is zero if it lies in the kernel of $`n^*`$, by clearing denominators and using $`J\le N^{1+o(1)}`$. This holds also for the sum of any bounded number of such rows. Thus every fixed enlarged observation window has no nonzero relation for the starred presentation. The sparse starred labels are distinct even up to sign. Their additive energy remains $`o(N^3)`$, since any additive coincidence holds on the rows and hence on the original labels. One can take absolute values, reflecting the intervals and numerator signs as needed, with the same energy conclusion by the Fourier triangle inequality. At a structural layer use the original linear and affine lattice for the signed functional, treating selected negative speeds by reflection when needed.

Independent bounded rows have starred pair height at least $`N^{9-o(1)}`$. Indeed a nonzero integral relation on the two values with coefficients at most $`N^{9-\eta}`$, $`\eta>0`$ fixed, would give a nonzero kernel vector of size at most $`N^{10-\eta+o(1)}`$ after clearing the two denominators. The common factor $`\Omega`$ does not enter. Independent rows giving simultaneous hits at an identical rational center cost at most $`O(N^{-10+o(1)})`$ per pair in any fixed bounded error window. Even multiplication of their summed probabilities by $`O(N^3)`$ is harmless.

If two sparse rows are dependent, their speed ratio is the original one and their signs agree. Thus the original masks already enforce the least-speed election on every such ray. For purposes requiring an actual election we intersect the masks with the internal starred election on all of $`W`$. By the preceding independent-pair estimate this changes no limiting law, even in products of three counts. The single means change by $`o(1)`$ too. In expansions on numerator levels we **use the original masks** without this intersection. Their divisor expansions cost only $`N^{o(1)}`$, because each original $`v`$ has polynomial size.

Let $`Y^*`$ be the ordered count of distinct sparse winners with these masks and the tested signed intervals in the two positions. Let $`T^*`$ count raw hits on a selected structural sublist with arbitrary label intervals. Use time uniform modulo $`N!`$. We claim that in any joint limit with converging means,

```math
\mathbb E[Y^* T^*]=\lim\mu_1\mu_2\tau. \tag{10}
```

In this formula $`\mu_i,\tau`$ use the original sparse masks and all signs have been adjusted with the labels.

## 2. Conditional second moments

Let $`Z^*`$ consist of the ordinary lattice observation of this presentation, with all fixed principal levels. We first have uniform integrability of $`Y^*`$ and

```math
\mathbb E[Y^*\mid Z^*]=\lim\mu_1\mu_2 \tag{11}
```

in the limiting law. We give the changes to the [prime argument](../joint-moments/prime.md), which in its initial formulation assumed polynomial height.

* Use the intersected masks of §1. They are stricter decreasing zero-one functions of the gcd at the starred labels. As in [the stricter mask argument](../marked-planar/reference.md#2-stricter-masks), preimages of a retained numerator remain retained when a prime multiplies that numerator, and a change of mask upon suppressing a prime factor requires divisibility of the numerator by that prime. Distinct centers are still required on pairs, including when masks are relaxed. The distinct-center bound in the prime argument therefore applies without change. For the conditional sparse first moment on full centered windows use [External](../progressions/external.md) with [its affine extension](../polynomial-marks/plane.md). These use the stated uniqueness and preimage conditions and no upper speed bound.
* The sparse pair means factor, also with fixed dilations of intervals and restrictions to sublists as in the prime proof. The pairs of dependent sparse rows are $`o(N^2)`$ by the [pair cuts](centered.md#1-splitting-by-denominators). For them use $`O(N^{-2})`$ on different centers. The others have the height bound in §1. Use the [marked pair formula](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers), or expand the original masks at polynomial $`v`$ and use the trapezoid bound on each divisor tuple. The internal correction on independent pairs is negligible by §1. This gives the same constant terms as in the prime proof. Its simultaneous prime lift uses just the divergence of the reduced pair height divided by $`N`$ outside negligible pairs.
* Write $`A_q`$ for the sparse winning count with all scaled errors bounded by $`1/q`$, $`q>0`$ fixed. For fixed $`k`$ the upper limit of

```math
\mathbb E[(A_q)_2\min((A_q-2)_+,k)]
```

is $`O(q^{-3})`$ with constant independent of $`k`$. Use the score $`\min(1,k/(A_q-2))`$ on all triples at $`A_q\ge3`$. Pairs of dependent rows cost $`o(1)`$ at fixed cap, and the other triples satisfy the height requirement in [the unrestricted raw estimate](../central-unbounded/README.md#2-a-raw-estimate). This gives uniform integrability of the sparse squares at fixed $`q`$ and the $`O(q^{-3})`$ third factorial moment bound in the limiting law. In particular, on a dyadic block the centered prime remainders of [§4](../joint-moments/prime.md#4-the-centered-prime-terms) have the same $`6/5`$ moment input, by the second and third factorial moment bounds after truncation.
* For any fixed bounded structural position and layer window the positive absolute labels form a list of $`O_R(N)`$ distinct speeds, omitting zero. For $`q\ge R\ge1`$, the upper limit of the second sparse factorial moment on the event of any such raw hit of scaled radius $`R/q`$ is $`O_R(q^{-3})`$. Indeed the [coincidence estimate](../progressions/coincidence.md) applies by sparsity and the fixed progression windows, without speed bounds. Remove the coincidence event by uniform integrability. Keep $`A_q`$ bounded by a fixed cutoff, choosing just one structural witness. Pairs of dependent sparse rows again cost $`o(1)`$. The unrestricted raw estimate applies to all the remaining triples, since their reduced height dominates that of the sparse pair. Send the cutoff to infinity. This gives the [additional-window input](../joint-moments/triples.md#3-an-additional-lattice-window), with the same argument also on any fixed enlargement or offset replacement needed in the prime proof.

These are the quantitative inputs to the conditional prime argument. Its shift and lift calculations at each fixed prime use valuations of the actual integral speeds, also when those valuations are large. The Haar law at fixed levels, the shift estimate in [§1](../joint-moments/prime.md#1-pairs-with-greater-common-divisibility) and the off-window prime mean estimate in [§5](../joint-moments/prime.md#5-the-prime-means) use the observations alone. For these the starred presentation can equivalently be divided by any common positive integral scale by time dilation. In particular after clearing the fixed number of matrix denominators in (1)–(2) of the main result, the speeds in its bounded windows have polynomial size up to one common scale. Ratios involving the sparse labels do not enter these observation-only estimates. Finally the [arbitrary interval step](../joint-moments/prime.md#6-arbitrary-intervals-and-sublists) gives (11). All sublists keep the original masks. Fixed multiplicative constants in list sizes can be treated by splitting as in [the planar proof](../planar-moments/mixed.md#3-unmarked-conditional-second-moments).

## 3. The plane supplied by each sparse pair

To prove (10), begin as in [the compact calculation before marking](../level-pairs/application.md#1-the-compact-calculation-before-marking). First fix one bounded interval per position, allowing sublists. Split by signs as needed, using the reflected structural layer and row for a negative third label. In the third role use a full bounding window of null real boundary, with the positive sign restriction. After extraction the sign restriction is read from the physical position by normalizing the corresponding affine form to have largest coefficient one. This includes a possible nonzero constant limit. The full count in this window with a fixed error interval is measurable on the ordinary charts in the limit, with mean equal to the nominal mean by the single-column intensity and shrinking mesh. The common scale in the observation does not affect the ordinary intensity. Equation (11) therefore gives the product of the three means on the full window by monotone convergence.

Compute its weighted count by compact exhaustion of the ordinary structural lattice. For a fixed compact cutoff the third count is bounded by packing, and the sparse pairs are uniformly integrable by §2. Hence truncating the number of raw sparse hits at a large fixed constant costs arbitrarily little, since their first moments are bounded. Coincidences between sparse and structural hits can be omitted by [the coincidence estimate](../progressions/coincidence.md). At these fixed truncations the pair loads on the triples are bounded constants. The following removals therefore have negligible cost.

* Impose the normalized determinant cut (7) on the sparse pair, with $`Q`$ as in [the centered calculation](centered.md#1-splitting-by-denominators). The determinant part uses just the rational rows. The omitted $`o(N^2)`$ pairs cost $`o(1)`$ also in the nominal product.
* On every remaining triple we will use the primitive relation of its three signed rows. The zero numerator level has negligible mass on compact exhaustion. Indeed the reduced triple height is at least $`N^{9-o(1)}`$ by the first pair. Apply the vanishing of [central scores at unrestricted heights](../central-unbounded/README.md#2-a-raw-estimate) with the fixed cap and the sparse starred list. If an entry of the relation vanishes then the level itself requires a coincident pair of centers, already omitted.

We verify that the [represented pair argument](../level-pairs/cutoff.md#2-two-cutoffs) applies to **every** remaining sparse pair, including for the whole third layer before selection. Write $`x,y`$ for the positive starred pair and $`T`$ for the two-column matrix of their signed rational rows. In a reduced horizontal basis use the side lengths $`L_i`$ with $`\|Pj\|\asymp\max |j_i|/L_i`$, $`\prod L_i\asymp N`$. The signed row of a structural label $`u`$ has coordinates relative to $`T`$

```math
r_u=b_0+\sum_i j_i b_i,\qquad u=(x,y)\cdot r_u.
```

Explicitly take $`b_0=T^{-1}C_2 k`$ and $`b_i=T^{-1}C_1 e_i`$ with the current sign convention. The determinant cut and the bounds on the physical rows imply

```math
|b_0|+\sum_i L_i |b_i|\le N^{o(1)}.
```

For example use the zero index for the offset and the horizontal indices $`\lfloor L_i\rfloor e_i`$ in fixed enlargements for the linear terms. Basis changes in a fixed dimension preserve the common subpower bound for the denominators of the entries by clearing the original finite set of denominators.

Let $`\Lambda`$ be generated by $`\mathbb Z^2`$ and all these $`b_i`$ including $`b_0`$. Then $`(x,y)`$ pairs integrally with all of $`\Lambda`$. Clearing a common denominator $`D=N^{o(1)}`$ for the two sparse rows and the finitely many structural matrix entries gives

```math
\Lambda\subseteq(DT)^{-1}\mathbb Z^2,\qquad
[\Lambda:\mathbb Z^2]\le |\det(DT)|\le N^{1+o(1)}.
```

Conversely the bounded horizontal linear window contains $`\gg N`$ indices with distinct rows of size $`N^{o(1)}`$ relative to $`T`$. Only $`N^{o(1)}`$ can represent each coset, so the index is $`N^{1+o(1)}`$. The system of congruences used at this pair is thus exactly the one in the represented pair argument. In particular for $`c`$ the order of $`r_u`$ modulo $`\mathbb Z^2`$, the relation $`a=c(-r_u,1)`$ is primitive, of size at most $`N^{1+o(1)}`$ and uniquely shortest up to sign. A second independent relation of that size, on clearing the index, would contradict the sparse pair height bound of §1.

## 4. Nonzero levels and compact exhaustion

We now use [the calculation on numerator levels](../level-pairs/transfer.md) and [its compact version](../level-pairs/cutoff.md). We justify the application with the possibly large common scale $`\Omega`$.

For a triple of starred speeds $`\mathbf v^*`$ put $`G=\gcd(\mathbf v^*)`$, $`D=\max_i v_i^*/G`$ and $`L_a=|a|/N`$. Here $`D\ge N^{9-o(1)}`$. On a nonzero level $`\ell=a\cdot m`$ use the measure (8) on $`a\cdot\xi=-N\ell`$ and the uniform congruence law on the solutions of $`a\cdot m\equiv\ell`$ modulo any common multiple of the test moduli. For a compactly supported Lipschitz test this agrees with the starred integral up to $`O(N^{-7+o(1)})`$ per triple after multiplication by $`N^3`$. Indeed the [line calculation](../level-pairs/transfer.md#1-a-measure-for-one-triple) costs $`O(N^2/D)`$ per level per divisor tuple, independently of the sizes of $`G`$ and the divisors. The line shift acceptance is a coset test periodic modulo $`\mathbf v^*`$ since the **original** $`v`$ divides $`v^*`$. There are $`N^{o(1)}`$ relevant levels and the two original masks use only $`N^{o(1)}`$ terms of subpower magnitude. The argument also works with any additional fixed-prime tests.

In particular unmasked nonzero levels cost $`O(N^{-3})`$ per triple for bounded errors. At a linear index of a fixed small window of radius $`\eta`$, with the first two errors bounded and third error at most $`\eta`$, the bound becomes $`O(\eta/N^3)+o_\eta(N^{-3})`$. Indeed there are $`O((\sqrt{a_1^2+a_2^2}+\eta|a_3|)/N)`$ nonzero levels and their individual masses are

```math
O\left(N^{-2}\min\left(\frac{\eta}{\sqrt{a_1^2+a_2^2}},
  \frac1{|a_3|}\right)\right)
```

by (8), omitting any infinite bound. The same quadrature works with fixed smooth majorants of these windows. This is the estimate used in [the two-cutoff comparison](../level-pairs/cutoff.md#2-two-cutoffs). The comparison holds by its packing proof using these linear indices and the ordinary unimodular lattice, with no height assumption on the common scale.

Here are the remaining hypotheses for moving from real cutoffs to selected levels and applying prime comparisons.

* At a fixed nonzero level there are $`N^{o(1)}`$ possible characters on $`\Lambda/\mathbb Z^2`$, given by pairing with the first two numerators. Each kernel has size $`N^{o(1)}`$, since the value at $`r_u`$ is $`-\ell/c\bmod1`$, $`c\ge N^{1-o(1)}`$ on such levels, and $`|\ell|\le N^{o(1)}`$. The number of choices follows by taking the quotient by $`\langle r_u\rangle`$. A character test is linear in residues, periodic under the full starred shift by the integral pairing in §3. For the restriction on the shortest central length, at each character the relevant rows in its kernel number only $`N^{o(1)}`$, by the kernel size, the size bound and distinctness. Hence the cuts on each section have only subpower many pieces of bounded variation, as in [the decision on levels](../level-pairs/cutoff.md#3-a-decision-on-each-level). The same quadrature error therefore suffices.
* The ordinary compact tail condition (5) of that argument holds by domination on compact sets by the full sparse winning pair times the third count, integrable in the limiting law by (11). The extra internal mask intersection may be used on this dominating count with negligible error, by §1. The two-cutoff and nondivergence arguments now allow the same exhaustion by the event $`\lambda_*\ge r`$ there.
* On compact exhaustion the required numerator marginal bound after truncation holds, since the third count is bounded on compact sets and the sparse counts may be truncated as in §3. The probability of a fixed numerator residue at a bounded-error hit on a starred label of absolute size $`v^*`$ is at most a constant times $`1/(Nv^*)`$. Each original mask is monotone in the starred gcd. Thus the [changes of primes with the extra restriction](../level-pairs/cutoff.md#4-changing-primes-with-the-extra-restriction) and [charging to individual numerators](../level-pairs/transfer.md#charging-changes-to-individual-numerators) apply. In these comparisons the auxiliary prime set and the cutoff parameters are fixed before the limit in $`N`$. The individual charge uses the uniform residue law and monotonicity, with no bound on the number of prime divisors of the starred integer. We continue to evaluate the masks using only the original divisors in all finite quadratures.

It follows from [the prime comparison on compact exhaustion](../level-pairs/cutoff.md#5-the-prime-comparison-on-compact-exhaustion) that on any family with $`\min L_a\to\infty`$, each triple's exhausted nonzero measure may be replaced by a constant density, with $`o(1)`$ mean absolute error for each fixed compactly supported continuous test in the normalizations there. In particular this holds also with a further restriction on the labels.

Apply [rigidity on the remaining triples](../level-pairs/application.md#4-rigidity-on-the-remaining-triples). Its full unmarked measure is the constant product by §3. Every triple used here is represented as required by that proof. No partition into early and late classes is needed. To recall the small-level argument, extract the nominal measures of $`L_a`$ in units of $`N^{-3}`$ on $`[0,\infty]`$. On the part tending to infinity along a slow threshold use the preceding constant densities. At $`L_a\le B`$ there is no nonzero level in a ball of radius $`1/(2B)`$ about the origin. Above $`B`$ each triple costs at most a constant times the volume of that ball in the same normalization, up to vanishing error for fixed $`B`$, by the number and areas of its sections. Thus letting $`B\to\infty`$ forces the constant from the part tending to infinity to give the entire unmarked density. Positivity then removes the smaller levels also after marking.

Consequently for every mark the limiting measure is a constant times Lebesgue measure in the errors. The [broadening argument](../level-pairs/application.md#5-broadening-the-third-interval) identifies the constant by widening the third interval. Its inputs are (11), the ordinary lattice intensity, and convergence in mean of the third count divided by the width as that width tends to infinity in the limit law. The proof there of the latter uses only the distinct-center bound, compact chart independence and the ordinary intensity of multiples. Scaling all the structural labels by a common factor leaves the ordinary count law unchanged. This proves (10) with fixed intervals and arbitrary sublists. Inner and outer meshes prove it for variable intervals, completing the high model argument.
