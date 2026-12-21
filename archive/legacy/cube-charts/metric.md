# Uniform pair heights on dense sublists

[Main results and proof index](README.md)

Use the polynomial-height field $`E`$, smooth projective models, their labels, and the three pair systems $`T`$ of [the pair factor argument](pair.md). Retain throughout a family of $`N^{3-o(1)}`$ original edges. We may start with any retained subfamily of that exponent, pruning modes to have minimum degree $`N^{2-o(1)}`$. The word *internal* below means given by finite choices along the ultrafilter, such as one finite subset per $`N`$. The labels of an internal list, as points over $`E`$, mean all sequences of choices from that list.

For a projective point $`P`$ over $`E`$ write

```math
h(P)=\lim_{\mathcal U}\log_N H(P_N)
```

where $`H`$ is the maximum absolute coordinate of a primitive integral representative. This is a well-defined real number since $`P`$ has polynomial height. All sequences of labels have bounded heights in the fixed embeddings.

**Claim.** We can restrict the three lists, keeping full edge exponent, so that each pair system, say $`T_{XY}`$, has a number $`\eta_{XY}`$ with

```math
\log_N H(p_{xy})=\eta_{XY}+o(1)
```

in the following strong sense. For every fixed $`\tau>0`$ the exceptional pairs with deviation greater than $`\tau`$ are at most $`N^{2-\delta}`$ for some fixed $`\delta>0`$ along the ultrafilter, even among **all** pairs. Here $`p_{xy}`$ is the projective image by the indicated system. The common generating sections of a pair bundle need not be restrictions of ordinary bihomogeneous polynomials.

## 1. Regularizing polynomial evaluations

For each fixed degree, on each list use the integral vector of all monomials of that degree in primitive projective coordinates. Impose the maximal determinant and lattice-index regularity of [the lattice argument, §1](extension.md#1-making-the-full-tensors-integral). Namely, any $`N^{1-o(1)}`$ labels span the full rational space of the rows, their maximal determinant in that space is within a factor $`N^{o(1)}`$ of the full maximum, and the lattice they generate has index $`N^{o(1)}`$ in the full lattice.

For a fixed degree on the three lists, first minimize the sum of the three span dimensions, then minimize the sum of the limiting normalized logarithms of the three determinant maxima in lattice coordinates. Both are monotone under restriction when compared in this order. Use only restrictions retaining $`N^{3-o(1)}`$ edges, and prune the degree afterward. A violation on a full-exponent single-mode subset would improve the selected values by minimum degree. Impose this simultaneously at every fixed degree by successively taking nested restrictions and then a slow diagonal restriction. Every fixed earlier regularity persists under any further restriction of the same exponent. For clarity, for a countable list of conditions attained with errors $`1/j`$ on a member of the ultrafilter for each initial segment of length $`j`$, take nested such members and impose the longest valid initial segment of length at most $`N`$. For a minimum computed as an ultralimit this gives attainment using candidates approaching the infimum. For nested restrictions this gives a list contained in each earlier one along the ultrafilter.

Two consequences apply to a fixed list of integral multihomogeneous polynomials $`P`$ in two modes, with polynomial-height coefficients allowed to vary along the sequence.

* If their global maximum absolute value on the product is $`L>0`$, then $`\max_i |P_i(x,y)|\ge L N^{-o(1)}`$ outside power-saving exceptions, in the sense of the claim. Indeed an upper bound on any full-exponent subfamily propagates to the entire product with a subpower loss, by spanning first along full-exponent fibers and then in the other mode, using Cramer's rule and determinant comparison.
* If all their values on a full-exponent family of pairs are divisible by an integer $`D>0`$, then their values at **every** pair are divisible by $`D`$ after multiplication by a common integer $`N^{o(1)}`$. Indeed on each full-exponent fiber extend by its lattice index, pigeonhole a common index and then extend in the other mode. The fiber size bounds may be uniform by choosing a sufficiently slowly shrinking exponent loss. The regularity estimates are uniform on such fibers, since otherwise one could select violating fibers along the sequence.

In particular normalize the vector of polynomials by dividing all evaluations by their global gcd. For any fixed sequence of integers $`0<B\le N^{O(1)}`$, we have

```math
\gcd(B,\gcd_i P_i(x,y))=N^{o(1)} \tag{1}
```

for the normalized evaluations outside power-saving exceptions. Indeed a large gcd on a full-exponent subfamily could be made common there by the divisor bound on $`B`$. The second consequence, applied before normalization with the global gcd included in $`D`$, would force it to be subpower.

## 2. Changing the generating sections

For any projective variety over $`E`$, two systems of global sections generating the same line bundle have heights differing by $`O(1)`$ on **all** its $`E`$-points. To verify this bound, denote the systems by $`f,g`$. The combined system $`[f:g]`$ has closed projective image disjoint from both coordinate subspaces $`f=0`$ and $`g=0`$. By the homogeneous Nullstellensatz, on this image fixed powers of each coordinate of $`g`$ are homogeneous combinations of the $`f_i`$ with polynomial coefficients of the complementary degree, and conversely. At any point represent the combined projective coordinates by a single vector. At the archimedean place the logarithm to base $`N`$ of the ratio of the two maximum norms is bounded uniformly in the point by the heights and number of coefficients in the identities. At finite places the absolute difference between the two minimum valuations is bounded by $`v_p(B)`$ for a fixed sequence of nonzero positive integers $`B\le N^{O(1)}`$ obtained by clearing the coefficients. Indeed use a coordinate of maximal local magnitude in the larger of the two blocks. The identities bound it by the maximum local magnitude in the other block times the local coefficient bound. Combining these estimates gives the asserted $`O(1)`$ bound.

On the two-mode label lists there is a stronger conclusion. The height difference is constant outside power-saving exceptions, in the sense of the claim. Indeed use polynomial representatives for the combined system, possibly with a common rational multiplier, by clearing denominators on a dense open. The excluded loci cost a power saving by [pair §1](pair.md#1-choosing-the-geometric-setting). The same two local estimates hold simultaneously on the remaining labels, since the identities have fixed coefficients over $`E`$. We may normalize both blocks by their separate global gcds. This introduces fixed scalar changes, still with polynomial-height coefficients and the local bounds for an enlarged fixed $`B`$. By the first consequence of Section 1, the normalized archimedean log ratio is constant up to vanishing errors outside power-saving exceptions. By (1) the sum of the absolute finite-place differences, weighted by $`\log_N p`$, tends to zero there. In fact

```math
|v_p(\gcd f)-v_p(\gcd g)|\le
  \min(v_p(B),v_p(\gcd f))+\min(v_p(B),v_p(\gcd g)).
```

This proves the conclusion.

Heights of tensor products of generating lists add exactly by the Segre formula. Pulling back a list composes its height with the map. Consequently integer linear combinations of heights of generating lists for isomorphic tensor products agree up to a constant outside power-saving exceptions, after moving negative terms to the opposite side.

## 3. A Hilbert pairing

For a pair bundle $`\mathcal M`$ on $`X\times Y`$ the product formula for Picard groups gives

```math
\mathcal M \simeq \mathcal M_X\boxtimes\mathcal M_Y
\otimes (\phi,\psi)^*\mathcal P,
```

where $`\phi:X\to A^\vee,\ \psi:Y\to A`$ map to dual abelian varieties and $`\mathcal P`$ is the normalized Poincaré bundle. See [Colliot-Thélène and Skorobogatov, equation (4.25) and its construction](https://www.imo.universite-paris-saclay.fr/~jean-louis.colliot-thelene/BGgroup_book.pdf#page=123). With $`E`$-rational origins the splitting is defined over $`E`$, since the homomorphism in that formula is fixed by Galois and the Albanese maps are based at the chosen origins.

On $`B=A^\vee\times A`$ choose a symmetric very ample exterior bundle $`\mathcal J`$, and take $`m`$ sufficiently large that $`\mathcal H=\mathcal P\otimes\mathcal J^m`$ is very ample. It is symmetric as well. Indeed the theorem of the cube gives separate additivity of $`\mathcal P`$ by applying it to the pullback under addition of two copies of one factor, divided by the two individual pullbacks. The restrictions to the three zero faces are trivial by normalization. Negating both factors therefore preserves $`\mathcal P`$.

Fix projective coordinates for $`\mathcal H`$ and write $`h_{\mathcal H}`$ for their height. We record the canonical height construction directly over $`E`$. The theorem of the cube gives

```math
(+)^*\mathcal H\otimes(-)^*\mathcal H
  \simeq \operatorname{pr}_1^*\mathcal H^2\otimes \operatorname{pr}_2^*\mathcal H^2
  \quad\text{on }B\times B,
```

with addition and subtraction on the left. Indeed apply the three-face decomposition to $`\mathcal H(P+Q+R)`$ and set $`R=-Q`$, using symmetry. On the diagonal this gives $`[2]^*\mathcal H\simeq\mathcal H^4`$. The first assertion of Section 2 shows $`h_{\mathcal H}(2P)=4h_{\mathcal H}(P)+O(1)`$ uniformly on $`B(E)`$. Thus

```math
\widehat h(P)=\lim_{j\to\infty}4^{-j}h_{\mathcal H}(2^jP)
```

exists with approximation error $`O(4^{-j})`$ uniformly. Likewise applying the two-point identity at $`2^jP,2^jQ`$ gives the parallelogram identity for the limit. The nonnegative function $`\widehat h`$ is a squared Hilbert seminorm. Indeed its polarization is biadditive by the parallelogram identity, positive semidefinite on rational spans by nonnegativity, and hence gives a real inner product after scalar extension and division by the null space. Use its Hilbert completion.

Put $`v_x`$ for the Hilbert image of $`(\phi(x),0)`$ and $`v_y`$ for the image of $`(0,\psi(y))`$. Their norms are bounded uniformly on all label sequences. For example a morphism from a fixed projective variety over $`E`$ is given on finitely many affine opens by polynomial tuples of bounded height and degree, giving a bound in terms of the input heights. Equivalently, choosing points with unbounded output heights from the lists would contradict this estimate.

By the stronger assertion of Section 2, for each fixed $`j`$ the difference

```math
4^{-j} h_{\mathcal H}(2^j(\phi(x),\psi(y)))-
  h_{\mathcal H}(\phi(x),\psi(y))
```

is constant outside power-saving exceptions. This means the corresponding statement about finite normalized heights before taking the ultralimit. We use the assertion for fixed maps and $`j`$, so it requires no uniformity as $`j`$ increases. By the decomposition of $`\mathcal M`$, its generating height on the pair list differs from $`h_{\mathcal H}(\phi(x),\psi(y))`$ by a sum of single-label heights with signs and a constant, again outside power-saving exceptions. For nongenerated single-mode bundles, tensor with sufficiently high very ample powers and subtract their generating heights. Restricting to individual labels as needed, make the finitely many single-label terms constant by dyadic pigeonholing on the retained edge family. These bounded real terms are normalized logarithms of polynomial heights. Include the squared norms $`\|v_x\|^2,\|v_y\|^2`$ as well by taking countably many successive thinnings for all fixed $`j`$ in their displayed finite-height approximations, then a slow diagonal restriction. Thus these norms are constant on all sequences of the retained labels.

It remains to show that the inner products $`\langle v_x,v_y\rangle`$ do not vary on full-exponent subfamilies, after a further thinning. Indeed the canonical height of the sum is

```math
\|v_x\|^2+\|v_y\|^2+2\langle v_x,v_y\rangle.
```

## 4. A restriction by enclosing balls

For one list and its bounded Hilbert vectors over $`E`$, minimize the radius of their smallest enclosing ball by internal restrictions of the label list to size $`N^{1-o(1)}`$. Such a restriction preserves the edge exponent after the minimum degree pruning. Prune the other lists again as needed. The infimum of the radii is attained. We detail why internal restrictions suffice even though the Hilbert space is external.

For a bounded subset of a Hilbert space the squared radius equals

```math
\sup_{n\ge1}\ \sup_{v_1,\ldots,v_n}
  \left(\frac1n\sum_i\|v_i\|^2-\left\|\frac1n\sum_i v_i\right\|^2\right). \tag{2}
```

The right side is bounded by the squared radius by subtracting any center. For the reverse, let the supremum be $`s`$ and take empirical distributions with variances tending to $`s`$. The variance of their equal mixture exceeds the average variance by a quarter of the squared distance between their means. Thus the means converge to a center $`c`$. Mixing such a distribution with a point mass at any vector $`v`$ in the set in rational proportions $`1-\lambda,\lambda`$ gives in the limit

```math
(1-\lambda)s+\lambda(1-\lambda)\|c-v\|^2\le s.
```

Let $`\lambda\downarrow0`$ to get the reverse inequality.

For any fixed $`n`$, the expression in (2) is a sum of pairwise squared distances divided by $`2n^2`$. Each distance is uniformly approximated on $`E`$-points by the $`j`$th canonical height approximant for the difference, with error $`O(4^{-j})`$. Each such approximant comes from internal finite functions on the lists by evaluating the corresponding fixed morphism. It is enough to use finitely many open charts for evaluation, or any fixed convention on invalid records away from the ultrafilter. For each fixed $`n,j`$, taking the supremum on an internal list commutes with taking the ultralimit of these finite functions, by choosing maximizing tuples. Thus (2) is a countable supremum of limits of internal maxima up to known vanishing errors. Taking a sequence of candidate lists with radii tending to the infimum, impose the corresponding upper bounds with those errors for increasingly long finite sets of $`n,j`$, together with the size bound, by the diagonal argument of Section 1. This gives an internal list attaining the infimum.

Write $`c_X`$ for the resulting center. On every full-exponent internal sublist the center is the same, since the radius cannot drop and uniqueness follows by the midpoint identity. In particular $`c_X`$ is a limit of finite averages from any such sublist, by the proof of (2). Proceed successively on the other modes and for each of the finitely many pair systems, pruning before each step. Later full-exponent restrictions preserve this conclusion for all earlier choices.

We now show that a full-exponent internal family of pairs cannot have

```math
\langle v_x,v_y\rangle\ge \langle c_X,c_Y\rangle+\tau
```

on all its sequences, for any fixed $`\tau>0`$. Restrict $`y`$ to the full-exponent list with $`N^{1-o(1)}`$ neighbors in this family, choosing a common lower bound. For each such $`y`$ over $`E`$ the internal list of its neighbors has center $`c_X`$ even after this restriction. Taking finite averages of those $`v_x`$ approaching $`c_X`$ gives $`\langle c_X,v_y\rangle\ge\langle c_X,c_Y\rangle+\tau`$. Averaging in $`y`$ now contradicts the center assertion for $`Y`$. The reverse deviation is excluded identically.

To conclude, suppose two internal full-exponent families have separated limiting values for the normalized height of the pair system, uniform within each family. In Section 3 choose $`j`$ sufficiently large relative to this separation. Remove the power-saving exceptions of the fixed height comparisons at a sufficiently small fixed tolerance. Outside them, the pair height and twice the displayed inner product differ up to arbitrarily small fixed errors by a common constant on all sequences through the two families. One family must have a prohibited deviation, a contradiction. One limiting height is always attained on an internal full-exponent family by pigeonholing into dyadic bins. Any failure of the claim would yield a second separated such family. This proves the uniformity assertion.
