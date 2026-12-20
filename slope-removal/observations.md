# Conditional intensities and shifts

[Statements](README.md) · [Frames](frames.md) · [Exchanges](exchange.md)

Take finitely many observations, in a piece of [Frames §3](frames.md#3-independent-frames). Use the field $`\mathcal B`$ of all their **linear** lattices together with all affine-invariant data $`\mathcal I`$. We need two different consequences of a translation at one large prime. Include any countable family of equivariant selections among the marks of $`X`$.

## 1. Point counts

The first intensity of $`X`$ given $`\mathcal B`$ equals its first intensity given $`\mathcal I`$. To see this take any bounded test of the ordinary lattices and the finite frames modulo a fixed $`M`$, with an additional bounded invariant factor. For a large prime $`p\nmid M`$ let $`a_j`$ be supported at $`p`$ with value $`j/p`$, $`0\le j<p`$. These translations leave the test unchanged. Indeed the linear shear coefficient $`\eta_p j/p`$ is integral in every factor.

Pair the test with the count in a fixed compact box and a fixed mark set. We may replace the count by its average under the $`p`$ translations. For large $`p`$ the translated boxes are disjoint, since the original finite projection lies in $`m^{-1}K`$ with $`p\nmid m`$. By the [conditional product pairs](../pair-criteria/observations.md#1-mark-rates-and-invariant-data) the conditional variance of the average given $`\mathcal I`$ is the conditional mean count divided by $`p`$. Its conditional mean is the original conditional mean. Taking $`p\to\infty`$ proves the assertion against these tests, which suffice by increasing $`M`$ through factorials.

## 2. The ordinary translate

For each nonhorizontal observation, represent $`\tau`$ with finite coordinates in $`K^2`$. Such a representative exists by clearing the finite denominators using rational rows. Its real part $`\tau_\infty`$ is unique modulo $`\Lambda`$. We claim it is uniform modulo $`\Lambda`$ given $`\mathcal B`$. This is a separate assertion for each observation. We will not need independence of these translates.

In a measurable ordinary basis write $`\tau_\infty=w g_\infty`$ for $`w\in\mathbb R^2/\mathbb Z^2`$. Under the same translation $`a_j`$, the real basis is unchanged, and

```math
w\longmapsto w-(j/p)r_p,\qquad
r_p\equiv (b_{0,p},0)g_p^{-1}\pmod p, \tag{4}
```

where $`g_p`$ is the $`p`$-part of $`g_f`$. Indeed at $`p`$ the only added fractional term in the finite translate is $`(j b_{0,p}/p,0)`$. The changed finite matrix is $`g_p u_{\eta_p j/p}`$, and right shear fixes the row $`(b_{0,p},0)`$. Thus subtracting the rational row with coefficient $`(j/p)r_p`$ restores integrality at all places, proving (4).

For a fixed nonzero integer column $`k`$ average the character of $`wk`$ over $`j`$. It vanishes unless $`r_p k=0\bmod p`$. For large $`p`$ this exception has probability $`1/(p+1)`$, since the direction of $`r_p`$ is uniform. Here apply [Frames §3](frames.md#3-independent-frames) with the observation in question as the representative of its class. Thus against every bounded test from §1 all nonconstant coefficients vanish in the limit. This proves conditional uniformity.

## 3. Missing a fixed box

For a width $`H>0`$ use the normalized lattice

```math
\Lambda(H)=\Lambda A_H,\qquad
A_H=\operatorname{diag}(H^{-1/2},H^{1/2}).
```

Suppose every retained lattice has $`\lambda_1(\Lambda(H))<\delta`$. In (3) of [Frames](frames.md#2-when-two-lattices-can-be-linked) restrict the link constants from representatives to all members to be at most $`C`$. Let $`H`$ vary in a fixed compact subinterval of $`(0,\infty)`$. Then each nonhorizontal $`\Lambda`$ has a primitive vector $`v`$ of length $`O_H(C\delta)`$, with the bound uniform over that interval.

Take a bounded real interval for the positions with finite coordinates in $`K`$ and bound the witnesses by $`[-m,m]\times m^{-1}K`$. In one observation the rows have real parts in a fixed disk of radius $`R_0`$ and finite parts in $`M^{-1}K^2`$ for fixed $`M`$. Their possible real parts are in

```math
\tau_\infty+M^{-1}\Lambda.
```

Project onto the normal to $`v`$. The spacing is $`1/(M|v|)`$, by the determinant formula using an ordinary basis starting with $`v`$. By §2 the phase is uniform even given $`\mathcal B`$. Thus the conditional probability of a visit is at most $`2R_0 M|v|`$. Sum over the finite tuple. The horizontal case has already been discarded. This estimate only bounds probabilities. The count on a rare visit can be large, consistently with §1.
