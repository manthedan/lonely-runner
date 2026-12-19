# A sharper bound for lines that coincide on a slice

[Main results and proof index](README.md)

We extend [the slice estimate](slices.md#1-statement) to $`s>11/6`$ for every $`d\ge2`$. Keep $`s<2`$ and the assumptions in that chapter. We also assume the short-kernel condition on $`b`$, meaning that no nonzero integer $`j`$ with $`|Bj|`$ bounded can have $`bj=0`$ eventually, for each fixed bound. Numbers in parentheses in references to slices are from that chapter.

## 1. The remaining range

We work throughout with its notation, putting

```math
v_0=u-\kappa,\qquad \sigma=e-h=2h-s-B_0,\qquad
\delta=e-\lambda.
```

Thus $`[V]=v_0`$ for the projected reciprocal covolume $`V`$ and $`0\le\delta\le e`$ for the primitive-normal band. Take all dyadic subdivisions and limiting exponents needed below, including the band of the primitive normal, before fixing the three denominators. We can also fix the rank of the three projections. Indeed under the pullback by $`I+y(Bw)^\top`$ the projection perpendicular to $`y`$ is unchanged. At each contributing label the projection is taken perpendicular to $`\nu_v`$, in the same physical direction.

The first and third comparisons of [slices §7](slices.md#7-the-incidence-bound) still have strict margins since $`7-4s<0`$ and $`5-3s<0`$. For the middle comparison the same-line term of (11), corresponding to $`p=2(u-h)+2B_0`$, gives $`11-6s<0`$. The second alternative exceeds it by

```math
Z-s-\kappa-p = \sigma.
```

There is also a saving of $`\delta`$ beyond the stated comparison, since $`2L_0+A_0`$ uses $`3e+\lambda=4e-\delta`$. Thus we need only consider

```math
0\le\delta<\sigma,\qquad B_0+\sigma=2h-s\le2-s<1/6,
  \qquad h>s/2. \tag{1}
```

In particular $`e=h+\sigma`$ and $`q_i\ge h-B_0`$ for all three slots. We split by the projected rank.

## 2. A single projected direction

Assume the three nonzero projected vectors are parallel. Follow [slices §§3–4](slices.md#3-the-shift-set), grouping their common primitive direction $`\omega`$ up to sign by $`\max(1,1/|\omega|)`$ of exponent $`l`$, $`0\le l\le v_0`$. The count of possible directions has exponent at most

```math
D=(v_0-2l)_+
```

by [the projected box count](../slope-shift/higher.md#3-projected-directions). For a fixed direction, (6) of slices places $`j`$ on the two-dimensional plane mapping under $`B^{-\top}`$ into the span of $`y`$ and a lift of $`\omega`$. In the selection of $`R`$ require it also to be injective on this plane. For each tuple the probability of failure is $`O_d(1/L)`$ by the degree-two determinant in the random entries, using a basis of the plane. A nonzero polynomial of bounded degree in independent uniform variables on $`[1,L]`$ vanishes with probability $`O(1/L)`$ by induction on the variables. Thus the same lower exponent is retained.

Apply the incidence count separately for each direction. For each fixed $`Rj`$ the vector $`j`$ is now unique on the plane. In the two successive projected products the multiplier of $`\omega`$ times $`a_i`$ is prescribed modulo the successive $`Q'`$ of [slices §2](slices.md#2-denominators-and-multiplicity). It costs exponent at most $`h+l-[Q']`$, including factorization since the multiplier is nonzero. The third product is fixed. Including the three lifts, (8) of slices may therefore be replaced for this direction by $`Z-2(v_0-l)`$, and (9) by $`L_0-2(v_0-l)`$. Two distinct hyperplanes in the direction group cannot induce the same line on any slice, by injectivity on the plane. Thus the maximum repetition on a slice has exponent at most $`\delta+p`$.

Use (13) of slices with all lines, using this maximum repetition in the first term, and sum over the directions. The first term now has exponent at most

```math
D+\delta+p\le u+\sigma+2(u-h)+2B_0
  =3u-s+B_0<T.
```

The second term still has exponent at most $`L_0-P_0`$ since $`D\le2(v_0-l)`$. The third is bounded by

```math
D+\frac{2L_0-4(v_0-l)+\delta+p-P_0}{3}
  \le\frac{2L_0+\delta+p-P_0}{3}<T,
```

using $`3D\le4(v_0-l)`$ and the first alternative of the middle comparison in §1. This excludes rank one.

## 3. Small projected volume

Suppose the projections span rank at least two and $`v_0\le1/3`$. Count at each original label $`v`$, before fixing the denominators and moving the labels, using $`y=\nu_v/g_*`$ and $`P`$ as in [slices §3](slices.md#3-the-shift-set). The projected vector $`\overline{B^{-\top}j}`$ is nonzero. Indeed otherwise $`j`$ is parallel to $`b^\top`$, contradicting the short-kernel condition by [the two-coordinate argument](parallel.md#1-denominator-choices).

Choose the three projected vectors at cost exponent $`3v_0`$. At most one can be parallel to $`\overline{B^{-\top}j}`$, since if two are parallel then the equation forces the third to be parallel as well. Choose an index $`i`$ covering that possibility, and choose $`Q_i`$ at cost exponent $`q_i`$. The vector $`j`$ lies in a space of dimension at most four, by taking the inverse image of the span of the three projections under $`j\mapsto\overline{B^{-\top}j}`$. Also $`Pj`$ modulo $`Q_i`$ lies in the reduction of the rank-two subgroup generated by $`y`$ and a lift of the primitive direction of the $`i`$-th projection. This condition on $`j`$ allows at most $`Q_i^2 X^{o(1)}`$ residues. By [the lattice estimate](../slope-shift/higher.md#1-critical-input) the choices of $`j`$ have exponent at most $`2e+2(e-q_i)`$, using $`e>h\ge q_i`$.

For $`k\ne i`$ the modulus $`Q_k`$ divides each coordinate of the nonzero exterior product

```math
\overline{B^{-\top}j}\wedge\bar\xi_k
```

in lattice coordinates of $`\Gamma`$. This follows by projecting (1) of slices and reducing modulo $`Q_k`$. All coordinates are polynomially bounded in $`X`$, since $`|B^{-\top}j|\le X^{3+o(1)}`$ by the equation, and reduced coordinates have expansion at most $`X^{v_0+o(1)}`$. Thus each $`Q_k`$ has only subpower many possibilities. Complete the denominator choices at cost exponent $`B_0`$ by [the denominator count](parallel.md#1-denominator-choices), and apply (3) of slices for the multiplicity at fixed $`j`$ and denominators. The total exponent at one label is at most

```math
\begin{aligned}
  3v_0+4e-q_i+B_0+p
  &\le 3v_0+9h-4s+2u\\
  &\le 3h+2u+7-4s<3h+2u.
\end{aligned}
```

This rules out the small-volume case.

## 4. The primitive normal of a coincidence

It remains to consider projected rank at least two with $`v_0>1/3`$. Use [slices §§3–6](slices.md#3-the-shift-set), imposing (7) there for **all three** slots by the same argument for a finite list of determinants. We sharpen the second alternative for $`A_0`$ in (11).

Fix the first hyperplane $`j\cdot w=z`$. Consider a second hyperplane $`j'\cdot w=z'`$ with nonparallel normal and with $`Rj,Rj'`$ proportional. Write

```math
Rj=A m_0,\qquad Rj'=A'm_0,\qquad
A j'-A'j=n\omega
```

for a common primitive $`m_0`$, a primitive $`\omega\in\mathbb Z^d`$ and $`n>0`$ integral. Then $`A,A'`$ are nonzero integers of absolute value $`\le X^{\delta+o(1)}`$ by (7) of slices, and

```math
n|\omega|\le X^{e+\delta+o(1)},\qquad
e+\delta\le h+2(2-s)<s.
```

The lines can agree on a slice only if its entire grid satisfies

```math
n\omega\cdot w=Az'-A'z.
```

The number of such squares is

```math
\ll S_0 X^{-s-\kappa+o(1)}/|\omega|. \tag{2}
```

Indeed the difference lattice in $`Bw`$ coordinates has covolume $`\|B^{-\top}\omega\|/N\ge |\omega|X^{s-o(1)}/N`$ in its span and covering radius $`O_d(\|B\||\omega|)=o(1)`$, by [the primitive-normal calculation](../slope-shift/higher.md#4-the-primitive-part-of-the-normal). Count its nearest-point cells inside an enlarged ball of radius $`O(K)`$ and divide by the square cardinality $`D_0^2`$.

For $`|\omega|\ge X^\sigma`$ this already saves exponent $`\sigma`$ on the nonparallel term of (11) of slices. For $`|\omega|<X^\sigma`$ we bound the choices of the second hyperplane including multiplicities, for each fixed $`A'`$. We show that their exponent is at most

```math
Z-\sigma+\delta. \tag{3}
```

In the second tuple, write the primitive direction of the projection in slot $`i`$ as $`w_i\in\Gamma`$ up to sign. Use dyadic groups with $`\max(1,1/|w_i|)`$ of exponent $`l_i`$, where $`0\le l_i\le v_0`$. At least two indices $`i`$ have

```math
[\gcd(n,Q_i)]\le(e+\delta)/2
```

since the $`Q_i`$ are pairwise coprime. Choose one of these with largest $`l_i`$. We can choose another index $`k`$ with

```math
l_k\le l_i,\qquad l_i+l_k\le v_0.
```

Indeed two independent directions have area at least $`X^{-v_0-o(1)}`$ by extending their span with bounded basis vectors of $`\Gamma`$ and using the covolume. Their lengths are at most $`X^{-l_i+o(1)}`$ and $`X^{-l_k+o(1)}`$ respectively. Thus the other small-gcd index works unless the two directions agree and $`2l_i>v_0`$. In that case use the third direction, which must be independent. There is no gcd requirement for $`k`$.

Choose $`w_i`$ at cost exponent $`D_i=(v_0-2l_i)_+`$ as in §2. The argument following (7) of slices with this one direction and $`Rj'=A'm_0`$ determines $`j'`$ modulo $`Q_i`$ up to subpower multiplicity. Therefore $`n\omega`$ has the same residue bound. Pick a nonzero coordinate of $`n\omega`$. Its literal value costs exponent at most $`e+\delta-q_i`$ since $`e>q_i`$. Factoring that value leaves subpower many choices for $`n`$. Now $`\omega`$ is prescribed modulo $`Q_i/\gcd(n,Q_i)`$, of exponent at least

```math
h-B_0-(e+\delta)/2
  \ge h/2-B_0-\sigma=s-3h/2>1/3>\sigma.
```

This recovers all of $`\omega`$ and hence $`j'`$.

At fixed $`j'`$ the product of the scalar in slot $`i`$ and the multiplier of $`w_i`$ costs exponent at most $`l_i+b_i`$, including factorization, as in §2. Remove this product and take slot $`k`$ next. Its successive modulus $`Q'_k`$ has exponent $`q'_k=h-b'_k`$, with $`b_i+b'_k=B_0`$ and $`q'_k\ge h-B_0>5/6`$. For the prescribed product residue in $`\Gamma`$, the choice of the projected vector and scalar costs exponent at most

```math
b'_k+\max(l_k,v_0-q'_k).
```

Indeed when the feasible vectors are on one line use the multiplier argument again. When they span rank at least two use [the box estimate (6)](../slope-cubic/aliases.md#3-estimates-for-a-single-slot) with volume exponent $`v_0`$ and modulus $`Q'_k`$. The last projected product is determined and nonzero. The three lifts cost exponent $`3\kappa`$ and determine $`z'`$.

In total the exponent at fixed $`A'`$ is at most

```math
\begin{aligned}
  D_i+e+\delta-q_i+l_i+\max(l_k,v_0-q'_k)+B_0+3\kappa
  &\le Z-\min(v_0,q'_k)+e+\delta-q_i\\
  &\le Z-1/3+2h-s+\delta\\
  &\le Z-\sigma+\delta.
\end{aligned}
```

Here $`D_i+l_i+l_k\le v_0`$ by the choice of $`i,k`$, and $`Z=2v_0+B_0+3\kappa`$. The last step uses $`2h-s<1/6`$ and $`\sigma<1/6`$. This proves (3).

There are at most $`X^{\delta+o(1)}`$ choices of $`A'`$. Using (2) for the long primitive normals and (3) for the short ones improves the nonparallel term by at least $`\sigma-\delta`$. Thus (11) of slices holds with

```math
A_0=\delta+\max(p,Z-s-\kappa-\sigma+\delta)
  =p+2\delta.
```

Since $`\delta<\sigma`$, this is no larger than the former bound. In the middle comparison of §1 the extra $`\delta`$ beyond $`p+\delta`$ is canceled by the retained saving $`4e-(3e+\lambda)=\delta`$. The upper bound is therefore $`11-6s<0`$. All three comparisons are strict, proving the required extension.
