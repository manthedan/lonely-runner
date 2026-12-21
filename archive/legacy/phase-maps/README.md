# Rational identifications chosen at a pair

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

Can the full data at two observed points distinguish a rational linear map between the directions of two recurring classes, consistently under restriction to a residue? We show that any such isomorphism is multiplication of physical values by a real scalar and respects the drifts. This also constrains singular phase interactions involving more than one class.

## 1. Setting

Use a stationary all-prime process with product factorial pairs, on its [ordered full affine extension](../prime-weyl/phases.md#2-ordering-on-the-full-extension). Write $`X`$ for the ordered configuration, $`\omega`$ for its ergodic component under real translations and $`\lambda`$ for the component law. Mark a fixed finite list of positive-rate cosets of real recurrent classes by their indices. Use fixed positive lower thresholds on coset and class rates and fixed dimensions as in [the component conventions](../prime-layers/choices.md#1-lists-fixed-throughout-the-process), conditioning on positive-probability events. The conclusions exhaust over these choices. No covering assumption is used.

For coset $`i`$ take its rational direction space $`U_i\subset\mathbb R`$ of dimension $`r_i`$, the physical evaluation $`L_i`$ on $`U_i\otimes\mathbb R`$ and drift $`u_i`$ with $`L_i u_i=1`$. We use the common rational identification under changes by positive rational multipliers and translations on the full process. In it $`U_i,L_i,u_i`$ stay fixed. Classes in [distinct link blocks](../prime-ratios/coverage.md#1-the-classes-to-be-removed) do not admit a scalar isomorphism respecting the drifts as in (1) below.

In the ordinary cell with finite labels in $`K=\widehat{\mathbb Z}`$ count ordered distinct pairs per unit time of first points. Keep the data $`z`$ of [the pair experiment](../prime-layers/change.md#1-pair-measure), consisting of $`\omega`$, the first label $`j`$, the displacement $`(s,a)\in\mathbb R\times K`$ and optionally the ordinary extra marks. Write $`\nu`$ for this data measure. Use the full range of displacements, restricting estimates to fixed windows $`|s|\le R`$.

For a prime $`p`$ and $`0\le j_0<p`$ the change at a pair with $`j\equiv j_0\bmod p`$ and $`a\in pK`$ takes $`X`$ to $`D_{1/p}(X-j_0)`$, where the subtraction is on finite labels only and $`D_t`$ is positive rational dilation on real and finite coordinates together. Use the resulting pair, so the first label becomes $`(j-j_0)/p`$ and the displacement becomes $`(s/p,a/p)`$. A measurable event or choice in the data is **preserved** if it is unchanged under each such change almost everywhere on its domain. For a choice on an event we require preservation of the event and equality on it. We use equality in the common rational identification. Further selections preserved on the full process by translations and positive rational dilations may also be used in defining $`\nu`$.

## 2. Results

**Theorem 1.** On a preserved event suppose there is a preserved choice of rational isomorphism $`M:U_1\to U_2`$. Then almost everywhere on that event for a nonzero real $`c`$,

```math
L_2 M=cL_1,\qquad M u_1=c u_2. \tag{1}
```

In fact its projective class, up to nonzero rational multiples, agrees there with a measurable choice from $`\omega`$ alone.

Here preservation is required of the actual map in the hypothesis. In particular two unrelated blocks cannot acquire such an identification even using both observed labels and their displacement.

**Theorem 2.** Take a first point with no recurring real gap, and phases at its time from cosets in distinct link blocks. In [the joint phase law](../phase-joint/README.md#1-result) consider any nonempty singular interaction $`S`$ with positive conditional mass. Almost everywhere in such data, for each nonzero rational character $`w=(w_i)_{i\in S}`$ of nonzero coefficient in $`\tau_{S,z}`$ and each $`\epsilon>0`$ there is a rational basis of $`\bigoplus_{i\in S} U_i^*`$ consisting of rows $`w'`$ satisfying

```math
\left|\widehat{\tau_{S,z}}(w')\right|
  > \left|\widehat{\tau_{S,z}}(w)\right|-\epsilon,
  \qquad
|w_i'u_i-w_i u_i|<\epsilon\quad(i\in S). \tag{2}
```

All rows may be required to have full support. This leaves open whether such a singular interaction occurs.

## 3. Proof

1. [Testing a finite place](local.md) shows that a prescribed isomorphism must match the changes of lattice at an independent random prime. A pair is initially tested with weight on an agreement at another prime. An exact projection identity allows this weight to be removed.
2. [Identifying a map](lines.md) proves uniqueness up to scalar for the resulting almost sure comparison in the ordinary component. This uses the distribution of the one-dimensional quotient modulo a prime in each enlarged component.
3. [Dilation and the Fourier span](proof.md) uses the stationarity of the projective class to determine its action on the real directions. This proves Theorem 1. The joint phase law then gives Theorem 2 by excluding relations on minimal subsets.

## 4. Finite checks

Run [the diagnostic script](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

The replay checks a residue model on 137,634 cases, including 32,884 agreements and 51 weight identities. It tests 2,550 invertible matrices on 19,218 lines, with 1,102 matrices having rootless characteristic polynomial, and 7,936 real scaling identities. Of 2,825 binary subspaces on three two-dimensional factors, 928 have full individual projections. Besides the full space, the minimal relation used by the script has a proper image in 783 cases and gives an isomorphism in 144. These finite checks address identities in the proof. The prime and limit claims require the arguments above.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
