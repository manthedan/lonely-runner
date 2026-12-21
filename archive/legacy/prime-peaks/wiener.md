# From peaks to real gaps and back

[Theorems](README.md) · [The scale law](scales.md) · [Predicted points](prediction.md)

Use the ordinary unmarked time process in its real components. Write $`\gamma`$ for its displacement measure per unit length of roots, including the self term $`c\delta_0`$. Equivalently integrate the number of partners at each displacement over roots in $`[0,1)`$ and then over the component probability. Write $`\sigma`$ for the centered count spectrum. In each component,

```math
\widehat\gamma=\sigma+c^2\delta_0,\qquad
\mathbb E\gamma=c\delta_0+c^2\,ds,\qquad
\mathbb E\sigma=c\,d\xi. \tag{9}
```

The last two equalities average over components. There is no atom of $`\sigma`$ at zero almost surely.

Here are details of the transform identity. In a component both measures are translation bounded. For $`\gamma`$ this follows on translates of the unit interval by Cauchy–Schwarz on the counts in the root interval and a translated interval of length two. For $`\sigma`$ use the [smoothed spectral measures](coefficients.md#2-coefficients-and-the-countable-frequency-list), modulating a fixed test whose transform is nonvanishing near zero. Its count second moment is bounded by that for the absolute value test. The centered translation covariance of a smoothed count with test $`g`$ is the convolution of $`\gamma-c^2\,ds`$ with $`g*\widetilde g`$, where $`\widetilde g(s)=\overline{g(-s)}`$. Its spectrum is $`|\widehat g|^2\sigma`$. Taking transforms and testing on intervals where the Fourier factor is nonvanishing gives the first identity of (9) as tempered distributions. Both measures are symmetric.

## 1. Broad averages

For a finite signed measure $`\tau`$ without atoms on the line,

```math
\frac1{2R}\int_{-R}^R |\widehat\tau(t)|^2\,dt\to0.
```

Indeed expand the square and use bounded convergence for the interval mean of the character at each difference, which tends to zero off the diagonal. For a random such measure with integrable total variation, this proves

```math
\frac1{2R}\int_{-R}^R \mathbb E|\widehat\tau(t)|\,dt
  \longrightarrow0. \tag{10}
```

Apply Cauchy–Schwarz on each sample, then use the total variation as a dominating random variable.

Use a smooth compactly supported nonnegative even function $`\phi`$ with nonnegative Fourier transform and $`\phi(0)=1`$. By dilation of a normalized convolution square we can take $`\widehat\phi(0)`$ arbitrarily large.

## 2. The two implications

If some positive spectral peak occurs with positive probability, there is $`\delta>0`$ for which peaks of mass at least $`\delta`$ have positive constant expected number per unit frequency by [the scale law (8)](scales.md#3-all-moments). By reflection this holds on the whole line. Choose $`\delta\widehat\phi(0)>2c`$. In (9) take the finite signed measure

```math
\tau=\phi\,(\gamma-c\delta_0-c^2\,ds).
```

Its total variation has finite expectation and

```math
(\widehat\tau(t))_+
  =(\widehat\phi*\sigma(t)-c)_+
  \ \ge\sum_{z:\,\sigma\{z\}\ge\delta}
(\delta\widehat\phi(t-z)-c)_+. \tag{11}
```

The inequality uses nonnegativity, first summing a finite number of terms. The right side has constant positive expectation for every $`t`$. Therefore (10) is impossible. A nonzero lag atom must occur with positive probability.

Conversely, for $`s\ne0`$ write $`\gamma\{s\}=c\,a(s)`$, so $`a`$ is the typical point frequency in [the real gap theorem](../prime-lags/README.md#2-proof). That theorem proves constancy per unit real gap of the expected pair measure weighted by every continuous function of $`a(s)`$, hence by bounded Borel functions by measure uniqueness. Thus if some nonzero displacement atom occurs with positive probability, there is a $`\delta>0`$ for which the expected number of nonzero displacement atoms of mass at least $`\delta`$ is a strictly positive constant per unit length. Use the weight $`1_{\{ca\ge\delta\}}/(ca)`$ with value zero at $`a=0`$.

Now apply the inverse transform to $`\phi\,\sigma`$ for $`\delta\widehat\phi(0)>2c^2`$. The result is $`\widehat\phi*\gamma-c^2`$ by (9). The inequality (11) with the roles exchanged and the self term omitted from the sum again contradicts (10) if $`\sigma`$ has no atoms. This proves the equivalence.
