# A choice of scale from pair intersections

[Main results and proof index](README.md)

[Incidence statement](README.md#1-incidences) · [Averaging](smoothing.md) · [Parallel classes](stars.md)

## 1. Initial family

Suppose the incidence conclusion fails. Use [the initial restriction](../dual-triples/adjacent.md#1-restriction) to pass to a transformed lattice, still called $`\Lambda`$, a set $`Y`$ of primitive points with no two proportional and a family $`\mathcal L`$ of prime-index sublattices. After a subsequence let $`\omega`$ now denote the exponent from the actual determinant. Thus

```math
\begin{gathered}
d=\det\Lambda\asymp_* P^{-1-\omega},\qquad
J\ge1,\qquad J/2\le\tau\le\omega<2/3,\\
|\mathcal L|\asymp_*P^J,\qquad
|Y|\lesssim P^{2\tau},\qquad
1/2\le\|y\|_\infty\le1\ (y\in Y),\qquad |Y\cap L|\gtrsim P^\tau
  \quad(L\in\mathcal L).
\end{gathered} \tag{F1}
```

For the size lower bound on the retained family, let $`d_y`$ count members through $`y`$. From $`\gtrsim P^{J+\tau}`$ retained incidences, Cauchy–Schwarz and $`J>\tau`$ give $`\sum_y d_y(d_y-1)\gtrsim P^{2J}`$. Each pair of distinct members shares at most one point, as in the cited restriction, giving the claim.

Here $`\omega`$ can only decrease, and $`\tau\le\omega`$ follows again by triangulation since $`Y\cap L`$ spans the plane. All choices of exponents below can be made after further subsequences. We use maximum norm throughout.

For each $`L`$, its shortest length is at least $`\gtrsim P^{-\omega}`$ by taking a determinant against an independent point of $`Y\cap L`$, and is $`O((\det L)^{1/2})`$ by planar lattice reduction. Restrict to a common dyadic length range, retaining $`\asymp_*P^J`$ members, and write $`P^{-s_0+o(1)}`$ for this length, so

```math
\omega/2\le s_0\le\omega.
```

If $`s_0>\omega/2`$, the shortest vector is unique up to sign, since the determinant of an independent pair of such vectors would be smaller than $`\det L`$. Use one sign by taking the first nonzero coordinate positive. Partition the family into classes according to equality of these signed shortest vectors. If $`s_0=\omega/2`$, take singleton classes.

Call two members in different classes a cross pair. The following elementary bounds hold uniformly for these pairs.

1. All common vectors in the unit square lie on a single line through the origin, by $`\det(L\cap L')\asymp_*P^{1-\omega}`$. Moreover for **any** nonzero vector in that square the number of members containing it is $`\lesssim P^\tau`$. Indeed their sets of points of $`Y`$ outside its direction are mutually disjoint and each has size $`\gtrsim P^\tau`$.
2. A nonzero common vector in the square has length at least $`\gtrsim P^{-(\omega-s_0)}`$. For singleton classes with $`s_0=\omega/2`$ use the shortest length. For $`s_0>\omega/2`$ one can take a determinant with one of the two shortest vectors unless all three vectors are parallel. For this last case let $`y`$ be primitive in $`\Lambda`$ on that line. In an index-$`p`$ member the shortest vector there is $`y`$ or $`py`$, up to sign. The former and the latter lengths cannot be comparable up to subpowers. Distinct shortest vectors of comparable length on this line therefore require two different primes $`p,p'`$, and every common vector there has length at least $`p`$ times the shortest length in the other member. This grows by a power.

## 2. Trimming the pair sum

For a subfamily $`\mathcal F`$ write

```math
E(\mathcal F)=|\mathcal F|^2+
  \sum_{\substack{L,L'\in\mathcal F\\\text{cross pair}}}
\#\{n\in L\cap L':0<\|n\|\le1\}.
```

Use ordered pairs, keeping the classes from §1. Define $`Q_L(\mathcal F)`$ by counting the same quantities with first member $`L`$ fixed, including $`|\mathcal F|`$ from the first term.

We can pass to a family of comparable size satisfying

```math
\max_L Q_L(\mathcal F)\lesssim E(\mathcal F)/|\mathcal F|.
\tag{F2}
```

Indeed start with the full family and remove all members with $`Q_L`$ larger than the current average times $`A=\exp(\sqrt{\log P})`$. At most a fraction $`1/A`$ is removed. If the sum drops by a factor of more than $`A`$, repeat. Only $`O(\sqrt{\log P})`$ such drops are possible since the initial sum is polynomially bounded by §1. At the first smaller drop the resulting family satisfies (F2) with factor $`A^2`$, by monotonicity of each $`Q_L`$. We use this family henceforth, with

```math
E(\mathcal F)\asymp_* P^{2J+\delta},
  \qquad\delta\ge0.
```

We will choose a scale

```math
R\asymp_*P^{-\rho},\qquad 0<R\le1,\qquad
\delta\le\rho\le\omega-s_0
```

and work with $`\Lambda/R`$ and the corresponding members $`L/R`$. After this change put

```math
\Omega=\omega-2\rho,\qquad s=s_0-\rho.
```

The determinant of the ambient lattice becomes $`\asymp_*P^{-1-\Omega}`$, and the shortest lengths of the members become $`\asymp_*P^{-s}`$. Equality or strict inequality between $`s`$ and $`\Omega/2`$ is preserved.

## 3. The points at the new scale

We claim there is such a scale and a set $`X`$ at norms between $`1/2`$ and $`1`$ in the new unit square, primitive in the new ambient lattice with no two points proportional. For $`\asymp_*P^J`$ members we have

```math
|X|\lesssim P^{2a+\eta},\qquad |X\cap(L/R)|\gtrsim P^a,\qquad
0\le\eta\le\rho,\qquad J/2-\eta\le a\le\Omega,\qquad
J-a-\eta>0. \tag{F3}
```

If $`\delta=0`$ use $`R=1`$, $`X=Y`$, $`a=\tau`$ and $`\eta=\rho=0`$.

Suppose $`\delta>0`$. In each contributing cross pair take the signed shortest vector of its intersection in the square. By §1 its length is between $`P^{-(\omega-s_0)-o(1)}`$ and $`1`$. Its multiples account for all terms of the pair. Thus at some dyadic length $`R/2<\|y\|\le R`$, the number of cross pairs with such a shortest vector, divided by $`R`$, is $`\gtrsim P^{2J+\delta}`$. This already gives $`\delta\le\rho\le\omega-s_0`$.

We may require these vectors $`y`$ to be primitive in $`\Lambda`$. In fact write $`y=k y_0`$ for primitive $`y_0`$. In each member the first positive multiple of $`y_0`$ has multiplier $`1`$ or its prime index. Thus $`k`$ is the least common multiple of the two multipliers. If $`k>1`$ then $`\|y_0\|\lesssim P^{-1}`$. This precludes $`y_0`$ lying in either member by §1. Also $`k`$ cannot be the product of distinct primes since $`\|y_0\|\gtrsim d`$ by taking a determinant against an independent point in $`Y`$. Thus the two prime indices agree and $`k=p`$. For a given first member there is at most one such signed $`y_0`$, since two independent vectors of length $`\lesssim P^{-1}`$ in $`\Lambda`$ would violate its determinant bound. This leaves at most $`\lesssim P^\tau`$ second members by §1. Their total cost including the factor $`1/R`$ is

```math
\lesssim P^{J+\tau+\rho}=o(P^{2J}),
```

since $`\tau+\rho\le3\omega/2<1`$.

For each remaining primitive $`y`$ let $`D_y`$ count all members of $`\mathcal F`$ containing it. All distinct members counted here are cross pairs. Indeed in the case $`s_0>\omega/2`$ a pair in one class already shares its shortest vector, so it can only have $`y`$ on that line. This is impossible by primitivity and the strict power gap between $`\|y\|\asymp_*P^{-\rho}`$ and $`P^{-s_0+o(1)}`$. Consequently $`D_y(D_y-1)`$ is exactly the number of ordered cross pairs with shortest intersection vector $`y`$.

Retain one dyadic band $`D_y\asymp_*P^\lambda`$ with $`\gtrsim P^{2J+\delta}R`$ ordered pairs. Write $`P^{x+o(1)}`$ for the number of these $`y`$, put $`X=\{y/R\}`$ over this band, and define

```math
\eta=\rho-\delta,\qquad a=x+\lambda-J.
```

The matching upper bound on the number of pairs follows from $`E(\mathcal F)`$ by counting their multiples. Thus

```math
x+2\lambda=2J-\eta,\qquad x=2a+\eta,\qquad
a=J-\eta-\lambda.
```

By §1, $`\lambda\le\tau`$, so $`a\ge J-\rho-\tau>0`$. For each member containing such a $`y`$, its row in (F2) pays $`\gtrsim P^\lambda/R`$ for that point, since $`D_y\ge2`$. Contributions from different $`y`$ use distinct pairs. By (F2) each member therefore has $`\lesssim P^{J+\delta-\rho-\lambda}=P^{a+o(1)}`$ of the selected points. Since the total number of incidences is $`\asymp_*P^{J+a}`$, we can keep $`\asymp_*P^J`$ members each containing $`\gtrsim P^a`$ of them. Triangulation gives $`a\le\Omega`$ and therefore $`\lambda=J-a-\eta\ge J-\omega+\rho>0`$. Counting ordered pairs of distinct points in the same member, each counted at most once, gives $`J+2a\le4a+2\eta`$. This proves (F3).

## 4. The two moments

Use the letters $`\Lambda,L,\mathcal L`$ henceforth for the rescaled lattice, members and retained family. Let $`\nu=J-\Omega`$. For the [frequency count](smoothing.md#1-the-frequency-count) we have

```math
\sum_{\text{cross pairs}}\int_G m_L m_{L'}
  \lesssim P^{2\nu}. \tag{F4}
```

Indeed the count of vectors of a cross pair in the new square is at most one plus $`O(R)`$ times its old nonzero count, by counting multiples on the line from §1. Its sum over the pairs is $`\lesssim P^{2J}`$ because $`\rho\ge\delta`$. Majorize $`m_L`$ by including the omitted coset $`\Lambda^*`$ in the sum defining it. The Fourier coefficients of this larger nonnegative function are supported on $`L\cap[-1,1]^2`$ and bounded by $`O(\det L)`$, by periodizing $`\Phi`$. Parseval and the intersection count give (F4).

If $`s=\Omega/2`$, only the diagonal pairs remain. These have $`\lesssim P^\Omega`$ common vectors per pair by triangulation, giving $`\lesssim P^{J+\Omega}\lesssim P^{2J}`$ in total. Thus

```math
\int_G m^2\lesssim P^{2\nu},\qquad
\int_G m^4\lesssim P^{2\nu+2a+4\eta},
```

where the second estimate uses [the pointwise bound (1)](smoothing.md#1-the-frequency-count).

If $`s>\Omega/2`$, restrict to a common dyadic class size $`\asymp_* P^\sigma`$, retaining $`\asymp_*P^J`$ members. Also keep one of the two types according to whether the common shortest vector is primitive in $`\Lambda`$ or is $`p`$ times a primitive vector. This is a property of the class, since a nonprimitive shortest vector in an index-$`p`$ lattice can have only that multiplier. The bounds (F3) and (F4) persist, so we can use [the estimates for parallel classes](stars.md). They give

```math
\int_G m^2\lesssim P^{2\nu+J+2a-3\Omega-5\eta/2-\epsilon},
  \qquad \int_G m^4\lesssim P^{2\nu+2a+4\eta} \tag{F5}
```

for some fixed $`\epsilon>0`$.

## 5. Contradiction

The [averaging estimate](smoothing.md#1-the-frequency-count) applies since

```math
\zeta=\Omega-a\le\omega-J/2-\rho <1/6-\rho<a/2,
```

using (F3). Also $`J+1-3\Omega-3\eta\ge J+1-3\omega>0`$. The exponent allowance in [its test (3)](smoothing.md#1-the-frequency-count) above $`2\nu`$ is positive, since

```math
J+2a-3\Omega-5\eta/2
  \ge 2J-3\omega+6\rho-9\eta/2>0.
```

This gives the required bound on the second moment in both cases. For the fourth moment the exponent after taking the square root and multiplying by $`P^{-\zeta}`$ is at most $`\nu+2a+2\eta-\Omega`$. The gap to $`2\nu+J+2a-3\Omega-5\eta/2`$ equals $`2J-3\Omega-9\eta/2>0`$. Hence both parts of (3) hold with a sufficiently small fixed $`\epsilon>0`$. This contradiction proves the incidence lemma.
