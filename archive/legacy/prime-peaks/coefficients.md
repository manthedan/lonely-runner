# Amplitudes in the real components

[Theorems](README.md) · [Separating the scales](scales.md)

## 1. The finite coordinates

Use the [all-prime law](README.md#1-the-process) of rate $`c`$. Write

```math
K=\widehat{\mathbb Z},\qquad
F=\mathbb A_f=\bigcup_{n\ge1} n^{-1}K,
```

with additive Haar measure $`dy`$ giving $`K`$ mass one. We may make a common independent Haar translation of all marks in $`K`$. Each residue projection then still has this law. Indeed a specified residue of the translated process selects a uniform residue of the original process, and the remaining translation in the image is uniform independently of that choice, including any carry. The real time process is unchanged.

Use a process on $`\mathbb R\times F`$ given on each $`\mathbb R\times n^{-1}K`$ by dividing the original translated coordinates by $`n`$. The laws are consistent on increasing denominators by the zero-residue projections. This gives a process by countable exhaustion, stationary under all translations and invariant under

```math
(s,y)\mapsto(qs,qy),\quad q\in\mathbb Q_{>0}.
```

For stationarity in $`F`$ one can take the denominator large enough to include the translating element. The dilation for a positive integer follows by comparing the domains with denominators $`nq`$ and $`n`$, giving rational invariance by inversion. First intensity $`c\,ds\,dy`$ and its product square for distinct points persist because simultaneous scaling preserves Haar volume.

Throughout, decompose for **real translations**. Passing to a stationary extension, including this one over the ordinary real process, preserves the conditional laws in the following sense. Almost every real ergodic component projects to one on the factor, by ergodicity of each image and uniqueness of the decomposition. Thus the gap measures, count spectra and real time averages for any retained observations have exactly their original component laws. The finite translations and simultaneous rational dilations also take real components to real components, as they intertwine the time actions up to a change of speed.

## 2. Coefficients and the countable frequency list

For a compact open cell $`C=y+dK`$ in $`F`$, where $`d>0`$ is rational, write $`X_C`$ for the time process in it. Use all these cells, a countable family. Their counts have rate $`c|C|`$ in almost every real component. Indeed the normalized counts on long intervals converge to this constant in mean square by the pair law.

The centered count spectrum in a real component is a positive, locally finite measure $`\sigma_C`$ on the frequency line. We use

```math
\widehat g(\xi)=\int g(s)e^{-2\pi i \xi s}\,ds.
```

For a compactly supported smooth time test $`g`$, the spectral measure of the centered linear count with test $`g`$ is $`|\widehat g|^2\sigma_C`$, choosing the sign of translation accordingly. To construct $`\sigma_C`$, convolving $`g`$ with $`h`$ multiplies this spectral measure by $`|\widehat h|^2`$. Interchange the two and patch on the open sets where the transforms are nonzero. Countably many tests suffice. The same construction applies to linear combinations of the cells. By the product pair law and Plancherel,

```math
\mathbb E\sigma_\psi(d\xi)
  =c\|\psi\|_{L^2(F)}^2\,d\xi, \tag{1}
```

where $`\psi`$ is any finite linear combination of their indicators and the expectation averages over components. Equivalently one can polarize first in the tests of time, obtaining all translation covariances.

Use the set $`S`$ of positive real frequencies at which at least one $`\sigma_C`$ has an atom. It is countable and component measurable. The component spectral measures are measurable by the translation correlations and uniqueness, and their positive atoms can be listed by mass thresholds on compact intervals. The following limits exist on the full process samples almost surely, simultaneously for $`\xi\in S`$ and all cells,

```math
a_\xi(C)=\lim_{R\to\infty}\frac1{2R}
\int_{[-R,R]}e^{-2\pi i \xi s}\,X_C(ds). \tag{2}
```

Here the phase is kept. Its squared modulus equals $`\sigma_C\{\xi\}`$.

For detail, work in each component at each of its countably many indicated frequencies. For a smoothed count the modulated averages converge almost surely by the ordinary ergodic theorem with an auxiliary rotating phase. Fubini and multiplication by that phase remove the auxiliary variable. In $`L^2`$ they converge to the corresponding eigenprojection by the spectral theorem. Its absolute value is constant by ergodicity and its squared norm is the spectral mass. Removing the smoothing divides by the nonzero Fourier factor, using a compactly supported smooth test with that property. The boundary error vanishes almost surely since the counts in fixed-length windows at the two ends are $`o(R)`$ by the finite first moments, stationarity and summability of the tail probabilities at integer arguments proportional to $`R`$. Centering has no effect at a positive frequency. This proves (2), also for linear combinations. Atoms of the latter outside $`S`$ are impossible by linearity of eigenprojections.


## 3. A bounded amplitude at the finite origin

Put the measure $`dM`$ on pairs $`(X,\xi)`$ of a full sample and a frequency by taking the probability of the sample and then counting measure on $`S`$. This is sigma finite by enumeration. Finite translation $`T_z`$ adding $`z\in F`$ to the finite coordinates preserves this measure, fixing $`\xi`$. Simultaneous dilation gives another measure-preserving transformation

```math
(X,\xi)\longmapsto(qX,\xi/q).
```

Indeed the count spectra transform by the permutations of the cells and the indicated rescaling of frequency, with a nonzero common amplitude multiplier for dilation. One can also see this directly from (2) on the transformed components, applying both directions.

For $`M`$-almost every pair, the linear functional $`a_\xi`$ on cell tests satisfies $`|a_\xi(\psi)|\le c\|\psi\|_1`$ by the component rates. Thus it has a density $`b_\xi(y)`$ of modulus at most $`c`$. Take a measurable version by limits of the normalized averages on $`y+n!K`$, using martingale convergence on each coset of $`K`$. Under $`T_z`$ the new density at $`y+z`$ is $`b_\xi(y)`$ almost everywhere, and under simultaneous dilation the new density at $`qy`$ is $`b_\xi(y)`$ almost everywhere. Indeed in (2) the coefficient at the dilated cell gains a factor $`1/q`$, just as the finite volume does.

Define

```math
b(X,\xi)=\lim_{n\to\infty}
  \frac{a_\xi(n!K)}{|n!K|}.
```

This exists for $`M`$-almost every pair and satisfies, with arbitrary definition by zero on failures,

```math
\begin{aligned}
  b(T_{-y} X,\xi)&=b_\xi(y)
  &&\text{for } dM\,dy\text{-almost every }(X,\xi,y),\\
  b(qX,\xi/q)&=b(X,\xi)
  &&\text{for }dM\text{-almost every }(X,\xi).
\end{aligned} \tag{3}
```

For the first assertion use translation of (2), Fubini on compact windows and differentiation of the density. Translation invariance of $`M`$ then gives existence at zero. For the second assertion the averages of $`a_\xi`$ use the cells $`q^{-1}n!K`$ instead. These converge to the same density almost everywhere by the same martingale argument on compact cosets. Translate again to conclude equality at zero. This step matters because the number of frequencies need not have finite expectation on any given band.

## 4. The linear map

For bounded products of finite cell tests with compactly supported positive frequency tests define

```math
B f(X,\xi)=\int_F f(\xi,y)b_\xi(y)\,dy.
```

This extends to a bounded linear map

```math
B:L^2((0,\infty)\times F,d\xi\,dy)\longrightarrow L^2(M),
  \qquad \|B\|\le\sqrt c. \tag{4}
```

Indeed on disjoint real frequency sets one uses (1) on each finite cell test, counting just the atoms by (2). The unitary operators

```math
W_q v(X,\xi)=v(q^{-1}X,q\xi),\qquad
R_q f(\xi,y)=q f(q\xi,y/q)
```

satisfy $`W_q B=B R_q`$, by the change of variables in §3. Taking Fourier transform in the finite variable, $`R_q`$ becomes

```math
\widehat f(\xi,z)\mapsto\widehat f(q\xi,qz).
```

Here $`F`$ is self-dual, with the product of the local pairings of conductor $`\mathbb Z_p`$, so $`K`$ is its own annihilator and the transform of $`1_K`$ is $`1_K`$. The identities can equally be checked by integration on cells.
