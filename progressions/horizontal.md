# A horizontal test for countably many parts

[Main results and proof index](README.md)

## 1. Classes and rational layers

Use the partition into positive-density parts and comparability classes of [the main proof, §1](README.md). The hypotheses on grids and the reduction in [Bases §1](bases.md) are in effect. The tail estimates below apply to a single class, however the densities of its parts decay.

In each class fix any finite prefix of parts, including at least one. Merge these into one data set as in [Bases §1](bases.md), so their indices are integral with no bounded relation in the combined base and offset system. This freedom to absorb the denominators of the prefix before measuring the tail is important. Fix its horizontal basis $`B`$, functional $`a`$ and first $`r`$ integral offset directions $`h`$. Each later comparable horizontal lattice embeds into a bounded-denominator enlargement of $`B`$ with bounded horizontal range, with the constants allowed to depend on that later part. Process their offset directions in order. If a new direction $`h'`$ satisfies a relation

```math
l h'=a B j+h^T k,\qquad l\ne0,\quad
|l|, |B j|, |k|=O(1),
```

on a further subsequence, with integral $`j,k,l`$, use this representation, fixing the bounded integer data after extraction. Otherwise adjoin it as a further independent offset. Each finite system has no bounded relation, by construction. Take the usual diagonal subsequence. The first $`r`$ directions are unchanged. All profiles now have bounded rational indices in this common system in the sense of [Incidence §1](incidence.md), with bounds and denominators fixed separately per profile. Different parts have disjoint signed indices eventually in every fixed finite system since the speeds were partitioned. In dimension one, any zero-layer indices at bounded denominators give only $`o(N)`$ speeds by (G), so ignore those for every fixed part.

For each part take the limiting densities of its signed positive and negative indices as in [Incidence (1)](incidence.md). The sum over parts in a class, at each fixed rational layer $`k`$ with finite support, has density $`0\le f_k(x,u)\le1`$. Indeed every finite subsum is bounded by one by using the common denominator and disjointness before passing to the limit. Write $`\rho_*`$ for the total unsigned density in this class. Then

```math
\sum_k\int f_k(x,u)\,dx\,du=2\rho_*.
\tag{3}
```

The observation for a class consists of the common base with all its congruence levels and countably many offset points with their matching congruences. This means the inverse limit over finite systems. Distinct class observations are independent by [Bases §2](bases.md).

Let $`F_*`$ denote the conditional expectation of the total **signed** hit count of the class given all observations. It is the sum of [Incidence (2)](incidence.md) over its parts, and depends only on that class's observation. These claims follow first at each finite stage for one part and then by conditional expectation on the increasing systems and monotone convergence. The total expectation of $`F_*`$ is $`4\rho_*`$.

## 2. Independent extra offsets and dimension one

Whenever a part uses a layer with a nonzero coefficient in an offset not yet observed, that layer contributes exactly twice its signed density in conditional mean after the extra offsets are integrated out. Here and below a layer may be split into separate parts. To verify this in the formula, the extra column is uniform in the real torus, with an independently uniform finite-coordinate column in $`\widehat{\mathbb Z}^D`$ after a lift is chosen. Together these are Haar on

```math
(\mathbb R^D\times\mathbb A_f^D)/
\{(Lq,\gamma_0 q):q\in\mathbb Q^D\},
```

where $`L`$ is a chosen real basis matrix of the linear lattice and $`\gamma_0`$ its finite-prime orientation. Indeed a fundamental region is a real fundamental parallelepiped times the finite integral columns since every finite adele is congruent to a rational modulo the finite integral ring. Multiplication by a nonzero rational is an automorphism of this compact group. Thus the shift from the extra column is uniform even for rational coefficients, and the lattice sum unfolds to Lebesgue times finite Haar measure. The vertical height window has length two and the vertical finite condition has measure one, proving the assertion. This argument applies in every dimension.

In particular, in dimension $`d=1`$ condition on the linear lattices with all their levels and on the observations of the higher-dimensional classes, integrating out all one-dimensional offsets. The tail of a class has conditional expected **unsigned** count equal to twice its unsigned density. For a fixed finite prefix we can make the conditional probability of any hit arbitrarily small. Force a primitive vector in its linear lattice of norm $`<\epsilon`$, an event of positive probability. All retained layers have nonzero offset coefficients. In each such bounded index window the conditional probability of any hit is $`O(\epsilon)`$ uniformly on these base lattices. Indeed the occurrence of a hit in the limiting count requires a corresponding point in the closed window. This follows by domination by the full lattice count and boundary-null convergence, allowing all columns of the fixed denominator. A point gives $`\gg 1/\epsilon`$ points in a fixed enlarged window by adding multiples of the short vector. The expected number in the latter window is bounded by uniform translation, even for rational coefficients, by clearing denominators and applying the integral torus law. Summing over the finitely many windows proves the claim. It holds jointly for finitely many such classes by independence of the linear lattices and the union bound.

## 3. An absolutely continuous horizontal test in dimension $`d\ge2`$

Fix a merged integral prefix of unsigned density $`\rho_0`$ in the class. Write $`\rho_1=\rho_*-\rho_0`$. We construct absolutely continuous tests, depending on parameters $`\delta,\epsilon,P`$, with $`\epsilon`$ chosen sufficiently small for each $`\delta`$. We prove

```math
\limsup_{\delta\downarrow0}\limsup_{P\to\infty}\mathbb E_{\mathrm{test}} F_*\le 2\rho_0+4\rho_1. \tag{5}
```

By Section 2 the layers using offsets beyond the first $`r`$ have precisely the permitted tail expectation under any change of law of the initial observations. We need only treat layers $`k\in\mathbb Q^r`$ from now on, with total signed densities as in (3), and the prefix has integral $`k`$ and $`u\in\widehat{\mathbb Z}^d`$.

Choose a small $`\delta>0`$. Take $`h`$ uniform in $`(1+\delta,1+2\delta)`$, using the letter $`h`$ locally for the **vertical spacing**. Take the lattice matrix $`A`$ to be $`h^{-1/d}`$ times a chosen measurable basis of a Haar unimodular horizontal lattice. Independently given $`A`$, choose the vector $`v`$ and the columns of $`Y`$ uniformly in its fundamental parallelepiped. Take $`\beta\in\mathbb R^d`$ and $`\theta\in\mathbb R^r`$ independent uniform in cubes $`[-\epsilon,\epsilon]^d`$, $`[-\epsilon,\epsilon]^r`$. The real basis $`M`$ is specified by

```math
x=A j+v n+Y k,\qquad z=\beta^T x+h n+\theta^T k
  \qquad((j,n,k)\in\mathbb Q^{D+r}).
\tag{6}
```

Its linear determinant is one. The resulting law is absolutely continuous with respect to Haar on the observation space because the displayed parameters are full local coordinates where the top left block is invertible, by the determinant constraint and solving for the lower row. The selected measurable basis can be taken on ordinary fundamental charts. Choose $`\epsilon>0`$ small enough that on the bounded prefix supports

```math
|\beta^T x+\theta^T k|<\delta.
\tag{7}
```

The real shifts $`v,Y`$ need no smallness condition.

Independently in the chosen basis take the finite orientation $`\gamma`$ uniform subject to

```math
(\gamma^{-1})_{D,D}\in\mathbb Z_p^\times\quad(p\le P).
\tag{8}
```

This finite restriction has positive probability for each fixed $`P`$. Leave the remaining offsets with their original conditional Haar laws. Every almost sure inequality for the observations survives the test for each finite $`P`$.

For given $`k,n`$, and fixed real $`x`$, averaging over finite orientations yields a function of the finite horizontal column $`j`$ invariant under

```math
j\mapsto S j+b n+C k,\qquad
S\in\mathrm{SL}_d(\widehat{\mathbb Z}),\quad
b\in\widehat{\mathbb Z}^d,\quad
C\in\widehat{\mathbb Z}^{d\times r}.
```

This follows by right multiplication of $`\gamma`$, which preserves (8). For any such nonnegative function $`H(x,j)`$ we have the unfolding identity

```math
\mathbb E_{A,v,Y}\sum_{j\in\mathbb Q^d}
H(Aj+vn+Yk,j)
  =h\int_{\mathbb R^d\times\mathbb A_f^d} H(x,j)\,dx\,dj, \tag{9}
```

omitting $`j=0`$ when $`(n,k)=0`$. The expectation is at fixed $`h`$. In the zero case group nonzero rational $`j`$ as $`c`$ times a primitive integral vector, $`c>0`$ rational. Its finite orbit has volume $`c^{-d}/\zeta(d)`$ and these orbits exhaust finite space up to null sets since a Haar integral tuple is divisible by only finitely many primes almost surely since $`d\ge2`$. Apply primitive Siegel to each orbit. Otherwise take $`c`$ the positive rational gcd of $`(n,k)`$. Finite translates make $`H`$ constant in its second argument on cosets of $`c\widehat{\mathbb Z}^d`$, represented by $`\mathbb Q^d/c\mathbb Z^d`$. The shift $`vn+Yk`$ is uniform modulo $`c A\mathbb Z^d`$. Unfold each coset to get $`h c^{-d}`$ times the real integral, as required. The invariance can be enforced for chosen measurable representatives by explicitly averaging the orientation first.

## 4. The finite-prime calculation

In (9) apply this to

```math
H(x,j)=\mathbb E_\gamma
[ f_k(x,u)\mathbf1_{s\in\widehat{\mathbb Z}}]
\mathbf1_{|\beta^T x+h n+\theta^T k|\le1},
  \qquad (u,s,k)=\gamma(j,n,k).
```

For fixed $`n,k`$ write $`K_p(u,n,k)`$ for the local density in $`u`$ arising from Haar integration in the horizontal $`j\in\mathbb Q_p^d`$ and the random orientation with $`s\in\mathbb Z_p`$. Normalize $`\mathbb Z_p`$ to measure one. In the inverse orientation the vertical coordinate reads

```math
n=w^T u+\Delta s+\eta^T k.
```

The row $`(w^T,\Delta)`$ is uniform primitive in $`\mathbb Z_p^{d+1}`$, restricted by (8) when applicable, and $`\eta`$ is uniform independent. The top left horizontal block of the original orientation has determinant $`\Delta`$ by the cofactor formula, nonzero almost surely. Therefore, writing $`e=v_p(\Delta)`$,

```math
K_p(u,n,k)=
  \mathbb E\left[p^e
  \mathbf1_{n-w^T u-\eta^T k\in p^e\mathbb Z_p}\right].
```

For $`e=0`$ the row $`w`$ is unrestricted uniform. For $`e>0`$ it is primitive and hence dominated by $`(1-p^{-d})^{-1}`$ times uniform. Write $`a_p`$ for the minimum valuation of the entries of $`(u,k)`$, allowing $`+\infty`$ for zero. Replacing $`w`$ by uniform makes $`w^T u+\eta^T k`$ uniform in $`p^{a_p}\mathbb Z_p`$, interpreted as zero if needed. It follows that

```math
K_p(u,n,k)\le c_p\,\mathbb E_e\left[
p^{\min(e,a_p)}
\mathbf1_{n\in p^{\min(e,a_p)}\mathbb Z_p}
\right],\qquad
c_p=\begin{cases}1&p\le P,\\(1-p^{-d})^{-1}&p>P.\end{cases}
\tag{10}
```

Let $`q\ge1`$ be the least common denominator of the finite column $`u`$ and rational layer $`k`$, and define

```math
D'=\prod_{p>P}p^{\max(0,\min(e_p,a_p))},\qquad
C_P=\prod_{p>P}(1-p^{-d})^{-1}\longrightarrow1.
```

The valuations $`e_p`$ are independent and $`\Pr(e_p\ge b)\le p^{-b}`$ for $`b\ge1`$, directly from the primitive-row law. For almost every $`u`$ the product defining $`D'`$ is finite, and (10) gives

```math
\prod_p K_p(u,n,k)
  \le C_P\,\mathbb E\left[\frac{D'}q
  \mathbf1_{n\in(D'/q)\mathbb Z}\right]. \tag{11}
```

We justify the infinite product below. In particular no globally invertible horizontal block over the finite adeles is assumed.

For $`u\in q^{-1}\widehat{\mathbb Z}^d`$ let $`g_P(q u)`$ be the part supported on primes $`>P`$ of the gcd of the integral finite column $`q u`$. Almost surely this is a positive integer. With $`\tau`$ the divisor count, define

```math
b_P(q u)=\tau(g_P(q u))\,\mathbf1_{g_P(q u)>1}.
```

We have $`\mathbb E[D'\mathbf1_{D'>1}]\le b_P(q u)`$ since $`D'\mid g_P(q u)`$ and $`\Pr(a\mid D')\le1/a`$ for each divisor $`a`$. For a uniform integral column $`U`$, every fixed moment of $`\tau(g_P(U))`$ is finite and

```math
\mathbb E b_P(U)^s\longrightarrow0\quad(s<\infty). \tag{12}
```

Indeed the valuations of the gcd are independent with tails $`p^{-bd}`$, giving convergent Euler products for all the moments and almost sure eventual value one for the tail gcd. This proves the asserted integrability for (11), also for finite partial products by the same estimate on each fixed denominator range.

Here is an explicit way to justify the passage to (11). Fix $`n,k`$ and work on $`Q^{-1}\widehat{\mathbb Z}^d`$ with $`Q`$ divisible by their denominators. Start the products on a finite prime set containing all primes of $`Q`$ and all $`p\le P`$. Integrality of the inverse full matrix gives $`j\in Q^{-1}\widehat{\mathbb Z}^d`$ whenever $`s`$ is integral and $`u`$ lies in this range. At all other primes, integral $`u,s`$ is equivalent to integral $`j`$, so each new factor has integral one on integral $`u`$. The partial densities are a nonnegative martingale for the finite-prime filtration of the normalized range. For $`q`$ the exact common denominator of $`(u,k)`$, $`q\mid Q`$. The same divisor bound as above gives every partial product the pointwise upper bound

```math
C_P(1+b_P(Qu)).
```

Indeed the finite analogue of $`D'`$ divides the tail gcd of $`Qu`$ and the probability of divisibility by $`a`$ is at most $`1/a`$. The displayed majorant has finite moments of every fixed positive order because the local gcd tails are $`p^{-bd}`$ and $`d\ge2`$. The martingale therefore converges in $`L^1`$ to the actual density on this range. For almost every $`u`$ the positive-exponent part stabilizes outside finitely many primes. Membership of a rational $`n`$ in all required local subgroups is equivalent to $`n\in (D'/q)\mathbb Z`$. This proves the upper bound in (11) without assuming adelic invertibility of the horizontal block.

## 5. Bounding all tails with one test

After summing (11) over the rational vertical coordinate $`n`$ and including the height indicator in (6), the kernel to bound, apart from $`C_P`$, is

```math
\mathbb E_{D',\beta,\theta}\left[
  \frac{D'}q\sum_{b\in\mathbb Z}
\mathbf1_{|\beta^T x+\theta^T k+h bD'/q|\le1}
\right]. \tag{13}
```

On the integral prefix $`q=1`$ and (7) allows only $`b=0`$, so this is at most $`1+b_P(u)`$.

For the other layers and indices with $`D'=1`$, the expression inside the expectation is at most two since $`h>1`$ and an interval of length $`2q/h`$ contains at most $`2q`$ integers. For $`D'>1`$ the average in the two small real shears is at most

```math
\frac2h+ O_{d,r}\!\left(
  \frac{D'/q}{1+\epsilon(|x|+|k|)}
\right).
```

Indeed the function of the translate $`y`$ given by $`\Pr(|\beta^T x+\theta^T k+y|\le1)`$ is of integral two, and its total variation is $`O_{d,r}(1/(1+\epsilon(|x|+|k|)))`$. This follows by convolution with the longest of the independent uniform intervals, or directly by the variation of an interval indicator when all are short. Compare the sum on its mesh with the integral. Consequently the full (13) on the tail is at most

```math
2+O_{d,r}\!\left(
  \frac{b_P(q u)}{q(1+\epsilon(|x|+|k|))}
\right). \tag{14}
```

The error on the prefix admits the same bound up to a fixed constant by its fixed support.

The error in (14) integrates to $`o_{P\to\infty}(1)`$ against the sum of **all** the densities $`f_k`$ from (3), for the fixed initial system and $`\epsilon`$. To see this take $`s>d+r+1`$ and use Hölder with $`0\le f_k\le1`$ and their total mass at most two. The $`s`$th power integral of the error over the unconstrained real, finite and layer spaces is bounded, up to fixed constants, by

```math
\sum_{q\ge1} q^{-s}
\int_{q^{-1}\widehat{\mathbb Z}^d} b_P(q u)^s\,du
\sum_{k\in q^{-1}\mathbb Z^r}\int_{\mathbb R^d}
(1+\epsilon(|x|+|k|))^{-s}\,dx
  \ll_{d,r,s,\epsilon}
\mathbb E b_P(U)^s\sum_{q\ge1}q^{d+r-s}.
```

Here we split by the exact denominator $`q`$ first and upper bound each piece by the larger denominator-dividing-$`q`$ domain. This tends to zero by (12). No relation between the decay of the omitted density and the growth of denominators or supports has been used.

Combine (9), (11), (13) and (14). The real horizontal factor is $`h\le1+2\delta`$. After also including the independent-offset contributions of Section 2, the expected signed hit count under this absolutely continuous test is at most

```math
(1+2\delta)C_P(2\rho_0+4\rho_1)+o_{P\to\infty}(1).
```

Send $`P\to\infty`$ first with $`\delta,\epsilon`$ fixed, then send $`\delta\downarrow0`$, choosing $`\epsilon`$ afresh for (7). This proves (5).
