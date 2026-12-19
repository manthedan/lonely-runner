# Scaling the finite-coordinate observations

[Results](README.md) · [Classes](classes.md)

Use the [stationary law on $`G`$](README.md#1-process) and write $`z`$ for the finite coordinate. We use one ergodicity fact throughout. A bounded measurable function on $`(0,\infty)\times F`$ invariant a.e. under simultaneous multiplication by positive rationals is constant a.e. This is [the prime exchange lemma](../prime-entropy/white.md#1-invariant-functions), with all primes available.

## 1. Time windows

For a bounded time interval $`I`$, take the point process $`X_I`$ of finite coordinates in this window. Disintegrate the law for the action of $`F`$ by translations, retaining the whole process. The rate of $`X_I`$ in almost every such component is

```math
m_I=c|I|.
```

Indeed the count per unit volume over $`A_n=(n!)^{-1}K`$ converges in mean square to this number by product pairs. This works simultaneously on rational windows, hence on all intervals by monotonicity. In the component let $`\gamma_I`$ be the measure of displacements of $`X_I`$ per unit volume of roots, including the self term $`m_I\delta_0`$. Thus take the expected sum of the displacement indicators with first point in $`K`$. Let $`\sigma_I`$ be the centered count spectrum on the dual $`F`$. We use the pairing

```math
(x,\xi)\longmapsto \exp\left(2\pi i
  \sum_p \{x_p\xi_p\}_p\right),
```

using the $`p`$-adic fractional part modulo one. In this convention $`K^\perp=K`$, and Haar for $`|K|=1`$ is self-dual.

The component and averaged laws satisfy

```math
\widehat\gamma_I=\sigma_I+m_I^2\delta_0,\qquad
\mathbb E\gamma_I=m_I\delta_0+m_I^2\,dz,\qquad
\mathbb E\sigma_I=m_I\,d\xi. \tag{1}
```

Here one may work just with compactly supported locally constant tests. For a test $`\phi`$ the spectral measure of its centered linear count is $`|\widehat\phi|^2\sigma_I`$. To construct $`\sigma_I`$, convolution of $`\phi`$ with another test multiplies the spectral measure by the squared modulus of that test's transform. Interchanging the tests patches the measures on the sets where the transforms are nonzero. In particular each compact open dual cell is tested by taking its indicator as the transform. The same covariance by counting pairs is obtained by convolving $`\gamma_I-m_I^2\,dz`$ with $`\phi*\widetilde\phi`$, where $`\widetilde\phi(x)=\overline{\phi(-x)}`$. Both measures in the transform identity are symmetric, with the first identity now following by testing on cells. The other two follow from the pair assumption. There is no centered atom at frequency zero by ergodicity.

We have

```math
\gamma_I\{z\}\le m_I,\qquad
\sigma_I\{\xi\}\le m_I^2. \tag{2}
```

For the first statement a root has at most one partner at any fixed displacement since finite coordinates are distinct. For the second, at a nonzero frequency use the normalized count on $`A_n`$ modulated by its character. Its squared norm for large $`n`$ is $`\sigma_I(\xi+A_n^\perp)`$ by (1) and the compact group integral. The unmodulated normalized count converges in component mean square to $`m_I`$ by the mean ergodic theorem, since its averages are the projections onto the decreasing $`A_n`$-invariant subspaces. Thus the limsup of the modulated squared norms is at most $`m_I^2`$.

All measures used here are measurable in the component and the time window, as is seen by the countable cell integrals. Atoms of each can be listed measurably by mass thresholds on compact cells. For instance trace nested subcells of masses above a fixed positive threshold, using weak inequalities and continuity from above.


## 2. Laws of the atoms

For $`I=[0,h)`$, $`h>0`$, put

```math
g_h(z)=\gamma_I\{z\}/m_I\quad(z\ne0),\qquad
a_h(\xi)=\sigma_I\{\xi\}/m_I^2.
```

We claim that for finite measures $`L,M`$ on $`(0,1]`$,

```math
\begin{aligned}
  \mathbb E\sum_{z:\,g_h(z)>0} g_h(z)\Psi(g_h(z))\delta_z
  &=h\,dz \int\Psi\,dL,\\
  \mathbb E\sum_{\xi:\,a_h(\xi)>0} a_h(\xi)\Psi(a_h(\xi))\delta_\xi
  &=h^{-1}\,d\xi\int\Psi\,dM
\end{aligned} \tag{3}
```

for every nonnegative Borel test $`\Psi`$.

First take a bounded Lipschitz test on $`[0,1]`$. Under simultaneous multiplication by $`q>0`$ rational the components map to components, intertwining the $`F`$-actions up to the automorphism $`z\mapsto qz`$. The image observation at $`qh`$ has its displacement measure given by $`q`$ times the image of $`\gamma_I`$ under $`z\mapsto qz`$, since $`|qK|=1/q`$. Its count spectrum is $`q^2`$ times the image of $`\sigma_I`$ under $`\xi\mapsto\xi/q`$, by (1). Thus the normalized atoms are unchanged.

By (1) the density on the first line divided by $`h`$ is bounded and invariant under simultaneous dilation in $`(h,z)`$, so constant. The density on the second line multiplied by $`h`$ is bounded and invariant under simultaneous dilation in $`(1/h,\xi)`$, so also constant. These uses of the lemma at the beginning concern joint densities against Lebesgue measure on the window parameter and Haar measure on $`F`$.

The identities extend from almost every $`h`$ to every $`h`$ by continuity on compact cells. For the first line the measures $`\gamma_I`$ increase with $`h`$, and their expectations on every cell are continuous. This gives convergence in mean of the total variation of differences on the cell, also after normalization near any fixed positive $`h`$. The same conclusion holds for the spectra. Indeed take a count test having transform the cell indicator. Its centered counts converge in mean square by the pair law. For two vectors $`v,w`$ the variation of their spectral measure difference is bounded by $`(\|v\|+\|w\|)\|v-w\|`$, by Cauchy–Schwarz on spectral projections of disjoint sets. Apply this in each component and then Cauchy–Schwarz over components. The resulting variation bounds control the sums over atoms, since $`x\mapsto x\Psi(x)`$ is Lipschitz and vanishes at zero.

Now define $`L,M`$ by the left sides evaluated on $`K`$ for $`h=1`$, retaining the normalized masses as marks. Equality on Lipschitz tests proves the full measure identities. Time stationarity gives the same conclusions on any fixed interval of length $`h`$.


## 3. A finite-coordinate Wiener test

For a fixed window of positive length, the presence of a peak with positive probability is equivalent to the presence of a nonzero displacement atom with positive probability.

Indeed for a finite random measure $`\tau`$ on $`F`$ without atoms and with integrable total variation,

```math
\frac1{|A_n|}\int_{A_n}\mathbb E|\widehat\tau(t)|\,dt\to0.
```

For each sample the average of the square tends to zero by expanding, using $`1_{A_n^\perp}`$ at the difference and applying dominated convergence off the diagonal. Take Cauchy–Schwarz before averaging over samples and dominate by the total variation.

If peaks occur, (3) gives a $`\delta>0`$ for which the expected number of peaks of mass at least $`\delta`$ per unit dual volume is a strictly positive constant. Choose $`\phi=1_{A_j}`$ with $`\delta |A_j|>2m_I`$. If there are no nonzero displacement atoms, apply the last limit to

```math
\tau=\phi(\gamma_I-m_I\delta_0-m_I^2\,dz).
```

By (1) and nonnegativity of $`\widehat\phi`$,

```math
(\widehat\tau(t))_+
  =(\widehat\phi*\sigma_I(t)-m_I)_+
  \ge \sum_{\xi:\,\sigma_I\{\xi\}\ge\delta}
(\delta\widehat\phi(t-\xi)-m_I)_+.
```

The expectation on the right is a positive constant for every $`t`$, a contradiction. Conversely, if nonzero displacement atoms occur, take their analogous threshold, take $`\delta|A_j|>2m_I^2`$, and use the inverse transform on $`\phi\sigma_I`$, giving $`\widehat\phi*\gamma_I-m_I^2`$. Summing over the nonzero displacement atoms gives the same contradiction if the spectrum lacks peaks.
