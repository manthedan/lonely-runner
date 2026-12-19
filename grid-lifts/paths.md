# Paths of affine permutations

This chapter uses a finite graph on points of the circle. The graph actions keep track of all lifts of a point under multiplication by a modulus $`d`$. The rank count takes place in the projective coordinates of these actions modulo $`d`$.

## 1. Setup and conclusion

Let $`N`$ tend to infinity. Write $`\lesssim`$ and $`\gtrsim`$ for bounds up to factors $`N^{o(1)}`$. Fix $`0<\delta<.1`$ and $`0<p<\delta/100`$. Suppose

```math
N^\delta\le H\le N^{1-\delta},\qquad
d=H N^{o(1)},\qquad P=N^{p+o(1)},\qquad
N^{c_0}\le R\lesssim P
```

with a fixed $`c_0>0`$, and $`d`$ an integer. Constants in $`P`$ may be chosen so that multipliers in this chapter lie in $`[P,2P]`$. Let $`X,Y`$ be sets of points of $`[0,1)`$ with

```math
\#X\lesssim H,\quad \#Y\lesssim H R^2/P^2,\qquad
\operatorname{sep}(X)\gtrsim 1/N,\quad
\operatorname{sep}(Y)\gtrsim P/N.
```

Use circle distances for separation. Each edge from $`x`$ to $`y`$ has a prime $`\pi\in[P,2P]`$ coprime to $`d`$ and an integer $`l`$ with

```math
|\pi x-y-l|\lesssim P/N. \tag{1}
```

Allow at most one edge for each $`x,y,\pi`$. The integer $`l`$ is unique for large $`N`$. Assume the degrees at $`X`$ and $`Y`$ are $`\lesssim R`$ and $`\lesssim P^2/R`$, respectively. At $`Y`$ require also degree $`\lesssim P/R`$ for each fixed prime.

For an edge $`e=(x,\pi,y)`$ use the affine permutation $`\sigma_e(j)=\pi j+l`$ of $`\mathbb Z/d`$. Let $`b_x,c_y`$ be vectors in $`L^2(\mathbb Z/d)`$ of norm at most one, with additive Fourier support on unit frequencies only. Write

```math
w_e=\langle b_x,c_y\circ\sigma_e\rangle.
```

**Proposition.** Suppose $`\sum_e |w_e|\gtrsim H R`$. Then $`R=P N^{o(1)}`$. Furthermore, there exist lists of rational numbers at the vertices, each of subpower size, with the following properties. At $`x`$ and $`y`$ the assignments $`r`$ with reduced denominator $`q`$ satisfy

```math
U_x(r)=\max(1,N|x-r|),\qquad
U_y(r)=\max(1,N|y-r|/P),\qquad
\sum_{q\ {\mathrm{distinct}}}q\max_{v,r:\operatorname{den}(r)=q} U_v(r)
  \lesssim H. \tag{2}
```

An edge matches two assignments if $`r_y=\pi r_x-l`$ and they have the same reduced denominator. All but $`o(\sum_e |w_e|)`$ of the absolute weight is on matching edges. Edges with more than one match have total weight at most $`H N^{o(1)}`$.

We can require error $`o(HR/L)`$ for any specified $`L=N^{o(1)}`$, including when $`\sum_e |w_e|<HR/L`$ after taking $`R=P N^{o(1)}`$ as hypothesis instead. The lists are allowed to depend on $`L`$ and the graph.

## 2. A large family of paths

Choose an integer $`j`$ with

```math
1-\delta/4< jp <1-\delta/8,\qquad M=P^j.
```

All paths considered below alternate between the two sides and use $`2j`$ edges, starting at $`X`$ and ending at $`X`$. Write their primes in order as

```math
\pi_1,\rho_1,\ldots,\pi_j,\rho_j,
  \qquad m=\prod_i \pi_i,\quad n=\prod_i\rho_i.
```

We call a path simple in primes when these $`2j`$ primes are pairwise distinct. There are $`\lesssim H M^2`$ paths. Those failing simplicity are negligible compared with $`H M^2`$ by a power. Indeed in a forward move each prescribed prime has $`\lesssim1`$ choices by (1) and spacing, compared with the degree bound $`\lesssim R`$. In the reverse move the comparison is $`\lesssim P/R`$ with $`\lesssim P^2/R`$. Use the first repetition and the remaining degree bounds.

Define an operator from the $`Y`$ sums of the vector spaces to the $`X`$ sums by

```math
(A c)_x=\sum_{e=(x,\pi,y)}\zeta_e c_y\circ\sigma_e,
```

choosing phases so that the scalar pairing with $`b`$ is $`\sum_e|w_e|`$. All norms on the outside sums use counting measure. Thus

```math
\langle b,AA^* b\rangle\ge (\sum_e|w_e|)^2/\|c\|^2
\gtrsim H P^2.
```

By convexity on the spectrum and $`\|b\|^2\lesssim H`$,

```math
\langle b,(AA^*)^j b\rangle\gtrsim H M^2. \tag{3}
```

In a path from $`x`$ to $`z`$ the real maps $`x\mapsto\pi x-l`$ and their inverses compose to $`x\mapsto (m x-L_0)/n`$ for an integer $`L_0`$. Thus

```math
|m x-n z-L_0|\lesssim M/N,\qquad
\sigma(i)=(m i+L_0)/n\bmod d. \tag{4}
```

The error follows by summing (1) through the bounded number of steps, each pair of successive real dilations having bounded product. The absolute value of the path summand in (3) is $`|\langle b_x,b_z\circ\sigma\rangle|`$.

For fixed endpoints, every triple $`(m,n,L_0)`$ occurs with subpower multiplicity among paths simple in primes. Indeed there are boundedly many prime orderings. Fix one such ordering. Apply the exact real maps starting at $`x`$, without the errors. Each intermediate vertex on the $`X`$ side is within $`\lesssim1/N`$ of its exact value and each on the $`Y`$ side within $`\lesssim P/N`$. The exact intermediate values on $`X`$ at step $`i`$ lie in a translate of $`(1/\prod_{a\le i}\rho_a)\mathbb Z`$ determined by $`x`$ and its forward multipliers. Working backwards from the exact endpoint $`(m x-L_0)/n`$, the same values belong to a translate of $`(1/\prod_{a>i}\pi_a)\mathbb Z`$. Since the two products are coprime the intersection lies in one translate of $`\mathbb Z`$. There are boundedly many choices in a bounded interval. Given this choice on $`X`$, the next exact value on $`Y`$ lies in one translate of $`\mathbb Z`$ in a bounded interval as well. Now use vertex separation. All edge integers are determined by the adjacent vertices and the corresponding prime.

For any unit-frequency vectors of norm at most one we have

```math
\sum_{\lambda\in(\mathbb Z/d)^\times}
\sum_{\mu\bmod d}
|\langle b_x,b_z(\lambda\,\cdot+\mu)\rangle|^2\le d.
\tag{5}
```

Indeed in orthonormal additive Fourier coordinates the sum in $`\mu`$ gives
$`d\sum_k |\widehat b_z(k)|^2|\widehat b_x(\lambda k)|^2`$ by orthogonality. Each supported $`k`$ is a unit, so summing over $`\lambda`$ proves the bound.

Group paths by endpoints and affine map $`\sigma`$. In (3) paths with the same such data can be counted in absolute value. The paths in groups with multiplicity below a sufficiently small subpower times $`M^2/(H d)`$ have negligible total. In fact if the threshold is $`\eta M^2/(H d)`$ then by Cauchy, (5) and the total path count their absolute contribution is

```math
\lesssim (H M^2)^{1/2}
  \left(H^2 d\cdot\eta M^2/(H d)\right)^{1/2}.
```

Here and below a sufficiently small subpower can be chosen after the bounds in the estimate and (3). We thus keep $`\gtrsim H M^2`$ paths, simple in primes, each in a group having

```math
\gtrsim M^2/(H d) \tag{6}
```

distinct triples in (4).

## 3. Projective rank

At fixed endpoints and affine map $`\lambda i+\mu`$, (4) requires the two congruences

```math
m\equiv\lambda n,\qquad L_0\equiv\mu n\pmod d.
```

This is a lattice of index $`d^2`$. Its intersection with the box $`|m|,|n|\ll_j M`$, $`|m x-n z-L_0|\lesssim M/N`$ has at most $`\lesssim M^3/(N d^2)`$ points if these points span three dimensions. Here we use the parallelepiped volume bound as in [Sparse §3](../sparse-paths/paths.md#3-the-rank-and-the-length). This is too small for (6) since $`M\le N^{1-\delta/8+o(1)}`$ and $`d=H N^{o(1)}`$. Rank one gives at most one triple since $`m,n`$ are positive and coprime, while (6) grows by a power. The projections to $`(m,n)`$ also have rank two, since proportional positive primitive projections agree and determine $`L_0`$ by (4).

On each retained group there are therefore rational numbers $`r_0,r_j`$ satisfying

```math
m r_0-n r_j=L_0.
```

Put

```math
q=\operatorname{lcm}(\operatorname{den}(r_0),\operatorname{den}(r_j)),\qquad
U=\max(1,N|x-r_0|,N|z-r_j|).
```

The projected lattice with this rational equality has index $`q`$ before imposing the two congruences. Indeed the image of $`m r_0-n r_j`$ modulo one has order $`q`$.

Imposing the congruences increases this index by at least $`d`$. The integral lattice of triples in the rational plane reduces to exactly $`d^2`$ points modulo $`d`$, by a primitive integral equation for that plane or a unimodular change of coordinates. At most $`d`$ points remain under the two congruences. Since projection onto the first two coordinates is injective on the plane this proves the index bound.

The projected region is bounded by $`|m|,|n|\ll_j M`$ and
$`|m(x-r_0)-n(z-r_j)|\lesssim M/N`$. Its area is $`\lesssim M^2/U`$. The rank-two area bound gives at most $`\lesssim M^2/(U q d)`$ triples. By (6),

```math
q U\lesssim H. \tag{7}
```

For each path propagate $`r_0`$ exactly through its real maps, obtaining $`r_j`$ at the end. Denote the assignments at steps $`i`$ of the two sides by $`r_i`$ on $`X`$ and $`s_i`$ on $`Y`$, so the order is

```math
r_0,s_1,r_1,s_2,r_2,\ldots,s_j,r_j.
```

Their errors relative to the actual vertices are $`\lesssim U/N`$ and $`\lesssim P U/N`$, respectively, by (1). A forward prime either preserves the denominator or divides it out once. Call the latter a loss. A reverse prime either preserves the denominator or multiplies it by that prime. Call the latter a gain. All primes are distinct, so the initial denominator is $`q`$ divided by the product of the gains, the final denominator is $`q`$ divided by the product of the losses, and all intermediate denominators divide $`q`$. In particular every assignment satisfies $`q' U_v\lesssim H`$ with its own denominator $`q'`$ and its own offset as in (2).

## 4. Uniqueness before the last steps

Choose common dyadic bands for $`q,U`$ and common positions of all gains and losses on $`\gtrsim H M^2`$ paths. Write

```math
q=N^{t+o(1)},\qquad U=N^{u+o(1)},\qquad
g=p\cdot\#\{\text{gains}\}
```

after passing to a subsequence. Then $`t+u\le1-\delta`$ and $`0\le g\le t`$. Choose $`0\le k<j`$ with

```math
k p>2t+u-1-g,\qquad (j-k)p>g. \tag{8}
```

Indeed $`jp-(2t+u-1)>7\delta/4`$, $`jp-g>3\delta/4`$ and $`p<\delta/100`$.

On this selection the path prefix through $`r_k`$ uniquely determines the rational assignment $`r_0`$. To check this, suppose two assignments at the same start with the same prefix are possible. Write them as $`a/b`$ and $`a'/b'`$ reduced. Both denominators have size $`N^{t-g+o(1)}`$. Thus

```math
|a b'-a'b|\lesssim N^{2(t-g)+u-1}. \tag{9}
```

A reverse prime of the prefix carrying no gain divides neither the initial nor the $`k`$-th denominator for either assignment. Indeed it cannot divide the denominator at the reverse step before the division, since that would force a gain, and no other operation uses this prime.

By (4) on the prefix with exact rational inputs and outputs, every such prime divides $`a b'-a'b`$. Their product is at least $`N^{k p-g+o(1)}`$. This exceeds (9) by a power by (8), proving the uniqueness. All later assignments are determined successively by the actual edges.

By (8) there is a step $`i>k`$ where the reverse prime gives no gain. Once $`s_i`$ is known, this reverse move has only $`\lesssim P`$ choices. For a fixed prime $`\rho`$, writing $`s_i=a/b`$ reduced, no gain requires $`\rho\nmid b`$ and

```math
a+b l\equiv0\bmod \rho.
```

The edge integer $`l`$ lies in an interval of length $`\rho+O(1)`$, and at each such $`l`$ the number of possible next vertices is $`\lesssim1`$ by (1) and spacing. This proves the choice bound. Comparing with the ordinary reverse degree $`\lesssim P^2/R`$ in the path count $`\gtrsim H M^2`$ proves

```math
R\gtrsim P.
```

In particular $`R=P N^{o(1)}`$, as claimed.

## 5. A short list at a vertex

Call a rational $`s`$ admissible at $`y`$ if $`q' U_y(s)\lesssim H`$ for $`q'=\operatorname{den}(s)`$, with the subpower allowance large enough to cover the preceding path construction. Call it frequent if at least $`P N^{-o(1)}`$ incident edges admit an inverse move from $`s`$ with no gain. The latter subpower threshold is taken sufficiently small below.

There are only subpower many frequent assignments at each $`y`$. Indeed two distinct rational assignments $`a/b,a'/b'`$ can both use the same inverse edge without gain only if its prime divides $`a b'-a'b`$. The latter is nonzero and polynomially bounded. For a fixed prime there are $`\lesssim1`$ available edges by the degree bounds using $`R\gtrsim P`$. Consequently any two of the edge sets have subpower intersection. If there are $`J`$ frequent assignments, Cauchy on the degrees of these sets over the $`\lesssim P`$ incident edges gives

```math
(J P)^2\lesssim P(J P+J^2).
```

It follows that $`J\lesssim1`$.

On the paths of §4 the assignment $`s_i`$ for the chosen no-gain move can be taken frequent. Indeed by prefix uniqueness it is known before choosing that move. Paths with a nonfrequent assignment use at most the frequency threshold there in place of the degree bound $`\lesssim P`$. Taking the threshold sufficiently small in subpowers makes those paths negligible compared with $`\gtrsim H M^2`$.

We spell out the use of the frequent assignment as a starting point. One may count paths in both directions from the $`Y`$ vertex carrying it. There are $`\lesssim H`$ choices of this vertex, $`\lesssim1`$ choices of the assignment there, and $`\lesssim P`$ choices at each further edge. Thus any forbidden choice costing a fixed power compared with $`P`$ is negligible. All assignments are propagated deterministically from this starting choice. In either direction a forward step $`X\to Y`$ dividing out its prime has only subpower choices, since the prime must divide the known denominator at its start. This excludes all later forward losses and all earlier reverse gains. It also excludes a gain at the pivot step by the prescribed pattern. A forward loss at that step is already excluded since $`i>k`$ and prefix uniqueness determined $`r_{i-1}`$ before the choice.

The same counting from that starting point gives frequency, with a **second smaller threshold**, at every later $`s_h`$ whose reverse step has no gain and every earlier $`s_h`$ whose forward step has no loss. Indeed the assignments are known before those inverse moves in the respective directions. One takes the second threshold sufficiently small to absorb the cost of the first list. The same intersection proof bounds these enlarged lists by subpowers. Using any of these frequent vertices as pivot in turn shows that no forward loss is possible after it and no reverse gain before it.

Therefore the losses form an initial block of forward moves and the gains a terminal block of reverse moves, with all other moves preserving denominators. The product of the loss primes times the product of the gain primes divides $`q`$, since all primes are distinct. The middle block where both moves preserve the denominator has length at least

```math
j-t/p>3\delta/(4p)> 2.
```

Every $`Y`$ assignment in this middle block is frequent at the second threshold.

At $`x`$ list all assignments $`r`$ with $`q' U_x(r)\lesssim H`$ that send at least $`P N^{-o(1)}`$ forward edges to a second-list assignment at $`Y`$ with the same denominator. Use a third sufficiently small threshold. These lists have subpower size too. Indeed for a fixed edge and target assignment there is just one preimage, and all target lists are subpower. For an $`X`$ vertex strictly inside the middle block, the preceding frequent $`Y`$ assignment and edge determine the $`X`$ assignment before the next move. Thus we may require the $`X`$ assignment to be listed, by the same counting in which the third threshold absorbs the cost of the second lists. We have obtained a matching edge on a family of $`\gtrsim H M^2`$ paths.

## 6. Keeping the matching edges

We detail the quantifiers in the preceding selections. Start with the original graph. Given a prescribed subpower $`L\ge1`$, include $`L`$, $`\log N`$, every subpower loss in the hypotheses in both directions and the fixed-order divisor bounds for the polynomially bounded integers above in one $`B=N^{o(1)}`$. To make the discarded absolute weight $`o(HR/L)`$ it suffices to force a matching edge in every subgraph with sum of absolute weights at least $`H R/(L\log N)`$. Use the original vectors and restrict the edges to the subgraph.

The path count (3) on any such subgraph has a lower bound $`H M^2 B^{-O_j(1)}`$, by the displayed Cauchy and convexity estimates. All path upper bounds, the multiplicity within a triple and the loss factors in (4) are bounded by fixed powers of $`B`$ times the stated powers of the basic parameters. Choose $`\eta=B^{-C_1}`$ in §2 for a fixed sufficiently large $`C_1`$. The lower bound (6) and hence (7) now also have losses bounded by fixed powers of $`B`$. Choose the allowance in §5 larger than all these bounds. Choices of bands and patterns have at most a fixed power of $`B`$ cost. The choice of $`k`$ in §4 is uniform in the sense that for any sequence of such subgraphs the argument applies after passage to a subsequence of exponents.

Once $`R\gtrsim P`$ is known, enlarge $`B`$ if necessary to bound $`P/R`$ too. Then the first threshold of §5 can be $`P B^{-C_2}`$, with $`C_2`$ sufficiently large after $`C_1`$. The size bound for the first lists is a fixed power of $`B`$ by the intersection inequality. Choose the second and third thresholds $`P B^{-C_3}`$ and $`P B^{-C_4}`$ successively smaller, each absorbing the preceding list size bounds. All these choices are uniform over the edge restrictions.

The lists defined with the original graph and these thresholds contain those for every restriction, by monotonicity. If the subgraph of all nonmatching edges had the stated lower bound on some subsequence, §§2–5 applied to that subgraph would yield a matching edge, a contradiction. This proves the absolute-weight assertion before the sum in (2) is imposed. Also, any edge with two matches uses two distinct target assignments at $`Y`$ and the inverse moves have no gain for both. By the intersection bound in §5 there are $`\lesssim H`$ such edges.

## 7. The sum over denominators

Form a new graph of matched assignments, with each vertex now a vertex-assignment pair and each edge required to match. The number of vertices is $`\lesssim H`$ and the degrees are $`\lesssim P`$. There is at most one preimage at a given edge for each target assignment and at most one image for each source. Prune vertices of degree less than $`P`$ times a sufficiently small subpower, removing all incident edges. This costs $`o(HR/L)`$ edges since the total number of vertices is $`\lesssim H`$ and $`R\gtrsim P`$. Keep only the assignments left by the pruning.

Every remaining edge preserves the denominator $`q`$ exactly. At either end the offset $`U_v`$ in (2) is at most a subpower times the other, by (1) and the affine relation. For each denominator in the surviving lists, take an $`X`$ vertex-assignment pair with offset $`U`$ at least a subpower times the maximum for that denominator. There are $`\gtrsim M^2`$ paths simple in primes from this start in the matched graph, by the lower degree after pruning and subpower upper bound for any fixed prime at a vertex. For a fixed terminal pair carrying the same denominator we claim that at most

```math
\lesssim M^2/(q U) \tag{10}
```

of these paths end there.

Indeed writing $`a/q`$ and $`b/q`$ for the two endpoint assignments, we have

```math
m a\equiv n b\bmod q,\qquad
|m(x-a/q)-n(z-b/q)|\lesssim M/N.
```

For each $`n\ll M`$ this puts $`m`$ in just one residue class modulo $`q`$ in an interval of length $`\lesssim M/U`$. For $`U=1`$ use the whole multiplier range. Since $`q U\lesssim H`$ and $`M`$ exceeds $`H`$ by a power, this gives $`\lesssim M/(q U)`$ choices per $`n`$. The two endpoint assignments determine $`L_0`$ for each $`m,n`$, so the subpower multiplicity of §2 proves (10), including the subpower possible lists along the path.

There are consequently $`\gtrsim q U`$ vertex-assignment pairs for this denominator. Summing over denominators gives (2), proving the proposition.
