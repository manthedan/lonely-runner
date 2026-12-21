# The joint phase law at a residual pair

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

The [one-phase alternatives](../prime-layers/README.md) and the [exclusion of simultaneous singularities](../phase-spans/README.md#2-results) still leave room for singular dependence of several phases with Haar marginals. We show that the conditional joint law is a mixture of particularly simple measures. Each singular component involves one finite set of coordinates. Forgetting any one coordinate from that set restores product Haar measure.

## 1. Result

Use the [pair measure and data](../phase-spans/README.md#1-setting) for a stationary all-prime process with product factorial pairs, on the full affine extension. In the ordinary cell of finite labels in $`K=\widehat{\mathbb Z}`$ count ordered distinct pairs per unit time of their first points. The first point belongs to the residual process of points without recurring real gaps. Further selections by rules preserved on the full process by translations and positive rational dilations are allowed. Use the data $`z`$ consisting of the ordered real ergodic component $`\omega`$, the first finite label $`j`$, the displacement $`(s,a)\in\mathbb R\times K`$ and optionally the ordinary extra marks of the two points.

Mark a finite or countable family of positive-rate cosets of real recurrent classes by their indices. Take their lattice phases $`\Phi_i`$ at the time of the first point, in a joint ergodic lift. Assume these phases at time zero have product Haar law in the ordinary real components. This holds for one coset from each of [distinct link blocks](../prime-peaks/rotations.md#3-relations-between-several-spaces). We may condition on the indices being present and these assumptions holding, or use a component-dependent index list preserved by the full affine changes below. We use the fixed thresholds on rates and the fixed dimensions of the marked cosets for every finite sublist, then exhaust by a countable choice of thresholds and dimensions.

Write $`I`$ for the index set, $`G_i=(U_i\otimes\mathbb A)/U_i`$ for the phase groups, $`U_i`$ for the rational direction spaces and $`\mathbb A`$ for the adèles. For $`J\subseteq I`$ let $`m_J`$ be product Haar probability on $`G_J=\prod_{i\in J}G_i`$. Let $`\mu_z`$ be the conditional law of $`\Phi=(\Phi_i)_{i\in I}`$ given $`z`$ in the pair measure.

**Theorem.** Almost everywhere there is a unique decomposition

```math
\mu_z=\alpha_\emptyset(z)m_I+
  \sum_{\emptyset\ne S\Subset I}
\tau_{S,z}\otimes m_{I\setminus S}, \tag{1}
```

where $`S\Subset I`$ means $`S`$ is finite. The summands are positive measures, $`\tau_{S,z}`$ is singular for $`m_S`$, and with $`\alpha_S(z)=\tau_{S,z}(G_S)`$ every projection of $`\tau_{S,z}`$ to a proper subset $`J`$ of $`S`$ equals $`\alpha_S(z)m_J`$. The measures are measurable in $`z`$, and $`\sum_{S\Subset I}\alpha_S(z)=1`$.

In particular for any nonempty finite $`S`$ and bounded measurable $`g:G_S\to\mathbb C`$ integrating to zero in each coordinate for every choice of the others, we have

```math
\left|\int g(\Phi_S)\,d\mu_z\right|
  \le\alpha_S(z)\sup_{x\in G_S}|g(x)|. \tag{2}
```

Only the term at $`S`$ can contribute. For example, for the Fourier coefficients

```math
\sum_{\emptyset\ne S\Subset I}
  \sup_{\operatorname{supp} w=S}|\widehat\mu_z(w)|\le 1, \tag{3}
```

where $`w=(w_i)`$ is a finitely supported list of rational rows $`w_i\in U_i^*`$. If the laws of any proper subvectors of $`\Phi_S`$ conditional on $`z`$ are all Haar, the marginal on $`S`$ itself can still have a singular component under (1). We do not assert realizability of arbitrary such mixtures by all-prime processes.

## 2. Proof

[One further coordinate](tests.md) extends the agreement test to a phase conditional on a list of other phases. It excludes two successive singular observations in any given order. [The smallest singular set](mixture.md) shows that the same set of coordinates is responsible in all orders, and proves the measure identities and uniqueness.

## 3. Finite checks

Run [the diagnostic script](check.py) with assertions enabled on Python 3.10 or later.

~~~sh
python3 -IB check.py
~~~

Of 167 increasing event tables on four indices excluding a singularity on the empty set, 16 obey (6) and 151 violate it. The replay compares this condition with (8), checks 84 individual and 336 ordered two-test costs, and finds 20 excess overlaps when dependence is allowed in both directions. For each modulus from 2 to 5 it checks 256 projections, including 191 uniform cases, and 15 interaction bounds. These finite models test the combinatorial and integration steps. At fixed finite modulus their measures are absolutely continuous. Singularity in the theorem uses the limiting argument.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
