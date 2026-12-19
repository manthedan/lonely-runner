# Congruences at large source primes

[Overview](README.md)

## 1. The hidden coordinate setting

Let $`H=H_\infty\times\mathbb A_f^r`$ where $`H_\infty`$ is a fixed Euclidean space of dimension at least zero, $`r\ge1`$ and $`\mathbb A_f`$ denotes the finite adèles of $`\mathbb Q`$. Use Lebesgue measure and the finite Haar measure for which $`K^r=\widehat{\mathbb Z}^r`$ has volume one. We call a map affine here when it is a common translation after invertible linear maps over the individual local fields, taking integral modules onto themselves outside finitely many primes.

Use a random probability density $`f`$ on $`H`$ and a measurable function $`F`$ sending that probability to Haar law on $`K`$. For a positive integer $`d`$ choose uniform $`j\bmod d`$ and form the probability measure

```math
d f(x)\,1_{\{F(x)\equiv j\bmod d\}}\,dx. \tag{1}
```

Suppose it is the image of a density $`g`$ by an affine map $`S`$ of volume multiplier $`1/d`$, with $`g`$ having the same law as $`f`$. The choices of $`g,S`$ can be random and can depend on $`d,j`$ and all the source data.

These hypotheses hold in [the hidden coordinate construction](../prime-hidden/partitions.md#1-a-partition-by-residues), at fixed rate and dimension. Choose a measurable rational basis and ordinary real coordinates on the hidden quotient normalized to give the indicated volume. The linear transfer on hidden variables under a projection to one residue has multiplier $`d`$. Its inverse followed by the translation to the chosen source coordinates is the required map. For precision in choosing the target density, draw the stationary source extension used to sample $`f`$. Project its ordinary component and sample a target extension by the same conditional rule from the projected component, which has the same law as the original one. By [uniqueness up to translation](../prime-hidden/coordinates.md#2-stationary-coordinates), these coordinates agree with the transferred ones up to translation in the target space.
Existence of the matching affine map suffices in what follows, so no choice of translation is needed.

Write $`H_{\le M}`$ for the Euclidean and finite coordinates through prime $`M`$, and $`G_{>M}=\prod_{\ell>M}\mathbb Z_\ell^r`$ over primes. Let $`\mu_{\le M}`$ denote the marginal of $`f(x)\,dx`$ on $`H_{\le M}`$. For an open subgroup $`L\le G_{>M}`$ write $`u_C`$ for uniform probability on an affine coset $`C`$ of $`L`$ in $`G_{>M}`$, and $`q(C)=[G_{>M}:L]`$.

**Lemma.** Take $`d\to\infty`$ with least prime factor tending to infinity. In probability there are affine cosets as above such that

```math
\begin{split}
q(C)/d&=1+o(1),\\
  \left\| d f\,1_{\{F\equiv j\bmod d\}}\,dx
  -\mu_{\le M}\otimes u_C\right\|_{\mathrm{TV}}&=o(1).
\end{split} \tag{2}
```

The cutoff $`M`$ may tend to infinity sufficiently slowly. Precisely, for any fixed tolerance on both errors, the upper limit of the probability of failure as the least prime factor tends to infinity goes to zero as $`M\to\infty`$. We use total variation distance between probabilities, taking the supremum over measurable sets. The same assertion holds for $`d=1`$ with $`C=G_{>M}`$.

## 2. Weak convergence of conditional samples

In each fixed source environment, (1) tends weakly to $`f\,dx`$ in probability over $`j`$. Indeed, the conditional expectation of any bounded measurable test given the coordinates of $`F`$ at primes above $`N`$ tends in $`L^2`$ to the constant mean as $`N\to\infty`$. This is the reverse martingale theorem and the independent tail zero-one law. Conditioning instead only on $`F\bmod d`$ with $`d`$ supported there cannot increase the squared error. Take a countable convergence-determining family of bounded continuous tests and integrate over the source law.
Also $`\|f\|_2=\|g\|_2`$ almost surely if $`f`$ is bounded, as in the application. In general the same statement holds for the bounded functional

```math
B(f)=\int f(x)\frac{f(x)}{1+f(x)}\,dx.
```

Indeed $`g(y)=f(S y)`$ almost everywhere on $`\{g>0\}`$ since the multiplier of $`S`$ is $`1/d`$ and $`g`$ maps to (1). Therefore $`B(g)`$ equals the integral of $`f/(1+f)`$ against (1), whose residue average is $`B(f)`$. The laws of $`B(g)`$ and $`B(f)`$ agree, so Jensen's inequality for their squares forces equality. The same argument for the bounded truncations of the integrand of the squared norm gives the norm assertion. The functional $`B`$ is continuous in $`L^1`$ on probability densities since the derivative of $`t^2/(1+t)`$ on $`t\ge0`$ is bounded by one.

## 3. Compactness of the transformations

We give the deterministic argument underlying (2). Take sequences of probability densities $`f_n,g_n`$ lying in a common compact family $`\mathcal B`$ in $`L^1(H)`$, with $`B(f_n)=B(g_n)`$, and affine maps $`S_n`$ such that the weak distance of $`(S_n)_*(g_n\,dx)`$ from $`f_n\,dx`$ tends to zero. Use any metric inducing weak convergence. Pass to subsequences with $`L^1`$ limits $`f_0,g_0`$.

The following approximation is uniform on $`\mathcal B`$. The distance in total variation from any law in this family to its marginal through $`M`$ times Haar probability on $`G_{>M}`$ tends to zero as $`M\to\infty`$. For a single density this follows by $`L^1`$ approximation by functions depending on finitely many places, extended by the indicator of the integral tail. The conclusion follows from compactness and contraction under taking marginals.
On each fixed local coordinate the coefficients and translations of $`S_n`$ are bounded after discarding finitely many terms. Otherwise divide the offending affine maps at that place by a scalar of magnitude tending to infinity so that a subsequence converges to a nonzero affine map. The rescaled images of $`g_n`$ tend in that coordinate to a point at zero by tightness. This is impossible since the local marginal of $`g_0\,dx`$ is absolutely continuous and the zero set of a nonzero affine map has measure zero.

Choose $`M_0`$ depending only on $`\mathcal B`$ so that the uniform tail error is below $`1/10`$. On the tail above $`M_0`$ the maps $`S_n`$ take the integral module **into** itself for all large $`n`$. Indeed their images of $`g_n\,dx`$ put mass above $`4/5`$ on that clopen tail condition by weak convergence. For the uniform input tail any failure of inclusion would give probability at most $`1/2`$ of meeting the condition, since the image is uniform on a compact coset. The error of $`1/10`$ is insufficient to allow this.

Pass to a subsequence with local limits everywhere. These give a continuous affine map $`S_0:H\to H`$, initially allowing singular matrices. The local convergence and inclusion on the fixed tail imply pointwise convergence on $`H`$. Thus

```math
(S_0)_*(g_0\,dx)=f_0\,dx.
```

All local linear parts are invertible by absolute continuity. At all primes above $`M_0`$ the limiting maps carry the integral modules **onto** themselves. Indeed both measures have integral tails within $`1/10`$ of uniform, while a proper image of the integral module has uniform measure at most $`1/2`$. Consequently $`S_0`$ is an affine isomorphism and its multiplier is one. For if its multiplier is $`J`$, expressing $`B(f_0)`$ in the $`g_0`$ variables gives

```math
B(f_0)=\int g_0\,\frac{g_0}{J+g_0}\,dx.
```

Equality with $`B(g_0)`$ forces $`J=1`$ by strict monotonicity.
## 4. The cosets

Fix $`M\ge M_0`$. The multipliers of the maps through $`M`$ tend to one by §3. If the total multiplier of $`S_n`$ is $`1/d_n`$, the tail image $`C_n=S_{n,>M}(G_{>M})`$ therefore has index $`q(C_n)`$ with $`q(C_n)/d_n\to1`$.

The low-coordinate marginals of $`(S_n)_*(g_n\,dx)`$ converge in total variation to those of $`f_0\,dx`$. This follows by $`L^1`$ convergence of $`g_n`$, convergence to invertible affine maps at these finitely many places, and continuity in $`L^1`$ of transport by such maps. The last fact follows by approximation by continuous functions of compact support and the continuous volume multipliers. Thus for the full law the upper limit of the second error in (2) is at most the uniform tail approximation error for $`\mathcal B`$ at $`M`$. Indeed we can replace the input to $`S_n`$ by the product of its low marginal with uniform tail, then use the low-marginal convergence and $`f_n\to f_0`$.

For the probabilistic conclusion choose $`\mathcal B`$ containing the two densities except on an event of arbitrarily small probability, possible since $`L^1(H)`$ is separable and complete and the two laws agree. Fix $`M`$ large enough that the last uniform error is strictly below the desired tolerance. If the limiting failure probability in (2) exceeded the discarded probability, §2 would give a deterministic sequence of failures inside $`\mathcal B`$ with weak distance tending to zero. The preceding argument rules this out. The tests for existence in (2) are measurable since open subgroups of the integral tail and their cosets are countable in number. This proves the lemma.
