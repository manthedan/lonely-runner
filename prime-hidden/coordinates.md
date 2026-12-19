# Hidden coordinates of one rational coset

[Statement and proof index](README.md)

Use [the selected coset](tubes.md#3-splitting-into-rational-cosets), now of fixed rate $`c>0`$. In a real ergodic component the selected times have differences in $`U\subset\mathbb R`$, of rational dimension $`r`$, with a drift $`u\in U_\mathbb R`$ of rationally independent coordinates and $`L(u)=1`$. Use the reference displacement $`w_t\in U`$ of the selected coset.

## 1. The space and its volume

Let $`\mathbb A_f`$ be the finite adèles and $`K=\widehat{\mathbb Z}`$. Use the locally compact abelian group

```math
H=(U_\mathbb R/\mathbb R u)\times (U\otimes_\mathbb Q\mathbb A_f),
  \qquad \iota(v)=(v+\mathbb R u,v_f),\quad v\in U.
```

The finite entry is the diagonal embedding, in rational coordinates. The map

```math
v\mapsto (L(v),v+\mathbb R u)
```

is a real linear isomorphism of $`U_\mathbb R`$ onto the time coordinate and the real factor of $`H`$ together. Give $`H`$ the Haar volume $`dy`$ obtained by taking ordinary Lebesgue measure in any rational basis of $`U_\mathbb R`$, removing the time measure $`ds`$ under this isomorphism and using finite Haar volume one for $`K^r`$ in that basis. This is basis independent by the product formula for the rational determinant. For positive integer $`d`$ the map $`y\mapsto y/d`$ of $`H`$ multiplies volume by

```math
d^{-(r-1)}d^r=d. \tag{5}
```

The subgroup

```math
\mathcal D=\{(L(v),\iota(v)):v\in U\}
\subset\mathbb R\times H
```

is a lattice of covolume one. In rational coordinates one uses the fundamental domain $`[0,1)^r\times K^r`$ before applying the real isomorphism. The time flow on this quotient has a unique invariant probability, Haar. Indeed project to the quotients modulo the compact subgroups $`n! K^r`$. These are the real tori modulo $`n!\mathbb Z^r`$, with the translation direction $`u`$. Rational independence gives Haar by testing characters. The projections together separate points.

## 2. Stationary coordinates

There is a stationary extension on which each selected point has an extra coordinate $`y_i\in H`$ such that

```math
y_j-y_i=\iota(s_j-s_i). \tag{6}
```

The coordinates stay on the points as the observation time changes. In each ergodic component of such an extension the joint law with all original data is unique up to translating all the $`y_i`$ by one element of $`H`$, for a fixed underlying ergodic law.

Here are details of existence and measurability. Use a measurable rational basis from the component data and the corresponding coordinates on $`H`$. One may restrict first to any fixed dimension $`r`$ and identify all real quotients with $`\mathbb R^{r-1}`$ by a measurable choice of basis. Put $`Y`$ at the reference point at zero and assign the other coordinates by (6). The extended flow is

```math
(X,Y)\longmapsto(T_t X,Y+\iota(w_t(X))).
```

In a component the variables $`\iota(w_t)`$ are uniformly tight in $`H`$ by [the tube property](tubes.md#1-tightness). The real image of the centers is bounded and their finite image lies in a compact subgroup, since the centers belong to one lattice in $`U`$. The same uniform tightness holds in the mixture over components at fixed $`r`$. Indeed in a compact exhaustion of the coordinate space the supremal tail probabilities tend to zero in each component, so integrate. Supremum over rational times suffices by continuity in probability of the reference displacement.

Start with $`Y=0`$ and average the pushed laws over $`0\le t\le T`$. They all have the same base marginal $`P`$ and are uniformly tight in the fiber. Take a weak-star limit along a subsequence as $`T\to\infty`$ on $`L^1(P,C_0(H))`$. This separable test space uses the fixed coordinate model. The positive limit of norm at most one defines a measurable kernel of subprobabilities, by the Riesz representation theorem. Indeed the limit on each fixed continuous test against base functions has a bounded density on the base, with the corresponding sup norm bound. Take a common full set for positivity, linearity and these bounds on a countable rational lattice of tests dense in $`C_0(H)`$. Uniform tightness and compactly supported cutoffs give total mass one. Composition by each fixed extended translation preserves the test space. The limit is therefore stationary by the vanishing relative length of the two boundary intervals. Split into ergodic components.

For uniqueness take two ergodic extensions over the same component and join them conditionally independently given the underlying sample. The joining is stationary by the displayed formula. In any ergodic component of this joining outside a null set the marginals are the original two extensions, and the difference of reference coordinates is constant by invariance. This gives the claimed uniqueness. In particular measurable quantities unchanged by a common translation have the same value in every such extension. Conditional distributions given the original component can be used for these quantities without choosing representatives.

## 3. A bounded density

The selected points $`(s_i,y_i)`$ in an ergodic extension belong to a single random coset of $`\mathcal D`$ by (6). Its distribution is stationary under real translation and therefore Haar by §1. The first intensity of the selected points in these coordinates is bounded by $`ds\,dy`$. Indeed sum a nonnegative test over the full coset, which can only increase the result by simplicity, then integrate over a fundamental domain of volume one. By stationarity there is a density $`f`$ for $`y_i`$ at a typical selected point, satisfying

```math
0\le f\le1/c,\qquad \int_H f\,dy=1. \tag{7}
```

All densities may be chosen measurably with the extended component, for example by differentiation on increasing countably generated partitions into finite-volume cells.
