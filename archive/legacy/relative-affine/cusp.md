# A short vector excludes a bounded point on a shifted layer

[Theorems](README.md) · [Prime averaging](lift.md) · [Conclusion](conclusion.md)

## 1. A test on the target lattice

Here is an observation about Haar probability on unimodular lattices $`L`$ in dimension $`D\ge2`$. Use Euclidean lengths. Write $`\lambda_1(L)`$ for the length of a shortest nonzero vector. For $`T\ge2`$,

```math
\Pr(\lambda_1(L)<1/T)\asymp_D T^{-D}. \tag{1}
```

The upper bound follows from Siegel's formula. For the lower bound unfold the primitive vectors of length below $`1/T`$. Their intensity is Lebesgue measure divided by $`\zeta(D)`$. Given a primitive vector $`w`$ in this unfolding, the perpendicular projection of $`L`$, of covolume $`1/|w|`$, has Haar shape by invariance under the determinant-one group fixing $`w`$ and acting on its perpendicular space. Thus with probability bounded below its shortest vector has length at least $`\tfrac12 |w|^{-1/(D-1)}`$, using a neighborhood of the standard lattice after normalization. This includes the case of a one-dimensional projection. There are then at most two such short primitive vectors in $`L`$, since all vectors of length below $`1/T`$ are parallel to $`w`$. Integrating gives the lower bound.

Conditional on $`L`$, let $`U`$ be a uniform offset modulo $`L`$. For any fixed $`C`$,

```math
\Pr\left(\lambda_1(L)<2/T,\
(L+U)\cap\{|y|\le C\}\ne\varnothing\right)
  \ll_{C,D} T^{-D-1}. \tag{2}
```

Indeed project perpendicularly to a primitive shortest vector. The offset is uniform modulo the projected lattice, whose covolume is at least $`T/2`$. A union bound by projected volume costs $`O_{C,D}(1/T)`$. Use (1). This applies to every nonzero fixed layer under the extended Haar law, including at a principal level, since a nonzero integral combination of uniform offsets is uniform modulo $`L`$.

## 2. Transferring the test

In the notation of [prime averaging](lift.md), take one remaining factor with linear lattice $`L`$ and offset matrix $`U`$. Write $`J=\operatorname{diag}(I_{D-1},p)`$. The event $`E_{C,p}`$ is that **some** factor has a nonzero extended point on a layer $`|k|\le C`$ with

```math
|J(v+Uk)|\le C,\qquad v\in L. \tag{3}
```

Use the original layers of the factor under consideration after any restrictions in the induction, including any constant extra slots. We show that, for fixed $`C`$, the upper limit of

```math
\left\langle p^2\mathbb E D_p 1_{E_{C,p}}\right\rangle
\tag{4}
```

can be made arbitrarily small by sending the pruning tolerance $`\delta`$ to zero. The limits at fixed $`\delta`$ take $`N`$ first and the prime blocks second as in [the lift](lift.md#2-the-lift).

First take $`k=0`$, with any fixed radius $`R`$ in (3). The linear lattice is read exactly on one side, at $`t`$ or $`t+\Delta`$. Drop the restriction to $`\mathcal R`$ on the product. The other count averages to its mean at cost $`o(1)`$ for fixed $`p`$ by [the one-count estimate](counts.md#2-projection-of-one-count) and Cauchy–Schwarz. The count on the chosen side has constant conditional first moment on its own observations. The Haar probability of the linear event is $`O_D(R^D/p)`$ by Siegel's formula. Each count has mean $`O_K(1/p)`$, so the resulting bound after multiplying by $`p^2`$ is $`O_{D,K}(R^D/p)`$ in upper limit. Observation boundaries here have Haar measure zero. This proves the assertion for linear points, even before averaging over the primes.

Now fix $`k\ne0`$ in this factor and a large fixed $`T`$. Test the target by a continuous weight $`0\le f\le1`$ equal to one when $`\lambda_1\le1/T`$ and layer $`k`$ contains a point of length at most $`C`$. Support it where $`\lambda_1<2/T`$ and that layer has a point of length at most $`C+1`$. One can use continuous cutoffs in the two minimum lengths.

By [the bounds (4) on the conditional density](counts.md#3-conditional-bounds-and-the-product-identity) at $`s=1`$ and (2), we have

```math
\limsup_N\mathbb E D_1 f\ll_{C,D,K}T^{-D-1}.
\tag{5}
```

Use (4) of [the lift](lift.md#2-the-lift) for **this same restriction** and replace the test by [its conditional prime mean](lift.md#3-conditional-prime-averages). In the source, if (3) holds at the specified layer, the target has a point of length at most $`C`$ on that layer for **every** prime line. Indeed the new linear lattice contains $`JL`$ and the target offset matrix is $`JU`$ modulo that lattice. Away from $`\lambda_1(JL)\le R`$, the probability that the target linear lattice has shortest length below $`1/T`$ is at least $`c_D T^{-D}`$ for sufficiently large $`R=R(T)`$ and sufficiently large $`p`$. This is (1) and [the varying superlattice lemma](../sparse-pairs/escape.md#1-linear-lattices), uniformly by contradiction along sequences with $`R,p\to\infty`$.

The complementary linear event was already disposed of for every fixed $`R`$. Since the prime mean is nonnegative everywhere, (5) bounds the upper limit of the contribution of this one layer to (4) by

```math
O_{C,D,K}(1/T+\delta T^D).
```

Here the lift error for a one-bounded test is uniform in $`T`$. There are only finitely many factors and layers. Choose $`T`$ large and then take $`\delta`$ small. This proves the claim.

## 3. Completing the product identity

It suffices to test a dense span as in [the reduction to observation tests](../slope-colors/centers.md#2-observation-tests). Use centered ordinary products with compact chart tests and finite offset Fourier expansions, allowing constants, or a nonzero central coefficient mode over a compact ordinary chart, also on any lower central quotient. Bounded density at $`s=1`$ allows approximation in limiting $`L^1`$. For such a centered $`F`$ use the restriction of [the common divisibility argument](lift.md#1-common-divisibility). After the lift and removal of remainders it remains to bound

```math
\left\langle p^2\mathbb E D_p |T_p F|\right\rangle.
```

For a nonzero central mode the prime mean vanishes off $`E_{C,p}`$ for some fixed $`C`$, by [the central period calculation](../nil-marks/prime.md#3-a-central-fourier-mode). This is a statement on the observation space and so also applies with the added slots. For the centered ordinary tests use [the estimate away from bounded points](../joint-moments/escape.md). For each $`\epsilon>0`$ it gives

```math
\lim_{C\to\infty}\limsup_{p\to\infty}\sqrt p\,
\|1_{E_{C,p}^c}(|T_pF|-\epsilon)_+\|_2=0
```

in the Haar norm. The limiting density of $`D_p`$ has mass $`O_K(p^{-2})`$ and second norm $`O_K(p^{-3/2})`$ by [the conditional bounds](counts.md#3-conditional-bounds-and-the-product-identity). Thus the last estimate gives a cost bounded by $`O_K(\epsilon)`$ plus a term tending to zero as $`C`$ grows. In passing to the limiting density one may extract for each fixed block and use that the boundaries of the bounded-point tests have Haar measure zero.

Choose $`\epsilon`$ small and $`C`$ large, then use §2 on the bounded-point part, taking the pruning tolerance sufficiently small. The change from the pruning itself is at most $`\delta`$ in upper limit. This proves the claimed vanishing against $`F`$, completing the induction and [the product identity](counts.md#3-conditional-bounds-and-the-product-identity).
