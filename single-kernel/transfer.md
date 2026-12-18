# Passage to the actual phases

[Main results and proof index](README.md)

Use [the setup](README.md#1-setup) and fix a principal level $`m`$. Let $`\nu_N`$ be the law of $`tc`$ modulo $`m`$, with time uniform modulo $`N!`$. Write $`\sigma_N`$ for Haar probability on the subtorus

```math
\mathbb T_{\mathcal H}=
  \{\theta\in(\mathbb R/m\mathbb Z)^b:\theta z=0\bmod m
\text{ for all }z\in\mathcal H\}.
```

This torus is connected since $`\mathcal H`$ is saturated. The law $`\sigma_N`$ is the product of [the auxiliary laws](frames.md#1-uncolored-limit-and-comparison-law) for factors with prescribed relations and the independent phase laws for the other factors. It has the ordinary limiting Haar frame law at every fixed level by that result. We show how to use [the proof at critical length](../shorter-colors/README.md#2-the-two-phase-distributions) with $`\sigma_N`$ in place of the fully independent law.

## 1. The two kinds of observations

First the actual observations have no nonzero relations at bounded scaled length within a factor. Indeed any such coefficient vector lies in $`\mathcal H`$ by (2) of the setup, and the scaled lengths there tend to infinity by the lower volume bound in (1). The same reasoning proves noncomparability of distinct bases on every subsequence. A comparison in [Bases (1)](../progressions/bases.md#1-presentations) would give, by clearing the fixed denominator, a joint relation between nonzero horizontal indices of bounded scaled lengths in the two factors. Nonzero projection onto a prescribed block is impossible at that length, and the other blocks have no prescribed relations. Hence ordinary and nilmanifold moment theorems for the actual observations apply under their stated speed and sparsity assumptions.

The assertions are stable under dropping whole factors and under fixed integral changes and restrictions of layer variables from [the shift induction](../ray-colors/shifts.md#1-reduction-by-shifts). These operations leave the prescribed lattices in surviving horizontal blocks unchanged. A short relation in the new system gives one in the old with at most a fixed-factor change in the bounds on its entries. Membership in $`\mathcal H`$ forces all the old layer coefficients to vanish and thus all the new ones to vanish, since the changes from the retained coordinates are injective. A smaller fixed $`\delta`$ in (2) suffices. Bounded windows of the new data have polynomial heights when this was true of the original ones.

## 2. Smoothing in the subtorus

Put $`D_0=\operatorname{diag}(NL_j)_{1\le j\le b}`$ and let $`\Pi`$ be orthogonal projection onto

```math
\mathcal U=(D_0^{-1}\mathcal H)^\perp
```

in real space. A character of $`\mathbb T_{\mathcal H}`$ has an index $`z`$ modulo $`\mathcal H`$. Its integral under $`\nu_N`$ is zero unless $`cz=0`$. The vectors $`\Pi D_0^{-1}z`$ for the remaining distinct characters are mutually separated by at least $`\delta/2`$ for large $`N`$.

Indeed $`D_0^{-1}\mathcal H`$ has a basis of lengths $`o(1)`$ in its real span. In a horizontal block the lengths are $`O(M_i/N)`$ by the reduced-basis bounds, and $`P=o(N)`$ since $`(\min_i L_i)^{d-s-1}\ll N^{(d-s-1)/d}`$. If a difference projected to length below $`\delta/2`$, subtract a member of $`\mathcal H`$ to bring its complementary component to $`o(1)`$ after scaling. The resulting vector is a relation in the box of (2), so the characters were equal.

For $`0<\epsilon<1`$ and $`Q\ge1`$ smooth $`\nu_N`$ by adding $`D_0^{-1}u`$ with $`u\in\mathcal U`$ sampled from a smooth radial probability density supported in the ball of radius $`\epsilon/Q`$, obtained by dilation of a fixed density in this dimension. This stays in the subtorus and changes each phase by at most $`\epsilon/(Q N L_j)`$. The density of the smoothed law with respect to $`\sigma_N`$ is bounded by

```math
O_{\epsilon,m,\delta,b}(Q^b). \tag{3}
```

In fact the Fourier multiplier is bounded for every $`A>0`$ by

```math
C_{A,b}(1+\epsilon|\Pi D_0^{-1}z|/(m Q))^{-A}.
```

Use the separation just proved to count $`O_{\delta,b}((1+T)^b)`$ surviving characters inside radius $`T`$ and sum absolute values with $`A>b`$. The constants are uniform in the varying subspaces.

For bounded products of colors in a fixed chart with continuous compact frame weight, these perturbations change every evaluation at $`p\theta`$ for $`1\le p\le2Q`$ by at most $`\omega(\epsilon)`$ with $`\omega(\epsilon)\to0`$. As in [the original perturbation argument](../shorter-colors/README.md#2-the-two-phase-distributions), the ordinary frame changes by left multiplication by a vertical shear of size $`O(\epsilon)`$ without changing the original horizontal column indices. The bound depends only on the weight and the fixed number and bounds of the colors. At $`Q=1`$ the estimate also holds at any phase translate, with the same modulus.

## 3. The shift and prime reductions

We detail the remaining dependencies. Split basic chart tests by [the decomposition on the box](../ray-colors/colors.md#2-approximation-on-the-box), combining proportional columns within each factor first. The [new single-form and cancellation estimates](colors.md) give the two required properties under $`\sigma_N`$. For approximation in unweighted $`L^2(\nu_N)`$ use (3) with $`Q=1`$ on the difference of the original and approximating tests as in [the approximation step](../shorter-colors/README.md#3-approximation-and-shifts). At fixed $`\epsilon`$ take $`N`$ and then the approximation complexity to infinity, then decrease $`\epsilon`$ to zero. Terms using only the nilmanifold approximations are treated by the nilmanifold moment theorems on the actual data. The same passage through the approximations with single or pair multipliers uses uniform integrability by first truncating the multiplier.

For pairs, consider the induction on the number of factors plus the number of offsets in [Rational shifts](../ray-colors/shifts.md). At a prime $`p\equiv1\bmod m`$ put $`e_p=\min_j\nu_p(c_j)`$. Translation by $`m c/p^{e_p+1}`$ preserves $`\sigma_N`$, since $`c`$ annihilates the prescribed relations exactly. It is a fixed rational phase translation modulo $`m`$ when the divided row is fixed modulo $`p`$, as one may assume on a subsequence for each fixed prime. The comparison of two distinct translations in [the changed-column proof](../ray-colors/shifts.md#2-changed-columns) now works under $`\sigma_N`$. Indeed the old and changed terms are computed by fixed rational forms in a common chart at a fixed finer level. The probability of a proportionality involving the designated changed column is still $`O(1/p)`$ in upper limit by the ordinary Haar frame law and the shift selection there. Away from this event the residual vanishes in the integral by [cancellation in the affine sum](colors.md#2-the-affine-sum). Thus the shift average tends to zero in $`L^2(\sigma_N)`$ as $`N`$ and then $`p`$ tend to infinity. For the corresponding bound under $`\nu_N`$, apply (3) with $`Q=1`$ and the preceding perturbation estimate to the average itself. The treatment of [surviving columns](../ray-colors/shifts.md#3-the-surviving-columns) uses the approximation under $`\nu_N`$, the actual nilmanifold laws and induction on the reduced system from §1. Therefore the deletion of highly divisible pairs is valid.

For a term with a distinguished residual apply the continuous old-point cutoff and prime operation of [the smoothed prime block](../shorter-colors/README.md#4-a-smoothed-prime-block). At any fixed collection of primes the operations $`\theta\mapsto p\theta`$ on $`\mathbb T_{\mathcal H}`$ act on the extended frames by exactly the same rational changes as for independent phases. At fixed higher principal levels the line choices are uniform and conditionally independent over the primes in the limiting ordinary law. The cutoff removes the possibility of an old column of bounded transformed length. Hence the [collision graph argument](../ray-colors/primes.md#2-controlling-the-sixth-moment) applies to all even moments under $`\sigma_N`$. For clarity, a prime appearing once with no collision of rational lines gives a vanishing integral by the isolated-line conclusion in [Colors §3](colors.md#3-reduction-to-ordinary-gowers-norms). In the remaining tuples of length $`2a`$ each connected component accounts for at least two slots. In a block $`[Q,2Q)`$ the spanning forest bound for $`l`$ vertices in $`j`$ components is $`O_a(Q^{-(l-j)})`$, with $`j\le a`$. This yields the $`O_a(\sqrt Q)`$ upper-limit bound for the $`2a`$ norm of the maximal partial sum under $`\sigma_N`$, including a fixed prime subset as there.

Apply (3) and Jensen to the tests smoothed on this block. For any fixed integer $`a>3b`$, $`a\ge3`$, the sixth norm of the smoothed maximal partial sum under $`\nu_N`$ is therefore

```math
O_{a,\epsilon}(Q^{1/2+\xi}),
  \qquad \xi=b/(2a)<1/6
```

in upper limit. The cutoff remains stable under the same perturbation since the vertical expansion by $`p`$ changes a shear of size $`O(\epsilon/Q)`$ into one of size $`O(\epsilon)`$. The [passage to the actual counts](../shorter-colors/README.md#5-returning-to-the-actual-counts) now applies without further changes. The ordinary, single and pair contributions per block are bounded respectively by constants times $`Q^{-1/2+\xi},Q^{-1/3+\xi},Q^{-1/6+\xi}`$. The old-point costs are summable and the smoothing error after harmonic normalization tends to zero with $`\epsilon`$. All prime ranges are held fixed in the limit in $`N`$. Increase the prime cutoff before decreasing $`\epsilon`$ and then the pair deletion tolerance. This proves the required cancellations, including the pair induction step. Passing to joint limits and countably many factors by the same finite test argument proves the theorem.
