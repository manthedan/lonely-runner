# Coordinates for the time marks

[Results](README.md) · [Rational cosets](cosets.md) · [Prediction](prediction.md)

Use the [selected coset](cosets.md#2-the-selected-coset), first with a fixed dimension $`r`$. In an $`F`$-component its nonzero finite differences lie in $`U\subset F`$ of rational dimension $`r`$ and the drift $`u\in U\otimes_\mathbb Q F`$ has rationally independent coordinates. Physical evaluation $`\lambda:U\otimes_\mathbb Q F\to F`$ satisfies $`\lambda(u)=1`$.

## 1. A lattice

Put

```math
P=1-u\lambda,\qquad
H=(U\otimes_\mathbb Q\mathbb R)\times\ker\lambda,\qquad
\iota(v)=(v_\infty,Pv_f)\quad (v\in U).
```

Use ordinary real and finite diagonal vectors in a rational basis. Apply the isomorphism

```math
(x_\infty,x_f)\mapsto
(\lambda(x_f),x_\infty,Px_f)
```

from $`\mathbb R^r\times F^r`$ to $`F\times H`$. Transport product Haar volume, normalized by $`|K^r|=1`$ in the finite coordinates. Removing $`dz`$ on the first factor gives the Haar volume $`dy`$ on $`H`$. This is independent of basis by the product formula for rational determinants. In particular $`|qE|=q|E|`$ on $`H`$ for positive rational $`q`$, since the combined volume is unchanged and $`|qK|=1/q`$.

The subgroup

```math
\mathcal D=\{(v,\iota(v)):v\in U\}\subset F\times H
```

is a lattice of covolume one. Before the isomorphism it is the diagonal $`\mathbb Q^r`$ with fundamental domain $`[0,1)^r\times K^r`$. The action by $`F`$ on the quotient by $`\mathcal D`$ has Haar as its unique invariant probability. Indeed in the original coordinates it acts by $`(0,u z)`$. The dual of the quotient is the rational lattice, with characters using opposite signs at the real place and in the [finite pairing](scales.md#1-time-windows). To see this, every rational diagonal parameter annihilates the lattice by the fractional-part identity on rational numbers. Conversely a character trivial on the lattice can first be adjusted by such a rational parameter so its finite entries are integral. Testing on integers then makes its real parameter integral. Subtract this rational parameter as well, and testing on $`p^{-j}`$ makes every remaining local parameter vanish. Thus a nontrivial character has a nonzero rational row, whose value on $`u`$ is a nonzero element of $`F`$ by rational independence. Invariance forces its integral to vanish, proving uniqueness.


## 2. Stationary positions

There exists an extension stationary for $`F`$ with a position $`y_i\in H`$ attached to each member of the coset, unchanged as a mark under translations of the observation, satisfying

```math
y_j-y_i=\iota(z_j-z_i). \tag{10}
```

Here $`z_i`$ are the original finite coordinates. For a given underlying ergodic law, all ergodic extensions of this kind agree in joint distribution of original data and positions up to a common translation in $`H`$.

Here are details, adapting the [stationary coordinate construction](../prime-hidden/coordinates.md#2-stationary-coordinates). Put the variable $`Y`$ at the reference member and use (10) for the rest. The extended action is

```math
(X,Y)\mapsto(T_z X,Y+\iota(W_z(X))).
```

The displacement in $`H`$ is uniformly tight by [the coset centering](cosets.md#2-the-selected-coset). Indeed $`P`$ kills the term $`u z`$ in (8). The common model for $`H`$ can be taken measurably as $`\mathbb R^r\times F^{r-1}`$. At each prime use any first nonzero pivot of largest absolute value in the row $`\lambda_p`$, dropping that coordinate on the kernel. The missing coordinate is recovered by coefficients in $`\mathbb Z_p`$. In this model the uniform tightness also holds in mixture. In a compact exhaustion by products of real closed boxes and finite compact open subgroups the supremal tail probabilities decrease to zero in each component. It suffices to take the supremum over a countable dense set in $`F`$, since the chosen reference at $`z`$ is locally constant as an original point when $`z`$ differs from all the observed finite coordinates in the window. For each fixed $`z`$ this holds almost surely by the component first moment. Integrate and use bounded convergence.

Start with $`Y=0`$ and average the pushed laws over $`z\in A_n`$. The base probability stays fixed and the fiber laws are uniformly tight. Take a weak-star subsequential limit against $`L^1`$ of the base with values in $`C_0(H)`$, using the fixed coordinate model. This gives a measurable probability kernel. Indeed the bounded positive functional gives densities on the base for each fixed continuous test. On a countable dense rational lattice of tests take a common full set for positivity, linearity and the sup norm bound. Use the Riesz representation theorem and compactly supported cutoffs with uniform tightness to recover mass one. The limit is invariant since composition with any fixed extended translation preserves the test space and all sufficiently large $`A_n`$ are unchanged by that translation. Pass to ergodic components.

For uniqueness, join two ergodic extensions conditionally independently over the same underlying ergodic law. In almost every component of this joining the marginals are the two original ergodic laws and the difference of the reference positions is constant by (10). This proves uniqueness up to translation. Consequently all measurable translation-independent statistics of such an extension are intrinsic to the original ergodic law, using disintegration without a distinguished choice of positions.


## 3. Time is a function of position

In an ergodic extension the positions $`(z_i,y_i)`$ lie in a single random translate of $`\mathcal D`$ by (10). This translate is Haar by §1. The mean measure for the members with times in an interval $`I`$ thus has the form

```math
dz\, f_I(y)\,dy,\qquad
0\le f_I\le1,\qquad \int_H f_I\,dy=w|I|. \tag{11}
```

Indeed translation gives the first factor, and counting all the points of the translate before taking expectation can only increase the measure. Its mean is $`dz\,dy`$ by the fundamental domain calculation. No position can be used twice since finite coordinates are distinct. In particular the densities for disjoint intervals add, and even $`f_\mathbb R=\lim_{k\to\infty} f_{[-k,k)}`$ satisfies $`f_\mathbb R\le1`$. All densities can be chosen measurably by differentiation on countable increasing partitions in the coordinate model.

For positive rational $`q`$, dilation takes the marked component to a marked component of the original distribution and $`y_i\mapsto qy_i`$ gives a valid ergodic extension there. By the volume calculation, in these choices of representatives,

```math
f'_{qI}(qy)=f_I(y).
```

Similarly translation of time just translates the window in this rule, with no scaling. Hence

```math
\frac{1}{|I|}\int_H f_I(y)^2\,dy
```

has the same distribution on all rational intervals, being invariant under common translation of the hidden positions. These expectations are finite by (11). Split one such interval into any finite disjoint union of rational intervals of positive length. On integrating the square of the sum and taking expectations, all cross terms must vanish. Thus the $`f_I`$ for disjoint rational intervals have disjoint supports up to null sets.

Consequently in each typical ergodic extension there is a measurable real function $`S`$ on $`\{f_\mathbb R>0\}`$ such that

```math
f_I=f_\mathbb R\,1_{\{S\in I\}},\qquad
s_i=S(y_i) \tag{12}
```

for every selected member almost surely. For instance disintegrate the intensity in the time variable given $`y`$ on this sigma-finite space. The conditional law is a probability assigning each rational interval mass zero or one, hence a point mass. Use the intensity and exhaustion to obtain the statement on all the actual members.

There is a stronger uniformity on levels. For any fixed Borel $`J\subset(0,1]`$,

```math
|I|^{-1}\int f_I\,1_{\{f_I\in J\}}\,dy
```

is the same random variable for all rational intervals $`I`$ almost surely. Indeed these quantities are bounded by $`w`$, have identical distributions, and the one for any partitioned interval is the length-weighted mean of its parts by disjointness. Take expectation of squares to force equality, then use common larger intervals. By a countable generating family the result holds as a measure identity, permitting also weighting by $`1/f_I`$ on $`\{f_I>0\}`$. In particular each set of positions with $`f_\mathbb R>\delta>0`$ and times in $`I`$ has finite volume proportional to $`|I|`$.
