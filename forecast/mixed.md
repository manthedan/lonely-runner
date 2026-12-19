# A mixed version of the compensation identity

[Main results and proof index](README.md)

This version works with a candidate process and a possibly different process providing the compensated counts. Both orders of real time are allowed. It uses [Predictable](predictable.md).

## 1. Statement

Let $`X`$ and $`W`$ be two cluster processes satisfying the model in [Splitting](splitting.md) §1, with possibly different label spaces and reference measures. Suppose their joint law is invariant under simultaneous real shifts and positive rational dilations. Write $`\eta_X=ds\,\tau_X`$ and $`\eta_W=ds\,\tau_W`$ for the two intensities. Assume

* the factorial moment measure of $`X`$ is $`\eta_X^{\otimes2}`$,
* off equal times, $`\mathbb E[X\otimes W]`$ is bounded by a constant times $`\eta_X\otimes\eta_W`$.

Take $`A`$ to be the predictable compensator of $`W`$ in its natural filtration, with $`M=W-A`$. Then

```math
\mathbb E\big[X(ds,dC)M(dt,dD)\delta_{(\theta_t W)^-}(d\zeta)\big]=0
  \qquad(s\ne t). \tag{1}
```

This is equality of measures on bounded windows, then by exhaustion. No inclusion of the two filtrations is assumed. We will use the result for independent thinning of individual roots of $`X`$ followed by grouping at equal times.

## 2. One-sided estimate on both sides of the candidate

The proof of (12) of [Predictable](predictable.md) gives

```math
\mathbb E\sum_{\substack{(s,C)\in X\\0\le s<1}} f(C)
\int\psi(t-s)g((\theta_t W)^-,D)\,dM(t,D)\le0 \tag{2}
```

for $`0\le f,g\le1`$ supported on bounded windows $`U',U`$ respectively, and every nonnegative continuous $`\psi`$ supported in $`a\le |y|\le b`$ with $`0<a<b<\infty`$. The following are the changes to that proof.

Use the joint law of $`(X,W,A)`$ for the candidate recentering, summing over $`X`$ points, with candidate marginal $`\tau_X`$. For the bounded integral $`G`$ use $`W,A`$ and the same cutoff on their past variation. Its predictability in the $`W`$ filtration does not depend on the sign of real times, and the shift continuity uses only the continuous test and cutoff. Apply the overlap bound to $`\tau_W`$ and $`U`$, and the candidate normal order and binned mark replacements to $`\tau_X`$ and $`U'`$.

In the entropy inequality the nonnegative weighting variable is bounded by the candidate count $`X([0,1]\times pU')`$, with second moment $`O_{U'}(1/p)`$. Its product with the observed quadratic term uses only distinct real times for sufficiently large blocks, since $`ap/k>1`$ throughout the indicated numerator ranges. Finitely many earlier blocks have bounded cost before removing the cutoff. Thus the assumed mixed bound gives exactly the required upper estimate, with an additional fixed constant. The overlap estimates for the annuli have at most a factor of two for the two signs. No adaptation of the candidate to the $`W`$ process is needed in (6) of [Predictable](predictable.md).

Finally on bounded windows the products of $`X`$ counts with $`W`$ counts are integrable, by the mixed bound off equal times and simplicity on the diagonal. Products of $`X`$ counts with $`A`$ counts are then integrable by writing $`A=W-M`$ and using Cauchy–Schwarz with (3) of [Predictable](predictable.md). This suffices for the cutoff removal.

## 3. Eliminating the defect

Use (2) with $`g`$ independent of history. It shows that, off equal times,

```math
\mathbb E[X(ds,dC)(A-W)(dt,dD)]
  =ds\,\Delta(dy,dC,dD),\qquad y=t-s\ne0
```

with $`\Delta`$ nonnegative. As in [Predictable](predictable.md) §5, $`\Delta`$ scales on images by $`1/q`$ under $`y,C,D\mapsto qy,qC,qD`$.

For fixed $`U',U`$ and $`0\le f\le1`$ supported on $`U'`$,

```math
\int f(C)\mathbf1_U(D)\,d\Delta
  \le\|f\|_{L^2(\tau_X)}\sqrt{\tau_W(U)}
  +\int f\,d\tau_X. \tag{3}
```

In fact use $`[0,T]`$ in both real times and take the covariance of the $`f`$-weighted $`X`$ count with the negative compensated $`U`$ count. This is the uncentered mixed expectation since $`M`$ has mean zero. By (3) of [Predictable](predictable.md) and the exact pair assumption on $`X`$, its absolute value is at most $`T\|f\|_2\sqrt{\tau_W(U)}`$. The possible negative equal-time part costs at most $`T\int f\,d\tau_X`$ by dropping $`A`$ on the diagonal and using simplicity of $`W`$. The off-diagonal term is integrated against $`(T-|y|)_+\Delta`$. Divide by $`T`$ and pass to the limit.

Consequently the candidate marginal of $`\Delta`$ restricted to $`C\in U',D\in U`$ over all nonzero delays has an $`L^2(\tau_X|_{U'})`$ density. If $`\Delta`$ gave positive mass on this restriction to $`a\le |y|\le b`$, dilate by primes $`p`$, noting $`pU\subset U`$. On the candidate side omit the cases where multiplication by $`p`$ gains eligible roots in $`U'`$. Their mass summed with weights $`1/p`$ through block $`J`$ is $`o(T_J)`$ by absolute continuity and (11) of [Predictable](predictable.md). All remaining dilated candidates have selected root divisible by $`p`$ in the rescaled finite coordinate. The resulting total mass would diverge, whereas the multiplicity is bounded by a fixed multiple of the supremum of the selected root's dyadic divisor counts, square integrable for $`\tau_X|_{U'}`$ by (9) of that paper. This contradicts (3) by Cauchy–Schwarz. Thus $`\Delta=0`$.

Apply (2) with the complementary test $`\mathbf1_U-g`$ to see both sides give equality. Stationarity and monotone classes now give (1), including the absolute times and earlier or later candidate as appropriate. In particular the compensated point can be later than the candidate, and the integrand there can use the whole strict history of $`W`$ up to that later time.
