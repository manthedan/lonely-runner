# Rational directions detected by phase at a pair

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

We give restrictions on the singular alternative in the [phase decomposition](../prime-layers/README.md). At a pair whose first point has no recurring real gap, every nonzero conditional character correlation forces correlations of comparable size spanning all rational directions, arbitrarily close in real frequency. Also, phases from two distinct link blocks cannot both realize the singular alternative at the same pair.

## 1. Setting

Use the [setting for short lists](../phase-lists/README.md#1-result) on the full affine extension of a stationary all-prime process with product factorial pairs. Mark a positive-rate coset of a real recurrent class by its index, conditioning as there on positive lower thresholds on both rates and a fixed dimension $`r`$. Its rational direction space is $`U`$ with drift $`u`$. We may take fixed finite lists of these markings with their thresholds, conditioning on positive probability.

Count ordered distinct pairs per unit time of first points, in the ordinary cell of finite labels in $`K=\widehat{\mathbb Z}`$. Require that the first point belong to the residual process of points with no recurring real gap. Further pair selections preserved on the full process by translations and positive rational dilations are allowed. Condition on the data $`z`$ consisting of

* the ordered real ergodic component $`\omega`$,
* the first finite label $`j\in K`$,
* the displacement $`(s,a)\in\mathbb R\times K`$,
* optionally the extra marks of the two points.

Write $`\nu`$ for the measure of the data, and $`\nu_z`$ for the conditional law of the lattice phase $`\Phi\in (U\otimes\mathbb A)/U`$ at the first point's time. Here $`\mathbb A`$ is the ring of adèles. Use an ergodic phase lift in each real component. We have $`\nu_z=\alpha_z m_{\mathrm{Haar}}+\sigma_z`$ with $`\sigma_z`$ singular. Write $`\mathbb P_s`$ for $`d\nu(z)\,d\sigma_z(\Phi)`$ restricted to any fixed window $`|s|\le R`$ and normalized when it has positive mass.

## 2. Results

**Theorem 1.** At almost every datum $`z`$, for every nonzero rational row $`w\in U^*`$ with $`|\widehat{\nu_z}(w)|>0`$ and every $`\epsilon>0`$, there exist $`r`$ linearly independent rational rows $`w_i`$ with

```math
|w_i u-wu|<\epsilon,\qquad
|\widehat{\nu_z}(w_i)|>|\widehat{\nu_z}(w)|-\epsilon.
```

In particular the Fourier support spans the full rational dual whenever the law is non-Haar. More generally any measurable rational subspace of $`U^*`$ chosen from $`z`$ and unchanged in the [prime changes](lattice.md#2-the-pair-experiment) has dimension zero or $`r`$ almost everywhere on the singular branch.

**Theorem 2.** Suppose two such phases have product Haar law in the joint real component lifts, as holds for [distinct link blocks](../prime-peaks/rotations.md#3-relations-between-several-spaces). Under the joint pair measure the two singular events have intersection of measure zero. Here the singular event is membership of the realized phase in a measurable carrier of $`\sigma_z`$ of conditional Haar measure zero. In particular the two conditional singular masses sum to at most one almost everywhere. This differs from an assertion of conditional independence at a pair.

Neither theorem rules out a single singular law.

## 3. Proof

1. [Rare choices](rarity.md) uses the quantitative bound on the Haar cost of each proposed profile of agreement primes. Any set of primes through $`T`$ chosen from $`(\omega,j)`$ with reciprocal sum $`o_{\Pr}(\log\log T)`$ in the ordinary law contains only $`o_{\Pr}(\log\log T)`$ of the actual agreements on the singular branch. A similar estimate holds for tuples. Multiplying the Haar costs for two phases proves Theorem 2.
2. [Two lattices at a pair](lattice.md) applies this transfer to bounded vectors at both ends of a prime change. This yields a prime denominator for every cross pairing of a bounded row at one end and a bounded vector at the other. An invariant proper nontrivial rational subspace would force one such pairing to vanish, giving Theorem 1.

## 4. Finite checks

Run the [diagnostic script](check.py) using Python 3.10 or later with assertions enabled.

~~~sh
python3 -IB check.py
~~~

The replay checks profiles at 30,030 residues, 192 weighted tests and 639 joint tails. It checks disjoint tuple counts on 4,224 patterns with 10,904 ordered disjoint choices, and tests the lattice argument on 1,250 integral rows and 47,670 pairings. The latter include 16,266 cases of dual extension and 2,210 zero pairings at a generating target class. There are 5,832 frequency scaling checks. These are finite identities. The probability and limiting claims rely on the proofs above.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
