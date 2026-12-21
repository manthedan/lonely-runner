# One further coordinate

[Result](README.md) · [Mixture](mixture.md)

## 1. Transport with additional observations

Work with the [pair measure](README.md#1-result), using a fixed finite list of indices throughout this chapter. We use real windows $`|s|\le R`$ of arbitrary fixed size, so may also use $`2R`$ for transported pairs. Before restricting to a window the measure is locally finite over the displacement. Write $`\lambda`$ for ordinary component probability.

Use jointly lifted phases as in [the single phase calculation](../prime-layers/phase.md#1-conditioning-and-transport). Joint lifts can be obtained by joining the individual lifts over the process, then taking a real ergodic component, using ordinary measurable disintegration. The marginals in an ergodic joining are the given individual ergodic laws. Any two choices differ by a translation in each phase in joint law with the process. Indeed join the two full lifts ergodically over the process in a given component. The difference is constant in each coordinate by the same common translation argument. These translations may be chosen measurably by disintegration and ergodic decomposition. This also works for a countable family.

At a change of primes, or a [change of products](../phase-lists/exchange.md), fix the integers of the change including the two finite residues. In the notation there let $`q/d`$ be the multiplier. The pieces of the data map bijectively, and the phase changes are

```math
\Phi_i'=(q/d)\Phi_i+c_i(\omega). \tag{4}
```

The constants can depend on the fixed branch parameters. Apply the change simultaneously to all coordinates of the joint lift, identifying the result with the chosen joint lift by the preceding translation rule. In particular (4) holds jointly, the changes preserve Haar measures, and they apply for all needed branches simultaneously outside null sets. Marks on cosets and assumptions in use are preserved under the full affine changes.

Consequently we may do both of the following.

1. Restrict the joint pair measure by an event in $`(z,\Phi)`$ transported by these changes.
2. In the resulting measure fix $`i`$ and disintegrate the law of $`\Phi_i`$ given $`(z,\Phi_C)`$ for a finite list $`C`$ omitting $`i`$.

The conditional kernel is still transported by (4). This follows by disintegration since $`(z,\Phi_C)`$ alone maps bijectively on the specified pieces. Domination of all relevant fixed marginal measures is preserved upon restriction.

**Lemma 1.** Under either or both operations, the conditional kernel of $`\Phi_i`$ is the sum of a multiple of Haar probability and a measure singular for Haar. The singular event, meaning membership in a measurable conditional Haar-null carrier of that singular measure, is transported up to null sets.

Indeed the [finite-coordinate split and separation proof](../prime-layers/phase.md#2-finite-coordinates) applies verbatim to this kernel. To detail the role of extra data, the split over the finite representative is preserved by (4) and countability of the diagonal translations used in taking representatives. The decay (14) there for its absolutely continuous part is a pointwise assertion about each conditional measure. The weighted source marginal still converges to ordinary pair mass on any fixed event by the same displacement domination. The target marginal bounds apply jointly by (4). A character chosen from the enlarged data has bounded norm and bounded denominator in the source up to arbitrarily small loss. The separation estimate holds simultaneously for all such characters on its good event, since it tests the component lattices alone. Thus the same argument kills each nonconstant Fourier coefficient of the absolutely continuous part. This proves the asserted Haar form, and the event statement follows by uniqueness of the split.

## 2. The agreement test

For the original kernel given $`(z,\Phi_C)`$ write $`E(i\mid C)`$ for the singular event of Lemma 1. Set

```math
H=\log\log T,\qquad I_*=\{p\text{ prime}:H^2\le p\le T\},
  \qquad A=\{p\in I_*:a\in pK\},\qquad d(F)=\prod_{p\in F}p.
```

**Lemma 2.** On any positive-mass singular event $`E(i\mid C)`$ in the fixed window, take the normalized measure. Given $`\epsilon>0`$, for all large $`T`$ we have tests of $`F\subseteq I_*`$ using $`(\omega,j,\Phi_C,\Phi_i)`$ which accept the true $`A`$ with probability at least $`1-\epsilon`$. Each test obeys

```math
m_{\{i\}}\{\Phi_i:F\text{ is accepted}\}\le e^{cH}/d(F) \tag{5}
```

for fixed $`\omega,j,\Phi_C`$, with $`c`$ independent of $`T`$.

Use the [full profile test](../phase-spans/rarity.md#1-a-test-of-the-full-profile) on coordinate $`i`$ with the following details.

* The lattices, retained primes and candidate products are the same as for $`i`$ alone. The exclusions in [the exchange](../phase-lists/exchange.md#1-the-retained-profiles) cost vanishing mass on $`E(i\mid C)`$ by domination. The transported target marginal is bounded by the target pair measure restricted to the same singular event by Lemma 1 and the branch count there.
* In [choosing a finite menu](../phase-lists/prediction.md#1-a-finite-set-of-tests) of polynomials on $`G_i'`$ allow the target selection rule to use $`(\omega',\Phi'_C)`$ exactly. Approximation of the selection events by finitely many rectangles uses this as a single variable in place of $`\omega'`$. The finite partitions of the other variables are unchanged in form. Given $`\omega,j,\Phi_C`$ and a candidate product, its substitution and the fresh residue, we can compute $`(\omega',\Phi'_C)`$ by (4) without guessing anything, independently of $`\Phi_i`$. Thus there are still boundedly many guesses for the remaining source data, and the success proof in [Prediction §2](../phase-lists/prediction.md#2-success-and-cost-of-a-test) applies with the target singular measure just described.
* For fixed $`\omega,j,\Phi_C`$ the same Parseval estimate applies to the resulting function of $`\Phi_i`$. Only the frequencies of this one coordinate are counted. The repeated-frequency bound in [Exchange §3](../phase-lists/exchange.md#3-counting-repeated-frequencies) holds for arbitrary choices of the individual polynomials after the target component cuts. Hence (12) of Prediction gives (5). We may reject on any undefined inputs.

## 3. Two tests

**Lemma 3.** For $`i\ne k`$, $`i\notin C`$, $`k\notin D`$ and $`k\notin C`$ we have

```math
E(i\mid C)\cap E(k\mid D)=\varnothing \tag{6}
```

up to pair null sets. In particular $`i`$ may belong to $`D`$.

Take the union $`J`$ of the indices in (6). The law at the first point of $`(\omega,j,\Phi_J)`$ on any positive-mass part of the fixed pair window is absolutely continuous with respect to

```math
d\lambda(\omega)\,dj\,dm_J,
```

where $`dj`$ is Haar probability on $`K`$. This follows as in [the two-phase argument](../phase-spans/rarity.md#4-two-phases-at-one-pair) since jointly the finitely many phases at time zero belong to the real Kronecker factor with product Haar law. The first point is residual.

If the intersection has positive mass, choose the two errors in Lemma 2 small enough that both tests accept $`A`$ simultaneously on at least three quarters of it. Also $`d(A)\ge H^H`$ with probability tending to one there, since the displacement marginal is dominated by a constant times Haar, for which $`|A|\ge H/2`$ with probability tending to one by independence. For each fixed candidate $`F`$ integrate first over $`\Phi_k`$ under product Haar. The other test does not involve this coordinate. Integrating next over $`\Phi_i`$ thus bounds the probability that both tests accept $`F`$ by $`e^{2cH}/d(F)^2`$, increasing $`c`$ to the larger of the two constants. Summing for $`d(F)\ge H^H`$ costs at most

```math
H^{-H} e^{2cH} \prod_{p\in I_*}(1+1/p)
  \le H^{-H}e^{(2c+1)H+O(1)}.
```

This vanishes, contrary to absolute continuity. This proves (6).
