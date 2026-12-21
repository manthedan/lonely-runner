# Lifting the group centers

[Main results and proof index](README.md)

Use the [selected family](classes.md#2-finding-the-scale) and set $`n=N/m`$. Thus $`n=N^{1-o(1)}`$. Aggregate by groups, keeping the center equations from the individual edges. Put $`\nu(I)=m_I/N`$ in each role. Divide the weights by $`N^2`$ for this chapter. A fixed pair of groups has weight at most the product of its two masses, and at $`I_2,I_3`$ a fixed adjusted slope costs at most $`e^{-T}`$ times that product. Each group has mass between $`e^{-6J}/n`$ and $`e^{6J}/n`$.

## 1. An initial progression

Repeatedly discard groups of current degree below $`\delta\nu(I)`$ for $`\delta=B^{-9}`$. At most $`3\delta`$ weight is lost, leaving at least $`B^{-8}`$. Denote the three centers for an edge by $`u,v,w`$ in this chapter. The equation has the form

```math
u=\alpha v+\gamma w,\qquad H(\alpha),H(\gamma)\le e^J.
```

Some fixed $`\alpha,\gamma`$ occur on at least $`n^2\exp(-O(J))`$ distinct pairs $`u,v`$. Indeed there are only $`\exp(O(J))`$ choices, and each pair costs at most $`e^{12J}/n^2`$. The sums $`u-\alpha v`$ here take at most $`ne^{6J}`$ values. Clearing all denominators and using the [graph argument](../short-span/dilate.md#7-a-large-dilate), we get a set $`A`$ of participating first centers of size $`n\exp(-O(J))`$ with $`|A+A|\le \exp(O(J))|A|`$.

As in [the progression step](../local-coordinates/lifting.md#2-the-first-represented-set), apply [Sanders, Theorem 1.1](https://arxiv.org/pdf/1011.0107#page=1) in the integers after clearing denominators and undo the scaling. This gives a proper symmetric progression $`P\subset 2A-2A`$ of rank $`O(J^6)`$ with $`|P|\ge |A|\exp(-O(J^6\log J))`$. Since $`|A-P|\le|3A-2A|\le |A|\exp(O(J))`$ by Plünnecke–Ruzsa, some translate captures at least $`n\exp(-T^8)`$ centers. Append the translation as an extra generator of half-length one. This represents first centers of total mass at least $`\exp(-T^9)`$ by a signed box of rank $`\le T^8`$, volume $`\le n\exp(T^2)`$.

## 2. Growing the represented set

Use the same representation cost as in [the lifting argument](../local-coordinates/lifting.md#2-the-first-represented-set), using rational generators. For clarity, a vector with common denominator $`q`$ and numerators $`v_i`$ in a box of half-lengths $`M_i`$ has cost $`\max(q,\max_i |v_i|/M_i)`$. Start at cost one. We can append single centers as new generators of half-length one.

Suppose first centers of mass $`s`$ have been represented. Stop when mass at least $`\delta/2`$ is represented in any role. On the edges from the represented first centers, consider pairs $`v,w`$ with two different slopes $`\alpha/\gamma`$. If the participating $`w`$ of such pairs have mass at least $`\delta/2`$, use Cramer's rule to represent them from two old representations and stop.

Otherwise ignore these $`w`$ this round, losing at most $`s\delta/2`$ by the $`u,w`$ pair bound. At least $`s\delta/2`$ weight from the represented set remains, with only one slope per $`v,w`$. By the fixed-slope bound, averaging over $`w`$, one choice of $`w`$ as new generator reaches $`v`$ of mass at least $`s\delta e^T/2`$. Use the equations to represent them. In the pruned family these have incident weight at least $`s\delta^2 e^T/2`$. By the $`u,w`$ pair bound a suitable $`w`$ now extends the first representations to mass at least $`s\delta^2 e^T/2`$. This more than doubles the mass. At most $`2\lceil T^9\rceil`$ rounds suffice.

Temporarily permute the roles so the represented set of mass at least $`\delta/2`$ is in the first. Write $`D(v)`$ for the normalized weight from it at $`v`$. The mass of $`w`$ meeting those edges at $`v`$ is at least $`D(v)/\nu(v)`$. Adding one suitable $`w`$ thus represents a set of $`v`$ on which the sum of $`D(v)`$ is at least

```math
\sum_v D(v)^2/\nu(v)\ge\delta^4/4.
```

Retain all edges counted by that sum on the reached $`v`$, and represent every participating third center using one such edge. The retained weight in the original normalization is at least $`N^2 B^{-40}`$. Make one choice per center in each role.

Each step using one old vector and one new generator multiplies cost by $`\exp(O(J))`$, by clearing the two scalar denominators. A two-equation solve with old vectors costs at most the square of the old bound times $`\exp(O(J))`$ by Cramer's rule. This and the final step combining two old vectors happen at most once each. Hence cost is at most $`\exp(T^{12})`$, dimension at most $`T^{10}`$, and box volume at most $`n\exp(T^{10})`$.

## 3. Enforcing all equations

Use [projection and integral coordinates](../local-coordinates/lifting.md#4-projection-and-integral-coordinates) with $`n`$ replacing $`N`$ in the volume bounds. The functional now has rational coefficients. The center equations have integral multipliers at most $`\exp(O(J))`$ after clearing the two scalar denominators, so their cleared kernel vectors still have norm below $`\exp(T^{13})`$. Consequently the same projection argument gives integer vectors $`X_I`$ and denominators $`Q_I\le\exp(T^{14})`$ assigned to the groups, with

```math
\begin{aligned}
  &u_I=f(X_I/Q_I),\quad \sum_i \rho_i X_{I_i}/Q_{I_i}=0,\\
  &|(X_I)_j|\le L_j,\quad 1\le r\le T^{10},\quad
    \prod_{j=1}^r(2L_j+1)\le n\exp(T^{30}),
\end{aligned}
```

for one linear functional $`f`$ and common sides $`L_j`$, longest first. Since each group mass is at most $`e^{6J}/n`$, the pair bound requires at least $`n e^{-6J}B^{-40}`$ centers per role. Counting all rational vectors forces $`L_1\ge\exp(T^{100})`$ as before.

Finally assign to each actual participating speed $`x_i`$ the nonzero vector

```math
V_i=\frac{d_i X_{I_i}}{b_i Q_{I_i}},
  \qquad x_i=f(V_i).
```

Then $`\sum_i a_i V_i=0`$ on all retained triples. In particular the estimates for [vector identities](congruences.md#2-vector-identities) apply.
