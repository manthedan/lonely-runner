# Four steps from an unrestricted endpoint

[Choice of the two graphs](mixed.md#4-fixing-a-system) · [Candidate argument](candidates.md)

## 1. Concentration on fewer right vertices

Retain the notation $`k,c,D,e,d,r,\rho`$ and the graphs $`A,U`$ from Mixed §4. Here

```math
T\asymp_* P^{k+2.75},\qquad
r=k-1+c+e,\qquad d=D-e,\qquad \rho=.25+c+D,
  \qquad .25\le c\le 1.
```

First suppose $`d\ge .5`$. Apply [Candidates §1](candidates.md#1-the-records) to $`U`$ alone, using its edges also in the middle. Thus $`s=r`$, $`j=.75`$ and

```math
g=3-k+c+2D-e\ge 4-k+c
```

since $`2D-e=2d+e\ge1`$. This is positive and exceeds the exponent $`3.25-k`$ of $`P^6/T`$. Also $`P^4/T`$ saves a power. Thus (11) and (12) give

```math
W\lesssim P^{k-c}.
```

It follows that $`W^2/T`$ saves a power since $`k-2c-2.75<0`$. Consequently at each endpoint only one rational approximant from (12) occurs, across all retained pairs. Indeed for each possibility $`n/b`$ we have $`b\lesssim W`$ and $`|n-bu|\lesssim W/T`$. The cross determinant of two possibilities is zero.

Write $`J(b,U_0)`$ for the number of endpoints with this approximant of reduced denominator $`b`$ in the dyadic band

```math
U_0\le\max(1,T|u-n/b|)<2U_0.
```

For an endpoint pair of common denominator $`m`$ as in (12), $`m`$ is a multiple of $`b`$ and $`m U_0\lesssim W`$. Therefore the endpoint pair count is at most

```math
\lesssim \sum_{b,U_0}
  \frac{W}{b U_0}J(b,U_0)^2.
```

Indeed fix $`m`$, square the sum of endpoint counts over its divisors and eligible bands, use Cauchy–Schwarz with the subpower number of choices, then sum over multiples. By (11) this count is at least $`\gtrsim P^{r-2w} W`$ with $`w=1.25-\rho=1-c-D`$, since $`s+2(j+\rho)-4=r-2w`$. As $`\sum J(b,U_0)\lesssim P^r`$ by uniqueness, there is a band with

```math
J(b,U_0)\gtrsim b U_0 P^{-2w}. \tag{20}
```

Project by multiplying by $`r_2`$ to the original rows $`x_{*,1}`$ of this system. Put $`b'=b/(b,r_2)`$. Each projected row is within $`\lesssim U_0/X`$ of a fraction with reduced denominator $`b'`$. At a fixed such row this fraction is unique modulo one by $`b'U_0\lesssim W`$ and $`W/X`$ saving a power.

It has at most $`(b,r_2)`$ lifts to fractions of denominator $`b`$ on the circle. At each lifted fraction the possible left vertices are within $`\lesssim U_0/T`$ and satisfy $`\|r_2 u-x_{*,1}\|\lesssim 1/X`$. Thus their count is subpower by spacing, since $`r_2 U_0/T\lesssim W/X`$ saves a power. By (20), at least $`\gtrsim b' U_0 P^{-2w}`$ original rows of the restricted set lie in this band of approximations. This contradicts [Mixed (18)](mixed.md#2-adding-unrestricted-choices) with subpower slack since

```math
2w=2(1-c-D)<1-c
```

by $`D\ge .5`$ and $`c>0`$.

## 2. Mixed paths

Suppose $`d<.5`$. Keep $`U`$ and restrict $`A`$ to a common dyadic band of left degrees $`P^{j+o(1)}`$ retaining $`\gtrsim P^{k+.5-d}`$ selected edges. Since the original left count of $`A`$ is $`\lesssim P^k`$, we have

```math
j=.5-d+f>0,\qquad s=k-f,\qquad f\ge0,
```

where $`\asymp_*P^s`$ is the number of retained middle left vertices. At the right vertices used by $`A`$ the degree in $`U`$ is still $`\asymp_*P^\rho`$ with multiplicity $`\lesssim P^{.25}`$ at one label, negligible since $`\rho\ge .5`$.

Take $`l=.75`$ and $`\theta=1`$ in [Candidates](candidates.md). We have

```math
s+j+\rho=r+l+\theta,\qquad
g=3.5-k+f>\max(0,3.25-k).
```

Thus (13) and the path hypotheses hold. We obtain

```math
W\lesssim P^{k+.5-f},\qquad
W^2/T\lesssim P^{k-1.75-2f}.
```

Use $`\gamma=\max(0,k-1.75-2f)\le1.25`$.

If the construction gives one value matching $`\gtrsim L`$ legs on each of $`\gtrsim P^s`$ middle vertices, we have (8) for $`\gtrsim P^{s+j}`$ edges of $`A`$ by [Candidates §4](candidates.md#4-corresponding-right-values). Since $`s+j=k+.5-d`$ while the number of right vertices is $`\lesssim P^{k-.5-d}`$, some right vertex has $`\gtrsim P`$ such edges. Their labels have subpower multiplicity there by [Mixed §4](mixed.md#4-fixing-a-system). Thus [Systems §2](systems.md#2-returning-assignments-to-the-rows) gives a contradiction.

Otherwise (16) says

```math
.5\le\rho\le 2\max(0,k-2.75-2f)\le .5.
```

This forces

```math
k=3,\qquad c=.25,\qquad D=e=d=f=0,\qquad
j=\rho=.5,\qquad L=P. \tag{21}
```

## 3. Equality and residue transport

At each of $`\gtrsim P^3`$ middle vertices $`u`$ in (21), use the selected $`M`$ candidates of [Candidates §3](candidates.md#3-candidates-at-one-vertex), each matching $`\asymp B`$ legs. The bounds there now give

```math
B\asymp_*P^{.75},\qquad M\asymp_*P^{.5}
```

by (15) and $`MB^2\gtrsim P^2`$. Each leg matches at most $`\lesssim P^{.25}`$ candidates by the lattice count at (15).

For an edge of $`U`$ with label $`h`$ and branch $`J`$ at $`v`$, give $`v`$ the residue $`-J\bmod h`$ at the prime $`h`$. Use each pair of a prime and a residue just once. Thus each right vertex has $`\lesssim P^{.5}`$ such pairs, with $`\lesssim P^{.25}`$ residues at one prime, and a pair accounts for only subpower many $`U`$ edges there. A leg from $`u`$ through an edge of $`A`$ with branch $`I`$ and label $`q`$ takes this residue at $`v`$ back to $`(I-J)/q\bmod h`$ at $`u`$.

At $`u`$ retain only pairs of a prime and residue obtained from $`\gtrsim P^{.5}`$ legs in this way. We justify a common subpower threshold preserving $`\gtrsim P`$ legs. Count triples consisting of a leg and two distinct selected candidates matching the leg. There are $`\gtrsim P^{1.5}`$ such triples by Cauchy–Schwarz over $`\lesssim P`$ legs with $`\gtrsim P^{1.25}`$ matches in all.

Use only legs with $`h\ne q`$ throughout, as in (14). Each ordered pair of candidates fixes the prime and residue up to subpowers by its nonzero cross determinant. Therefore those prime and residue pairs with too few legs can be discarded while retaining at least half the triples. Each retained leg accounts for $`\lesssim P^{.5}`$ triples, giving the claimed leg count.

The list at $`u`$ has size $`\lesssim P^{.5}`$ by the leg threshold. At one prime $`h`$ there are $`\lesssim P^{.75}`$ legs by the degree of $`u`$ and the multiplicity bound in $`U`$. Thus $`u`$ has at most $`\lesssim P^{.25}`$ retained residues at each $`h`$.

Use edges of $`A`$ to join a residue $`d_u`$ at $`u`$ to a residue $`d_v`$ at $`v`$ for the same prime $`h\ne q`$ when

```math
d_v=q d_u-I\bmod h. \tag{22}
```

For a fixed edge and prime this matching is injective in either direction. Each retained leg gives such a match, with subpower multiplicity by the branch count in $`U`$. Thus we have $`\gtrsim P^{4}`$ matches across edges, using the $`\gtrsim P^3`$ middle vertices.

We finish by [following these residues on longer paths](residues.md).
