# A Haar or singular decomposition of phase at pairs

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

A recurring class has a lattice phase on a compact group. At an observed pair its conditional distribution can differ from Haar measure. We show that all such deviation comes from a measure singular already in the finite coordinates. We allow the observed pair to consist of two points without recurring real gaps.

## 1. Setting and result

Use a [stationary all-prime process](../prime-lags/README.md#1-setting) with product factorial pairs and optional extra marks. Use its [full extension](../prime-locality/recurrent.md#2-the-extended-process-and-its-factor) to $`G=\mathbb R\times\mathbb A_f`$. Put $`K=\widehat{\mathbb Z}`$, giving it volume one. The points in the ordinary cell have finite coordinates in $`K`$. The times of points with recurring real gaps in components for real translations split into positive-rate classes and those into positive-rate cosets of finite-dimensional rational spaces. Use the [ordering on the full extension](../prime-weyl/phases.md#2-ordering-on-the-full-extension) and select a coset by its index when present.

In a real component the selected coset has direction space $`U`$, drift $`u`$, and [phase](../prime-decoding/setting.md#2-lattice-phases)

```math
\Phi\in (U\otimes\mathbb A)/U,
  \qquad \mathbb A=\mathbb R\times\mathbb A_f.
```

One may use an ergodic lift for this phase. Its ordinary law is Haar. In rational coordinates of dimension $`r`$ take its unique representative in $`[0,1)^r\times K^r`$. Refer to the second part as its finite coordinates.

Count ordered pairs of distinct points in the ordinary cell per unit time of first points. They may be restricted by any measurable selection of ordered pairs on the full extension preserved by translations and positive rational dilations. Condition on

* the real ergodic component of the full configuration with its order,
* the finite coordinate of the first point,
* the displacement in $`G`$ and, optionally, the extra marks of the two points.

Denote these data by $`z`$ and write $`\nu_z`$ for the conditional distribution of the lattice phase at the real time of the first point, using that time as the real origin. These are conditional probabilities under a locally finite pair measure, with finite mass on bounded time gaps.

**Theorem 1.** For almost all the data $`z`$ there is a decomposition

```math
\nu_z=\alpha_z m_{\mathrm{Haar}}+\sigma_z,
  \qquad 0\le\alpha_z\le1,
```

in which the finite coordinates of $`\sigma_z`$ have singular distribution with respect to Haar probability on $`K^r`$. Here $`\sigma_z`$ is a positive measure of mass $`1-\alpha_z`$. In particular, absolute continuity in the finite coordinates alone forces the entire phase law to be Haar. The statement is independent of the phase origin and rational basis.

The [Fourier form](phase.md#4-a-fourier-form-without-any-density-assumption) shows that every nonzero character correlation can be matched up to arbitrary accuracy in magnitude or exceeded by character correlations at bounded real frequencies and arbitrarily large denominators. In particular correlations vanishing as the denominator grows on each bounded real frequency set also suffice for Haar measure.

The theorem does not rule out singular conditional laws for pairs of points with no recurring real gaps. That case matters for understanding how a recurrent part can affect the remaining points in an all-prime cover.

## 2. Proof

Work at fixed positive rate thresholds for the class and coset, and fixed dimension, and exhaust at the end.

1. [Small pairings](short.md) uses the exact location pair law to give a bound of order $`1/T`$ for an eigenrow with frequency within $`1/T`$ of zero and bounded hidden norm, on an intrinsic high-probability region.
2. [Simultaneous control](choices.md) uses the posterior theorem to compare many enlarged windows at once. When a larger window projects onto the given one at a prime $`q`$, there is at most one finite place where the local module can change unexpectedly, apart from a short list of excluded primes.
3. [Change of primes](change.md) replaces $`p`$ dividing the observed finite displacement by another prime $`q`$ of comparable size. Uniform comparison of the two projections through the larger window and the small pairing estimate separate the bounded rows in these two configurations. Here the prime $`p`$ is selected with a weight as high as $`p`$ from the pair, so an ordinary unweighted comparison would be insufficient.
4. [Phase](phase.md) transports the conditional measures and applies Fourier decay just in the finite coordinates.

## 3. Checks

Run the [diagnostic script](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

The tests cover 1,622 tile overlaps and 22 variance identities, 1,482 random-subset bounds, 167,616 changes of residue pairs, 17,028 pairs of finite dual rows at distinct primes, 882 character tests and 832 posterior ratios. They check finite ingredients. The assertions on limiting measures rely on the proof.

OpenAI Codex and collaborating AI agents developed these arguments under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
