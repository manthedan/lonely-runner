# Nonconcentration of short rows and columns after changing two primes

[Simultaneous lattice changes](transport.md) · [Repeated vectors](coincidences.md) · [Finite checks](check.py)

## 1. Results

We study the [all-prime process](../prime-lags/README.md) with a marked positive-rate coset of a class for recurring real gaps. The coset supplies a finite-dimensional rational space $`U`$, a lattice $`\Gamma`$ in it and intrinsic real norms on vectors and linear forms. All are defined from the law in a real ergodic component, as detailed in [the construction](transport.md#1-intrinsic-lattices).

For $`J\to\infty`$ take $`P=2^i`$, with $`2\le i\le J`$ drawn with weights $`1/i`$. Use the $`m`$ primes in $`[P,2P)`$, omitting initial blocks if necessary. One can couple the original process $`X`$ to an array of processes $`X(p,q)`$, $`p\ne q`$ in this block, by a common parent. In passing to $`X(p,q)`$ one undoes a projection at $`q`$ and makes a projection at $`p`$. The scale in the time coordinate is $`q/p`$. For a fixed $`p`$ use the same uniform residue in $`X`$ for all $`q`$. Each target has the original law.

**Theorem 1.** Write $`\Gamma'_{p,q}`$ for the lattice of the target and $`\Lambda_{p,q}=(p/q)\Gamma'_{p,q}`$ in source coordinates. Use source norms and fix $`B<\infty`$. Write a star for a dual lattice or norm. Then

```math
\begin{split}
\mathbb E\frac1m\sum_p\max_{\alpha\in\Gamma^*/p\Gamma^*}
  \frac{\#\{q\ne p:\exists b\in\Lambda_{p,q}^*,\
0<\|b\|_*\le B,\ pb\in\alpha\}}{m}&\longrightarrow0,\\
\mathbb E\frac1m\sum_q\max_{\alpha\in\Gamma/q\Gamma}
  \frac{\#\{p\ne q:\exists v\in\Lambda_{p,q},\
0<\|v\|\le B,\ qv\in\alpha\}}{m}&\longrightarrow0.
\end{split}
```

Here the residue classes are viewed as subsets of the corresponding source lattices. Also with probability tending to one for a uniform ordered pair of distinct primes, $`p\Lambda_{p,q}^*\subset\Gamma^*`$ and $`q\Lambda_{p,q}\subset\Gamma`$.

The maxima may depend on all the component data and all the projection choices. The result controls a whole residue class of bounded vectors, including the integral case. The proof uses many changes in one component. Concentration on a positive fraction of rows would give a rational subspace preserved by a positive fraction of both types of change. Applying enough of those changes simultaneously would produce arbitrarily short vectors in a process with fixed law.

**Proof.** The [transfer lemma](transport.md#3-a-common-family-of-extensions) replaces $`\Lambda_{p,q}`$ by $`\Lambda(p,q)`$ outside an expected $`o(1)`$ fraction of pairs, which bounds the change of each averaged maximum. The inclusions follow from $`p\Gamma\subset\Lambda(p,q)\subset q^{-1}\Gamma`$. Apply [the dual and primal estimates](coincidences.md#3-nonconcentration-in-a-fixed-coordinate).

## 2. An average of phase observations

The phase of the coset is Haar on $`(U\otimes\mathbb A)/U`$, where $`\mathbb A=\mathbb R\times\mathbb A_f`$. In a basis of $`\Gamma`$ this uses an independent uniform real representative in $`[0,1)^r`$ and uniform finite coordinates in $`\prod_\ell K_\ell`$. In the common-parent construction the source phase $`\Phi`$ is uniform even given the parent ergodic component and the projection choices. The phase at target $`p,q`$ is

```math
\Phi_{p,q}=(q/p)\Phi+t_{p,q}
```

for component-dependent constants $`t_{p,q}`$. Indeed take [hidden coordinates in the parent](../prime-hidden/coordinates.md#2-stationary-coordinates) and divide them by the projection denominators, so the identity holds with zero translation. The extensions are ergodic under the respective rescalings of the time action. A change of hidden origins adds only a constant. The character $`\chi_a`$ for a rational row $`a`$ uses the exponential of $`2\pi i`$ times the real pairing minus the sum of the finite fractional parts of the local pairings. This is well defined on the quotient by the product formula for additive characters. The characters are complete, for example by exhaustion by the real tori modulo $`n!\Gamma`$.

**Corollary 2.** On every marked component prescribe a measurable square-integrable function of the phase, of Haar mean zero. Assume its mean square, averaged over the components, is finite. Use this prescription at the target to give $`f_{p,q}`$, allowing arbitrary additional translates of the argument by constants depending on the array of components. Then

```math
\mathbb E\frac1m\sum_p
  \left|\frac1m\sum_{q\ne p}w_{p,q} f_{p,q}(\Phi_{p,q})\right|^2
  \longrightarrow 0. \tag{1}
```

The complex weights have modulus at most one. They may be functions of the component array, projection choices, real representative and all source finite coordinates except the one at $`p`$.

**Proof.** Approximate the prescription in mean square by a finite sum of nontrivial characters in measurable integral bases of target lattices, with bounded coefficient functions. The error in the square root of (1) is bounded by the approximation error by Cauchy and the common law. Translations leave that error unchanged. For each character, let $`a'`$ be its row at the target. Multiplication by a fixed integer $`M`$ makes $`Ma'`$ integral on the target lattice. Its target dual norm is bounded in probability by the fixed law. On the transfer event, $`b=(q/p)Ma'`$ is integral on $`\Lambda_{p,q}`$ and has source dual norm at most twice that target norm, by the real-norm formula of the transfer lemma. Thus we may discard the failure of transfer, $`p\mid M`$, and $`\|b\|_*>B`$ at arbitrarily small limiting cost for large enough $`B`$.

Condition on all allowed data for the weights. The remaining $`p`$ coordinate is independent Haar on $`K_p`$. The pulled-back character has row $`b/M`$. On $`K_p`$ two such characters at the same $`p`$ are orthogonal unless $`pb`$ lies in the same residue class modulo $`p\Gamma^*`$ for both. Indeed $`M`$ is a unit there, and both rows before division by $`M`$ have $`p`$-denominator at most $`p`$. Expanding the square now bounds the result by the squared coefficient bound times the first average of Theorem 1. This proves (1).

The average here samples the component and its phase according to their ordinary law. Conditioning on a rare event selected using the $`p`$ coordinate can invalidate the orthogonality. No quantitative rate in $`P`$ is asserted.

## 3. Checks

Run `python3 -IB check.py` with Python 3.10 or newer and assertions enabled. This compares local and generator descriptions of the lattice and its dual, measures the index gained by lifting one subspace at two primes, verifies the common projection with its mixed bases, and checks character orthogonality by exact residue histograms.

```
two-place diagrams, primal, dual, classes 316 170496 170496 2980
simultaneous diagrams, added classes 2352 82320
mixed-radix lifts 10710
character tests, orthogonal 1626 1603
```

The checks concern finite identities. The distributional limits and the adaptive choice of rational subspace use the arguments in the linked chapters.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
