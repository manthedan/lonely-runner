# Short lists for the primes of agreement

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

At a pair of observed points, the singular alternative for a recurring phase can be detected in the [individual lattice digits](../phase-digits/README.md). Here we prove a converse prediction. If the first point has no recurring real gaps, its finite label and the phase at that point can narrow down the complete set of agreement primes up to $`T`$ to a list of size polynomial in $`\log T`$. This statement concerns the singular alternative.

## 1. Result

Take the stationary all-prime process, full affine extension and pair measure of [the phase decomposition](../prime-layers/README.md#1-setting-and-result). Points have a real position, a finite label and possibly an extra mark. In the ordinary cell the finite label belongs to $`K=\widehat{\mathbb Z}`$. We use product factorial pairs. Fix a coset by its index among those of real recurrent classes on the full extension, with fixed positive lower thresholds on class and coset rates and fixed dimension $`r`$. Condition on this event if it has positive probability. As in that theorem the phase of this coset in an ergodic lift of the real component takes values in the compact group $`(U\otimes \mathbb A)/U`$ with $`U`$ the coset's rational direction space and $`\mathbb A`$ the adèles.

Take ordered distinct pairs in the ordinary cell with the first point in the [residual process](../prime-locality/recurrent.md#1-ordinary-process), consisting of points with no recurring real gap. We allow any further selection by a measurable rule preserved on the full process by translations and positive rational dilations. Count per unit real time of first points and restrict to real displacements $`|s|\le R`$ with $`R`$ fixed. Use the data

* $`\omega`$, the real ergodic component of the full process with its order,
* $`j\in K`$, the first finite label,
* $`(s,a)\in\mathbb R\times K`$, the displacement,
* optionally the extra marks at the two positions.

Write $`z`$ for these data, $`\nu`$ for their measure and $`\Phi`$ for the phase at the first point's time. Use the decomposition of the conditional phase law

```math
\nu_z=\alpha_z m_{\mathrm{Haar}}+\sigma_z,
```

with $`\sigma_z`$ singular. Use $`\mathbb P_s`$ for $`d\nu(z)\,d\sigma_z(\Phi)`$ normalized to probability when it has positive mass. Define the observation and the agreement profile

```math
W=(\omega,j,\Phi),\qquad
A_T=\{p\le T:a\in pK\},
```

using primes only.

**Theorem.** Under $`\mathbb P_s`$, for every $`\epsilon>0`$ there is $`C<\infty`$ such that for all sufficiently large $`T`$ a measurable list $`\mathcal L_T(W)`$ of at most $`(\log T)^C`$ subsets of primes contains $`A_T`$ with probability at least $`1-\epsilon`$. In particular

```math
-\log\mathbb P_s(A_T\mid W)=O_{\Pr}(\log\log T),\qquad
\mathsf H_s(A_T\mid W)=o(\log T). \tag{1}
```

The probability in the first expression is evaluated at the realized value. The entropy in the second is averaged conditional Shannon entropy with natural logarithms.

The list estimate also implies prediction of individual agreements with constant probability after learning earlier ones. For any fixed ordering of the primes through $`T`$, use $`A_{<p}`$ for the profile on primes preceding $`p`$ in that ordering. Sample $`p`$ uniformly in $`A_T`$ when this set is nonempty. For any $`\epsilon>0`$ there is $`c>0`$ such that, with probability at least $`1-\epsilon`$ for large $`T`$,

```math
\mathbb P_s(p\in A_T\mid W,A_{<p})\ge c. \tag{2}
```

Here the probability on the left is computed at the fixed prime before the sampling. The theorem gives no exclusion of a singular phase law.

## 2. Proof

1. [Products of primes](windows.md) gives simultaneous control of the local lattices on every corner of a family of projections. Each hidden place depends on boundedly many primes, so a single random comparison can test even an adaptively chosen corner.
2. [Transport](exchange.md) replaces the entire observed profile on a range by another with product of comparable size. The two marginals are bounded by the ordinary pair measure on fixed windows. For the target characters, the number of substitutions giving any one pulled back frequency is polynomial in $`\log T`$, after discarding arbitrarily little mass.
3. [Prediction](prediction.md) uses the frequency bound and Haar measure at the first point. A trigonometric test for singularity at the second configuration gives the short list in the first. We also prove (1) and (2) there.

## 3. Finite checks

Run `python3 -IB check.py` with Python 3.10 or later and assertions enabled. The [script](check.py) checks 8,064 local patterns and 162,816 matches, 32 profiles with 2,240 displacement tests, 12 overlapping product pairs and 205,756 root branches. In a two-dimensional model it checks 28,665 repeated rows with 21,206 marked primes and 16,452 excluded users. It also tests 27 character averages over 1,512 choices of shifts, 96 conditional chains and 22 information tails. These exact checks address the finite identities. The limiting probability estimates require the arguments in the proof.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
