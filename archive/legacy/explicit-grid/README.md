# A single almost-covering grid below exponent 37/27

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

We give an explicit range for [the single-grid theorem](../taller-grid/README.md#1-the-results) and extend its pair-height obstruction. The input is the [estimate on finer rows](../finer-rows/README.md#1-results). We spell out its use since several intermediate results were formulated with a slightly smaller auxiliary ceiling.

## 1. Concentration

Take a set $`V`$ of at most $`N`$ distinct positive integers. Write

```math
p_N(U)=\Pr_t\{\|vt\|>1/N\text{ for every }v\in U\},\qquad
g[L]=\{gj:1\le j\le L,\ j\in\mathbb Z\},
```

where $`t`$ is uniform modulo one and $`\|\cdot\|`$ denotes distance to the nearest integer. We call a sequence with $`p_N(V)\to0`$ an almost cover. All sublists keep the parameter $`N`$.

**Theorem 1.** Fix $`s<37/27`$. If an almost cover satisfies $`\max V/\gcd V\le N^s`$ then

```math
\min_{g\in\mathbb Z_{>0}}p_N\big(V\cap g[N H_N]\big)\longrightarrow0
  \qquad\text{for every prescribed } H_N\longrightarrow\infty. \tag{1}
```

In fact, at arbitrary heights it suffices that only $`o(N^3)`$ triples have **all three** pair heights above $`N^s`$, where

```math
H(v,w)=\max(v,w)/\gcd(v,w).
```

In particular the height assumption may be imposed separately on two parts of a partition, dividing each part by its own gcd. The two steps can have arbitrarily large reduced ratio. For example, within each part one can have any subset of $`g_i[N^s]`$.

For the height version, given $`s<37/27`$ and any $`\epsilon>0`$ there are $`C,c>0`$ and $`N_0`$ such that $`N\ge N_0`$, $`p_N(V)<c`$ and the stated height bound imply $`p_N(V\cap g[CN])<\epsilon`$ for some $`g`$. Indeed otherwise choose counterexamples at successively larger $`N`$ with $`C=j`$ and $`c=1/j`$, contradicting (1).

The conclusion concerns covered measure. It does not give exact clearance or remove all height assumptions.

## 2. Using the angular estimate

Fix

```math
4/11<\alpha<10/27,\qquad 0<\alpha_0<\alpha.
```

**Lemma 2.** [Exterior Scores](../exterior-scores/README.md#1-the-estimate) and [Plane Scores, Theorem 1](../plane-scores/README.md#1-result) hold with these parameters. In particular their speed cutoff is $`N^{1+\alpha_0}`$.

**Proof.** In those results $`\alpha`$ was chosen below $`.37`$ to use the consequences of [Active Lifts](../active-lifts/README.md#1-results). The three inputs there now hold throughout the stated range by [Finer Rows](../finer-rows/README.md#1-results). The following are the scale checks for this substitution.

* At the common scale $`H^{1/\alpha}\le N\le H^C`$, $`C>3`$ fixed, we have $`N\ge H^{27/10}`$. In particular $`H^2/N\le H^{-7/10}`$ and $`H^5/N^2\le H^{-2/5}`$. Both [Joint Large Values](../joint-large-values/README.md#1-theorem) and [Wiener Cubics](../wiener-cubics/README.md) require only $`H^{5/2+\epsilon}\le N`$ for some fixed $`\epsilon>0`$ on this side of the range. This still allows the subpower change of $`N`$ in [Common Steps](../common-steps/steps.md), which uses $`5/2+1/20`$. The [paired large value estimate](../paired-peaks/README.md#1-event-theorem) takes the multiplier cutoff between $`N^\tau`$ and $`N^{1-\tau}`$ for sufficiently small fixed $`\tau>0`$ when the cutoff has positive exponent.
* In [Conditional Peaks, Deletion §2](../conditional-peaks/deletion.md#2-from-one-large-residual-to-assignments), replace the numerical estimate $`H^2\le N^{.74}`$ by $`h_1 M\le H^2\le N^{20/27}<N^{3/4}`$. Its assignment theorem only needs a fixed power gap below $`N`$. The angular applications in [Assigned Peaks](../assigned-peaks/deletion.md), [Peak Energy](../peak-energy/digits.md), [Conditional Peaks](../conditional-peaks/deletion.md) and [Slice Peaks](../slice-peaks/sampling.md) use the same assignment test, with multiplier and length parameters of exponent at most $`\alpha`$. They use the graph estimate directly or its assignment and sampling arguments. In particular a concentration in $`\lesssim h\ell^2`$ bins of width $`\asymp_*1/(Nh)`$ on the selected $`\asymp_*hP^2`$ rows with a power number of multipliers per row is excluded by the new theorem. Here comparison symbols with a subpower allowance are as in Finer Rows.
* [Cluster Planes](../cluster-planes/concentration.md) uses the second theorem of Double Angles through **Corollary 2** of Active Lifts. It is important to use the full corollary here, including the large-count estimate outside progressions. This supplies the residual estimate used also in [Axial Counts](../axial-counts/README.md). These applications of the angular bounds in [Cut Harmonics](../cut-harmonics/README.md#2-proof-guide) and [Wide Harmonics](../wide-harmonics/README.md#1-the-result) take the upper scale first at $`H\le N^{\alpha_0}`$. Replacing $`H`$ by $`H'=H N^{o(1)}\ge H`$ to absorb multiplier and length factors gives $`H'\le N^\alpha`$ eventually, as in [the residual calculation](../cut-harmonics/residual.md). The lower power bound on $`H`$ permits increasing $`C`$.

* In [the normal cutoff](../exterior-scores/normals.md#3-the-normal-cutoff) let $`1+\theta`$ be the exponent of the maximum speed divided by the triple gcd, and $`\gamma`$ the exponent of the primitive coefficients being removed. The positive-power case has $`0<\gamma\le.9\theta`$, $`\theta\le\alpha_0`$. Hence $`1+\gamma<1+\theta<1+\alpha`$, precisely the range in **Corollary 3**. The subpower case uses [Harmonic Projections](../harmonic-projections/README.md#2-hits-and-the-single-grid-question), which permits any fixed polynomial height.

Thus the [integral comparison](../exterior-scores/integrals.md#3-the-comparison) gives Exterior Scores with the new parameters. The [splitting argument](../plane-scores/parts.md) for Plane Scores uses this estimate, [Two Grids](../two-grids/README.md#1-the-estimate) and [the rational-plane bound](../plane-scores/plane.md). The latter two allow any fixed polynomial height. This proves Lemma 2.

## 3. The pair-height obstruction

**Theorem 3.** In [Middle Band, Theorem 1](../middle-band/README.md#1-a-necessary-configuration), the lower exponent $`a`$ can be **any fixed number** in $`(15/11,37/27)`$. In particular the upper exponent $`b<2.702`$ may be held fixed while varying $`a`$.

**Proof.** Choose

```math
a<A<1+\alpha_0<1+\alpha<37/27.
```

Keep the two exponents $`B,b`$ of [the height cut](../middle-band/height.md) unchanged. The [product selection](../middle-band/products.md) takes place at an arbitrary fixed polynomial height and is unchanged. On the blocks of its proof write $`D_*`$ for the largest upper band endpoint divided by the triple gcd. By [the lower cutoff argument](../middle-band/height.md#2-the-lower-cutoff), we need the normal cutoff and integral comparison only on blocks with $`D_*\le N^A`$.

For clarity, the normal cutoff there is summed on the original list. For positive coefficient exponent its height parameter now satisfies $`1+\theta\le A`$, so the last comparison in Lemma 2 applies. For subpower coefficient height the original list still has polynomial height. For the integral comparison one first divides **within each block** by the triple gcd. The resulting speed bounds are $`N^A`$, with room for subpower factors under $`N^{1+\alpha_0}`$. Both progression exclusions used in the comparison lift by multiplying the steps by the triple gcd. The power errors sum over the subpower number of blocks, and the product charges use disjoint label triples. This proves the same lower cutoff. The upper cutoff and the subsequent triangle argument use only $`B,b`$, the fixed gap $`A-a>0`$ at the lower end and the comparability of the three pair heights up to subpower factors. This proves Theorem 3.

**Proof of Theorem 1.** Choose $`\max(s,15/11)<a<37/27`$. If (1) fails, Theorem 3, even just its conclusion for one fixed interval exponent, gives $`\gg N^3`$ triangles with all pair heights at least $`N^a`$. This contradicts the triple hypothesis. For the height version every pair height is at most $`\max V/\gcd V`$. For a partition into two parts every triple contains a pair in one part, so the corresponding height bound there suffices.

There is also a short route to the height version alone. Normalize the list by its gcd. In [the sparse reduction](../middle-band/products.md#1-the-sparse-lists) omit the polynomial sublist extraction since the normalized labels already satisfy the height bound. Failure gives a product with a fixed positive excess in (2) there. Choose $`s<1+\alpha_0<1+\alpha<37/27`$ as above. Apply Lemma 2 in the form of Plane Scores with all marks one, the centered shortened intervals, and the indicated winner and truncation tests inside the score. The sparse list has energy $`o(N^3)`$, all scored pair heights have a fixed power gap above $`N`$, and the cutoff bounds the total score and every pair sum. The upper bound is the very product of raw masses used there, a contradiction.

## 4. Checks

Run [the finite checks](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

The checks use rational arithmetic for the exponent gaps, test the relation between band endpoints and pair heights, and check the two-part criterion with overlapping grids and exceptions. The asymptotic estimates use the proofs above.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
