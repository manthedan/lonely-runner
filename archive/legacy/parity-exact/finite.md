# Passing from countably many columns to finitely many

[Main results and proof index](README.md)

Let $`\Gamma`$ be a lattice of rank three in $`V=\Gamma\otimes_{\mathbb Z}\mathbb R`$ and let $`\chi:\Gamma\to C_2`$ be a nonzero character. Suppose a finite or countable family of nonzero columns $`v_i`$ generates $`\Gamma`$. Give column $`i`$ mark $`\chi(v_i)`$ and capacity $`\lambda_i>0`$. Write

```math
Z=\sum_i[0,\lambda_i]v_i,\qquad S=\Gamma\cap\operatorname{int} Z,
  \qquad \lambda(U)=\sum_{v_i\in U}\lambda_i.
```

Assume

```math
\sum_i\lambda_i=4,\qquad R=\sum_i\lambda_i\|v_i\|<\infty,\qquad
\sum_{\chi(v_i)=0}\lambda_i<2.
```

Suppose $`\lambda(L)<1`$ on every line through zero and $`\lambda(P)<3`$ on every plane through zero. Assume there is no nontrivial finite nonnegative dependence among the columns.

A **supported even hit** uses real counts $`0\le t_i<\lambda_i`$ with finite nonempty support $`J=\{i:t_i>0\}`$ and satisfies

```math
b=\sum_{i\in J}t_i v_i\in\ker\chi,\qquad
b\in\langle v_i:i\in J\rangle_{\mathbb Z}.
```

The second condition allows arbitrary integral coefficients. Their total mark is automatically zero by the first condition.

**Proposition.** If there is no supported even hit, one can keep finitely many of the original columns and assign them positive real capacities so that all the assumptions and the absence of supported even hits persist. The generated lattice and character, total capacity, even mass, first absolute moment $`R`$ and set $`S`$ are unchanged. More generally, for any prescribed finite collection of translates of $`\Gamma`$, one can preserve exactly their intersections with both $`Z`$ and $`\operatorname{int} Z`$. In particular any collinearity of $`S`$ persists.

## 1. Finite tests for membership

For a subfamily $`I`$ let $`V_I`$ be its real span and $`Z_I=\sum_{i\in I}[0,\lambda_i]v_i`$. The sums are compact by absolute convergence and diagonal extraction. The finite subsums are dense in $`Z_I`$. For a linear form $`f`$ on $`V_I`$ its support value is

```math
h_I(f)=\max_{x\in Z_I} f(x)=\sum_{i\in I}\lambda_i\max(0,f(v_i)).
```

Any point in the interior of $`Z_I`$ relative to $`V_I`$ is interior there to some finite subsum. Indeed take a small simplex about the point inside $`Z_I`$ and approximate its vertices by points of finite sums. A sufficiently close approximation still contains the point strictly inside the simplex, and the union of the finitely many indices suffices. The point then has a representation on those indices with every count strictly between zero and its upper bound. To see this, dilate the point slightly away from the center of the finite sum while staying inside it, represent the dilated point, and contract the counts toward the midpoints of their intervals.

Include the ordinary lattice among the prescribed translates. It suffices to test their finitely many points of norm at most $`R`$, since we will preserve $`R`$. For each interior point retain the corresponding finite subsum with all its capacities fixed. For each point $`x`$ outside the interior, choose a nonzero form $`f`$ with $`h(f)=\max_{z\in Z} f(z)\le f(x)`$, using strict separation if $`x\notin Z`$. Require that this support value be preserved. Among the tested points this excludes new interior members and keeps every original exterior point outside the closed sum.

For each tested boundary point choose one representation $`x=\sum_i\lambda_i\theta_i v_i`$ with $`0\le\theta_i\le1`$. Preserve this vector sum with the same coefficients $`\theta_i`$ when changing the capacities. This keeps $`x`$ in the closed sum as well. Each requirement here is a finite list of equalities of the form $`\sum_i\lambda_i A_i=\text{constant}`$ with $`\|A_i\|=O(1+\|v_i\|)`$.

## 2. Preventing new supported hits

Zero is already excluded by the assumption on finite nonnegative dependences, which passes to subfamilies. For each nonzero $`b\in\ker\chi`$ of norm at most $`R`$, let $`I`$ be the union of the supports of **all finite nonnegative real representations** of $`b`$ on the original columns, ignoring upper bounds. If $`I`$ is empty, or $`b\notin\langle v_i:i\in I\rangle_{\mathbb Z}`$, a supported hit of $`b`$ is impossible on any subfamily regardless of capacities.

Otherwise $`b`$ has no finite nonnegative representation with every count strictly below capacity. Indeed fix an integral representation of $`b`$ supported on a finite $`J\subseteq I`$. For each $`j\in J`$ choose a finite nonnegative real representation of $`b`$ positive at $`j`$. Average these finitely many representations. Mixing a sufficiently small positive proportion of this average into a representation with upper slack would preserve that slack on its finite enlarged support and put every index of $`J`$ in the positive support. This would give a supported even hit.

By Section 1, $`b`$ is therefore outside the relative interior of $`Z_I`$ in $`V_I`$. Take a nonzero form $`f`$ on $`V_I`$ with

```math
h_I(f)\le f(b).
```

In fact $`f(b)>0`$. Otherwise $`0\le h_I(f)\le f(b)\le0`$, so $`f(v_i)\le0`$ throughout $`I`$. Every $`i\in I`$ occurs positively in a nonnegative representation of $`b`$, and $`f(b)=0`$ forces $`f(v_i)=0`$. This contradicts nonvanishing on $`V_I`$.

Require that $`h_I(f)`$ be preserved, using the statistic $`\max(0,f(v_i))`$ on $`I`$ and zero elsewhere. Every candidate representation of $`b`$ on the retained columns still uses only indices of $`I`$. Since $`f(b)>0`$, some used column has positive $`f`$ value. Upper slack there forces $`f(b)`$ strictly below the new support value on $`I`$, contradicting the preserved inequality. There are only finitely many $`b`$ to test.

## 3. Realizing the tests

The line and plane inequalities have a uniform positive gap. Indeed on each of the two compact Grassmannians the mass function is upper semicontinuous. For each fixed column the containment condition is closed, and the finite mass sums converge uniformly by summability. Choose an initial finite set of indices whose omitted mass is smaller than both gaps. Enlarge this set to contain the indices required in Section 1 and a finite generating set for $`\Gamma`$. The latter exists by expressing a lattice basis in terms of the original generators. Keep these capacities fixed. Reallocating the tail mass among its original indices can increase the mass of any subspace by at most that tail mass.

Combine all the statistics from Sections 1 and 2 with $`1`$, $`\|v_i\|`$ and the even-mark indicator in one finite-dimensional vector $`A_i`$. We need only replace the weighted sum on the remaining indices by a finite one there with the same statistics. If the tail is nonempty, normalize its masses to probabilities. The mean of the $`A_i`$ belongs to their convex hull. Indeed it belongs to the closed convex hull by integrability. A proper supporting hyperplane there through the mean, taken inside the affine span, would have to contain every positive-probability atom, which is impossible. Thus the mean is in the relative interior of that closed hull. Approximate the vertices of a small surrounding simplex by points of the convex hull to obtain membership in the convex hull itself. The assertion is immediate in affine dimension zero.

Use a finite convex representation of the mean, multiply its coefficients by the original tail mass and discard zero coefficients. This preserves all required statistics. The preceding sections give the proposition. $`\square`$

One may also keep precisely the same planes of mass at least two, with their exact masses and the lattices generated by the columns on each. Choose the initial finite set with omitted mass below $`1/2`$. A plane containing no two independent columns of that set has mass below $`1+1/2`$ even after reallocation. For the finitely many planes spanned by pairs from the set, include their membership indicators among the statistics and fix a finite generating subfamily for the columns on each plane before reallocating the tail.

## 4. Preserving collinearity in all monochromatic fibers

For models from [the exact reduction](../parity-fibers/compact.md) satisfying the strict line bound above, one can additionally arrange that **every monochromatic fiber of the new body is collinear**. A fiber consists of the interior points in one lattice translate. It is monochromatic if all their differences lie in $`\ker\chi`$. We use the [common-plane lemma and the alternating argument](../parity-fibers/parallel.md).

Take the main and exceptional positions there and fix an ordinary interior site $`s\in S`$. Such a site exists by strict covering and is odd by lifting. For a subset $`T`$ of exceptional positions, call a main subset a completion if together with $`T`$ it gives a nonempty projected zero. A pair of completions at the same $`T`$ with integer main sums $`V_p,V'_p`$ gives a bounded lattice difference

```math
(V_p-V'_p)/p\in\Gamma.
```

Let $`D`$ be the real span of all such lattice differences occurring infinitely often along the sequence, allowing $`T`$ and both completions to vary with $`p`$. Then $`s\in D`$. Otherwise there is an integral form $`\ell`$ vanishing on $`D`$ with $`\ell(s)\ne0`$, since $`D`$ is spanned by lattice vectors. Only finitely many difference values are possible by boundedness. Hence for all sufficiently large primes and every $`T`$ the value $`\ell(V_p)`$ is constant over its completions. For the empty $`T`$ the common value is $`p\ell(s)`$ by the exact lifting of $`s`$. These are precisely the hypotheses for the contradiction by alternating separately at each $`T`$.

Choose at most three recurring differences spanning $`D`$. For each, pass along a sequence of occurrences to limits of the two normalized main sums and of the corresponding shift modulo $`\Gamma`$. By the lifting argument, the resulting translate has a nonempty monochromatic interior fiber, and the two limits lie in the closed sum with the same color as that fiber. Their difference is the chosen lattice vector.

Apply the proposition preserving these finitely many translates. If any monochromatic fiber of the new sum contained three noncollinear points, the common-plane lemma would give a linear plane $`W`$ with $`\chi=0`$ on $`W\cap\Gamma`$. For each preserved translate compare each of the two closed points to one interior point of the fiber. Both differences lie in $`W`$, so their difference lies there too. Thus $`D\subseteq W`$, impossible since $`s`$ is odd. This uses only finitely many prescribed translates in the reduction.
