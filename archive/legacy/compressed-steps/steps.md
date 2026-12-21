# Restricting the steps at one anchor

[Main results and proof index](README.md)

Use [the determinant projection](../anchor-determinants/incidences.md#1-a-neighborhood-with-one-prime-per-lattice). We prove the strengthened lemma of [the statement](README.md#1-lattice-bound).

## 1. One common divisor for each target lattice

Assume the incidence bound fails. Use the first section of the cited proof with

```math
J\ge1,\qquad 0<\tau\le\omega<3/5,\qquad
\lambda=J-\tau>\omega/2.
```

That section uses only $`\lambda>\omega/2`$ and $`\omega<1`$. Thus $`B=[-1,1]^2`$ in transformed coordinates and there is a primitive anchor $`y`$. For the linear form

```math
D(x)=\frac{\det(y,x)}{\det\Lambda}
```

and the set $`S`$ of neighbors in one norm shell, the values $`D(x)`$ have bounded multiplicity on $`S`$. Each $`x\in S`$ has

```math
D(x)=p_x m_x,\qquad p_x\asymp_*P,\quad
0<|m_x|\lesssim P^\omega,
\tag{2}
```

with all the $`p_x`$ belonging to one list of $`\lesssim P^\lambda`$ primes.

There are $`\lesssim P^J`$ target lattices $`L`$ not through $`y`$, with $`A_L=S\cap L`$ satisfying

```math
|A_L|\gtrsim P^\lambda,\qquad \sum_L |A_L|\gtrsim P^{J+\lambda}.
```

Within any one $`A_L`$ the primes in (2) are distinct. Each such $`L`$ has determinant $`\gtrsim P^{-\omega}`$, so its count of primitive points in $`B`$ gives $`\lambda\le\omega`$ by triangulation. This count uses that $`A_L`$ spans the plane, since it has growing size with no two proportional. Moreover $`D(L)=\mathbb Z`$. Indeed $`D(\Lambda)=\mathbb Z`$ by primitivity, and the order of $`y`$ modulo $`L`$ equals the prime index of $`L`$ because $`y\notin L`$. Thus $`L+\mathbb Z y=\Lambda`$.

Choose $`0<\epsilon<3-5\omega`$, and let $`T\lesssim1`$ bound divisor counts of positive integers up to $`P^{10}`$. For each $`L`$ start with $`g=1`$ and $`A=A_L`$. While there is an integer $`e>P^\epsilon`$ such that $`ge\mid D(x)`$ for at least $`|A|/(2T)`$ of its points, keep those points and replace $`g`$ by $`ge`$. After boundedly many steps this terminates since $`0<|D(x)|\le P^{10}`$. We have kept $`|A|\gtrsim|A_L|`$ uniformly. Work in

```math
L_g=\{x\in L:g\mid D(x)\}
```

of index $`g`$ in $`L`$. For any $`h\in L_g`$ with $`0<|D(h)|\le P^{10}`$, at least half the points $`x\in A`$ satisfy

```math
\gcd(D(x),D(h))\le gP^\epsilon.
\tag{3}
```

This follows by taking the union over divisors above $`P^\epsilon`$ of $`|D(h)|/g`$. The points retained in (3) may vary with $`h`$.

## 2. Small steps and the common factor of three multipliers

Use a reduced basis of $`L_g`$ for the points of $`A`$, as in [the planar box argument](../paired-lattices/lattices.md#1-choosing-the-two-basis-directions). In integer coordinates this puts $`A`$ in a box of side parameters $`I\ge I'\ge1`$, with basis vectors of norms $`O(1/I)`$ and $`O(1/I')`$ respectively and

```math
V=I I'\lesssim P^\omega/g,\qquad
Z=\lceil 1000V/|A|\rceil\lesssim P^{\omega-\lambda}/g.
\tag{4}
```

We identify integer vectors in these coordinates with their images under the basis map.

As in [the short step count](../anchor-determinants/incidences.md#2-the-number-of-short-relations), there are $`\gg V/Z^2`$ nonzero steps $`h`$ of coordinate sizes at most $`I/Z,I'/Z`$, since $`I/Z`$ grows by a power. Their physical norms are bounded. Thus $`|D(h)|\le P^{10}`$ since $`|B|/\det\Lambda\lesssim P^{1+\omega}`$. Also $`D(h)\ne0`$. Otherwise $`h`$ is a nonzero multiple of $`y`$ by primitivity. That multiple is divisible by the prime index of $`L`$ because $`y\notin L`$. But $`\|y\|\gtrsim P^{-\omega}`$ by the original shell choice, so $`h`$ cannot have bounded norm.

For every such step use only the points in (3) at that step. Over starts $`u`$ in the doubled box and indices $`1\le i\le Z`$ these points occur at least $`Z|A|/2`$ times as $`u+i h`$. The same cubic mean argument gives $`\gg |A|^3/V`$ records

```math
x_1=u+i h,\quad x_2=u+j h,\quad x_3=u+k h,\qquad
a=j-i,\quad b=k-j,\qquad 1\le i<j<k\le Z
```

counting just $`(x_1,x_2,x_3,a,b)`$. In detail, starts with fewer than three indices contribute at most $`50V`$. Each step gives $`\gg Z^3 |A|^3/V^2`$ ordered choices of a start and three increasing indices. Each record determines the step, leaving at most $`Z`$ starts. Distinct target lattices give disjoint records by intersection. By (4), even ignoring the gain of $`g`$ in the volume and using $`|A|\gtrsim P^\lambda`$, the total count is

```math
\gtrsim P^{J+3\lambda-\omega}.
\tag{5}
```

Write $`p_i=p_{x_i}`$ and $`m_i=m_{x_i}`$. Applying $`D`$ to $`b x_1-(a+b)x_2+a x_3=0`$ gives

```math
b p_1 m_1-(a+b)p_2 m_2+a p_3 m_3=0.
\tag{6}
```

The gcd of the three $`m_i`$ divides each $`D(x_i)`$, so divides $`D(x_1),aD(h),bD(h)`$. With $`d=\gcd(a,b)`$ this implies

```math
\gcd(m_1,m_2,m_3)\le d g P^\epsilon
\tag{7}
```

by (3) for $`x_1`$.

## 3. The planar count

Band the records by $`G\le g<2G`$ dyadically. In one band use a common upper bound $`U\lesssim P^{\omega-\lambda}/G`$ for $`a,b`$ by (4). Fix $`p_1,p_2,p_3`$ in their common list and fix $`a,b`$. Since the primes are distinct and exceed $`a+b`$ for large $`P`$, dividing (6) by $`d`$ gives a primitive row with largest absolute entry

```math
\asymp_* P\max(a,b)/d.
```

The number of possible $`(m_1,m_2,m_3)`$ is at most

```math
\lesssim P^{2\omega-1}\frac{d}{\max(a,b)}
  + d G P^\epsilon.
\tag{8}
```

Indeed projecting away the coordinate at that largest entry puts the two remaining coordinates in a lattice of index its absolute value, by the resulting surjective congruence. The projection is one-to-one on solutions. If the vectors span the plane, triangulation in the box of area $`\lesssim P^{2\omega}`$ gives the first bound. Otherwise all nonzero solutions under consideration are integer multiples of one primitive triple, and (7) gives the second bound. The primes and $`m_i`$ leave only boundedly many choices of the $`x_i`$ by (2) and the shell bound. In particular no factor for the number of possible $`g`$ is required.

Summing over $`1\le a,b\le U`$ costs at most $`\lesssim U`$ for $`d/\max(a,b)`$ and $`\lesssim U^2`$ for $`d`$. This follows by first fixing $`d`$ and counting pairs by the maximum after division by $`d`$. With the primes and the subpower number of bands included, (8) gives

```math
\begin{aligned}
  \#\{\text{records}\}
  &\lesssim P^{3\lambda}
    \left(P^{2\omega-1+\omega-\lambda}
    + P^{2(\omega-\lambda)+\epsilon}\right).
\end{aligned}
```

Both exponents are strictly below that of (5). Indeed $`J+\lambda+1-4\omega\ge 3-5\omega>0`$ and $`J+2\lambda-3\omega\ge 3-5\omega>\epsilon`$. This proves the lemma.
