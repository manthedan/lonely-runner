# Arbitrary integer heights

[Main results and proof index](README.md)

We keep the family of full exponent in [Theorem 1](README.md#1-statement), removing the upper bound on the speeds. We prove [the divided progression conclusion](divided.md). This chapter gives planar coordinates of bounded rational height even if the original integers have no height bound.

## 1. Two rational coordinates or one

Use the [complete box count](box.md#2-a-common-parallelogram) to fix one edge $`(x_0,y_0,z_0)`$ so that $`N^{3-o(1)}`$ triples of other labels give all eight edges with these anchors. Restrict to those triples. At each retained label $`v`$ the two anchors from the other modes occur with $`v`$ in an edge. Since all coefficients are nonzero, solving this edge and the anchor relation gives

```math
v=U_v x_0+V_v y_0
```

with $`U_v,V_v`$ rational of polynomial height. Use one choice at each label. In this chapter a rational has polynomial height if its reduced numerator and denominator have magnitude $`N^{O(1)}`$.

If any retained relation fails to hold on the pairs $`(U_v,V_v)`$, then $`x_0/y_0`$ has polynomial height by the resulting linear equation. In this case the retained labels are a common multiple of positive rationals of polynomial height. This same conclusion holds after a further restriction if a family of full exponent of the triples has proportional pairs of coordinates in all three positions. Indeed on each such triple the three nonzero vectors have a single rational direction. One direction retains full exponent, since directions occurring on fewer than $`N^{1-\sigma}`$ labels account for at most $`3N^{3-2\sigma}`$ triples for any fixed $`\sigma>0`$. Take $`\sigma`$ down to zero sufficiently slowly and select one of the remaining subpower many directions. The multipliers relative to any one of its vectors are positive rationals of polynomial height.

In either case write the actual speeds as a common scalar times positive rational labels $`R`$ of polynomial height. These labels are distinct in each mode, with the original relations and the same reduced triple heights. On a rational triple we use $`D`$ for the maximum absolute entry of the primitive integer vector on its ray.

In the remaining case retain a family of full exponent of triples on which the two-coordinate relations hold and the three vectors span the plane. Every pair is then independent by the relation. Use two independent rational linear forms of polynomial height to evaluate the vectors, giving labels $`R,S`$, with $`R`$ positive and distinct in each mode. To obtain the first form take $`R=U+tV`$. The finitely many order and positivity conditions on these values hold for $`t=y_0/x_0`$. Their strict inequalities have rational walls of polynomial height. Use the midpoint of an admissible bounded interval, or a point a unit beyond its finite endpoint in the unbounded case. One may take $`S=V`$. The actual speeds are given by a common linear form on $`(R,S)`$ with no height restriction on that form.

## 2. Normalizing rational speeds

In both cases multiply all $`R`$ by the same positive rational of polynomial height so that, writing

```math
R_1=X/m_X,\qquad R_2=Y/m_Y,\qquad R_3=Z/m_Z
```

in lowest terms, on the retained edges the three numerators are pairwise coprime and the three denominators are pairwise coprime. Indeed first use [common divisor selection](solution.md#1-normalization) to fix all three pair gcds of the denominators. Multiply the rationals by their lcm and reduce. Now fix the three numerator pair gcds in the same way and divide the rationals by their lcm. At a given prime, this second operation subtracts the second largest numerator valuation from all three rational valuations. If this quantity is positive, at least two of the three valuations remain nonnegative. The numerator and denominator assertions follow.

By the equation with the original coefficients we have

```math
m_X\mid A,\qquad m_Y\mid B,\qquad m_Z\mid C. \tag{7}
```

In the case of a common scalar times $`R`$, the original reduced triple height is

```math
D=\max(Xm_Ym_Z,Ym_Xm_Z,Zm_Xm_Y). \tag{8}
```

Indeed no prime dividing a denominator can divide all three displayed integers, and any other common divisor would divide all three numerators.

We already have two solutions $`R,S`$ in the planar case. In the case of (8), §§3–4 below supply a second rational solution of polynomial height with $`S_i/R_i`$ distinct on every remaining edge. Thus in both cases the original speeds are images under a common linear form of planar points $`(R_i,S_i)`$, and the original coefficients give the relations on these points. The first coordinates remain positive and distinct within each mode.

## 3. The chart with rational labels

We make explicit the changes to [the second solution proof](solution.md#2-the-input-from-the-dense-quadratic-theorem) for the case of (8). Use the **original** primitive coefficients $`(A,B,C)`$ for the chart and sample, with $`R`$ the speed.

For the rectangle determinant alone use integral speeds $`X,Y,Z`$ with coefficients $`A/m_X,B/m_Y,C/m_Z`$. They satisfy the strict determinant condition (3) of that proof by (8). In fact after adding $`[m_Xm_Ym_Z]`$ to both the maximum term exponent and the sum of coefficient exponents, one obtains exactly these two quantities for the primitive integral speed vector in (8) and the original coefficients. Thus the same [rectangle argument](../one-multiplier/charts.md#1-the-rectangle-determinant) gives the required vanishing. Repetitions among integral numerators do not affect the determinant identity. In the slope matrix at the first mode the use of the divided coefficients multiplies the original slope $`B/C`$ by $`m_Z/m_Y`$. Therefore the matrix of homogeneous slope monomials differs from the original one just by row and column factors. The original slope determinant vanishes as well, in all three orders.

The [chart argument](../cube-charts/chart.md#1-a-generic-rectangle-and-coding) uses distinct rational labels $`R`$ in each mode. The rules on labels may use their reduced numerators and denominators. The genericity counts, polynomial height of all entries, and the exclusion of a subpower list for the variable label are unchanged. The speed equation with these labels still determines the other projective coordinate given one slope. Thus [the chart and interpolation](../cube-charts/chart.md#4-applying-the-observation-to-all-pairs) apply using the original coefficients. The [pair factorization](../cube-charts/pair.md) and [tensor extension](../cube-charts/extension.md#1-making-the-full-tensors-integral) work directly on these labels as in the integral proof.

Use [the modular sample](../cube-charts/sample.md), imposing lattice-index regularity separately on the features $`X`$ and $`m_X`$ in the first mode and likewise in the other modes. For each fixed $`\tau>0`$, pairs on which either numerator or denominator gcd exceeds $`N^\tau`$ have power-saving count by [the same argument on both features](../cube-charts/sample.md#2-the-sample-size-and-its-exceptional-pairs). This estimate counts labels, allowing repetitions of the individual features. A large shared divisor fixes for a full exponent of labels on one side a large common divisor with the gcd of the opposite list, and regularity on the first side would then contradict the edge condition.

At a sample prime $`q`$ keep only units $`R`$ for which both numerator and denominator are units, imposing $`R\equiv at\bmod q`$ as usual. In the [sample moment estimate](../cube-charts/extension.md#2-a-common-residue-sample) the fraction of excluded labels has a power saving for almost all primes by the divisor bound applied to numerator and denominator. For collisions at a prime among retained labels use the nonzero numerator of the difference of two distinct rational labels. This gives exactly the same estimates for the class second moment and the mean. The character estimate on the small integers $`a`$ does not involve the original labels. In the joint sample of two different modes the exceptional-pair proof likewise uses the nonzero numerator of $`bR_1-aR_2`$, while exact equality specifies $`R_2`$ given $`a,b,R_1`$. Finally $`aA'+bB'+cC'`$ for the auxiliary integral relation in the sample is still a multiple of $`q`$ by the unit congruences.

It follows that we have the same alternating cube ratios in the subpower field, and a second test vector of integral coefficients of size at most $`N^{1+o(1)}`$ orthogonal to the sampled speed triple but not to the scalar triple $`(a,b,c)`$. Every sampled triple obeys

```math
D\ge N^{2+\epsilon-o(1)}. \tag{9}
```

Indeed take fixed dyadic bands of numerators and denominators before the chart construction, with limiting exponents. Then the maximum in (8) has the required lower bound throughout the product, up to a constant factor. On a sampled triple the gcd of the three integers in (8) is subpower by the numerator and denominator pair gcd conditions. For a prime occurring in exactly one denominator this gcd has valuation zero. For a prime occurring in at least two denominators it has valuation at most twice their second largest valuation, by testing the term omitting a largest denominator. The primes outside the denominators are controlled by numerator gcds. This proves (9).

## 4. Rational cross ratios

Suppose rigidity holds. Apply [descent](../cube-charts/descent.md#1-statement) with these rational speed functions. We have infinitely many sampled parameters $`a/R`$ on the resulting opens whose projective cross ratios belong to the subpower field $`K`$. We can take distinct parameters, with infinitely many from each mode, by Zariski density in each augmented mode. Write them as inverses of

```math
z_i=\frac{X_i}{m_i a_i},
```

using the corresponding reduced numerator, denominator and scalar at each index. We have $`m_i\le N^{1+o(1)}`$ by (7), since the lists used are incident to edges, and $`a_i`$ is a positive integer of subpower size.

As in [the projective ratio calculation](../cube-charts/fraction.md#1-from-a-projective-chart-to-an-affine-one), write

```math
z_i=\frac{P u_i+Q v_i}{g(Hu_i+Jv_i)},\qquad E_i=H u_i+J v_i.
```

Here the matrix with rows $`(P,Q)`$ and $`g(H,J)`$ is fixed, invertible, integral and of polynomial height, and $`(H,J)`$ is primitive. The pairs $`(u_i,v_i)`$ are primitive integers of subpower size. Take the fractional linear map sending the three standard points to three fixed anchors among the $`z_i`$. Then the preimages of all other points are given by cross ratios, giving these subpower pairs. The divisibilities of the cited calculation now read

```math
\gcd(E_i,E_j)\mid u_i v_j-u_j v_i\quad(i\ne j),\qquad
E_i\mid m_i a_i(PJ-QH).
```

Indeed $`E_i`$ divides $`m_i a_i(Pu_i+Qv_i)`$ and the two eliminations use the primitive conditions. For any fixed $`k`$ the product of $`k`$ distinct $`|E_i|`$ is at most

```math
|PJ-QH|\prod_{i=1}^k m_i a_i\prod_{1\le i<j\le k}\gcd(E_i,E_j)
  \le N^{O(1)+k+o_k(1)}.
```

The constant in $`O(1)`$ only uses the three anchors. Thus

```math
\max(|H|,|J|)\le N^{1+o(1)}.
```

Otherwise all but at most one of the $`k`$ factors would be at least $`N^{1+\rho}`$ for some fixed $`\rho>0`$, by solving any two of the independent equations for $`H,J`$. Taking $`k`$ large gives a contradiction.

Choose three of the sampled points, one per mode. Let $`(l_1,l_2,l_3)`$ be the signed minors of their three pairs $`(u_i,v_i)`$, so $`\sum l_i(u_i,v_i)=0`$. Then

```math
\sum_i (l_i E_i/a_i) R_i=0,\qquad
\sum_i (l_i E_i/a_i)a_i=0.
```

The first equality uses $`E_i R_i/a_i=(P u_i+Q v_i)/g`$, and the second uses the denominator forms. Clear the subpower denominators. This gives a nonzero integral relation of height at most $`N^{1+o(1)}`$ independent of the sample relation from §3. Their cross product contradicts (9).

Therefore rigidity fails. As in [the integral argument](solution.md#3-directions-in-each-mode), a second rational solution supplies the claimed coordinates $`S`$ of polynomial height after discarding the proper closed exceptional loci. This completes the reduction in both cases.
