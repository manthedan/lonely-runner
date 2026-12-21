# The covariance of the conditional future

[Statement and proof index](README.md)

## 1. Projections to label sets

Work first on any fixed measurable subset of the labels. At every cluster keep the roots in this subset and drop empty marks, preserving the time. Continue to use the full observed history and the original [unlisted color](lists.md#3-detection-at-all-fixed-leads-or-at-none), tested before projection. Write $`X`$ for this projection without the color restriction, $`\eta=ds\,\tau`$ for its intensity, and $`Y\le X`$ for the unlisted points of this projection. The uncolored projected process has the properties in the [original model](README.md#1-the-process), including the exact factorial pair measure by projection. The common coordinates are unchanged at surviving marks. The two projected processes are jointly invariant under the symmetries together with the original configuration, by the color construction.

## 2. The colored second moment

Let $`\mathcal I`$ be the real-shift invariant sigma field on the original stationary process. The conditional intensity of $`X`$ given $`\mathcal I`$ is $`\eta`$. Indeed for any finite mark set $`V`$, the variance of $`X([0,T]\times V)`$ is $`T\tau(V)`$ by the exact pair law. Thus division by $`T`$ gives convergence in $`L^2`$ to $`\tau(V)`$. By stationarity the conditional expectation of the count given $`\mathcal I`$ is linear in $`T`$, and the assertion follows by conditioning and a countable determining family. Put

```math
\nu=\mathbb E[Y\mid\mathcal I].
```

Then $`\nu\le\eta`$ almost surely. Moreover $`\mathcal I`$ is contained in the completed past at every deterministic cutoff, by approximation with finite observations and shifting them into the past. The conditional measure is transported under simultaneous dilations and shears, which preserve this field.

We claim that the factorial pair measure of $`Y`$ is

```math
\mathbb E[\nu\otimes\nu]. \tag{1}
```

In fact $`Y\le X`$ bounds that pair measure by $`\eta^2`$. Its density inherits simultaneous dilation and shear invariance by §1. Apply [the invariant-density lemma](density.md) on the product of projected cluster spaces. This gives invariance under simultaneous **real time scaling alone** on pairs of positive times. Stationarity gives a density depending on the times only through their difference. In the positive-difference region the density is therefore independent of that difference, and likewise in the negative region. For clarity, restrict to countably many dense rescalings. On each half-line the logarithm of the absolute difference gives a locally integrable function invariant under a dense group of translations, so the function is constant almost everywhere by translation continuity.

Test this density on any two finite mark sets and unit time intervals of positive separation, the first before the second. Its integral is independent of the positive separation. Average the second interval over all shifts in $`[2,T]`$ from the first. The mean ergodic theorem on $`L^2`$ identifies the limit with the corresponding expectation of the product of conditional counts given $`\mathcal I`$. To see this directly, the averages are contractions and act as the identity on invariant vectors. On a difference of a vector and one fixed translate they tend to zero in norm by bounding the end intervals. The span of these differences has orthogonal complement exactly the invariant subspace. The counts belong to $`L^2`$ by domination by $`X`$. The same argument in the other order identifies both densities. The conditional intensity $`\nu`$ is stationary given $`\mathcal I`$, and both measures give equal-time pairs zero mass. This proves (1).

In particular for every bounded deterministic test $`f`$ supported on a finite-intensity window,

```math
\mathbb E[(Y(f)-\nu(f))^2]
  =\mathbb E Y(f^2)\le\eta(f^2). \tag{2}
```

The diagonal term counts each actual cluster only once.

## 3. A contraction vanishing on small time scales

On the future put $`Q_Y=\mathbb E[Y\mid\mathcal F_0]`$. By (2) and conditional Jensen,

```math
\langle K f,g\rangle
  =\mathbb E[(Q_Y(f)-\nu(f))(Q_Y(g)-\nu(g))]
```

defines a positive contraction on $`L^2(\eta)`$ of the future. It commutes with every simultaneous rational dilation and every shear by their joint invariance. Moreover $`Q_Y`$ gives zero mass to **every** individual $`\lambda_2`$ fiber almost surely. Indeed on the open future the original color equals the restriction to the complement of the prior list $`D_0`$, a restriction known when conditioning. The projection of marks cannot increase coordinate mass. The same diffuse-coordinate conclusion holds for $`\nu`$ by domination by $`\eta`$ and the raw first moment bound.

Put

```math
U_y f(s,C)=y^{-1/2}f(s/y,C)
  \qquad(y>0),
```

a unitary real time scaling. We show that

```math
\langle K U_{2^{-n}}f,U_{2^{-n}}f\rangle\longrightarrow0
  \qquad(n\to\infty)
```

for every $`f\in L^2(\eta)`$. Let $`B=\mathbb Z_2`$ and let $`G`$ require some root in a fixed finite-measure label set with $`|u_2|_2`$ bounded there and the outside-$`2`$ coordinates in a fixed compact subgroup $`d^{-1}\prod_{l\ne2}\mathbb Z_l`$. This gate ignores the $`2`$-coordinate. Use a bounded positive time interval $`I`$ and put

```math
H=I\times\{C\in G:\lambda_2(C)\in B\}.
```

Its intensity is finite by the raw bound. For $`n\ge1`$ partition $`B`$ into its $`2^n`$ equal child balls, giving the windows $`H_a`$ with $`a\in\mathbb Z/2^n\mathbb Z`$. If $`|f|\le\mathbf1_H`$, apply dilation by $`2^n`$ to the expectation defining $`\langle K U_{2^{-n}}f,U_{2^{-n}}f\rangle`$. It transports the compressed time gate back to $`I`$, preserves $`G`$, sends $`B`$ to $`2^n\mathbb Z_2`$ and leaves a factor $`2^n`$ from the two test amplitudes. By shear invariance the corresponding squared-mass bound is the same for every child. Thus

```math
0\le\langle K U_{2^{-n}}f,U_{2^{-n}}f\rangle
  \le\mathbb E\sum_a (Q_Y(H_a)+\nu(H_a))^2
  \longrightarrow0. \tag{3}
```

The limit follows by diffuse coordinate projections on the finite window and domination by the integrable square of the total mass there. No factor depending on the time interval changes in this calculation.

The same argument works with $`B=2^{-m}\mathbb Z_2`$ for any fixed $`m`$, using the partition by its children of relative depth $`n`$. Such gates exhaust the entire projected space up to null sets, since all tags are finite and nonzero and every cluster has some root. Bounded tests on these gates are dense in $`L^2(\eta)`$. Since $`K`$ is a contraction and real dilations are unitary, (3) follows for all tests in that space.

## 4. The representing measure

On pairs of positive times and cluster marks put

```math
\Delta=\mathbb E[Q_Y\otimes Q_Y]-\mathbb E[\nu\otimes\nu].
```

This denotes a compatible family of signed measures on products of finite-intensity windows. It is invariant under joint dilations and shears, and on bounded tests supported on finite windows

```math
\Delta(f,g)=\langle Kf,g\rangle.
```

Indeed $`\mathcal I\subseteq\mathcal F_0`$ up to completion. Importantly, positivity of the quadratic form here does not give positivity of the measure.

Its negative part is at most $`\eta^2`$ and it vanishes in total variation on $`\{\lambda_2=\lambda_2'\}`$ by the two diffuse projections. We will use the estimate, for any pair of finite windows $`E,F`$,

```math
|\Delta|(E\times F)
  \le\sqrt{(\eta(E)+\eta(E)^2)(\eta(F)+\eta(F)^2)}
  +\eta(E)\eta(F). \tag{4}
```

In fact use $`Q_Y\le\mathbb E[X\mid\mathcal F_0]`$ on the future, conditional Jensen, the uncolored second moment and Cauchy–Schwarz on the first term, and $`\nu\le\eta`$ on the second. This controls small exceptional sets in the [level comparison](levels.md).
