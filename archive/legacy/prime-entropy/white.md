# White covariance under prime dilations

[Results and proof index](README.md) · [Conditioning on other lanes](prediction.md)

## 1. Invariant functions

Write $`m`$ for any positive integer supported on $`T`$ and $`U_m`$ for the group of positive rationals supported on $`S`$ that are one modulo $`m`$. Multiplication by each such rational preserves Haar measure on $`G`$.

**Lemma 2.** Every bounded measurable function on $`G`$ invariant almost everywhere under $`U_m`$ is constant a.e. on positive real coordinates, and likewise on negative real coordinates.

Here is a proof using the prime exchanges of [Prior coordinates](../prior-coordinates/density.md). Write the function as $`F(s,a)`$. Work first on $`a\in K_S`$, with $`s`$ in a compact subinterval of the positive half-line. Let $`1<t<2`$, $`u\in K_S^\times`$. We claim

```math
F(s,a)=F(ts,ua)\quad\text{a.e.} \tag{9}
```

Approximate $`F`$ in $`L^1`$ to arbitrary accuracy on a larger compact interval containing the initial one and its dilates by $`[1,2]`$. Use a bounded function continuous in the real variable, depending on the finite variable modulo a fixed $`e`$ supported on $`S`$. Take small disjoint intervals $`I_1,I_2\subset(1,4)`$ with every ratio in $`I_2/I_1`$ as close as needed to $`t`$ in $`(1,2)`$.

For $`j\in J`$ large, take independent uniform primes

```math
p\in 2^j I_1,\quad p\equiv1\bmod em,\qquad
q\in 2^j I_2,\quad q\equiv1\bmod m,\quad q\equiv u\bmod e.
```

Average $`j`$ through a large cutoff with probability proportional to $`1/j`$. By the prime number theorem for fixed progressions each selected prime $`l`$ has marginal probability $`O(1/(lH))`$, where $`H`$ is the sum of the weights $`1/j`$ before normalization and tends to infinity. The constants may depend on the fixed approximation and intervals.

Draw $`a`$ at density $`p1_{pK_S}`$ in $`K_S`$ and set $`a'=qa/p`$. Its density for fixed primes is $`q1_{qK_S}`$. Both averaged densities tend to one in $`L^2`$, since the divisibility events at distinct primes are independent and the variance for marginal probabilities $`w_l`$ is

```math
\sum_l w_l^2(l-1)=O(1/H).
```

But $`F(s,a)=F(qs/p,a')`$ and $`a'\equiv ua\bmod e`$. Thus the average integral of $`|F(s,a)-F(ts,ua)|`$ is at most a constant times the approximation error, plus the uniform continuity error of the approximant at the chosen scale, plus $`o(1)`$. Indeed the finite marginal bounds apply to each approximation error, and the real Jacobians stay bounded. The initial marginal also tends to Haar, so this proves (9).

Taking first $`u=1`$ and a countable dense family of $`t`$ shows independence of the positive real coordinate by translation continuity in its logarithm. Then unit averaging shows dependence only on the valuation vector of $`a`$. To remove a single valuation fix a prime $`r\in S`$. The multiplier $`r`$ itself need not be one modulo $`m`$. Instead average primes $`q\in S`$ with $`q\equiv r^{-1}\bmod m`$, $`q\ne r`$, using the same block distribution. We have

```math
F(s,a)=F(rqs,rq a).
```

Approximate the valuation function by one depending on finitely many valuations and take all $`q`$ outside those primes. The approximant has the same value at $`rq a`$ and $`ra`$. The averaged density at $`rq a`$ tends in $`L^1`$ to the density $`r1_{rK_S}`$ at $`ra`$ by the same variance bound. Hence the valuation function is unchanged a.e. by increasing the $`r`$ valuation by one. All finite values have positive probability, so each valuation can be dropped. They are independent under Haar and the tail is trivial.

Finally every gate $`d^{-1}K_S`$ can be sent inside $`K_S`$ by a multiplier $`dq\in U_m`$ chosen as above. Exhaustion proves the claim on the positive half-line, and reflection gives the negative case.

## 2. A conditional mean

Use $`\mathcal F=\mathcal P`$ or $`\mathcal B_j`$ for a fixed residue modulo $`n`$ as in [Prediction](prediction.md). Set

```math
A=\mathbb E[X\mid\mathcal F]
```

as a random measure retaining all marks, and let $`A_G`$ be its marginal in $`G`$. Then for some constant $`\gamma\in[0,c]`$,

```math
\mathbb E[A_G(dg)A_G(dh)]
  = c^2\,dg\,dh+\gamma\,dg\,\delta_g(dh). \tag{10}
```

Indeed the map from a compactly supported bounded test $`f`$ to $`X(f)-c\int f\,dg`$, testing the $`G`$ coordinate, has squared norm $`c\|f\|_2^2`$ by product pairs. Composing with conditional expectation is a contraction step. The resulting positive quadratic form on $`L^2(G)`$ commutes with translations and the action of $`U_n`$ by joint invariance.

In Fourier coordinates its operator is multiplication by a bounded measurable function. Here use ordinary Plancherel on the locally compact abelian group $`G`$, self-dual by the usual characters of $`\mathbb R`$ and the standard local characters with annihilator of $`K_S`$ equal to $`K_S`$. Explicitly the finite pairing is

```math
(a,z)\longmapsto
\exp\left(2\pi i\sum_{q\in S}\{a_qz_q\}_q\right)
```

with finite sum of $`q`$-adic fractional parts modulo one. The characters on the compact open groups $`d^{-1}K_S`$ factor through their finite quotients, giving the dual identification by restriction and exhaustion.

After the Fourier transform the translations act by multiplication by characters. Commuting with them implies commuting with all measurable indicator multipliers, since a countable family of characters generates the Borel sets. Applying the operator to indicators of an increasing finite-measure exhaustion gives the claimed multiplier on each piece, agreeing on intersections and bounded by the operator norm.

The multiplier is invariant under simultaneous multiplication by $`U_n`$, hence constant on each real half by Lemma 2. Reality gives equality of the constants by inversion. Polarization now gives (10). In particular almost surely every real-time atom of $`A`$ sits at a single $`g`$, since (10) gives zero mass to different $`G`$ positions having the same real coordinate.

## 3. Diffuse submeasures

Let $`B`$ be a random submeasure of $`A`$ diffuse in $`G`$, meaning it has no $`G`$ atoms. Suppose its law is stationary in $`G`$ and invariant under $`U_n`$ with the same simultaneous action on $`\lambda`$. For every mark set $`M`$ of the form

```math
\lambda\equiv i\bmod b,\quad x\in E_0
```

with $`b`$ supported on $`T`$, the measure $`B_M`$ on $`G`$ obtained by restriction has second moment measure bounded by $`c^2\,dg\,dh`$. Indeed the diagonal has zero mass and one can use (10) elsewhere. Its density depends only on $`h-g`$ by stationarity. Since the density is invariant under $`U_{nb}`$, Lemma 2 and symmetry make it constant a.e.

Thus $`B_M(f)=0`$ almost surely for every compactly supported bounded $`f`$ with integral zero, by taking its second moment. Using countable determining sets and a countable generating algebra for the marks,

```math
B=dg\,\beta(d\lambda,dx), \tag{11}
```

where $`\beta`$ is the projection to the marks of $`B`$ on $`D`$. Moreover $`\beta`$ is measurable in $`\mathcal P`$ if $`B`$ is an equivariant function of the original configuration. Indeed (11) makes it a translation invariant variable.

In particular this applies to the part off the $`G`$ atoms of $`A`$. The result does not require that the atoms have finite expected number in a window. Their total expected mass there is finite on bounded sets.
