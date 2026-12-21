# The remaining products outside common planes

[Results](README.md) · [Reduction](reduction.md) · [Products](planes.md#2-the-decomposition)

Use the products left at the end of the decomposition. Put $`\alpha>10/27`$ as in [Paired Lattices](../paired-lattices/README.md#1-result), sufficiently small for the parameter checks there. Choose fixed

```math
37/27<s<A<1+\alpha_0<1+\alpha.
```

We give the lower cutoff on these products. The important point is to keep the original labels for the estimates with no power saving.

## 1. Blocks

Split each role into dyadic bands $`T_i/2<x_i\le T_i`$. There are only $`O(\log N)`$ possibilities per role, since $`x_i/v_0`$ and its reciprocal are bounded by fixed powers of $`N`$ on the reference rectangle. Split further by the three exact pair gcds occurring on the support of $`\mu'`$. There are $`N^{o(1)}`$ choices by (5) and its construction. These choices determine $`G`$. A block is **all** triples of the given product, bands and exact pair gcds, even those omitted by the restriction of the score. Distinct blocks do not overlap. Omit blocks carrying zero score.

Define $`Y_i=T_i/G`$ and $`D_*=\max_i Y_i`$. Throughout each remaining block,

```math
D_*/2<D_0\le D_*,\qquad u_i=N^{o(1)},\qquad
H_{\min}=D_* N^{o(1)}.
```

Indeed the largest two $`T_i`$ are comparable up to subpowers because the block meets the support in (6), and the $`u_i`$ are fixed.

Consider the blocks with $`D_*\le N^A`$. Require $`G\mid x_i`$ on each individual list. We may suppose $`Y_i\ge N^{1-o(1)}`$. At any smaller scale $`Y_i<N^{1-\delta}`$ for fixed $`\delta>0`$, the number of labels in this role divisible by $`G`$ is at most $`N^{1-\delta}`$. The corresponding scores cost $`o(1)`$ in total by the pair cap and the subpower number of blocks. Decrease $`\delta`$ slowly.

## 2. Removing short normals

Write $`y_i=x_i/G`$, $`H=D_*/N`$ and $`m=y\times n`$ at contributing hits. By (6) the scale $`H`$ is at least $`N^\epsilon`$. Use [the two normal cuts (8) and (9)](../exterior-scores/normals.md#2-three-scales). We verify that their summed cost estimates apply.

* The first omits nonzero displacements that are a small fraction of the scale for their own pair. At tolerance $`\delta>0`$ this costs $`O_R(\delta)`$ up to the fixed pair cap, summed once over the original pairs. Indeed $`m_i/u_i`$ up to sign is the displacement integer at the opposite pair, whose pair height is within a factor of two of $`\max(T_j,T_k)/(x_j,x_k)`$. Use [the displacement bound](../exterior-scores/normals.md#1-a-pair).
* The second removes $`(m_1,m_2,m_3)>H^{1/10}`$. The primitive part $`a`$ then has height $`h\ll_R H^{9/10}`$, with all coordinates of size $`h N^{o(1)}`$ at the retained displacements. For $`h=N^{o(1)}`$ use [Reduction §1](reduction.md#1-one-reference) on all the original triples together.

If the second cut still costs positive mass, pass to $`h\ge N^\nu`$ for some fixed $`\nu>0`$, by a slow diagonal choice as in [the normal cutoff](../exterior-scores/normals.md#3-the-normal-cutoff). **Fix one block** and one dyadic range of $`h`$ retaining $`N^{-o(1)}`$ mass, and use the polynomial integer labels $`y_i`$ on that block. Give each record $`(y,a)`$ weight $`N^2`$ times its expected removed score, normalizing the sign. The total is $`N^{2-o(1)}`$. The opposite pair bound at $`d\mid a_i`$ is $`N^{o(1)}/d`$ since $`d/(d,u_i)`$ divides the pair displacement and $`u_i=N^{o(1)}`$ is fixed. This estimate is on the original scores, with pairs corresponding injectively since $`G`$ is fixed. All pair gcds on the divided labels are subpower.

Writing $`\theta`$ for the limiting exponent of $`H`$ and $`\gamma`$ for that of $`h`$ on a further subsequence gives $`0<\gamma\le.9\theta`$ and $`1+\theta\le A`$. The divided labels have triple gcd one and maximum of exponent $`1+\theta`$. This contradicts [Active Lifts, Corollary 3](../active-lifts/README.md#1-results) in [the extended range](../paired-lattices/README.md#1-result), exactly as for [the angular substitution](../explicit-grid/README.md#2-using-the-angular-estimate). This proves the negligible cost of the second cut.

## 3. Harmonic comparison

We obtain on the union $`\mathcal V`$ of the low blocks

```math
\mu'(\mathcal V)\le\pi(\mathcal V)+o(1). \tag{14}
```

Here are the details of the transfer. Round the radii outwards on a fixed mesh of width $`\zeta`$, splitting products accordingly. The total change in the product bound is $`O_R(\zeta)`$ since the blocks are disjoint and each triple charge changes by $`O_R(\zeta/N^3)`$. After §2, drop all remaining score restrictions except the label conditions, the rounded intervals and the two normal cuts. The upper bound uses uniform time $`Gt\bmod1`$ on the labels $`y_i`$, since $`y\times n`$ is unchanged on shifting $`n`$ by a multiple of $`y`$.

Use [the lower cutoff comparison](../middle-band/height.md#2-the-lower-cutoff) from the integral step onward. Each individual list now has integer labels of size at most $`N^A`$. The required pair gcds are exactly $`(y_j,y_k)=u_i`$. Enforce them by [the independent sign expansion (5)](../exterior-scores/divisors.md#2-a-large-pair-gcd) **on the divided labels**, so all divisor counts used in the expansion are subpower. The gcds $`u_i`$ have gcd one and determine the restriction to triple gcd one. There are no numerator tests. The [integral comparison](../exterior-scores/integrals.md#3-the-comparison) thus has $`q_i=g'=1`$ there. Its two large scales are $`NH N^{o(1)}`$ and all three scales are at least $`N^{1-o(1)}`$. The subpower normalizations fit below exponent $`\alpha_0`$ by $`A<1+\alpha_0`$.

Both geometric exclusions lift by multiplying the steps by $`G`$, so they hold after division, allowing a small decrease in the fixed exponent to absorb normalizations. The harmonic comparison uses [the extended parameters](../paired-lattices/README.md#1-result). Its power errors sum over the subpower number of blocks and the separate label weights in the expansion have subpower size uniformly. In [Wide Harmonics (1)](../wide-harmonics/README.md#1-the-result), take the weight to be the **average** over signs before invoking the estimate. Its support then has the required small pair gcd, although an individual sign sample need not have that support. The main term charges the rounded product mass only on the exact block, with arbitrarily small additional error $`O(\delta/N^3)`$ per label triple as in the cited comparison. First let $`N`$ tend to infinity and then take the fixed errors and $`\zeta`$ to zero. This proves (14).

## 4. The retained excess

Remove the low blocks using (14) and then all remaining individual triples with $`D_0\ge N^b`$ using [the high estimate (9)](reduction.md#3-very-large-reduced-heights). All product charges used are disjoint. There remains a fixed positive excess on the other triples. Their pair heights satisfy $`H_{\min}>N^s`$ eventually by $`D_*>N^A`$ and (6), and $`H_{\max}\le D_0<N^b`$.

In this family retain just the positive part of $`\mu'-\pi`$. By (7) we may discard $`\lambda>C N`$ with arbitrarily small excess loss by taking $`C`$ sufficiently large. We may also discard $`\lambda<N^\nu`$ at arbitrarily small cost for some fixed sufficiently small $`\nu>0`$, since otherwise a diagonal subsequence would contradict [the small relation bound](reduction.md#1-one-reference). On what remains $`\mu=\mu'`$. Now (3)–(4) and the geometric exclusions hold, and the conclusion on arbitrary divisor families follows from [the divisor comparison](divisor.md). This proves Theorem 2.
