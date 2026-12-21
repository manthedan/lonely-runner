# Integral points over all extensions of bounded degree

[Main results and proof index](README.md)

## 1. Counting classes with prescribed values at infinity

Assume (F). Fix positive integers $`n,D,d,r`$, real $`B,\epsilon>0`$, and a number field $`K\subseteq\mathbb C`$ of degree at most $`d`$. Take a smooth projective geometrically integral curve $`C\subseteq\mathbb P^n_K`$ of degree $`k\le D`$ meeting the chart $`X_0\ne0`$. Write $`\Delta`$ for the **set** of geometric points at infinity, and $`U=C\setminus\Delta`$. This set $`\Delta`$ is finite and nonempty.

Take $`\Sigma`$ and its set $`S`$ of underlying rational primes as in [the common-field theorem](fields.md#1-uniform-image-bound), so $`\prod_{p\in S}p\le H^B`$ or $`|S|\le B\log H`$. For $`1\le s\le r`$ consider all degree-$`s`$ closed points $`P`$ over $`K`$ on $`U`$, of absolute projective height at most $`H\ge2`$, whose affine coordinates are integral at every place of $`K(P)`$ outside those above $`\Sigma`$. There is no common residue field restriction.

Regard these points as prime divisors. On geometric divisors supported off $`\Delta`$, use the equivalence

```math
P\sim_\Delta Q\quad\Longleftrightarrow\quad
P-Q=\operatorname{div}(g),\quad g(R)=1\text{ for every }R\in\Delta
```

with $`g`$ a rational function on $`C_{\mathbb C}`$.

**Theorem.** Each of the following counts, summed over $`1\le s\le r`$, is $`O_{n,D,d,r,B,\epsilon}(H^\epsilon)`$.

1. The number of classes for $`\sim_\Delta`$ represented by the listed points.
2. The number of listed $`P`$ that are not the entire fiber at a finite $`K`$-value of any degree-$`s`$ morphism $`f:C\to\mathbb P^1`$ over $`K`$ with $`f(\Delta)=\{\infty\}`$.

Moreover except for $`O_{n,D,d,r,B,\epsilon}(H^\epsilon)`$ listed points, each $`P`$ admits such a map with $`f^{-1}(0)=P`$ and a positive integer $`a\le H^{C_0}`$ so that **every** fiber $`f=a\ell`$ for $`\ell\in\mathbb Z`$ is integral outside the original $`\Sigma`$. Each geometric point of that fiber has height at most

```math
\big(H(1+|\ell|)\big)^{C_0}. \tag{1}
```

The constant $`C_0`$ depends only on $`n,D,d,r`$. Integrality of a fiber means integrality of all its geometric points in their respective fields, with the same affine coordinates as above.

## 2. The boundary condition on a linear system

Use the [projective symmetric power embedding](../uniform-covers/pencils.md#2-a-bounded-embedding-of-the-symmetric-power) on $`C`$. It maps an effective divisor of degree $`s`$ with slots $`x_1,\ldots,x_s`$ to the coefficient vector $`w`$ of

```math
\prod_{i=1}^s\left(\sum_{j=0}^n x_{ij} T_j\right). \tag{2}
```

Its image $`W_s`$ is a model of $`\operatorname{Sym}^s C`$ of degree at most $`s!D^s`$ in bounded ambient dimension. The listed divisors give $`K`$-points $`w_P`$ of height at most $`(n+1)^sH^s`$. Use the open chart $`w_0\ne0`$, where $`w_0`$ is the coefficient of $`T_0^s`$. This is exactly $`\operatorname{Sym}^s U`$. Normalizing $`w_0=1`$ gives coefficients integral outside $`\Sigma`$ by taking the conjugates in (2). Indeed each slot can then be represented with first coordinate 1 and all other coordinates locally integral at every place in question.

Apply the construction in [the common-field proof](fields.md#3-encoding-the-boundary) to $`W_s`$ with the single boundary form $`w_0`$. The coded rational labels lie on $`O(H^\epsilon)`$ pieces. Each gives a morphism from a smooth connected complex open variety with finite étale fundamental group into $`\operatorname{Sym}^s U`$ whose image contains the assigned divisors. This morphism extends to the smooth projective model with target $`\operatorname{Sym}^s C`$ by the projection used in the encoding.

The projective model also has finite étale fundamental group since connected covers stay connected on a dense open. Its map into $`\operatorname{Pic}^s C`$ via Abel–Jacobi is constant by [the abelian image bound argument](../uniform-covers/README.md#1-main-theorem). Thus the assigned piece maps into one [complete linear system](https://arxiv.org/pdf/2406.14353#page=8), a projective space of sections of a line bundle $`L`$ on $`C_{\mathbb C}`$. On our open variety none of these sections vanishes at a point of $`\Delta`$. Choose identifications $`L_R\simeq\mathbb C`$ at these points and a reference point $`R_0\in\Delta`$. Each evaluation ratio

```math
\frac{v(R)}{v(R_0)},\quad R\in\Delta
```

is an invertible regular function on the open variety, where $`[v]`$ denotes the varying section up to scalar.

Every such unit is constant. Otherwise in the function field of the smooth projective model it has a nonzero order $`h`$ at a prime divisor. For primes $`\ell\nmid h`$, adjoining an $`\ell`$-th root gives a connected finite étale cover of degree $`\ell`$ on the open variety. Indeed the valuation of a root forces ramification index divisible by $`\ell`$ at that divisor, and the root is a unit on the open. This is impossible for the finite group. Constant evaluation ratios mean that two sections have quotient with the same nonzero value at all points at infinity. Rescaling to value 1 proves that each piece contributes just one class for $`\sim_\Delta`$.

If distinct $`P,Q`$ occur in the same class, the function $`g`$ in the definition is unique since $`\Delta`$ is nonempty. It is defined over $`K`$. Indeed the equations for such a function inside $`H^0(C,\mathcal O_C(Q))`$ impose vanishing at $`P`$ and values 1 on the reduced boundary. These are linear conditions over $`K`$, with the boundary and $`P`$ taken as finite $`K`$-schemes. Solvability after scalar extension gives solvability over $`K`$, and the degrees force the divisor to be exactly $`P-Q`$. Thus

```math
f=g/(g-1)
```

is a degree-$`s`$ morphism over $`K`$ with fibers $`P,Q`$ at $`0,1`$ and $`f(\Delta)=\{\infty\}`$. This proves both counting bounds.

## 3. A polynomial vector for the fibers

Fix $`P,Q`$ as above. Write $`w(t)`$ for (2) on $`f^{-1}(t)`$, normalized by $`w_0(t)=1`$ for finite $`t`$. The fibers form the line in the complete linear system spanned by $`P,Q`$. Their supports are disjoint at $`0,1`$, so the pencil has no base point. The parameter $`t`$ gives an isomorphism from $`\mathbb P^1`$ onto this line. The vector $`w(t)`$ has polynomial entries over $`K`$ since the map is defined over $`K`$ and all finite fibers avoid the boundary.

The hyperplane line bundle of the embedding (2) restricts to $`\mathcal O(k)`$ on the complete linear system. To compute its degree on the pencil, take a general hyperplane of $`\mathbb P^n`$ cutting $`C`$ in $`k`$ distinct points, avoiding the ramification of $`f`$ and with their $`f`$-values distinct. Indeed pairs of distinct geometric points in one fiber vary in dimension at most one, and requiring the hyperplane to pass through any given pair imposes two linear conditions, with no such hyperplane when $`n=1`$. The hyperplane test on $`w(t)`$ obtained by evaluating (2) at the hyperplane coefficients vanishes at exactly those $`k`$ values, with simple zeros. For simplicity of a zero one may also choose the hyperplane to avoid every point above every branch value, and the fiber at infinity. Then the local inverse branches give just one vanishing factor, with simple zero by transversality. This gives degree $`k`$, as claimed. Consequently the entries of $`w(t)`$ have degree at most $`k`$.

## 4. Uniform heights for the pencil

If the entire list over all $`s`$ has at most $`k^2`$ geometric points there is nothing to prove about (1) after omitting them. Otherwise choose $`k^2+1`$ distinct geometric points from the list, using affine representatives. Their coordinates are algebraic of absolute heights at most $`H`$. All degree-$`k`$ equations vanishing at those points vanish on $`C`$ by Bézout. Such equations cut out $`C`$ set-theoretically by [projection to hypersurfaces](../field-lifts/abelian.md#1-statement), multiplying lower-degree equations by monomials if needed. Minors of the evaluation matrix give a bounded number of equations with algebraic coefficients of height $`H^{O_{n,D}(1)}`$.

Consider polynomial vectors $`w'(t)`$ of degree at most $`k`$ in the coordinates of (2), with $`w'_0(t)=1`$, $`w'(0)=w_P`$ and $`w'(1)=w_Q`$ in the normalized chart. Require membership in $`W_s`$ at the $`1+k s!D^s`$ integers starting at 0. These finite tests imply membership at every finite $`t`$, since $`W_s`$ has defining degrees at most $`s!D^s`$ by the same projection bound. Membership at each test is encoded by adjoining $`s`$ affine points on $`C`$, using the bounded-height equations just obtained, and equating (2) to the given vector at the test. For each vector there are at most $`s!`$ choices of these auxiliary points at a test by unique factorization.

In fact $`w(t)`$ is the unique vector passing these tests. Homogenize $`w'(t)`$ to its maximum entry degree. It gives a morphism on the projective line, since at finite $`t`$ the first coordinate is 1 and at infinity a leading coefficient survives. Its Abel–Jacobi image is constant. Hence it lies in the same complete linear system as $`P,Q`$. By Section 3 the degree into this projective space, multiplied by $`k`$, is at most $`k`$. Since $`P\ne Q`$ it parametrizes their line isomorphically. On this line the unique point with $`w_0=0`$ is the divisor at $`t=\infty`$ for the original pencil. The new parametrization must also send infinity there. Agreement at $`0,1,\infty`$ gives equality, including the normalization.

This is a bounded system of polynomial equations with finitely many complex solutions and algebraic coefficient heights $`H^{O(1)}`$. All its solutions have height $`H^{O(1)}`$. For completeness, if not, take a sequence of violations along a nonprincipal ultrafilter. The algebraic coefficients lie in the subfield of polynomial-height elements of the ultraproduct of $`\overline{\mathbb Q}`$. This subfield is algebraically closed by the [height bound for roots](../uniform-covers/surfaces.md#5-points-in-a-common-number-field). Solvability and the fixed bound on the number of solutions pass to the ultraproduct, in which all solutions must belong to that subfield. Indeed a finite affine algebraic set over an algebraically closed field gains no geometric points on extension, by the Nullstellensatz. This contradicts the chosen violations. All bounds for $`w(t)`$ therefore depend only on $`n,D,d,r`$.

## 5. Integral progressions of fibers

Take a positive integer $`a`$ clearing the denominators in $`\mathcal O_K`$ of the coefficients of positive powers of $`t`$ in $`w(t)`$. By the height bound and $`[K:\mathbb Q]\le d`$ we can take $`a\le H^{O(1)}`$, using leading coefficients of primitive minimal polynomials. The constants are those of $`w_P`$ and are already integral outside $`\Sigma`$. Thus $`w(a\ell)`$ has entries integral outside $`\Sigma`$ for all integers $`\ell`$.

Each affine coordinate of every point of the fiber is a root of a monic polynomial obtained by taking $`T_0`$ variable, setting the corresponding $`T_j=-1`$ and all other $`T_i=0`$ for $`i\ne0,j`$ in (2). These polynomials have coefficients integral outside $`\Sigma`$ and of height bounded by a fixed power of $`H(1+|\ell|)`$. This gives integrality and (1), by the root height bound and multiplication of the affine coordinate heights. Omitting singleton classes costs only $`O(H^\epsilon)`$ points by Section 2.

## 6. Fixed curves and fields

For fixed $`C,K,\Sigma,r`$, the count of integral points of degree at most $`r`$ fails to be $`O_\epsilon(H^\epsilon)`$ for some $`\epsilon>0`$ if and only if there is a nonconstant morphism $`f:C\to\mathbb P^1`$ over $`K`$, of degree at most $`r`$, with

* $`f(\Delta)=\{\infty\}`$, and
* some fiber at a finite value in $`K`$ entirely integral outside $`\Sigma`$.

Precisely, such a morphism forces growth by a positive power of $`H`$, and in its absence the subpower upper bound holds. The upper bound follows from Section 1. For the lower bound translate the specified finite value to 0. The construction of Section 5 applies with no uniformity needed on the coefficients, since the normalized vector (2) of finite fibers again has polynomial entries over $`K`$ and integral constant terms outside $`\Sigma`$. Taking one point per fiber along the progression gives the desired lower bound. Every selected point has degree at most $`r`$. This direction is independent of (F).

If one may enlarge $`\Sigma`$ by finitely many places then the second condition can always be arranged, by using any finite $`K`$-value and allowing the denominator primes in its fiber. The geometric condition still asks for one value at infinity. In particular it is impossible when $`|\Delta|>r`$.

For comparison, [Levin, Theorem 1.3](https://arxiv.org/pdf/1402.2346#page=2) treats **infinitude** of bounded-degree integral points after allowing a finite extension of the ground field and a choice of bad places. His geometric condition maps the points at infinity into $`\{0,\infty\}`$. Our conditional upper bound concerns growth as a function of height with the field and the bad places prescribed. For example on $`\mathbb G_m`$ over $`\mathbb Q`$ allowing the prime 2 already gives infinitely many rational integral points away from 2, but the degree-one count grows only logarithmically in the height.

## 7. Removing (F) for a fixed curve and ground field

For fixed $`C,K,r`$ the upper bounds and the criterion of Section 6 also follow unconditionally. For fixed $`\Sigma`$ one can replace the bound for the number of classes by a power of $`\log(2H)`$, with constants now allowed to depend on these fixed data. We give the argument to distinguish the role of (F) in uniformity.

First the number of ordinary linear equivalence classes is polylogarithmic by [the Mordell–Weil count](../uniform-covers/pencils.md#4-scope-and-related-work). One translates the Abel map by a fixed $`K`$-rational class of degree $`s`$ if such points exist. On the fixed projective symmetric power the height bound for (2) gives canonical height $`O(1+\log H)`$ on the Jacobian. The canonical height is a positive definite quadratic form on its finitely generated group of rational points modulo torsion.

Within each ordinary class choose one of the listed divisors $`Q`$. For any other $`P`$ there is a function with divisor $`P-Q`$ over $`\overline K`$, unique up to scalar. The ratios of its values at $`R\in\Delta`$ to its value at one fixed $`R_0\in\Delta`$ determine the refined class relative to $`Q`$. These ratios and their inverses are polynomial expressions in the affine coordinates of the two ordered tuples, with a finite list of fixed algebraic coefficients independent of $`P,Q`$ and the ordinary class.

Indeed work over $`\overline K`$. In $`U^s\times U^s`$ the condition of equal Abel images defines a closed affine variety $`Y`$. Use the reduced structure. On $`C\times Y`$ the difference of the two sums of universal point graphs defines a line bundle whose class gives the zero map to the Picard scheme. By [the Picard functor exact sequence](https://stacks.math.columbia.edu/tag/0B9K) this line bundle is pulled back from $`Y`$. Here the projection has the section $`R_0`$ and its direct image of the structure sheaf is the structure sheaf also after base change, by geometric integrality and properness of the fixed curve. Restricting the canonical meromorphic section of the difference divisor to any $`R\times Y`$ gives a nowhere vanishing section of the same bundle on $`Y`$. Dividing by the section at $`R_0`$ gives a regular unit with precisely the stipulated values, since on a fiber the bundle is trivial. Affineness gives the polynomial expressions for the unit and its inverse.

Take a fixed finite extension $`L/K`$ containing the coefficients and all boundary points. On the two tuples of conjugates each ratio belongs to $`L`$, since the value is unchanged by permuting either tuple. Its height is $`H^{O(1)}`$, and both it and its inverse are integral away from the places over $`\Sigma`$ and a fixed set of denominator primes. For fixed $`\Sigma`$ there are only polylogarithmically many possible valuation vectors there, since each entry is $`O(\log(2H))`$. At a fixed valuation vector two possibilities differ by an ordinary unit. Their archimedean logarithms are bounded by $`O(\log(2H))`$ in each coordinate. A unit has only boundedly many choices in any unit box of logarithms, by dividing by one choice and using finiteness of algebraic integers in $`L`$ bounded at every archimedean place. This proves the asserted polylogarithmic count.

For varying $`\Sigma`$ in Section 1 one still obtains a subpower estimate. Indeed the numerator and denominator ideals each have norm $`H^{O(1)}`$, and at most $`[L:\mathbb Q]`$ prime ideals lie over each allowed rational prime. The [product estimate](primes.md#2-cardinality-alone) applies to the ideals by replacing $`p`$ by the norm of a prime ideal over $`p`$, which is at least $`p`$, and allowing this fixed multiplicity in the product. The remaining unit estimate is unchanged. This proves the required class bounds without (F) for fixed $`C,K,r`$. The arguments from the class bounds to the pencils and (1) require no additional counting hypothesis.
