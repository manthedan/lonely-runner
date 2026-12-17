# Coefficient ratios at arbitrary height

[Main results and proof index](README.md)

This result is independent of the [absolute height exponent](README.md). It uses the [short-relations theorem](../short-relations/README.md) only for its application to almost-covers.

## 1. A squared bound for the loads of rational ratios

Let $`V`$ be a set of $`n\le N`$ distinct positive integers with **no height restriction**. Put

```math
E=\#\{(x,y,z,w)\in V^4:x+y=z+w\}.
```

Consider ordered triples $`(x,y,z)\in V^3`$ satisfying

```math
ax+by+cz=0,\qquad abc\ne0,\qquad
h=\max(|a|,|b|,|c|)\le N^B
```

with integer coefficients and fixed $`B>0`$. Give each such labeled triple a nonnegative weight at most $`1/h`$, counting all copies with the same labels and coefficients together. Primitivity, uniqueness of the relation on a triple and pairwise load constraints are unnecessary. Let $`R_s`$ be the sum of the weights with $`a/b=s`$.

**Ratio estimate.** Uniformly over these data,

```math
\sum_s R_s^2\le N^{o(1)} n E. \tag{1}
```

The same conclusion holds for either other pair of coefficient positions. More generally one may replace $`a/b`$ by any specified ordering of a pair of the coefficients.

The key is an additive energy estimate for a multiplicative convolution, retaining the multiplicities of all products.

## 2. Dilation and additive energy

Write $`\lesssim`$ for an $`N^{o(1)}`$ loss depending on fixed polynomial cutoffs. For a trigonometric polynomial $`P`$ with zero mean and at most $`N^{O(1)}`$ nonzero Fourier coefficients, and integers $`1\le a\le D`$ for $`D\le N^{O(1)}`$ with arbitrary complex weights $`\alpha_a`$, we have

```math
\left\|\sum_a \alpha_a P(a\theta)\right\|_2^2
  \lesssim \|\alpha\|_2^2\,\|P\|_2^2. \tag{2}
```

Norms on the circle use Haar probability and coefficient norms use counting measure. The bound (2) requires no cutoff on the Fourier support beyond its cardinality. Indeed treat positive and negative frequencies separately. On the positive ones let $`c_m`$ be the coefficients of $`P`$. Use independent uniform unit complex values on the finitely many relevant primes, extended to a completely multiplicative character $`\chi`$ on positive integers. By unique factorization and orthogonality the norm squared in (2) is the mean square of

```math
\left(\sum_a\alpha_a\chi(a)\right)
  \left(\sum_m c_m\chi(m)\right).
```

For each fixed integer $`r\ge2`$ the $`2r`$-th moment of the first factor is at most $`N^{o(1)}\|\alpha\|_2^{2r}`$. Group ordered $`r`$-fold products by their integer value, and apply Cauchy in each group, which has size $`N^{o(1)}`$ by the divisor bound on $`D^r`$. The squared $`L^{2r/(r-1)}`$ norm of the other factor is at most $`|\operatorname{supp} c|^{1/r}\|c\|_2^2`$ by interpolation with the supremum. Apply Hölder and then take $`r`$ arbitrarily large. The argument is a weighted form of [multiplicative expansion](../polynomial-height/README.md).

Put $`F(\theta)=\sum_{v\in V}\exp(2\pi i v\theta)`$, $`\|F\|_4^4=E`$, and $`U_\alpha=\sum_a\alpha_a F(a\theta)`$. We have

```math
\|U_\alpha\|_2^2\lesssim n\|\alpha\|_2^2,\qquad
\|U_\alpha\|_4^4\lesssim d E\|\alpha\|_2^4,\qquad
d=|\operatorname{supp}\alpha|. \tag{3}
```

The first is (2). To prove the second take $`\|\alpha\|_2=1`$ and put

```math
C(\theta)=\sum_{a\in\operatorname{supp}\alpha}
(|F(a\theta)|^2-n).
```

By (2) on the nonzero differences, $`\|C\|_2^2\lesssim dE`$. Pointwise $`|U_\alpha|^2\le dn+C`$ by Cauchy. On $`|U_\alpha|^2\le2dn`$, the fourth integral costs at most $`2dn\|U_\alpha\|_2^2\lesssim dn^2\le dE`$. On the remaining set $`|U_\alpha|^2\le2C`$, giving the result. For the counting measure on any multiplier set $`A\subset [1,D]`$, (3) in particular says that the additive energy of the multiset $`AV`$ is at most $`N^{o(1)} |A|^3 E(V)`$.

We also use a bilinear estimate. For an arbitrary matrix $`M=(M_{pq})_{1\le p,q\le D}`$ and either choice of signs put

```math
W(\theta)=\sum_{p,q}M_{pq} F(\pm p\theta) F(\pm q\theta).
```

Then

```math
\|W\|_2^2\lesssim D E\sum_{p,q}|M_{pq}|^2. \tag{4}
```

In fact by Cauchy

```math
|W|^2\le\left(Dn+\sum_{p=1}^D(|F(p\theta)|^2-n)\right)
\sum_{p=1}^D |U_{M_p}(\pm\theta)|^2,
```

with $`M_p`$ the $`p`$-th row. The constant term on integration costs $`\lesssim Dn^2\sum_p\|M_p\|_2^2`$. For the other term the centered sum has second norm $`\lesssim\sqrt{DE}`$ by (2). The sum over rows of the fourth norms squared is $`\lesssim\sqrt{DE}\sum_p\|M_p\|_2^2`$ by (3). Cauchy on the circle proves (4).

## 3. Proof of the ratio estimate

Test the nonnegative $`R_s`$ against nonnegative $`b_s`$ with $`\sum b_s^2=1`$. Separate the signs of $`a,b,c`$, then work on dyadic ranges

```math
H/2<h\le H,\qquad D/2<\max(p,q)\le D,\qquad
|a|=dp,\quad |b|=dq,\quad (p,q)=1.
```

Thus $`d\le2H/D`$ and $`|c|\le H`$. In the matrix of (4) take $`M_{pq}=b_{\pm p/q}`$ on those primitive pairs in the dyadic range, with the prescribed ratio sign, and zero elsewhere. Its squared coefficient sum is at most one because the ratios are reduced. By nonnegativity the tested weight on this part is at most

```math
\frac{2}{H}\int_{\mathbb T}
  \left(\sum_{1\le d\le2H/D} W(d\theta)\right)
  \left(\sum_{1\le c'\le H} F(\pm c'\theta)\right)
\,d\theta.
```

This simply counts all the allowed equations after dropping the remaining height cutoffs. The second factor has mean zero. In the first factor we can therefore subtract the mean of $`W`$ before applying (2). Its Fourier support has polynomial cardinality, at most $`D^2 n^2`$. By Cauchy, (2), (3) and (4), the last display is

```math
\lesssim H^{-1} \sqrt{(H/D)DE}\sqrt{Hn}
  =\sqrt{nE}.
```

The number of parts costs only logarithms. Duality on the ratio weights proves (1).

**Different sets in the three roles.** For sets $`V_i`$ of sizes $`n_i\le N`$ and energies $`E_i`$, the proof gives

```math
\sum_s R_s^2\lesssim n_3\sqrt{E_1E_2}.
```

Indeed the two terms in the proof of (4) are now bounded by $`D n_1 n_2\sum_p\|M_p\|_2^2`$ and $`D\sqrt{E_1E_2}\sum_p\|M_p\|_2^2`$ up to subpowers. Use $`n_1n_2\le\sqrt{E_1E_2}`$, then the second factor in the last display uses $`n_3`$.

## 4. Consequences for an almost-cover of low energy

For $`\mathcal S\subset\mathbb Q^\times`$ finite the weight using ratios in $`\mathcal S`$ is at most $`N^{o(1)}\sqrt{|\mathcal S| n E}`$. The reduced height of $`s=\pm p/q`$, with $`p,q`$ positive and coprime, is $`\max(p,q)`$. Ratios of reduced height at most $`D`$ number $`O(D^2)`$, so these cost at most $`N^{o(1)}D\sqrt{nE}`$ in all. This controls each pair of positions independently even if the original coefficients have large common factors within the pair.

**Theorem 2.** Suppose $`p_N(V)\to0`$ and $`E(V)\le N^{3-\kappa}`$ for a fixed $`\kappa>0`$. Apply the [short-relations theorem](../short-relations/README.md). It gives ordered triples $`(x,y,z)`$ from three disjoint subsets of $`V`$, with one primitive relation of height $`h\le KN`$ per triple and weights satisfying

```math
\sum w\gg N^2,\qquad 0\le w(x,y,z)\le1/h,\qquad
\sum_z w(x,y,z)\le1,\qquad \sum_y w(x,y,z)\le1.
```

Here $`K`$ is absolute and missing triples have weight zero. Apply (1) with $`B=2`$ for large $`N`$. The family has the following properties.

* Any chosen set of at most $`N^{\kappa-\epsilon}`$ reduced ratios in any one pair of coefficient positions carries $`o(N^2)`$ weight for each fixed $`\epsilon>0`$. In particular each of the three ratio projections requires at least $`N^{\kappa-o(1)}`$ distinct values.
* After deleting $`o(N^2)`$ weight all **three** ratios have reduced height at least $`N^{\kappa/2-o(1)}`$ simultaneously. Indeed remove the three exceptional events just bounded, taking the exponent loss to zero slowly.
* The surviving triples number at least $`N^{2+\kappa/2-o(1)}`$, since they have weight at most $`N^{-\kappa/2+o(1)}`$ and that family uses at most one relation per triple. A positive fraction of the speeds in the distinguished position still have linear matchings of partners, by the same two pair caps and greedy extraction as in the short-relations theorem.

If additionally all speeds are at most $`N^A`$ with fixed $`A`$, then for any fixed pair $`x,y`$ and ratio $`s`$ of the corresponding coefficients the surviving weight is at most $`N^{-\kappa/2+o(1)}`$. In fact write the primitive relation as

```math
d(px\pm qy)=\pm c z,\qquad (c,d)=1,
```

with $`\max(p,q)`$ the reduced height $`D_s`$. Use positive $`c,d`$ and fixed signs. Since $`px\pm qy\ne0`$, $`c`$ divides this nonzero polynomially bounded integer and has $`N^{o(1)}`$ choices. For fixed $`c,d`$ there is at most one $`z`$ and its weight is at most $`1/(dD_s)`$. Summing over $`d\le KN`$ proves the claim. In particular for either capped pair there are $`\gg N^2`$ fixed ordered speed pairs each requiring $`N^{\kappa/2-o(1)}`$ distinct coefficient ratios, since each pair carries total weight at most one. No height bound is needed for the preceding global assertions.

## 5. Sharpness for unrestricted loads

The square estimate cannot gain a fixed power for all relation families. The following polynomial-height examples attain the exponent even at growing coefficient heights. For any fixed $`B>0`$ choose a fixed integer $`m\ge\max(5,\lceil 1/B\rceil)`$. Take integers $`H\to\infty`$, $`L=H^m`$ and $`N=HL`$, so $`H\le N^B`$. Use $`H`$ blocks $`q_i[1,L]`$ for $`i=1,\ldots,H`$ with

```math
J=10 L H^3,\qquad q_i=1+iJ+i^2J^2+i^3J^3.
```

All speeds are $`O(L^4H^{12})`$, hence at most $`N^6`$ for large $`H`$. In an equality of two sums of at most two speeds apiece, each base-$`J`$ digit agrees since there are no carries. For the at most four distinct block indices involved this means that the signed coefficients have vanishing moments of orders zero through three. By the Vandermonde determinant they vanish separately. Thus the blocks are disjoint. Within one block the numbers of representations of successive sums are $`1,2,\ldots,L,\ldots,2,1`$. For each ordered pair from distinct blocks there are exactly two permutations on the other side. Hence

```math
E(V)=H(2L^3+L)/3+2H(H-1)L^2\asymp HL^3=N^3/H^2.
```

In each block take the equations $`a x+b y=c z`$ after division by its common factor, with $`H/2<a,b,c\le H`$ and $`(a,c)=1`$. There are $`\gg H^3`$ such coefficient triples. For instance, the number of pairs $`(a,c)`$ in this half interval with some common divisor is at most $`\sum_{d=2}^H (H/(2d)+1)^2`$, which is at most $`(\sum_{d=2}^\infty d^{-2}) H^2/4+O(H\log H)`$, with $`\sum_{d=2}^\infty d^{-2}<1`$. Take $`x,y\in[L/10,L/5]`$. For each $`y`$, the congruence $`ax=-by\bmod c`$ gives $`\gg L/H`$ choices for $`x`$, all with $`z`$ integral and in $`[1,L]`$. We may require $`\gcd(x,y)\le L/(100H^2)`$, losing at most $`O(LH^2)`$ pairs for each fixed coefficient triple by summing $`L^2/d^2`$ over larger divisors. We may also discard all coincidences among $`x,y,z`$, costing $`O(L)`$ pairs.

On these triples no other linearly independent relation of height $`\le H`$ is possible. The cross product of two such relations has entries at most $`2H^2`$ and is an integer multiple of the primitive speed vector, whose first entry is at least $`10H^2`$. Thus the primitive relation with these signs is unique. Weighting each of the $`\gg H\cdot H^3\cdot L^2/H`$ surviving triples by $`1/H`$ gives total weight $`\gg N^2`$. There are only $`O(H^2)`$ ratios, so $`\sum_s R_s^2\gg N^4/H^2\asymp NE`$ by Cauchy.

These examples violate the pair caps, since the support of the pairs within blocks has size at most $`HL^2=N^2/H`$. They demonstrate sharpness for unrestricted weights in (1). No assertion of almost-coverage is made for these examples.

## Checks

Run `python3 -IB check_ratios.py` here with Python 3.10 or later. The finite checks exercise the reduced-ratio Fourier counting identity for 384 signed tests with 67,328 equations, 6,419 progression equations, 128 exact block energies and 200 weighted energy identities. The subpower estimates and the asymptotic sharpness assertion use the arguments above.
