# Polynomial units on lists of integral points

[Main results and proof index](README.md)

This chapter is independent of (F). It shows that the extra conditions at infinity in [the pencil argument](pencils.md) cost only a subpower factor within each ordinary linear equivalence class, uniformly even when the curve and field vary.

## 1. A uniform bound without coefficient restrictions

Fix positive integers $`m,D,d`$ and real $`B,\epsilon>0`$. Let $`K\subseteq\mathbb C`$ be a number field of degree at most $`d`$ and $`\Sigma`$ a set of finite places above at most $`B\log H`$ rational primes, $`H\ge2`$. Take any finite list

```math
w_i\in\mathcal O_{K,\Sigma}^m,\qquad
H([1:w_i])\le H.
```

Let $`G,J`$ be arbitrary complex polynomials in $`m`$ variables of degrees at most $`D`$. Suppose

```math
G(w_i)J(w_i)=1\qquad\text{for every }i.
```

Then

```math
\#\{G(w_i)\}\ll_{m,D,d,B,\epsilon}H^\epsilon. \tag{1}
```

The same bound holds eventually for at most $`(\log H)^{1+o(1)}`$ underlying primes, with the starting index allowed to depend on the rate. The hypothesis only concerns the listed points. Neither polynomial needs to be defined over a number field.

## 2. Choosing algebraic coefficients

Select one label per distinct value and write $`N`$ for their number. We may assume $`2\le N\le H^{O_{d,m}(1)}`$. To see the upper bound, each coordinate has degree at most $`d`$ and absolute height at most $`H`$. The primitive minimal polynomial of any such number has coefficients of size at most $`2^d H^d`$, by bounding each elementary symmetric function of its conjugates in the height formula. Counting these polynomials bounds the number of possible tuples.

There are polynomials $`G',J'`$ of the same degree bounds such that

```math
G'(w_i)J'(w_i)=1,\qquad G'(w_i)\ne G'(w_j)\quad(i\ne j)
```

on this list, and all their coefficients belong to one extension $`L/K`$ of bounded degree and have height $`H^{O(1)}`$. All constants here depend only on $`m,D,d`$.

Indeed take the coefficients as unknowns in a fixed affine space. The product conditions are quadratic equations over $`K`$ with coefficients of polynomial height. A bounded number of the equations give the same zero locus $`X`$, by taking a basis of their linear span as polynomials. We must avoid at most $`N^2`$ hyperplanes over $`K`$, also with coefficients of polynomial height. There is a solution over $`\mathbb C`$ by hypothesis.

The number and degrees of the irreducible components of $`X`$ over $`\mathbb C`$ are bounded by Bézout. Call a component bad if it lies in one of the forbidden hyperplanes. For each bad component select one such hyperplane and let $`A`$ be the product of their linear equations, with empty product 1. The equation $`uA=1`$ for a further variable $`u`$ removes every bad component.

Here is a choice of additional linear equations giving a nonempty finite solution set with all forbidden hyperplanes avoided. Let $`r`$ be the largest dimension of a good component. In the projective closure take the good components and, separately, all their intersections with the forbidden hyperplanes and the hyperplane at infinity. The latter sets have dimension at most $`r-1`$. Make $`r`$ successive hyperplane cuts, each time avoiding containment of every current irreducible component of every one of these sets. Their total degree is $`O(1+N^2)`$ initially and never increases by Bézout. Each component imposes at most one hyperplane to avoid in the coefficient space, by asking the new equation to be nonzero at one point of that component. On a coefficient grid $`\{0,\dots,M\}`$ in each coordinate one hyperplane occupies at most the fraction $`1/(M+1)`$, so $`M=O(1+N^2)`$ suffices. Projective dimension drops by one at each cut, each positive-dimensional component having nonempty intersection with a hyperplane. Thus some points survive on the good components and none lie at infinity or on any forbidden hyperplane. Restriction to the affine chart and adjoining $`uA=1`$ now give the required finite system.

Its number of solutions is bounded by Bézout. The solutions have algebraic coordinates and each tuple generates an extension of $`K`$ of bounded degree by counting its conjugate tuples. The [finite-system height argument](pencils.md#4-uniform-heights-for-the-pencil) gives polynomial height as well. For clarity, if a sequence violated this, the ultraproduct field of sequences of algebraic numbers of polynomial height would contain the coefficients and would be algebraically closed by the root height bound. The fixed system in the full ultraproduct has a finite solution set by the uniform size bound. By the Nullstellensatz it has no solution outside that algebraically closed subfield, a contradiction. Taking any resulting solution proves the assertion.

## 3. Counting the new units

The values $`v_i=G'(w_i)`$ lie in $`L^\times`$, have heights at most $`H^C`$ with fixed $`C`$, and are distinct. Clearing denominators of all coefficients of $`G',J'`$ uses a single positive integer $`\le H^{O(1)}`$ by the leading coefficients of primitive minimal polynomials. Thus $`v_i`$ and $`v_i^{-1}`$ are integral away from primes of $`L`$ lying over a set $`S'`$ of $`O(\log H)`$ rational primes. If the initial bound was $`(\log H)^{1+o(1)}`$, this larger set still has that bound.

For any such $`v_i`$ both the numerator and denominator ideal have norm at most $`H^{C[L:\mathbb Q]}`$. For fixed $`0<s<1`$ the number of possibilities for either ideal is at most

```math
H^{Cs[L:\mathbb Q]}
\prod_{p\in S'}(1-p^{-s})^{-[L:\mathbb Q]}
  \le H^{Cs[L:\mathbb Q]}
\exp\!\big(O_{s,[L:\mathbb Q]}(|S'|^{1-s})\big).
```

Indeed at most $`[L:\mathbb Q]`$ prime ideals lie above $`p`$, each of norm at least $`p`$. The last inequality is [the elementary product estimate](primes.md#2-cardinality-alone). The field degree is bounded, so the exponential is $`H^{o(1)}`$ for every fixed $`s`$. We can take $`s`$ arbitrarily small.

At fixed numerator and denominator ideals the archimedean logarithms of the values fit in a box of side $`O(\log H)`$ in bounded dimension by the height bounds on the values and their inverses. In each unit box in these logarithmic coordinates, divide by one representative. The quotients are algebraic units of bounded degree with every conjugate bounded by $`\exp(1)`$ in absolute value. Their monic integral minimal polynomials therefore have bounded coefficients, giving only boundedly many possibilities uniformly in $`L`$. Summing over the boxes and taking $`s`$ sufficiently small proves (1).

## 4. Uniformity within a linear system

Consider [the setup on curves](pencils.md#1-counting-classes-with-prescribed-values-at-infinity) with no assumption (F). In any **one** ordinary geometric linear equivalence class the number of classes for $`\sim_\Delta`$ represented by the listed points is $`O_{n,D,d,r,B,\epsilon}(H^\epsilon)`$.

It suffices to consider an ordinary class containing two distinct listed prime divisors $`P,Q`$ of the same degree $`s`$. Their supports are disjoint. The complete linear system is a projective space of dimension $`m'\le s`$, with a basepoint-free pencil through $`P,Q`$. The [symmetric power embedding](../uniform-covers/pencils.md#2-a-bounded-embedding-of-the-symmetric-power) restricts to a closed immersion on this projective space. Its hyperplane bundle is $`\mathcal O(k)`$ for $`k=\deg C`$, by the hyperplane calculation in [the pencil argument](pencils.md#3-a-polynomial-vector-for-the-fibers). That calculation uses only disjoint support and ordinary linear equivalence to compute the degree on a line.

Write $`F_0,\ldots,F_b`$ for degree-$`k`$ forms giving the immersion, with $`F_0`$ the coefficient testing avoidance of infinity. There is a **uniformly bounded** positive integer $`j`$ for which every form of degree $`jk`$ is a homogeneous polynomial of degree $`j`$ in the $`F_i`$. Indeed for each fixed closed immersion this holds for all large $`j`$ by applying [Serre vanishing](https://stacks.math.columbia.edu/tag/0B5T) to its image ideal sheaf twisted by $`j`$ in the target projective space. For fixed $`m',b,k`$, surjectivity at each $`j`$ is an open rank condition on the affine space of tuples $`(F_i)`$, since the matrix columns are the products of $`j`$ forms of the tuple. The union of these opens is quasi-compact by Noetherianity, hence finitely many suffice. Only boundedly many choices of $`m',b,k`$ occur here.

For each boundary point $`R`$ let $`l_R`$ denote the linear form obtained by evaluation of sections at $`R`$ after a choice of fiber coordinate. It is nonzero since the pencil is basepoint free. It divides $`F_0`$, as every section vanishing there gives a divisor meeting infinity. Fix $`R_0\in\Delta`$. Both

```math
F_0^j l_R/l_{R_0},\qquad F_0^j l_{R_0}/l_R
```

are forms of degree $`jk`$. After expressing them as above and dividing by $`F_0^j`$ we obtain polynomials of bounded degree in $`F_i/F_0`$ representing the evaluation ratio and its inverse on the open part.

The normalized vectors of the listed divisors are $`\Sigma`$-integral of height at most $`(n+1)^s H^s`$. Apply (1) to each evaluation ratio, with a smaller exponent since there are at most $`k`$ distinct points at infinity. All those ratios together determine the class for $`\sim_\Delta`$. This gives the asserted uniform bound. No estimate on the section coordinates or the coefficients of the immersion was needed.

Consequently all conclusions of [the integral pencil theorem](pencils.md) hold for any family satisfying the ordinary class count there. In particular they are unconditional and uniform for all genus-zero curves of bounded degree, since in each degree there is just one geometric linear equivalence class. For general curves [the projective pencil theorem](../uniform-covers/pencils.md) supplies the ordinary class count under (F).

## 5. Torus maps on open projective spaces

Suppose $`X\subseteq\mathbb P^m_{\mathbb C}`$ has degree at most $`D`$ and is isomorphic over $`\mathbb C`$ to some $`\mathbb P^a`$. Suppose $`V=X\cap\{X_0\ne0\}`$ is nonempty. On lists $`[1:w_i]\in V`$ as in Section 1, every morphism

```math
\phi:V\longrightarrow(\mathbb G_m)^b
```

takes $`O_{m,D,d,B,\epsilon}(H^\epsilon)`$ values. The constant is independent even of $`b`$ and the degrees of the functions defining $`\phi`$.

The case of a point is immediate. Otherwise the embedding is given by degree-$`k`$ forms $`F_0,\dots,F_m`$ in $`a+1`$ homogeneous variables with $`k^a=\deg X`$. Write $`F_0`$ as a constant times the product of positive powers of distinct irreducible forms $`h_1,\dots,h_c`$ of degrees $`d_1,\dots,d_c`$. Every regular unit on $`V`$ is a constant times a product of integral powers of the $`h_i`$ of total degree zero. Indeed its rational divisor is supported on their zero sets, and factorization of a degree-zero fraction gives the assertion.

By the same open rank argument as in Section 4, requiring $`j\ge k`$ there, all forms of degree $`jk`$ are polynomials of degree $`j`$ in the $`F_i`$ for some uniformly bounded $`j`$. For each $`i>1`$ put

```math
R_i=h_i^{d_1}/h_1^{d_i}.
```

Both $`F_0^jR_i`$ and $`F_0^j/R_i`$ are forms of degree $`jk`$. Thus $`R_i`$ and its inverse are polynomials of uniformly bounded degree in the affine coordinates on $`V`$. Sections 1–3 bound the number of joint values of all $`R_i`$ by $`O(H^\epsilon)`$, using smaller exponents since $`c\le k`$.

For each point choose a homogeneous representative in the source projective space with $`h_1=1`$. Once the $`R_i`$ are fixed there are at most $`d_1^{c-1}`$ possible tuples of values of the $`h_i`$ on these representatives. Every unit is determined by that tuple. This proves the assertion simultaneously for all coordinates of $`\phi`$.
