# The grid bound at arbitrary height

[Main results and proof index](README.md)

Choose fixed exponents

```math
2.70<b'<b<B<2.702,\qquad \eta=2.702-B,
```

with $`b'`$ as in [the weighted triple threshold](../return-pairs/threshold.md). We prove that an almost cover has $`\gg N`$ labels on a grid of length $`N^B`$. Compared with the [earlier grid argument](../positive-grid/README.md), we keep the same weighted threshold and take $`B>b`$.

## 1. Centered triples with the new grid hypothesis

Use all the hypotheses of the [centered triple estimate](../positive-grid/sparse.md#1-a-triple-estimate), except that the exponent in the grid hypothesis is now $`B`$. Thus three lists have $`O(N)`$ positive labels each and polynomial height. At least one list has additive energy $`o(N^3)`$, counting ordered solutions of $`a+b=c+d`$. At least one, possibly another, satisfies

```math
\sup_g |V_i\cap g[N^B]|=o(N). \tag{5}
```

For label-dependent centered radii $`r_i(v)/N`$ with $`0\le r_i(v)\le R`$, elect the least speed at each center within each list before testing the radii. Further deletions are allowed. The scores in $`[0,1]`$ on three eligible hits at distinct centers have a fixed completion cap through any two labels, and are bounded by $`K_0/U(t)`$ with $`K_0`$ fixed and $`U(t)`$ the number of distinct active centers in the union at full radius $`R/N`$.

For these scores we still have

```math
\sum_{x,y,z}\mathbb E S_t(x,y,z)
  \le\prod_i\left(\frac2N\sum_{v\in V_i}r_i(v)\right)+o(1).
\tag{6}
```

Indeed use [the transfer proposition](transfer.md) with $`\pi`$ the product of these raw single means. The pair and uniform integrability requirements hold by §1 there. For the second line of (4) use $`L_N=N^b`$ and [the varying-width bound](../positive-grid/widths.md).

On a rectangle keep the original scores, since restriction preserves eligibility of winners and only decreases $`U`$ in the upper bound on each score. Sparse energy is inherited by subsets. No grid hypothesis is needed for this large-height comparison.

For the first line of (4) take $`M_N=D_N`$ from [the simultaneous projection](../projected-hits/cuts.md) with the displayed example of $`P`$ there. We have $`(\log\log N)\log D_N=o(\log N)`$. Use the [private rectangle proof](../positive-grid/sparse.md#1-a-triple-estimate), which uses no bound on $`B`$. To spell out the election, elect again separately in the three restricted lists on the rectangle and use the same narrowing intervals. Every hit supporting the original scores remains. The inside two lists consist of multiples of $`G`$, so their winning configurations translated together by $`1/G`$ preserve the widths, errors and coincidences. Their count of eligible pairs at distinct centers, clipped to a fixed bound, is measurable in $`Gt`$ modulo one. The outside label fails divisibility by $`G/\gcd(G,D_N)`$, as needed for projection. On times when the full number of distinct active centers is bounded by $`L`$, clipping at $`L^2`$ suffices. The omitted score is uniformly negligible as $`L\to\infty`$. The projected outside mean is at most the outside raw mean, and the inside pair mean is at most the product of the two inside raw means by the distinct-center estimate. This proves (4). If (6) failed, the transfer proposition would contradict (5) since $`b<B`$.

Consequently all [three sparse consequences](../positive-grid/sparse.md#2-applications-to-sparse-lists) hold under (5). These are the cubic upper bound in the limiting law, the narrow-window tail estimate and the narrow-window estimate with an additional lattice witness. In the last application the grid hypothesis need only hold for the sparse role. The logic and all cutoffs there use (6) with the same score bounds as before.

## 2. Sparse and structural lists

Suppose now there is an almost cover with (5) on the entire list. Use the [polynomial-height extraction and decomposition](../positive-grid/README.md#2-from-almost-coverage-to-two-kinds-of-speeds) with the new $`B`$. A grid on a sublist divided by a common integer scales back without any increase in length. All the preparation there needs from (5) is the absence of positive proportions on grids of each fixed linear length. We obtain a polynomially bounded almost cover, still called $`V`$, with

```math
\#\{(v,w)\in V^2:H(v,w)\le LN\}=o_L(N^2)
  \quad(L>0\text{ fixed}), \tag{7}
```

and a decomposition $`V=W\sqcup S`$. Here $`W`$ has additive energy $`o(N^3)`$ and $`S`$ is exhausted in proportion by finitely many progression parts at a time. Use the same grouping by horizontal lattice bases, mergers and separate elections as in that preparation.

The [conditional and marked moment estimates](../positive-grid/inputs.md) now hold. Indeed the marked pair input needs just (7), and the three sparse estimates used there were verified in §1. For fixed integer dilates and their finite unions use the same argument there with any intermediate $`b<B_1<B`$ in place of its intermediate exponent. In particular, $`g\mid av`$ and $`av/g\le N^{B_1}`$ imply $`v\in(g/\gcd(g,a))[N^{B_1}]`$. The energy and pair hypotheses for such unions follow by the $`L^4`$ triangle inequality on the exponential sums and by $`H(av,cw)\ge H(v,w)/\max(a,c)`$. All restrictions of winning masks in those arguments can retain the election of the containing list.

## 3. The mixed cubic

We check the change of exponents in the [mixed moment with one structural hit](../positive-grid/mixed.md). The target is the same identity in the limiting law, with the sparse election kept fixed and an arbitrary selection on the structural role.

Choose $`\bar b`$ strictly between $`b`$ and $`B`$. At each fixed finite stage take the whole enlarged layer containing a positive-density structural selection. By [the crossing estimate](../positive-grid/crossing.md#1-active-layers) the union with $`W`$ satisfies (7), and all except $`o(N^2)`$ crossing pairs have

```math
H(w,u)\ge N^{\bar b}. \tag{8}
```

This uses only $`B-\bar b>0`$. It includes the unselected indices of the enlarged layer, and continues to apply under the [fixed denominator changes](../positive-grid/crossing.md#2-use-in-lattice-presentations). Thus the [early upper comparison](../positive-grid/mixed.md#2-the-early-upper-bound-with-weaker-pair-heights) holds, using (7). Also [the sorting of the early classes](../positive-grid/mixed.md#3-the-active-layer-calculation) holds with (8) in place of the power $`3.05`$. Its unmarked calculation uses the conditional sparse pair identity from §2. In particular the removal of the exceptional crossing pairs in (8) is made at fixed compact and raw-count truncations with bounded pair density, before exhaustion.

For the remaining triples $`x,y,u`$ with sparse labels $`x,y`$, put $`G=\gcd(x,y,u)`$ and $`D=\max(x,y,u)/G`$. The two early cuts and (8) give

```math
D\ge N^{\bar b},\qquad
D/H(v,w)=N^{o(1)}\quad\text{on each of the three pairs}. \tag{9}
```

These are uniform assertions after the slow choice of the early thresholds. Here is the verification for [the short-relation and marking argument](../positive-grid/mixed.md#4-short-relations-and-marks-on-the-remaining-triples).

1. For deletion of zero levels at bounded relative shortest relation height, (9) has the needed margin to apply [the central estimate](../positive-grid/widths.md#3-the-other-triples) with exponent $`b`$. As there, the raw position may be thinned on a fixed raw-count cap to elect its designated hit with probability bounded below. At larger relative heights $`N^2/D=o(1)`$ still holds.
2. In the [rank-two representation](../level-pairs/collapse.md#1-statement) order $`x\ge y`$. We have $`u\le xN^{o(1)}`$, $`x/G\ge N^{\bar b-o(1)}`$ and both $`\gcd(x,y),\gcd(x,u)\le GN^{o(1)}`$. Take the exponent $`\mu=b`$ in that representation. The original modular threshold there is lowered to $`2.70`$ by [the balanced lift](../dense-shift/modular.md#5-box-and-order-consequences), as in [the pair threshold calculation](../return-pairs/threshold.md). Explicitly, on the restricted edges in [§4 of the representation](../level-pairs/collapse.md#4-representing-many-edges), let $`\theta`$ be the coefficient divisor exponent, $`\sigma=1-\theta`$. The two residue multiplicities are at most $`N^{\theta+o(1)}`$, the rational ratio height at most $`N^{\sigma+o(1)}`$, and the modulus has exponent at least

```math
b-\theta>2.70(1-\theta).
```

   In the [two-list box step](../level-pairs/collapse.md#2-two-lists-in-a-common-modular-box), both support exponents are at least $`\sigma`$ after multiplicity selection. Thus the lift uses $`r=\sigma`$ and ratio exponent sum $`2\sigma`$, giving exactly the test $`2.70\sigma`$ with no imbalance term. The inequality is strict also at $`\sigma=0`$. The enlargement and additive arguments there require only modulus exponent above $`2\sigma`$, and for the step differences above $`1+\sigma`$, both satisfied. The row identities use $`b>2`$.

3. The [separation into blocks](../level-pairs/separation.md) therefore applies on the remaining edge families of shortest relation height $`N^{1+o(1)}`$ or smaller. A one-dimensional representation would put the active layer on a grid of length $`N^{1+o(1)}`$, contradicting (5). The two-dimensional case only uses the height bounds on those edges, so no stronger version of (7) on all sparse pairs is required.
4. The [affine comparison](../level-pairs/affine.md) and [two compact cutoffs](../level-pairs/cutoff.md#2-two-cutoffs) require $`H(x,y)\ge N^{2.70}`$ on the represented triples, given by (9). Thus the passage from unmarked to marked masses, compact exhaustion and broadening the structural interval work with the same hypotheses. The [election expansion and midpoint widths](../positive-grid/mixed.md#5-elections-and-displacements) use only fixed denominator changes at each cutoff.

This proves the mixed moment identity at the new exponent. The power savings just checked are required on the specified families of triples only. In particular no substitution of the grid hypothesis for a pointwise height assumption on every sparse pair is being made.

## 4. Completing the proof

We have verified all changed inputs to the [midpoint line calculation](../positive-grid/common.md) and [the contradiction for almost covers](../positive-grid/README.md#3-proof-of-the-contradiction). To summarize the application, use the two displacements at prescribed raw departure masses $`s=3/8,1/8`$. The sparse and structural elected counts of common intervals at the midpoint have the same line identities, the common sparse cubic is at most the cube of its raw mean by (6), and the event of no common interval has probability at most $`s^2/2`$ by [the last-departure argument](../positive-grid/basic.md#2-a-bound-on-the-probability-of-no-common-interval). That argument uses (7).

In particular [the sparse winning mass argument](../positive-grid/inputs.md#4-sparse-winning-mass) gives original sparse elected mean at least one in the limit. It uses the conditional sparse moments and fixed dilations checked in §2. Thus at departure mass $`1/8`$ the common sparse mean is at least $`7/8`$.

At the first displacement the [integer inequality](../positive-grid/basic.md#3-a-lower-bound-on-the-common-structural-mean) forces the common structural mean above $`1/2`$. At the second displacement this mean is still at least $`1/2`$, and the [line-probability calculation](../positive-grid/profiles.md) with [the structural turnover bound](../positive-grid/turnover.md) gives probability strictly greater than $`1/128`$ of no common interval. This contradicts $`s^2/2=1/128`$. Hence there is no almost cover satisfying (5) on the whole list.

By taking putative failures with constants decreasing to zero, this proves (1) for some constant $`c_0>0`$ without the requirement on $`\omega_v`$. For the full result take $`0<c<c_0/3`$ and remove from the original list all labels with $`\omega_v<c`$. Only points of their original winning intervals can be newly missed, at total cost at most $`2c`$. Thus if $`p_N(V)<c`$ the sublist has miss probability below $`c_0`$ at the same $`N`$. Applying the unweighted conclusion there proves (1).
