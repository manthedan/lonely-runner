# The range of high row degree

[Normalization](normalize.md#4-order-of-limits) · [Lift](systems.md) · [Four steps](candidates.md)

## 1. Paired edges at full count

Take one sequence satisfying (5) with $`t\le .05`$. Use the pairs $`\Omega`$ in the order $`r,q`$, at bins $`y,b`$ respectively. We will use only selected edges. In this chapter retain all of $`\Omega`$ as first chosen, before any coarse-bin restriction. For fixed $`y,q`$ let $`d_{yq}`$ count these pairs. Then

```math
\sum_{y,q}d_{yq}^2\gtrsim R P^3
```

by Cauchy–Schwarz since $`\sum d_{yq}\gtrsim RP^2`$. Each pair shares its $`y,q,r`$ with $`\lesssim\lambda`$ others. Thus ordered tuples of two pairs at the same $`y,q`$ with distinct labels $`r_1,r_2`$ also number $`\gtrsim RP^3`$.

Use each such tuple as a [lifted edge](systems.md#1-the-vertices) in its system $`r_1,r_2`$, labeled by $`q`$. The number of left vertices in a system is

```math
\lesssim R\lambda^2=K
```

by the multiplicity at an original bin and fixed label. There are $`\lesssim P^2`$ systems. The total right vertex count is $`\lesssim R P^{2+\zeta}`$ for $`\zeta=\beta-2t`$. Indeed each pair of projected items $`(r_i,b_i)`$ at a common coarse bin contributes at most one such right vertex per bin. There is such a bin since $`r_i b_i`$ agrees with $`q y\bmod1`$ to within $`\lesssim P/Y`$ for both $`i`$. Use the index given by the coarse bin of $`q y`$ if necessary.

By [centered projection](../dense-completion/completion.md#1-a-centered-estimate),

```math
\sum_z A_z^2\lesssim RP^2(1+RP/Y)
  \lesssim R P^{2+\zeta}.
```

Here one can square the individual projection bound, sum the constant term over $`\lesssim Y/P`$ bins at each $`r`$, and use Cauchy–Schwarz over $`r`$.

Retain a common dyadic scale $`P^{d+o(1)}`$ of edge count per system, keeping $`\gtrsim RP^3`$ edges in all. Further select common dyadic scales of left and right degrees in those systems with the same total lower bound. Within each system discard edges outside the chosen bands. Keep only systems retaining $`\gtrsim P^d`$ edges, possible with a sufficiently small common subpower threshold. If the degree scales are $`P^j,P^\rho`$, the vertex counts imply

```math
j\ge1-2t,\qquad \rho\ge1-\zeta. \tag{17}
```

We can retain $`\gtrsim P^d`$ edges in each such system with all positive degrees $`\asymp_*P^j`$ on the left and $`\asymp_*P^\rho`$ on the right. Indeed the number of vertices in each band is at most the initial number of edges in that system divided by the lower end of the band. Iteratively remove vertices with too few remaining edges, taking the thresholds small enough up to subpowers.

All assertions below made for one system hold uniformly in the retained systems at subpower precision. Equivalently take a system with worst loss at each instance, and apply the argument to that sequence.

## 2. One graph in both roles

In [Candidates](candidates.md) take $`A=U`$ equal to the retained graph in the system, with

```math
s=r=d-j\le k,\qquad l=j,\qquad \theta=\rho.
```

Here $`r`$ refers to the endpoint count exponent of that chapter. The right multiplicity at one label is $`\lesssim\lambda`$, saving a power by (17). We have (13) and

```math
j+\rho\ge 2-\beta,\qquad
g=2(j+\rho)-s\ge 4-2\beta-k>0.
```

Since $`T=P^{k+3-\beta+o(1)}`$, $`P^4/T`$ saves a power and the exponent of $`P^6/T`$ is $`3+\beta-k<g`$. By (11),

```math
W\lesssim P^{k+2\beta},\qquad
W^2/T\lesssim P^{k-3+5\beta}
  \lesssim P^{1.27}.
```

Thus $`2\omega=.54<\rho`$ with $`\gamma=1.27`$ in (16). By [Candidates §4](candidates.md#4-corresponding-right-values) we can assign one rational value per lifted vertex, with (8) and (9) on $`\gtrsim P^d`$ edges. Prune low degrees again to have the same two exponents at all vertices in use.

Together these assignments apply to $`\gtrsim RP^3`$ tuples. Each gives the two original assignments in (10). We show that the edge with label $`q`$ in each original row suffices to identify its assigned value, with no knowledge of the paired row or either system label.

## 3. Class sizes at the second bins

Fix a retained lifted right vertex. In position $`i`$ all its incident edges project to a common class at $`b_i`$ with value $`b_i^\circ`$, by [Systems §2](systems.md#2-returning-assignments-to-the-rows). A fixed projected edge gives only subpower many of these edges. Indeed it fixes $`q,x_i`$ and hence $`y`$. Then $`x_{3-i}`$ is fixed up to subpowers by $`r_{3-i},q`$ at $`y,b_{3-i}`$. Thus the class has size $`\gtrsim P^\rho\ge P^{.749}`$ up to subpowers. Call classes of size at least $`P^{.74}`$ large.

At any original bin there are $`\lesssim P^{.26+t}`$ large classes. In fact for their number $`J`$ and total size $`S`$ the intersection bound gives

```math
J P^{.74}\le S,\qquad S^2\lesssim P^{1+t}(S+J^2)
```

and $`1+t<1.48`$. The number of original edges in multiple large classes is at most $`\lesssim R P^{.52+2t}`$. Each occurs as the $`q`$ edge of $`\lesssim P^2`$ tuples in either position. Choose $`r_i`$ among $`\lesssim\ell`$ labels there. This fixes $`y`$, giving $`\lesssim P\lambda`$ choices for the other edge at $`y`$. Discarding all tuples using such ambiguous edges therefore costs $`o(RP^3)`$.

Each retained original edge $`(x_i,q,b_i)`$ now has just one $`b_i^\circ`$, hence one $`x_i^\circ`$ by (10). Remove vertices of low degree in the lifted systems on the left so that every such vertex still in use has $`\gtrsim P^j`$ incident edges. The total left vertex bound from the degree bands permits this retaining $`\gtrsim RP^3`$ tuples.

Indeed before the ambiguity cut the total was comparable up to subpowers to the number of selected systems times $`P^d`$, and the cut lost a negligible part of that count.

At each original row only $`\lesssim P^t`$ values $`x_i^\circ`$ can now occur in either position. Each is supported on $`\gtrsim P^j`$ different labels $`q`$ there by taking one lifted left vertex providing it, using (10) and the subpower multiplicity at fixed label. Distinct values use disjoint labels there and
$`\ell/P^j\lesssim P^t`$ by (17). Remove tuples where either $`r_i`$ divides the denominator of one of the values at the row $`x_i`$. At each such row this excludes $`\lesssim P^t`$ primes by polynomial height. Each choice accounts for $`\lesssim P^2`$ tuples by choosing $`q`$ at that row and then the other edge at $`y`$. The cost is

```math
\lesssim K P^{2+t}=o(RP^3)
```

since $`3t<1`$.

## 4. At the original common bin

For either pair of $`\Omega`$ in a remaining tuple the value

```math
f=r_i x_i^\circ-K_i
```

is fixed by the pair itself and puts its first edge in the class (2) at $`y`$. Here $`K_i`$ is the branch at $`r_i`$ from [Systems §1](systems.md#1-the-vertices). Both values agree by (10), and their heights are well within $`P^{1000}`$.

When $`t>0`$, at any one pair with its assigned value $`f`$ the choices of the other pair number less than $`P^{1-\xi}`$ by (3) at $`y,q,f`$. There are $`\lesssim RP^2`$ pairs, contradicting the lower bound for tuples.

When $`t=0`$, there are $`\gtrsim KP^2`$ pairs occurring in these tuples whose value $`f`$ gives a class of size $`\gtrsim P`$ at $`y`$. Indeed for any pair its partner count is bounded by this class size, itself $`\lesssim P`$. Take a sufficiently small subpower threshold and use the tuple count. There are $`\lesssim1`$ such classes per bin by the same Cauchy–Schwarz estimate as in §3. After forgetting $`q`$ we have $`\gtrsim KP`$ original edges $`(x_i,r_i,y)`$ with assignments

```math
r_i x_i^\circ=f+K_i,\qquad f\equiv-K_i\bmod r_i.
```

Each vertex has subpower many possible values. Keep one such assigned pair per edge, then at each row one most frequent row value and finally at each bin one most frequent bin value. We retain $`\gtrsim KP`$ edges. [Prime Paths Finish §2](../prime-paths/finish.md#2-a-path-count-without-initial-closeness) now applies with these polynomial height assignments, which satisfy its (25) and bin class condition. It contradicts (1). This completes the high-degree case.

For the remaining case we use [both kinds of lifted edge](mixed.md).
