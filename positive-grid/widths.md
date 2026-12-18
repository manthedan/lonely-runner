# Centered tests of varying widths at large triple height

[Main results and proof index](README.md)

The upper bound uses triple height even when one of the projections contains many pairs of small height. The contribution charged to an ordered triple will be the product of its three interval measures.

## 1. Statement

Use three lists of $`O(N)`$ distinct positive integers apiece in $`[1,N^C]`$ for fixed $`C`$. They may overlap or coincide. Suppose at least one list $`W`$ satisfies

```math
E_+(W)=\#\{(a,b,c,d)\in W^4:a+b=c+d\}=o(N^3).
```

Fix $`L>0`$, write $`M=L N`$ and assign to each label in each role a number $`a_v\in[0,1]`$, allowed to depend on the role. Use uniform time $`\theta`$ modulo one. A full hit and a tested hit respectively have

```math
|v\theta-n|\le 1/M,\qquad |v\theta-n|\le a_v/M,\qquad n\in\mathbb Z.
```

Within each list separately allow only the least speed at each center $`n/v`$ modulo one. This election is made before narrowing the widths. Further deletions are allowed.

Let each ordered triple $`(x,y,z)`$ receive a measurable score in $`[0,1]`$ supported on three allowed tested hits with distinct centers. Assume that at each time the sum over completions of any pair in any two positions is bounded by a fixed constant, and each positive score is at most

```math
\min(1,K_0/U(\theta)).
```

Here $`K_0`$ is fixed and $`U`$ counts all distinct centers of **full** hits in the union of the three lists, before deletions. Take the exponent $`b`$ in [the main theorem](README.md#1-statement), strictly between $`b'`$ of [the threshold argument](../return-pairs/threshold.md) and $`2.702`$. Assume uniformly on positive scores

```math
D=\frac{\max(x,y,z)}{\gcd(x,y,z)}\ge N^{b-o(1)}.
```

**Proposition.** The sum of the expected scores is at most

```math
\sum_{x,y,z}\frac{8a_x a_y a_z}{M^3}+o(1). \tag{1}
```

The sum on the right is over the entire product of lists. No coverage or pair height hypothesis is required. Averages over auxiliary randomness are allowed by first averaging the scores conditionally on $`\theta`$. Lists of size zero are harmless.

We verify the changes in [the sparse triple proof](../joint-moments/triples.md#1-an-upper-bound-at-three-different-centers). In particular the only use there of a lower bound on a pair height before the two preliminary deletions was to obtain the displayed lower bound on $`D`$ with the exponent in use. The replacement exponent here is justified below. As there, a fixed multiple of $`M`$ in the list sizes is harmless. If needed, use boundedly many sublists of at most $`\lfloor M\rfloor`$ labels. The score restrictions persist since $`U`$ can only decrease and an allowed label still wins.

## 2. Deletions at the product baseline

For a fixed $`\epsilon>0`$ first remove the products in [the one-fast estimate](../triple-heights/fast.md) with factor $`N^\epsilon`$. On the remaining dyadic products remove triples where any pair gcd divided by the triple gcd is at least $`N^\epsilon`$, using [the gcd estimate](../triple-heights/gcd.md). We check that each deletion costs at most the sum in (1) over the triples in its own family, plus $`o(1)`$ in aggregate. For these estimates one may ignore the lower bound on $`D`$ when forming majorants.

The original full count has $`\mathbb E U^2=O(1)`$ by the raw mean and the distinct-center overlap bound. With narrowed intervals the latter bound at any two labels $`x,y`$ becomes $`4a_xa_y/M^2`$ by evenness and monotonicity of the overlap in the absolute center displacement. Repeated labels cannot give simultaneous hits at different centers.

**One fast speed.** Use narrowed raw indicators for the fastest list $`Z`$. In the sliding average calculation for speeds $`z,z'`$ the smoothed overlap still decreases on the positive half-line. Its integral is $`4a_z a_{z'}/(M^2zz')`$. The nonzero mesh points cost at most $`4a_z a_{z'}/M^2`$ and the zero term only decreases. The comparison mean in (1) of the one-fast estimate thus becomes $`2\sum_{z\in Z}a_z/M`$, with the same variance error.

Discard scores where a slower tested interval fails to contain the entire time cell. The endpoint-neighborhood estimate there counts a translated mesh for either endpoint and is uniform in $`a_v`$. An endpoint-neighborhood hit costs at most a constant times $`U(\theta)`$ after summing the other two labels. Indeed at each active center there is at most one eligible label from each role, and the individual score is at most $`K_0/U(\theta)`$. Thus the original Cauchy estimate of the discarded contribution still applies.

Use the whole-cell pair majorant with the full widths to count centers and test least labels, adding the requirement that both narrowed slower intervals contain the cell. Each remaining scoring pair passes these tests. A center covering the whole cell contributes to $`U`$ throughout it. With the cap constant $`K_0`$ and at most three candidates per center, the summed majorant is still bounded in $`L^2`$. Its integral per pair is at most $`4a_xa_y/M^2`$. Multiplying by the new fastest mean gives the required main term.

**Different pair gcds.** For a pair divisible by $`g`$ use the projected majorant in [§2 of the gcd estimate](../triple-heights/gcd.md#2-a-conditional-majorant-for-the-two-labels-divisible-by-g), counting full projected centers and testing candidates separately within each role. Add the two narrowed width tests. Both are read at the projected time $`g\theta\bmod 1`$. This preserves the pointwise bound by a constant times the number of projected centers after summing pairs. That count is bounded in $`L^2`$ and is at most $`U(\theta)`$ for every lift. As before the integral per pair is at most $`4a_xa_y/M^2`$.

For the third label $`z`$ the conditional function with denominator $`d=g/\gcd(g,z)`$ uses radius $`d a_z/M`$ in its sum. Its mean is $`2a_z/M`$. The nonzero displacements in the variance again cost at most the product of the new means. The zero contribution only decreases. Thus (2) in the gcd estimate holds with the new means uniformly over the subsets used in the divisor expansion. Recombine that expansion after replacing the functions by their means, before using the pair integral. The means depend only on the third label, so the same nonnegative weights are restored on the desired triples.

The rare-divisor errors apply without change, using the integrated load $`O(M^{-2})`$ at every fixed pair by the pointwise completion cap. One may use the union of the three lists for the frequent-divisor counts and keep each role restricted to its own labels in all sums. These arguments also allow full widths in some or all roles.

## 3. The other triples

Take $`\epsilon`$ down to zero sufficiently slowly by diagonal selection. On every remaining positive triple each pair height $`H`$ satisfies $`D/H=N^{o(1)}`$ by [comparison (5)](../long-paths/reduction.md#2-the-central-score). Indeed the ratio of the largest to the second largest speed and all three gcd ratios are now subpolynomial. This is where the triple height hypothesis gives the lower bound $`H\ge N^{b-o(1)}`$ on all three pairs.

Choose a shortest nonzero integral relation in the maximum norm for each remaining positive triple. For relation height above a sufficiently large fixed multiple of $`M`$, use the [positive Fourier majorant](../short-relations/README.md#2-the-contribution-of-a-triple). At fixed tolerance $`0<\delta<1/2`$ convolve the interval of half-width $`(a_v+\delta)/M`$ with the same kernel and divide by $`1-\delta`$. Only the zero frequency contributes to the integral of the product, giving a charge at most $`8a_xa_ya_z/M^3+O(\delta/M^3)`$.

For smaller relation heights the relation is primitive with three nonzero coefficients, by the pair heights. Apply [the slice estimate](../triple-heights/central.md#1-a-slice-estimate) to the box

```math
[-a_x,a_x]\times[-a_y,a_y]\times[-a_z,a_z].
```

We may omit triples having a zero width. The lengths of the parameter intervals along the speed direction are still at most two and unimodal on parallel lines in the determinant summation. The section areas on the nonzero levels are bounded in sum by their integral by central symmetry and convexity. The box volume is now $`8a_xa_ya_z`$. Thus the noncentral charge is at most

```math
8a_xa_ya_z/M^3+O_\delta(1/(M D)),
```

with total error $`o(1)`$ since $`b>2`$.

The remaining central scores contribute $`o(1)`$ by the central part of [the sparse triple proof](../joint-moments/triples.md#1-an-upper-bound-at-three-different-centers). They are supported on the original full windows with the same pointwise caps and the same distinct-center restriction. For precision, the [weight and displacement reduction](../long-paths/reduction.md#3-weights-and-displacements) now has $`D\ge N^{b-o(1)}`$ and $`D/H=N^{o(1)}`$ throughout. For every fixed $`\lambda>0`$, [the weighted estimate at the lowered threshold](../return-pairs/threshold.md) excludes positive total contribution at relation heights at least $`N^\lambda`$, since $`b>b'`$. At subpolynomial relation heights the [path estimate](../freeze/README.md) and [three-pair estimate](../rescaled-triples/README.md) apply as in that sparse triple proof. Bounded relations give only $`o(N^2)`$ triples by Cauchy applied to the sum of two scaled lists including a sparse one, then against the third list.

All product charges refer to disjoint families of triples. Sending $`\delta`$ to zero proves (1).
