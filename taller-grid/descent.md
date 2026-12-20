# The shortened cubic under the higher speed bound

[Main theorem](README.md) · [Exterior comparison](boxes.md)

Here we prove the sparse estimate in the main theorem. We give the changes to the [descent in rational-grid size](../relative-grid/descent.md#1-three-excesses), including which earlier comparisons still apply. Only the first of the three excesses there is needed.

## 1. Excess and domination

For every restriction $`S\subset W`$ keep the given $`a_v\in[0,1]`$ and elect the least speed at each center again within $`S`$. The election uses **all** centers before any shortening. Let $`x_S`$ count its winning intervals $`|N(vt-n)|\le a_v`$, and put

```math
s_S=|S|/N,\qquad w_S=\frac2N\sum_{v\in S}a_v,\qquad
E_S=\mathbb E F_k(x_S)-w_S^3,\qquad
F_k(x)=(x)_2\min((x-2)_+,k).
```

Give each ordered triple of current winners weight $`\min(1,k/(x-2))`$ when the current count is $`x\ge3`$. These scores have cap $`k`$ at any pair and distinct centers. Even when restricted to a subset of the triples, their sum on $`S^3`$ is bounded by $`F_k(x_S)`$. Indeed the surviving original count is at most both $`x`$ and $`x_S`$. Reducing $`x`$ to the surviving count can only increase the per-triple weight if there is a triple. Then use monotonicity of $`F_k`$. This covers zero radii up to null sets.

Use the original scores outside the child cubes and charge a child cube to its own raw cube plus the positive part of its excess. Any upper bound by products of winning means can be relaxed to the product of the corresponding raw means. Raw means do not change under re-election. On disjoint Cartesian products the products of raw means sum to at most the raw product of the full lists, by expansion over ordered labels. Deleting $`\eta N`$ labels costs $`O_k(\eta)`$ in score by the cap and the $`O(1/N^2)`$ probability bound on each pair of distinct centers. This also gives $`E_S\ll_k s_S^2`$.

## 2. Height in the descent

Use $`D(P)=\exp((\log\log P)^2)`$ and the [local hypothesis (2)–(4)](../relative-grid/descent.md#1-three-excesses), now with $`P=H\le N^{\alpha_0}`$. Thus on the list under consideration

```math
v/G\le NP^{1+o(1)},\qquad G/(G,v)\le D(P)^{1/2}. \tag{1}
```

The local claim is that for any positive tolerance $`\delta`$, on further subsequences there are finitely many disjoint children satisfying (1) with their own steps and $`NP^{o(1)}`$ on the first right side, such that

```math
\limsup E_W\le\delta+\sum_i\max(0,\limsup E_{S_i}). \tag{2}
```

This suffices by [the extremal-sequence proof](../relative-grid/descent.md#3-the-extremal-sequence). We spell out the scope of that implication.

* Maximize limiting excess divided by limiting relative size to the power $`3/2`$, assuming positive supremum. The cap bound in §1 keeps the limiting relative size $`s_*`$ bounded below on near-maximizers. The diagonal selection needs only the energy and pair hypotheses with countably many fixed pair thresholds. No regularity of the radii is required.
* The minimal parameter $`H_t`$ of that proof for containing $`tN`$ labels tends to infinity for fixed $`0<t<s_*`$ by the pair hypothesis. It is at most $`N^{\alpha_0}`$ by using step one. When the top equivalence class reaches $`s_*`$, removing the outside portion costs $`O_k(s_*-t)+o(1)`$. Reducing the denominator bound from $`D(H_t)`$ to $`D(H_t)^{1/2}`$ uses [the normalization and large-denominator comparison](../relative-grid/lifts.md#1-normalization), which allows $`H_t\le N^{O(1)}`$, bounded intervals depending on each label and containing winner masks. The comparison applies on the complement of the retained cube as in [Descent (7)](../relative-grid/descent.md#2-splitting-off-a-small-outside-portion). Use §1 here and below.
* In the other case the separated endpoint construction uses $`\log H=o(\log H_t)`$ for some fixed higher $`t<s_*`$. In particular $`H=N^{o(1)}`$. The sharper [outside comparison (6)](../relative-grid/descent.md#2-splitting-off-a-small-outside-portion) works without change. The [outside list estimate](../relative-grid/outer.md#1-statement) imposes no absolute speed bound, and two outside positions already cost $`O_k((s_*-b)^2)+o(1)`$ by the cap when $`b`$ is the limiting inside proportion. All tests there use the original intervals and masks.

In the top case (2) forces the maximizing quotient to decrease by a fixed factor since every child has size bounded by $`bN+o(N)`$ for a fixed $`b<s_*`$ independent of how close $`t`$ is to the top. In the other case a single inside restriction of relative size at most $`b+o(1)`$ gives an error quadratic in $`s_*-b`$ against a linear decrease, with $`b`$ arbitrarily near $`s_*`$. These are the two contradictions in the extremal-sequence proof.

## 3. Products within one plane

We check [the centered estimate (2) in Planes](../relative-grid/planes.md#1-data-and-conclusions) for the new range, using just a fixed pair cap at all three pairs and at least two shifted positions. Keep all the data there, except that (1) above replaces the old scale bound and the actual labels may be as large as $`N^{1+\alpha_0}`$. In the plane coordinates the relative height satisfies

```math
P^\lambda\le H_0=\max(AI,BJ)/N\le P^C,\qquad
IJ=NP^{o(1)},\qquad I\le J
```

for fixed $`\lambda,C>0`$. All subpower losses in this section are to base $`P`$. The cuts and the minor estimate of [Planes §§2–3](../relative-grid/planes.md#2-the-cuts) use the normalized rows and their subpower denominators. In particular $`J\ge N^{1/2-o(1)}`$ dominates subpower factors, and the divided labels are at most $`2NH`$ with $`H=H_0 P^{o(1)}`$. The divisor restrictions follow from the uniform integer interval estimates of [Regularity §1](../relative-grid/regular.md#1-typical-labels-and-pairs). These cuts use no upper exponent $`1/3`$.

After the cuts the central score has a primitive equation on the actual labels with all three entries nonzero and height $`P^{o(1)}`$. Indeed (5) in Planes gives $`Q^{30}`$ with $`Q=P^{o(1)}`$. All pair heights exceed $`NP^{\lambda/2}`$. Recombine these scores before estimating them.

* When $`\log P=o(\log N)`$, use [Growing §2](../relative-grid/growing.md#2-application-to-central-scores) with the determinant test exactly as in Planes §3. The statement of Growing bounds the relative numerators and denominators, with no absolute height restriction on the common step.
* When $`P=N^{\omega+o(1)}`$ with $`\omega>0`$, use [Harmonic Projections, Theorem 2](../harmonic-projections/README.md#2-hits-and-the-single-grid-question) directly at the original labels. Pair heights exceed $`N^{1+\omega\lambda/3}`$, the equation height is $`N^{o(1)}`$, the scores have a fixed cap at all pairs, and every role is a subset of the sparse set. This gives total central score $`o(1)`$ without the positive-power part of the shorter-equation calculation in [Records](../relative-grid/records.md).

For the nonzero levels [Plane Kernels](../relative-grid/plane-kernels.md) allows $`H\le N^{O(1)}`$ with $`D^2IJ/N=H^{o(1)}`$ for the cleared row denominator $`D`$. The uniform summation over products and the centered box volume bound in [Planes §4](../relative-grid/planes.md#4-nonzero-levels) therefore apply for fixed radii in the three roles.

Finally round each $`a_v`$ up on a fixed mesh of size $`1/L`$ in $`[0,1]`$ and split the three role lists by mesh value. Keep the actual scores. They are bounded by the enlarged hit indicators and retain their pair caps. Apply the fixed-radii assertion on each product, omitting zero radii. The raw products sum to the product for the three rounded lists and the rounding costs $`O(1/L)`$ there. Take $`N\to\infty`$ and then $`L\to\infty`$ for the desired comparison.

## 4. Proof of the local claim

Apply [Classes §§1–2](../relative-grid/classes.md#1-inverse-to-pair-separation) and [Parts §§1–3](../relative-grid/parts.md#1-a-separated-grid-list-and-ordinary-labels) to (1), using the normalization in Lifts. We record the parameter checks because Classes was stated with the former restriction on $`P`$.

* The normalized positive integer numerators are at most $`NP^{1+o(1)}`$ with multiplicity $`P^{o(1)}`$. Classes uses the uniform divisor moments, the bound $`P^{o(1)}\sum_{d>P^{10}}(NP^{1+o(1)}/d)^2=o(N^2)`$, and counting multiples at fixed steps. The path count and the maximality arguments use just these size and multiplicity bounds. In each fixed class the step $`b`$ is at most $`P^{1+o(1)}`$. Its common-divisor part $`T_i`$ is a child by [Classes (5)](../relative-grid/classes.md#2-maximal-classes-and-common-divisors).
* The packing and intersection arguments in Parts, including the verification of the plane parameters in its §§2–3, use fixed positive gaps against subpowers, $`NP^{o(1)}=N^{1+o(1)}`$, and these same bounds for the numerators and steps. Specifically, for the disjointness estimate in [Parts §1](../relative-grid/parts.md#1-a-separated-grid-list-and-ordinary-labels) the number of labels in intersections for the separated steps is at most $`O(P^{2\rho+o(1)}(1+NP^{\rho-\theta'}))=o(N)`$ on taking $`0<\rho<\min(\theta'/10,1/10)`$. This uses $`2\rho\alpha_0<1`$ and $`3\rho<\theta'`$. There are no observed selections here.
* For two positions in one fixed class use [Class Moments](../relative-grid/class-moments.md). Outside $`T_i^3`$ the product comparison uses the marked pair estimate on the original list, the divisor and prime calculations at $`\log P`$, and normalized inside speeds bounded by $`NP^{o(1)}`$ relative to $`Gb`$. Its faster outside comparison only needs a ratio gap $`P^\eta`$ for some $`\eta>0`$. The center masks and the interval tests are still those allowed there. In particular the winner choice is made before shortening. On the child cube use §1.

For the remaining products follow [the local inequality §§1–3](../relative-grid/aggregate.md#1-products-with-grid-positions). Impose the pair cuts with arbitrarily small fixed error after fixing the finite parts. On every exterior comparison in that proof use the following choices, taking further subsequences.

* For $`\log P=o(\log N)`$ use [the slow range](../relative-grid/exterior.md#3-the-slow-range) as stated in its proof. The elimination of short equations there uses Growing on the actual labels, or the direct translate calculation. For the remaining terms the fixed-denominator change in Lifts gives integer labels at most $`NP^{1+o(1)}`$ in each product, using one aggregate error. The absolute size of the original step does not enter.
* For $`P=N^{\omega+o(1)}`$, $`\omega>0`$, use [the new comparison](boxes.md). Its fixed-tolerance option in case 2 permits the greedy splitting in §3 of the local inequality, with the volume and count exponents chosen after the incompatibility exponent.

This leaves precisely the products (1)–(2) of [the local inequality](../relative-grid/aggregate.md#2-two-aligned-lists-and-their-axis), with at least two shifted positions. Use §3 above on each. Send auxiliary tolerances to zero at fixed finite truncations. Summing raw products on disjoint pieces as in §1, the only remaining losses are the truncation and deletion errors $`O_k(\varepsilon)`$ in that proof and the positive parts of the finitely many child excesses. Taking $`\varepsilon`$ sufficiently small proves (2), completing the descent.
