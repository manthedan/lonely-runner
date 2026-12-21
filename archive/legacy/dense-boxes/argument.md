# From almost coverage to a bounded equation

[Main results and proof index](README.md)

We prove [the theorem](README.md). First suppose $`p_N(V)\to0`$. In dimension two assume that $`o(N)`$ speeds have first coefficient zero, and remove them at cost $`o(1)`$ in uncovered probability by the union bound. We will find a fixed equation with a positive fraction of solutions on a subsequence. The uniform assertion follows in §5.

## 1. Projection of short kernel vectors

For $`d\ge3`$ we first reduce to a box of the type used in [the transverse estimate](transverse.md#1-setup-and-estimate). This reduction handles the possibility of many representations of a speed. Keep one representation per label throughout.

Use the scaled ambient lattice and its kernel

```math
\Gamma=\{b/L:b\in\mathbb Z^d\},\qquad
\Lambda_L=\{b/L:b\in\mathbb Z^d,\ n\cdot b=0\}.
```

The functional $`x\mapsto(nL)\cdot x`$ takes $`\Gamma`$ onto $`\mathbb Z`$. Let $`\lambda_1\le\cdots\le\lambda_{d-1}`$ be the Euclidean successive minima of $`\Lambda_L`$. Their product is comparable to $`H/K`$, by [the covolume computation](higher.md#1-the-lattice-of-levels) and Minkowski's second theorem.

We describe the projection for an initial segment of $`s`$ minima with $`\lambda_s=H^{o(1)}`$ or smaller and $`s\le d-2`$. Include $`s=0`$ as the identity. Take $`W`$ spanned by corresponding independent vectors and $`\Gamma_W=\Gamma\cap W=\Lambda_L\cap W`$. Write $`D=\det\Gamma_W`$ in its span, taking $`D=1`$ for $`s=0`$. Then

```math
D\asymp\prod_{i\le s}\lambda_i.
```

Indeed the minima in that subspace agree up to $`s`$. Project orthogonally to $`W^\perp`$. The image lattice has covolume $`(NKD)^{-1}`$ by extending a basis of the saturated sublattice $`\Gamma_W`$. The functional descends with unchanged norm and image. Let $`\mu_i`$ be the successive minima of the image lattice. They are all at most $`1/\min L_j`$ by the projected coordinate vectors.

Take a basis of the image lattice of lengths $`O_d(\mu_i)`$. To see its existence, choose a shortest vector, which is primitive, and project along it. The successive minima in the quotient are bounded above by $`\mu_2,\ldots,\mu_{d-s}`$ by projecting independent sets. Apply induction and lift the quotient basis with components along the first vector bounded by half its length. This gives a basis as asserted. Since the product of minima is comparable to the covolume, the map from coordinates in this basis weighted by the $`\mu_i`$ to the Euclidean subspace has norm and inverse norm bounded in terms of $`d`$ only. This follows from the determinant and the uniform upper bounds on the rescaled columns.

Consequently every projected label has integral coordinates in a box of half-lengths $`L'_i=\lceil C_d/\mu_i\rceil`$, with $`C_d`$ large enough for the original normalized box of radius $`\sqrt d`$. Its speed is the dot product with an integral primitive vector $`n'`$. In this model

```math
K'=\prod_i L'_i/N\asymp K D,\qquad
H'=\max_i |n'_i|L'_i/N\asymp H,\qquad
\min_i L'_i\gg_d\min_i L_i. \tag{1}
```

The height comparison uses the unchanged norm of the functional and the same bounded linear distortion. Different labels stay different. Take one representation per label throughout. Also $`K'\gg_d1`$ along any almost cover since $`|V|\ge(1-o(1))N/2`$.

The minimum kernel length in the new scaled coordinates is at least a constant times the shortest nonzero projection of $`\Lambda_L`$. If $`\lambda_s/\lambda_{s+1}\to0`$ this is $`\gg_d\lambda_{s+1}`$ for large indices. Indeed a lift of a projected vector can have its component in $`W`$ reduced to length $`O_d(\lambda_s)`$ by rounding in the original independent set. A lift of a nonzero projection is independent of that set.

Pass to a subsequence on which each $`\log\lambda_i/\log H`$ has an extended limit. Project out the initial segment with limits at most zero. At least one minimum remains, since $`\prod_i\lambda_i\asymp H/K`$ and $`K=H^{o(1)}`$. By (1) the new model has $`K'=H^{o(1)}`$, $`\min_i L'_i\ge (H')^{4-o(1)}`$ and scaled kernel minimum at least $`(H')^\sigma`$ for some fixed $`\sigma>0`$. For the lower bound on $`K'`$ use $`|V|\ge(1-o(1))N/2`$, a consequence of the union bound. If the new dimension is two, order its axes by increasing length and discard the labels with first coefficient zero. These number $`O(NK'/L'_1)=o(N)`$.

In every case write $`K,H,d,L`$ for the parameters in use from this point on. The old height and the new one are comparable. We can reduce the fixed exponent $`\delta`$ slightly to retain $`\log H\ge(\log N)^\delta`$. In particular all speeds have polynomial height in $`N`$, since the box contains a side of length at least $`H^{4-o(1)}`$ and $`NK=\prod L_j`$.

## 2. Choosing scores

Make the $`o(N)`$ preliminary label deletion in [the determinant estimate](transverse.md#2-divisors-and-exceptional-pairs). This leaves an almost cover. By (3) there, apart from $`O(N^2 H^{-\rho/2+o(1)})`$ pairs, the reduced heights satisfy

```math
H(v,w)=\max(v,w)/\gcd(v,w)\ge NH^{1-2\rho}. \tag{2}
```

Here $`\rho`$ is fixed on our subsequence. In the planar case take a further subsequence with $`I=H^{o(1)}`$ or $`I\ge H^\epsilon`$ for some fixed $`\epsilon>0`$, as in [the planar comparison](plane.md).

At each center retain just the hit interval from the least speed supplying that center. This interval contains all the others. Write $`\alpha_v`$ for the fraction of centers at which $`v`$ is retained. Keep only the labels with $`\alpha_v\ge d_0`$ for a sufficiently small fixed $`d_0>0`$ and recompute retention on this list $`U`$. Every remaining fraction is still at least $`d_0`$, and $`p_N(U)\le 2d_0+o(1)`$ by summing the lengths of the removed winning intervals.

Use [the capped score and two-displacement bound](../dense-equations/proof.md#1-retention-and-the-raw-surplus). Namely at time $`t`$ let $`X`$ count the retained hits, and score each ordered triple with three different centers by

```math
\begin{cases}
  \min(1,8/(X-2)), &\text{three retained hits},\\
  \min(1,2/(X-2)), &\text{one discarded and two retained hits},\\
  0,&\text{otherwise}.
\end{cases}
```

The integrated sum is at least

```math
(2|U|/N)^3+1/100-o(1). \tag{3}
```

Indeed the only pair sparsity used in that bound is $`o(N^2)`$ pairs of height $`\le C N`$ for each fixed $`C`$, supplied by (2). The [two shifts](../short-relations/moments.md#applying-the-shifts) apply since the retained mean is at least $`1-2d_0-o(1)`$. The loss in the two integer inequalities from vanishing totals is $`O(d_0)+o(1)`$. Fix $`d_0`$ small enough to pass from $`1/80`$ to (3).

Apply the [discarded numerator gcd truncation](../long-paths/reduction.md#1-a-score-with-small-pair-loads) at $`K_*=\lceil\exp((\log\log N)^3)\rceil`$. It costs $`o(1)`$ since the speeds are of polynomial height. All pair loads are now $`O(K_*)=H^{o(1)}`$. We may suppress all hits with a pair failing [any cut in (3) of the determinant estimate](transverse.md#2-divisors-and-exceptional-pairs) at cost $`o(1)`$ by the distinct-center pair probability bound. We keep the same list $`U`$. By [the transverse estimate](transverse.md#1-setup-and-estimate), the total score remaining after also suppressing transverse hits is at least $`1/100-o(1)`$.

## 3. Bounding the primitive relation

Every remaining hit has

```math
v=(v_1,v_2,v_3),\qquad
h=(v/\gcd(v_1,v_2,v_3))\times m,\qquad
\sum_\ell h_\ell b_\ell=0
```

where $`m`$ denotes the hit numerators. Since the centers are distinct all entries of $`h`$ are nonzero. The three coordinate vectors have rank exactly two by the determinant cuts. Thus for each participating ordered triple the vectors have one primitive relation $`a`$ up to sign. All its entries are nonzero, and

```math
a\cdot v=a\cdot m=0.
```

Choose one sign per ordered triple independently of time.

Put $`P=\max(K,\log H)`$. We show that $`\|a\|_\infty\le P^{30}=N^{o(1)}`$ outside $`o(1)`$ integrated score. It is important here to use only one pair with **constant** load in each of the four patterns. For three retained hits choose any one pair. In a mixed pattern choose the discarded and one fixed retained hit. Their pointwise completion loads in these patterns are at most eight.

At the distinguished pair, say $`v_1,v_2`$, strengthen the lower bound on the absolute normalized determinant of the first two scalar coordinates to $`P^{-8}`$, and require $`\gcd(v_1,v_2)\le P^{10}`$. These cuts affect $`o(N^2)`$ pairs. For the determinant apply the strip argument in [§2](transverse.md#2-divisors-and-exceptional-pairs) at width $`P^{-8}`$. It costs $`O_d((NK)^2 P^{-4})`$, since in the planar case the short coordinates are nonzero. For the gcd, sum squared counts of multiples from $`P^{10}`$ to $`H^3`$ using the bound $`O_d(NK/a)`$ at modulus $`a`$ in this range. Here the long sides exceed $`H^3`$, so completing the residues costs a bounded factor. Above $`H^3`$ use the trivial bound $`dNH/a`$, giving $`O_d(N^2/H)`$. Thus the two exclusions cost $`o(1)`$ score.

The integer $`s=|a_3|`$ divides both the **unscaled** minor of these two positions and the displacement $`v_1m_2-v_2m_1`$. Indeed the cross product of the two scalar coordinate columns of the three labels is a nonzero integral multiple of $`a`$, and so is $`v\times m`$. The displacement is nonzero and has magnitude at most $`2dH`$. Under the gcd cut the hit probability at this pair with displacement divisible by $`s`$ is

```math
O(P^{10}/(sN^2))
```

by counting nonzero multiples and their lifts as in [the displacement estimate](transverse.md#3-the-multiplier-cuts).

At each $`s\le 2dH`$, the number of possible pairs with minor divisible by $`s`$ is

```math
O_d((NK)^2\,\tau(s)/s). \tag{4}
```

In dimension two fix both short coordinates $`i_1,i_2\ne0`$. Among complete residues for the two long coordinates a fraction $`\gcd(i_1,i_2,s)/s`$ works. The mean of this gcd, summing over the box of nonzero short coordinates, is $`O(\tau(s))`$ by summing $`l`$ over divisors $`l\mid s`$ that divide both coordinates. Each such condition has proportion $`O(1/l^2)`$. In dimension at least three all sides are long and the complete-residue average of the gcd has the same bound, including zero residues. The other coordinates can be summed freely. This proves (4).

By the constant load at this pair the total score cost for $`s>P^{20}`$ is at most

```math
O_d\left(P^{12}\sum_{s>P^{20}}\frac{\tau(s)}{s^2}\right)
  =o(1)
```

by $`\sum_{s\le t}\tau(s)\ll t\log(2t)`$ and dyadic summation. The other two normalized minors have absolute value at most two. Taking ratios with the distinguished one now gives

```math
\|a\|_\infty\le2P^8 s\le P^{30}.
```

## 4. Recovering a bounded equation

The integrated score is still at least $`1/100-o(1)`$. All vector equations hold with the chosen label coordinates and every participating pair is independent. The lower bound (2) exceeds $`N\exp((\log N)^{\delta/2})`$ and also $`N`$ times the square root of the original height ratio, by comparability under projection. Apply [exact recovery on vector equations](vector-recovery.md#3-bounded-equations-in-hit-scores) using the recomputed fractions. We obtain a fixed primitive equation with nonzero coefficients and $`\gg N^2`$ solutions on a subsequence, all within the surviving triple family. In particular a pair of labels determines its completion.

If every nonzero kernel vector $`\nu`$ in the original box satisfies $`\|\nu/L\|_\infty>3\|a\|_\infty`$, this equation holds on the original coefficient vectors too. Indeed a lack of equality would give a nonzero kernel vector of scaled sup norm at most $`3\|a\|_\infty`$. Independence of participating pairs persists in the original vectors because projection and coordinate changes are linear.

## 5. Uniformity

If the finite theorem failed, take counterexamples with $`c=1/j`$, $`B=j`$ and $`N`$ increasing to infinity. Since $`|V|\ge(1-o(1))N/2`$ we have $`K\gg_d1`$, so $`K\le H^{1/j}`$ gives $`K=H^{o(1)}`$. The long sides are at least $`H^{4-o(1)}`$. We have $`p_N(V)\to0`$, and in dimension two the unshifted part has size less than $`N/j`$. The conclusion of §4 contradicts the failure of the bounded-equation alternative. The extra conclusion on original coefficient vectors holds whenever the gap in §4 is imposed. This proves the theorem.
