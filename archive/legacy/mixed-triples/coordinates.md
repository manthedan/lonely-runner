# Rational coordinates using two pair bounds

[Main results and proof index](README.md)

Start with the [selected family](classes.md#2-finding-the-scale). We retain weight at least $`N^2B^{-40}`$ in the original normalization. We use a single linear functional, with a common set of coordinates and at most one extra coordinate per group. This extra coordinate allows us to handle many completions on the uncapped pair.

Set $`n=N/m=N^{1-o(1)}`$ and give each group mass $`\nu(I)=m_I/N`$, between $`e^{-6J}/n`$ and $`e^{6J}/n`$. Divide weights by $`N^2`$ throughout the construction. Their sum is at least $`B^{-7}`$. Aggregate by groups, keeping the center equations attached to the individual edges. A pair of groups at capped positions has weight at most the product of its masses. Each group alone has incident weight at most its mass.

Temporarily use $`u,v,w`$ for the group centers in an order chosen as follows. Put the index attaining the maximum in [the definition of $`L`$](classes.md#1-relative-weights-at-a-pair-of-groups) at $`u`$. Choose $`w`$ from the other two positions so that $`u,w`$ is capped. Thus the equations have the form

```math
u=\alpha v+\gamma w,\qquad H(\alpha), H(\gamma)\le e^J,
```

and at each fixed $`v,w`$ the weight of any one slope $`\alpha/\gamma`$ is at most $`e^{-T}\nu(v)\nu(w)`$. We write the masses using center names since the centers within each position are distinct.

## 1. Representing a set of positive mass

Put $`\delta=B^{-9}`$. Repeatedly discard a group of current incident weight below $`\delta`$ times its mass. The loss is at most $`3\delta`$, leaving weight at least $`B^{-8}`$. Use this pruned family in the following growth argument.

Apply the [initial progression construction](../rescaled-triples/coordinates.md#1-an-initial-progression) to $`u,w`$. Indeed some fixed $`\alpha,\gamma`$ occur on at least $`n^2\exp(-O(J))`$ such pairs, since there are only $`\exp(O(J))`$ choices and each pair costs at most $`e^{12J}/n^2`$. The sums $`u-\gamma w`$ take at most $`ne^{6J}`$ values. Thus that construction gives a set of centers $`u`$ of mass at least $`\exp(-T^9)`$ represented in a signed box with rational generators, integral half-lengths $`M_i\ge1`$, dimension at most $`T^8`$ and volume $`\prod_i(2M_i+1)\le n\exp(T^2)`$. The construction uses no bound on the other pairs.

Representations are rational linear combinations of the generators, initially integral. Measure the cost of such a representation with common positive denominator $`q`$ and numerators $`v_i`$ by

```math
\max(q,\max_i |v_i|/M_i).
```

The initial cost is one. Individual centers can be appended as generators of half-length one, padding the old representations by zero.

Repeat the following until some role has represented mass at least $`\delta/2`$. Let $`s`$ be the current represented mass at $`u`$. On the edges from these represented $`u`$, consider pairs $`v,w`$ with at least two different slopes. If the $`w`$ occurring in such pairs have mass at least $`\delta/2`$, represent them by solving the two equations at each such pair using two old representations, and stop. The different slopes give a nonsingular matrix.

Otherwise ignore these $`w`$ for this round only, losing at most $`s\delta/2`$ by the cap at $`u,w`$. At least $`s\delta/2`$ weight remains from the represented $`u`$. Each remaining $`v,w`$ uses only one slope. Its weight bound and averaging with masses $`\nu(w)`$ give a choice of $`w`$ reaching $`v`$ of mass at least $`s\delta e^T/2`$. Add that $`w`$ as a generator and represent these $`v`$. Their incident weight in the pruned family is at least $`s\delta^2 e^T/2`$. The cap at $`u,w`$ now gives a choice of $`w`$ reaching $`u`$ of mass at least $`s\delta^2 e^T/2`$. Add this $`w`$ as a generator and represent these $`u`$. Thus the represented mass at $`u`$ more than doubles.

At most $`2\lceil T^9\rceil`$ rounds suffice. An extension using one old representation and one new generator multiplies the cost bound by $`\exp(O(J))`$ by clearing the scalar denominators. The simultaneous solve occurs at most once, at most squaring the old bound and multiplying by $`\exp(O(J))`$ by Cramer's rule. The cost therefore remains at most $`\exp(T^{11})`$.

## 2. Completing the representations

Rename the roles $`u,v,w`$ so that represented $`u`$ have mass at least $`\delta/2`$. All ratios of the three coefficients in each center equation still have height at most $`e^J`$. The edges from these represented $`u`$ have weight at least $`\delta^2/2`$.

If $`v,w`$ is capped, let $`D(v)`$ be the weight of these edges at $`v`$. The mass of $`w`$ meeting them at $`v`$ is at least $`D(v)/\nu(v)`$. Thus some $`w`$ as new generator represents a set of $`v`$ with sum of $`D(v)`$ at least

```math
\sum_v D(v)^2/\nu(v)\ge\delta^4/4.
```

Retain the edges counted by this sum on the reached $`v`$, and represent each participating third center from one such edge. Choose one representation per center per role. This costs at most $`\exp(T^{12})`$, by at most squaring the previous bound and multiplying by $`\exp(O(J))`$.

Suppose now that $`v,w`$ is the uncapped pair. In particular both $`u,v`$ and $`u,w`$ are capped. Make a bipartite graph on $`v,w`$ with the weights of the edges from the represented $`u`$. Each graph edge has weight at most $`\exp(O(J))/n^2`$. Indeed there are $`\exp(O(J))`$ choices of the two coefficients in $`u=\alpha v+\gamma w`$, each determining $`u`$, and a fixed $`u,v`$ costs at most $`e^{12J}/n^2`$.

Repeatedly remove any vertex whose weight here is less than $`\delta^2/16`$ times its mass. This costs at most $`\delta^2/8`$. Now each vertex has at least $`n\exp(-O(J))`$ distinct neighbors, since its mass is at least $`e^{-6J}/n`$. Choose a maximal set of vertices at pairwise graph distance at least three, allowing infinite distances. Its size $`s_0`$ is at most $`\exp(O(J))`$ by the disjoint neighborhoods and the bound $`2ne^{6J}`$ on the total number of vertices. Every vertex is within distance two of the set.

We can assign all vertices to members of this set at distance at most $`T^{3/2}`$, keeping at least half the weight on edges assigned to the same member at both ends. To see this, take a uniform random order of the set and a uniform integral radius $`j`$ from $`3`$ through $`\lfloor T^{3/2}\rfloor`$. Assign each vertex to the first member within distance $`j`$. For a fixed edge let $`n_i`$ count the members within distance $`i`$ of at least one endpoint. The first of the $`n_j`$ members works for both endpoints if it is among the $`n_{j-1}`$. The probability of separation at radius $`j`$ is therefore bounded by

```math
1-n_{j-1}/n_j\le\log n_j-\log n_{j-1}.
```

Since $`n_2\ge1`$, averaging costs $`O((\log s_0)/T^{3/2})=o(1)`$. Fix a successful assignment and keep all triples corresponding to the graph edges with common assignment.

In each assignment class use its chosen member as a new formal generator. Represent each assigned $`v,w`$ by following a path of length at most $`T^{3/2}`$ from that member, with an old represented $`u`$ at every step. Paths can leave the class, since the temporary expressions along a path are used only for the destination. Use half-length one for the new generator. Each step costs at most $`\exp(O(J))`$ times the product of the preceding cost and the old cost bound $`\exp(O(T^9J))`$ from §1. Thus the path cost is at most $`\exp(O(T^{21/2}J))`$.

Substitute these representations into each retained equation in the class. If the coefficient of the new generator is nonzero in any such equation, solve that equation for the generator in terms of the old ones, substituting the result throughout the class. This uses a bounded number of additions and scalar operations with common denominators, so the same bound $`\exp(O(T^{21/2}J))`$ still holds. Otherwise keep the new generator as a free coordinate. Every retained equation now has zero coefficient on each free coordinate.

## 3. Integral coordinates and the collection of boxes

In both cases the retained weight is at least $`B^{-40}`$. There are at most $`T^{10}-2`$ old generators, of box volume at most $`n\exp(T^{10})`$. The cost of every expression is at most $`\exp(T^{12})`$, since $`T^{21/2}J=T^{11.6}`$. Each expression uses at most one additional free generator.

Apply [projection and integral coordinates](../local-coordinates/lifting.md#4-projection-and-integral-coordinates) on the old generators alone, replacing $`N`$ by $`n`$ in the volume bounds. The old functional has rational coefficients. Clearing the three denominators and the two scalar denominators of a retained equation gives an old kernel vector of norm at most

```math
3T^5\exp\big(3T^{12}+O(J)\big)<\exp(T^{13}),
```

since the free coordinates have canceled. Thus all these equations become vector identities. The inverse covolume bound $`n\exp(T^{24})`$ there and the construction using successive minima give common integer sides with volume at most $`n\exp(T^{26})`$. Indeed each half-length is at most $`2\exp(T^{13})/\lambda_i`$ for the corresponding successive minimum $`\lambda_i\le1`$, with $`\prod_i\lambda_i\ge\det\Gamma`$ for the projected lattice $`\Gamma`$.

Append the free axes with half-length $`\lceil\exp(T^{13})\rceil`$, keeping the original denominators from the rational expressions. Use the projected functional on the common coordinates and the value of each free generator on its own axis. In this way we have one linear functional $`f`$ and, at each participating group, a nonzero integral vector $`X_I`$ with positive denominator $`Q_I\le\exp(T^{14})`$, satisfying

```math
u_I=f(X_I/Q_I),\qquad
\sum_i \rho_i X_{I_i}/Q_{I_i}=0.
```

We can divide each vector and its denominator by their common gcd.

Take the common box and its extensions by one free axis at a time, padding all absent coordinates by zero. There are at most $`1+\exp(O(J))\le\exp(T^2)`$ boxes with total volume at most $`n\exp(T^{30})`$. Any pair of boxes uses at most $`T^{10}`$ axes in its union. Label the longest common axis first. Its half-length $`L_1`$ is at least $`\exp(T^{100})`$. Otherwise the boxes and denominators together allow at most

```math
\exp(T^2+T^{14})\big(3\exp(T^{100})\big)^{T^{10}}
```

rational vectors. But each group costs at most $`e^{6J}/n`$ weight, requiring $`ne^{-6J}B^{-40}`$ distinct group centers in each role. This is impossible since $`N\ge\exp(T^{1000})`$ and $`n=N^{1-o(1)}`$.

Finally assign each actual label in each position its rational vector

```math
V_i=\frac{d_i X_{I_i}}{b_i Q_{I_i}}.
```

Then $`x_i=f(V_i)`$ and $`\sum_i a_i V_i=0`$. The surviving family has original weight at least $`N^2 B^{-40}`$. The [vector congruence estimate](../rescaled-triples/congruences.md#2-vector-identities) applies at both capped pairs. All pair counts using the boxes can sum over the two chosen boxes and work on their union of axes.
