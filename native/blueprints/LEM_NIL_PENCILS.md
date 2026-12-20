# [LEM_NIL_PENCILS](../claims.jsonl)

AI-assisted proof for independent review.

Step 1 [uses LEM_PRIME_PENCILS]. Let $`L_i=(m_i,n_i)`$ be primitive pairwise nonparallel integer rows, $`1\le i\le k`$, $`k\ge3`$. Let $`\lambda`$ be ergodic for the $`\mathbb Z^2`$ action $`T_i^{L_i(r,s)}`$ on a product of compact nilsystems, with Haar marginals. Let $`0\le f_i\le1`$ be continuous and have mean $`b_i`$ on **every** connected component of their respective nilmanifolds. If

```math
\min_i b_i\ge\tau,\qquad \sum_i(1-b_i)\le2-\tau,
```

then $`\int\prod f_i\,d\lambda\ge c(k,\tau/2)>0`$, independent of the systems. The key is to put a whole prime plane into the joining, rather than merely find a cyclic orbit in each marginal.

Step 2 [uses 1 setup]. By [Leibman §§1.1–1.7](https://people.math.osu.edu/leibman.1/papers/orb.pdf) and [Host–Kra Appendix B, Theorem B.3 and proof](https://sites.math.northwestern.edu/~kra/papers/convnil.pdf#page=66), an ergodic measure for commuting niltranslations is Haar on a possibly disconnected subnilmanifold. Indeed take a point with dense orbit in its support, then use the minimal uniquely ergodic orbit closure. Work on any one connected component. Translate its chosen origin and all marginal origins to the identity by left translations, conjugating the actions. Use simply connected covers $`G_i`$ of the marginal identity groups, with lattices $`\Gamma_i`$, as in Leibman §§1.1–1.5. The joined component is the image of a connected rational subgroup $`H\subset\prod G_i`$ with Haar measure on $`H/(H\cap\prod\Gamma_i)`$. Here rational means its Lie algebra is defined over the lattice rational structure. Equivalently its intersection with the lattice is cocompact. Projection onto each marginal component is onto and Haar, since any lower dimensional projected subnilmanifold would give positive mass on a Haar null set. In particular $`H\to G_i`$ is onto.

Step 3 [uses 2]. Choose $`d\ge1`$ so $`T_i^d`$ preserves every marginal component and both $`d`$-th powers of the joining generators preserve our component. In the chosen coordinates $`T_i^d`$ acts as $`x\mapsto u_i\sigma_i(x)`$, where $`\sigma_i`$ is a unipotent automorphism preserving $`\Gamma_i`$. Indeed write the translating element as $`u_i\gamma_i`$ with $`u_i`$ in the identity group and $`\gamma_i`$ in the original lattice, then lift conjugation by $`\gamma_i`$. Put $`D_i=\log\sigma_i`$ on the Lie algebra, a rational nilpotent derivation since $`\exp(tD_i)`$ preserves brackets for all integral $`t`$ and thus for all real $`t`$ by polynomiality.

Step 4 [uses 3]. Suspend into the simply connected group

```math
\widetilde G_i=G_i\rtimes_{\exp(tD_i)}\mathbb R,\qquad
\widetilde\Gamma_i=\Gamma_i\rtimes_{\sigma_i}\mathbb Z.
```

This is nilpotent. Both $`D_i`$ and bracketing with elements of $`\mathfrak g_i`$ lower the filtration on the identity Lie algebra induced by the closed lower central series of the original nilpotent group (conjugation by $`\gamma_i`$ acts trivially on successive quotients). The lattice is cocompact by using a unit interval in the added variable and compact fiber. Its rational structure extends the old one and the added coordinate is rational. Put $`z_i=\log(u_i,1)`$. The elements

```math
A=\exp((m_i z_i)_i),\qquad B=\exp((n_i z_i)_i)
```

preserve the image of $`H`$ on the zero-time fibers.

Step 5 [uses 4]. Write $`\mathfrak h=\operatorname{Lie}H`$. Then $`A=h\gamma`$ with $`h\in H`$ and $`\gamma\in\prod\widetilde\Gamma_i`$. The lattice element preserves the component and therefore its tangent at the origin. Thus $`\operatorname{Ad}\gamma`$ preserves $`\mathfrak h`$ and so does its finite logarithm $`\operatorname{ad}(\log\gamma)`$. By the finite Baker–Campbell–Hausdorff formula

```math
\log A-\log\gamma\in\mathfrak h,\qquad [\log A,\mathfrak h]\subset\mathfrak h.
```

The same holds for $`B`$. Only lattice rationality of $`\log\gamma`$ is used here.

Step 6 [uses 5]. Define the rational vector space over the reals

```math
W=\{w\in\bigoplus\mathfrak g_i:(m_iw_i)_i,(n_iw_i)_i\in\mathfrak h\}.
```

In lattice rational coordinates write $`z=z^0+\sum_j\theta_j z^j`$ for rational vectors and $`1,\theta_j`$ rationally independent. Every $`z^j`$ for $`j>0`$ has added coordinates zero, and lies in $`W`$ by Step 5 and rationality. For $`w\in W`$, both $`(m_i[z_i,w_i])_i`$ and $`(n_i[z_i,w_i])_i`$ belong to $`W`$, by applying the two adjoint actions in Step 5.

Step 7 [uses 6]. The projection of $`W`$ onto each horizontal space $`V_i=\mathfrak g_i/[\mathfrak g_i,\mathfrak g_i]`$ is full. Indeed its image $`E_i`$ is rational and stable under $`D_i`$ because $`\operatorname{ad}z_i`$ induces $`D_i`$ and $`(m_i,n_i)\ne0`$. If $`E_i`$ were proper then $`E_i+D_i V_i`$ would be proper by nilpotence. A nonzero rational functional killing that sum, extended by zero on the suspension coordinate, is a Lie character. Clear denominators to make it integral on the lattice. Its value on $`z_i`$ is rational by Step 6, so a further multiple gives a nonconstant continuous invariant character on the marginal component for $`T_i^d`$. This is impossible. $`T_i`$ is ergodic on its full marginal by primitivity and ergodicity of $`\lambda`$. A continuous $`T_i^d`$-invariant function (extend by zero on other components) has constant multiset of values along $`d`$ successive iterates by ergodicity and full support. It is therefore constant on each connected component.

Step 8 [uses 2,6–7]. Write $`\mathcal M`$ for averaging along a fixed nonprincipal limiting mean of two-sided Følner sets in $`H`$. It is positive and invariant under both translations. Such sets exist directly in exponential coordinates adapted to the lower central series. Take side radii $`R^j`$ at depth $`j`$. Fixed left or right translates change that coordinate by $`O(R^{j-1})`$ by the bracket filtration, and Haar is Lebesgue in these coordinates. On continuous functions of the joined quotient this mean is Haar by left invariance. Write $`h_i`$ for the projection of $`h\in H`$. We claim that for any $`\epsilon>0`$ we may choose a rational $`w\in W`$ with $`\exp w_i\in\Gamma_i`$, then all sufficiently large primes $`p`$, so that

```math
\mathcal M\left|\frac1p\sum_{t=0}^{p-1} f_i(h_i\exp(t w_i/p)\Gamma_i)-b_i\right|^2<\epsilon
  \quad\text{for every }i. \tag{3}
```

Working on the covering group is essential, as right multiplication need not act on the compact quotient.

Step 9 [uses 8]. Approximate each $`f_i`$ uniformly by a finite sum of components as follows. Expand along the compact central torus from the last nonzero lower central group $`G_{i,s}`$ by Fejér approximation. Recurse on the trivial character component, which descends to the quotient by that group. The lower central algebras are rational by the rational bracket structure. The result consists of constants, horizontal characters and vertical character functions on quotients of steps $`s\ge2`$. A vertical character function $`F`$ obeys $`F(zx)=e(\xi(\log z))F(x)`$ for central $`z\in G_{i,s}`$, with nonzero integral functional $`\xi`$ there and $`e(u)=\exp(2\pi i u)`$.

Step 10 [uses 7,9]. Choose $`w\in W`$ avoiding the zero of each nontrivial horizontal character differential in this finite list. For each listed vertical character, in its corresponding quotient choose $`\gamma\in\Gamma_i\cap G_{i,s-1}`$ with $`\xi([\log\gamma,\cdot])`$ nonzero. This is possible since these brackets span the last layer and the lattice logarithms span the penultimate layer. Their values depend only on the horizontal argument. Avoid the zero of each such functional on $`w_i`$ too. All are proper conditions by Step 7. Use rational coordinates and multiply by a common integer so that $`\exp w_i\in\Gamma_i`$ for all $`i`$, using Leibman §1.5. The resulting finitely many character values are nonzero integers (for the vertical case take the group commutator in the quotient).

Step 11 [uses 8–10]. Each nonconstant listed term has zero Haar mean. A horizontal term averages to zero on the $`p`$ points as soon as $`p`$ exceeds its absolute character value. For a vertical term the off-diagonal correlations in the square of its average vanish. Indeed right invariance and surjectivity in Step 2 reduce such a correlation to the mean of

```math
F(h_i)\overline{F(h_i\exp(l w_i/p))},\qquad 0<|l|<p.
```

Right translation of $`h_i`$ by the chosen lattice $`\gamma`$ fixes the first value. Commuting $`\gamma`$ past the exponential in the second introduces a central phase $`e(l\,\xi([\log\gamma,w_i])/p)\ne1`$, after which the right lattice factor drops out. The mean must vanish. The diagonal contributes $`O_F(1/p)`$. Finite approximation and the triangle inequality give (3).

Step 12 [uses 1,8,11]. Take $`\epsilon`$ small enough in (3) that the indicator of any deviation above $`\tau/(2k)`$ has total mean below $`1/2`$, summing over $`i`$. This uses only the pointwise square inequality, so a finitely additive mean suffices. Apply LEM_PRIME_PENCILS (2) to the $`k`$ words on this good event, using $`p`$ above every nonzero determinant. The argument $`t=L_i(r,s)`$ may be used without reducing modulo $`p`$ by right lattice periodicity. For each $`(r,s)`$ the displacement $`(\exp(L_i(r,s)w_i/p))_i`$ belongs to $`H`$ by Step 6. Thus right invariance followed by left invariance gives the original joined integral on this component, bounded below by $`c(k,\tau/2)/2`$. Letting $`\epsilon`$ tend to zero gives the full stated bound. This is uniform over components.

Step 13 [checks]. The oracle nilcharacters checks 405 wrapped progressions, 2,241 addition identities, 1,215 central commutations and 810 nonzero character permutations in the integral Heisenberg model.
