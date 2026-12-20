# How finely a third lattice vector samples a plane

[Statement](README.md) · [Numerator masks](weights.md)

## 1. The integer row

Use the two side lengths $`L_1 L_2=N`$, the primitive speed row $`s`$ and the rational lifts of [the theorem](README.md#1-results). Write $`z/L`$ for componentwise division, $`\|z\|_L=|z/L|`$ for Euclidean length in these coordinates and $`[z,w]`$ for the determinant. Use three independent choices of labels with counting mass $`1/N`$ per label in each position. The first two have lifts

```math
z_i=J_i/b_i,\qquad J_i=c_i w_i,\qquad
b_i,c_i>0,\quad (b_i,c_i)=1,\qquad w_i\in\mathbb Z^2\ \text{primitive}.
```

Take the third lift $`z_3=j`$ integral with $`\|j\|_L\ll1`$. We have $`s\cdot z_i=v_i\asymp NH`$ in all three positions. Assume at least one of the first two lists has additive energy $`o(N^3)`$. Fix

```math
A_i=\max(1,\|z_i\|_L),\quad M_i=b_i A_i,\quad
M\le\max(M_1,M_2)<2M
```

with $`M`$ dyadic. Thus $`1\le M\le N^{o(1)}`$. The mass with $`M\le C`$ is $`o(1)`$ for each fixed $`C`$. Indeed this places the labels of the sparse role in a fixed union of rank-two boxes with pair sumset of size $`O_C(N)`$, by clearing the bounded denominators. A positive proportion there contradicts Cauchy–Schwarz on equal sums.

For rank two let $`r`$ be the primitive integer row of the relation $`\sum_i r_i z_i=0`$ with sign chosen arbitrarily. Put $`R=|r|/N`$.

**Lemma 1.** Outside a set of triples of mass $`o(1)`$ all pairs are linearly independent and

```math
R\ge M^\gamma,\qquad
(v_1,v_2),\ (r_1,r_3),\ (r_2,r_3)\le M^{C_0} \tag{1}
```

for absolute constants $`\gamma>0,C_0<\infty`$. Only the two gcds with $`r_3`$ are needed.

We give bounds summable over the large dyadic $`M`$. Put $`L_*=\min L_i`$, bounded below by a fixed power of $`N`$. We write $`O(N^{-\sigma})`$ for power errors, decreasing $`\sigma>0`$ as needed. Discard $`c_i>M^5`$ at cost $`O(M^{-2})+O(N^{-\sigma})`$. Indeed for two nonzero coordinates there are $`O(N M^2/c_i^2)`$ choices per denominator and content, by counting the two coordinates of $`w_i`$. The two axes cost $`O(N^{1+o(1)}/L_*)`$ choices of $`J_i`$ per denominator.

For the remaining labels the number of candidates with given $`b_i,c_i`$ is

```math
\ll NM/c_i^2 + N^{1-\sigma}. \tag{2}
```

Indeed in the scaled coordinates $`w_i/L`$ use the disk of radius $`2M/c_i`$ and the strip $`|s\cdot w_i|\ll NH b_i/c_i`$. The scaled area is $`O(M b_i/c_i^2)`$. The condition $`b_i\mid s\cdot w_i`$ selects $`b_i`$ classes modulo $`b_i`$ by primitivity. Counting cells of side $`b_i`$ in the original integer coordinates gives (2) with a boundary error $`O(N^{1+o(1)}/L_*)`$.

Linear dependence of any two vectors now costs $`O(N^{-\sigma})`$ mass. The primitive directions are fixed up to sign after choosing the first label. There are only subpower many choices of the first two contents and denominators. In the third role a line has $`O(1+\max L_i)`$ choices.

## 2. The common contents

The integer minors giving $`r`$ before primitive reduction can be taken to be

```math
b_1 c_2 [w_2,j],\quad b_2 c_1 [j,w_1],\quad c_1 c_2 [w_1,w_2].
```

Let $`G=(b_1c_2,b_2c_1)=(b_1,b_2)(c_1,c_2)`$. In particular $`G`$ need not divide the third minor. Take $`A=\max(A_1,A_2)`$ and put

```math
U=\frac{b_1b_2 A}{G}=\frac{\operatorname{lcm}(b_1,b_2)A}{(c_1,c_2)}.
```

Fix $`\beta=1/20`$. The event $`U\le M^\beta`$ costs $`O(M^{-\beta})+O(N^{-\sigma})`$. On this event $`c=(c_1,c_2)\ge M^{1-\beta}`$. Fixing label one, we have $`M^{o_M(1)}`$ choices for $`c`$ by divisors of $`c_1\le M^5`$, where $`o_M(1)`$ tends to zero with $`M`$ alone. For fixed $`b_2`$ summing (2) over multiples of $`c`$ costs mass

```math
O(M/c^2)+O(N^{-\sigma}).
```

For $`c\ge M^{1+\beta}`$ this suffices even summing over all $`b_2`$. The same is true at the lower cutoff for $`c`$ if $`b_2\le M^{1-4\beta}`$. By symmetry we may therefore assume $`b_i>M^{1-4\beta}`$ for both positions and $`c<M^{1+\beta}`$. But $`\operatorname{lcm}(b_1,b_2)\le M^{1+2\beta}`$, so $`b_2/(b_1,b_2)\le M^{6\beta}`$. There are at most $`M^{6\beta+o_M(1)}`$ choices for $`b_2`$ with the divisor choice included. This proves the claim.

## 3. Gcds with the last vector

Write $`D=|[w_1,w_2]|`$, now nonzero. For any fixed $`a>0`$, except at mass $`O_a(M^{-\sigma_a})+O(N^{-\sigma})`$ for some $`\sigma_a>0`$, one has

```math
\big(D,[w_1,j]\big),\quad\big(D,[w_2,j]\big)\le M^a. \tag{3}
```

Here $`a`$ can be arbitrarily small. First, for each fixed primitive $`w_i`$ and $`d\mid D`$, $`d\le N^\xi`$ for a sufficiently small fixed $`\xi>0`$, the mass of $`j`$ with $`d\mid[w_i,j]`$ is $`O(1/d)`$ by the residue count, since $`d<L_*`$.

For larger $`d`$ the count is $`O(1/d+1/L_*)`$ in the same units. In fact fixing $`j_1`$ requires $`(d,w_{i,1})\mid j_1`$ and then puts $`j_2`$ in one class modulo $`d/(d,w_{i,1})`$. The divisor bound on $`D`$ thus allows us to ignore the larger $`d`$. For a fixed pair the remaining cost of violating (3) is bounded by a constant times

```math
M^{-a/2} S(D),\qquad S(D)=\sum_{d\mid D} d^{-1/2}.
```

All fixed positive integral moments of $`S(D)`$ over the first two roles have the **same** polynomial loss in $`M`$. More precisely, at fixed first label and fixed $`k\ge1`$,

```math
\frac1N\sum_{v_2:\ D\ne0} S(D)^k\ll_k M^8. \tag{4}
```

We may sum over all $`b_2\le2M`$, $`c_2\le M^5`$ and the full box $`\|w_2\|_L\le2M`$. Expand $`S(D)^k=\sum_{e\mid D} h_k(e)`$, grouping tuples of divisors by their lcm. Then $`0\le h_k(e)\le\tau(e)^k/\sqrt e`$, with $`\tau`$ the divisor function. For $`e\le N^\xi`$ use the residue count for $`[w_1,w_2]`$, at cost $`O(M^2/e)`$, and the convergence of $`\sum_e h_k(e)/e`$. For larger $`e`$ the divisor sum itself saves a power pointwise. This proves (4). Applying Hölder back on the actual list of bounded mass, choose $`k>32/a`$. This proves (3) including the stated exceptional set.

The same estimate (3) holds with $`D`$ replaced by $`D'=c_1 c_2 D`$. Indeed $`S(D')\le S(c_1 c_2)S(D)`$ and $`S(c_1 c_2)\le M^{o_M(1)}`$. Use this version with $`a=\beta/8`$. The gcd of the three minors is then at most $`G M^{2a}`$, since at every prime one of the first two prefactors after division by $`G`$ is a unit. The same bounds without removing $`G`$ show that $`(r_i,r_3)\le 2M^{6+a}`$ for $`i=1,2`$.

For the index $`i`$ with $`A_i=A`$, $`\|z_i\|_L\gg A`$ by the speed lower bound. Outside another set of mass $`O(M^{-a})+O(N^{-\sigma})`$, we have $`|[z_i,j]|\ge N A M^{-a}`$. This follows by the area of a strip of width $`O(M^{-a})`$ in the scaled box for $`j`$ and the boundary error. Hence

```math
R \ge \frac{b_1 b_2 A}{G M^{3a}}> M^{\beta-3a}.
```

Finally if $`d`$ divides two speeds in the first two positions of a surviving triple, the lattice $`d\mid s\cdot J`$ of index $`d`$ contains two independent vectors in $`\|J\|_L\le2M`$. It has $`O(N M^2/d)`$ vectors in this box. Indeed translate the half-open parallelogram of the two vectors by each of those lattice points. The translates fit in the tripled box with multiplicity at most the index of the sublattice spanned by the two vectors. Comparing areas proves the bound. Counting also denominators, each role thus costs $`O(M^3/d)`$. Summing the product over $`d>M^{10}`$ costs $`O(M^{-4})`$.

Sum the power errors over the dyadic scales. The bounds with negative powers of $`M`$ have arbitrarily small sum after a sufficiently large fixed cutoff, and smaller scales have vanishing mass by §1. This proves Lemma 1, for instance with $`\gamma=1/40`$, $`C_0=12`$.

## 4. The other pairs

The conclusion extends to all three pairwise gcds among the speeds and all three among the entries of $`r`$, changing $`C_0`$ to 30. For a pair involving the third speed use the last lattice count in §3, with denominator one and a bounded box in its position. For $`(r_1,r_2)`$, remove third vectors of content greater than $`M`$, at mass cost $`O(1/M)+O(N^{-\sigma})`$ by the same box count as in §1. Put $`j=e j_0`$ with $`j_0`$ primitive. Then the gcd of $`[w_1,j_0]`$ and $`[w_2,j_0]`$ divides $`D`$, as is seen by making $`j_0`$ a basis vector. It is therefore at most $`M^a`$ by (3). Multiplying by $`e`$ and both prefactors in §2 costs $`O(M^{13})`$. This gives the asserted extension.
