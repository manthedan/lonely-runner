# The limit count with a slow observation

[Main results and proof index](README.md)

## 1. The retained clocks

Use $`W`$ from [the deletion argument](deletion.md#2-all-primes). Pass to a subsequence on which $`m_N\to m`$ and the tuple of all clocks on $`W`$ has a joint limit $`\omega`$ as in [the construction with valuation classes](../profile-clocks/clocks.md#1-joint-limits). Keep this subsequence fixed. The convergence and shear identities there require tightness of the speeds and of the indices and offsets at each prime, and the pair-height condition. They apply without any assumption on the miss probabilities. The raw intensity bound on a clock uses

```math
ds\,\rho(db)\,da,\qquad
\int x^{-1}\rho(db)\le C,
```

with label $`b`$ containing the speed $`x`$, indices and normalized tags, and $`da`$ Haar measure on the finite adèles normalized on the integer subgroup. We group the roots by time separately in each clock.

Let $`\mathcal X`$ be the cluster process of clock zero with intensity $`\eta`$. Its ordered pair measure is $`\eta\otimes\eta`$. Write $`U`$ for the set of time and cluster marks having some root with

```math
|s|\le1/x,\qquad a\in\widehat{\mathbb Z}.
```

Thus $`X(W)`$ converges with the clocks to $`\mathcal X(U)`$ and $`m(W)\to m_W:=\eta(U)\le m`$. Indeed compact speed restrictions pass by grouping and boundary nullity. The expected loss from restricting the speeds is at most twice the normalized number omitted and is arbitrarily small by tightness. The same argument with the raw bound applies in the limit. The empty $`W`$ case uses zero intensities and the empty process.

Use the augmented real-time filtration $`\mathcal G_t`$ of the whole clock tuple, and let $`\mathcal I`$ be its completed real-shift invariant field. Split

```math
\mathcal X=S+P
```

into the actual points on the time atoms of the $`\mathcal G_t`$-predictable compensator and the remaining points. The following facts apply before any use of coverage.

* By [the diffuse compensator argument](../profile-clocks/diffuse.md#2-the-density-is-invariant-in-time) and [the independence proof](../profile-clocks/independence.md#3-removing-the-addition), conditional on $`\mathcal I`$ the process $`P`$ is Poisson with intensity $`\nu=\mathbb E[P\mid\mathcal I]\le\eta`$ and independent of $`S`$. On every open future after a deterministic cutoff $`t`$, its conditional mean given $`\mathcal G_t`$ is the same $`\nu`$ there. This last assertion follows directly by compensation since $`\nu`$ is the diffuse compensator, measurable in $`\mathcal I\subseteq\mathcal G_t`$.
* By the exact factorial measure, $`\mathbb E[\mathcal X\mid\mathcal I]=\eta`$. For a mark window of finite intensity, time averages over intervals of length $`n`$ converge in mean square to its intensity since the variance of the count equals its mean. Test against invariant events and exhaust. In particular

```math
\sigma:=\mathbb E[S(U)\mid\mathcal I]
  =m_W-\nu(U)\in[0,m_W]. \tag{9}
```

* By [profile detection](../profile-clocks/profiles.md#1-a-statement-for-the-limiting-observations), after every deterministic cutoff $`t`$ the entire sequence of classes and coordinates $`\lambda_p=a_p/u_p`$ of every actual $`S`$ point in the open future is on a countable $`\mathcal G_t`$-measurable list almost surely. Here each such sequence is common to the roots of its cluster. The set of time atoms is predictable with countable sections on exhausting windows, exactly as required there.

## 2. Including a slow environment

Take a compact metric space and any $`\mathcal B_N`$-measurable elements $`\zeta_N`$ of it. On any further subsequence with a joint limit $`(\omega,\zeta,Z)`$ of the retained clocks, $`\zeta_N`$ and the **original** count $`X_N`$, we have

```math
\begin{aligned}
  \mathcal L(Z\mid\zeta)
  &=\mathbb E\!\left[\delta_{S(U)}*
    \operatorname{Pois}(m-\sigma)\mid\zeta\right],\\
  \mathbb E[S(U)\mid\zeta]&=\mathbb E[\sigma\mid\zeta].
\end{aligned} \tag{10}
```

The convolution is addition of integer counts. The first line identifies a conditional distribution, without specifying the actual coupling of $`Z`$ to the earlier clocks.

To see this, the marginal joint law of $`(\omega,\zeta)`$ is invariant under real translations acting on $`\omega`$ alone, by (1). One can choose versions of $`\zeta_N`$ that are measurable functions of $`B_N`$, so any change requires a change of $`B_N`$. For bounded continuous $`f`$, the projection $`\mathbb E[f(\zeta)\mid\omega]`$ therefore belongs to $`\mathcal I`$. This gives the second line of (10) and permits multiplication of any $`\mathcal I`$-conditional identity on $`\omega`$ by $`f(\zeta)`$ in expectation.

By (8) and convergence of the retained count, for each $`0\le z\le1`$ we have

```math
\begin{aligned}
  e^{(1-z)m}\mathbb E[f(\zeta)z^Z]
  &=e^{(1-z)m_W}\mathbb E[f(\zeta)z^{\mathcal X(U)}]\\
  &=\mathbb E[f(\zeta)z^{S(U)} e^{(1-z)\sigma}].
\end{aligned}
```

Indeed the Poisson component of $`\mathcal X`$ supplies the factor $`e^{-(1-z)\nu(U)}`$ by §1. Divide by the exponential on the left and use uniqueness of generating functions for the nonnegative integer counts, then measure uniqueness on the compact space. This proves (10).

In particular, with $`R=S(U)`$,

```math
\begin{aligned}
  \Pr\{R=0\mid\zeta\}
  &\le e^m\Pr\{Z=0\mid\zeta\},\\
  d_{\mathrm{TV}}(\mathcal L(Z\mid\zeta),\operatorname{Pois}(m))
  &\le2\mathbb E[R\mid\zeta].
\end{aligned} \tag{11}
```

The first line uses $`\sigma\ge0`$. For the second, use fresh Poisson counts of means $`m-\sigma`$ and $`\sigma`$ conditional on $`(\omega,\zeta)`$, independently. The first count plus $`R`$ gives the desired conditional law. Using the second count in place of $`R`$ gives $`\operatorname{Pois}(m)`$, and the chance of a change is at most $`\mathbb E[R+\sigma\mid\zeta]`$.
