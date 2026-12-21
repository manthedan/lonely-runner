# Three congruences at the critical exponent

[Main results and proof index](README.md)

## 1. A counting statement

Fix a dimension $`d\ge2`$. Let $`X=M/N\to\infty`$ and take

```math
\det B=1/N,\qquad \|B\|\le X^{-2+o(1)},\qquad
b=aB\in\mathbb Z^{1\times d},\qquad \|a\|\ll M.
```

For every bounded window there is eventually no nonzero $`j\in\mathbb Z^d`$ with $`Bj`$ in the window and $`bj=0`$. Write $`b=b_0 b'`$ with $`b'`$ primitive. Use a list $`\mathcal V`$ of at most $`N`$ distinct speeds $`v\asymp M`$, with

```math
C_v=v/(v,b_0),\qquad U_v=C_v/N=X^{1+o(1)},\qquad
\nu_v=a^\top/v,\qquad
\Lambda_v=B\{j:v\mid bj\}.
```

Assume the shortest length of $`\Lambda_v`$ tends to infinity uniformly. Use any of the [dual bases](../slope-radial/local.md#4-dual-coordinates) of $`\Lambda_v^*`$, with reciprocal lengths $`T_1\ge\cdots\ge T_d\gg 1`$ and $`\prod T_l\asymp U_v`$. The coordinates of vectors of length $`\le X^{o(1)}`$ satisfy $`|x_l|\le X^{o(1)}T_l`$. In this basis let $`P`$ be the matrix of $`B^{-\top}`$ and $`y`$ the vector of $`\nu_v`$. Thus $`P`$ has cyclic cokernel of order $`C_v`$ and the content of $`y`$ is $`g_v=b_0/(b_0,v)`$.

Use positive integral $`g`$ and integral $`r`$ of absolute values at most $`X^{o(1)}`$, varying freely. For $`X^{1/4}\le H\le X^{1+o(1)}`$ count tuples of three reduced fractions $`a_i/c_i`$ and three nonzero vectors $`\xi_i\in\Lambda_v^*`$ with coordinates $`x_i`$, satisfying

```math
1\le |a_i|,c_i\le H X^{o(1)},\qquad (C_v,c_i)\le X^{o(1)},
  \qquad |\xi_i|\le X^{o(1)}.
```

At least two vectors are off the first coordinate axis. Write $`m=[c_1,c_2,c_3]`$ for the least common multiple and require

```math
g\sum_i(m/c_i)a_i x_i=Pj+r m y,\qquad
0\ne j\in\mathbb Z^d. \tag{1}
```

**Lemma.** The sum over $`v`$ of these counts is $`\ll NH^3 X^{2-c}`$ for some $`c>0`$ depending only on $`d`$. With two fractions and both vectors off the axis the bound per $`v`$ is $`H^2 X^{1/2+o(1)}`$.

As usual the subpower restrictions are uniform along a sequence. We use contradiction with counts of exponent arbitrarily close to the claimed threshold, passing to convergent exponents for dyadic sizes. This proves a fixed positive margin by diagonal selection. No polynomial upper bound on $`N`$ in terms of $`X`$ is imposed.

## 2. Standard congruences

Write $`[Z]`$ for the limiting exponent of $`Z`$ in base $`X`$, using upper limits for estimates. Fix dyadic sizes including the $`T_l`$. Take

```math
\begin{gathered}
h=[H],\qquad \alpha_i=h-[c_i],\quad
\alpha_*=\max_i\alpha_i,\qquad
\omega=[c_1c_2c_3/m],\qquad B_0=\sum_i\alpha_i-\alpha_*+\omega,\\
Q_i=m/[c_k,c_l]\quad(\{i,k,l\}=\{1,2,3\}),\qquad
b_i=h-[Q_i],\qquad t_i=[T_i]\quad(1\le i\le d).
\end{gathered}
```

The number of denominator triples has exponent at most $`3h-B_0-\alpha_*`$ by summing over $`m`$ and its divisors. We work at fixed denominators until indicated. As in [the three-ratio estimates §§2–3](../slope-cubic/aliases.md#2-the-three-moduli),

```math
\begin{split}
e=3h-2-B_0\ge0,\qquad & |j|\le X^{e+o(1)},\qquad
|B^{-\top}j|\le X^{3+o(1)},\\
\sum b_i\le 2B_0+\alpha_*,\qquad &
b_i\le B_0\text{ for at least two slots}.
\end{split} \tag{2}
```

Indeed (1) before taking coordinates gives the length bound $`X^{o(1)}Hm/\min c_i`$ on $`B^{-\top}j`$. If $`e<0`$ there is no contribution.

At fixed $`j`$ let $`P_i(j)`$ be the number of individually eligible pairs $`(a_i,x_i)`$ with the prescribed residue of $`a_i x_i`$ modulo $`Q_i`$, obtained by dividing the right side of (1) by $`g`$ when integral. As $`Q_i\mid m`$, a fixed product, or a fixed line through zero containing $`x_i`$, restricts $`Pj`$ modulo $`Q_i`$ independently of the shift. If $`b_i\le B_0`$ then $`h-b_i\ge e`$, so a fixed product permits $`X^{o(1)}`$ choices of $`j`$, and a fixed rational line permits at most $`X^{e+o(1)}`$ choices. These use the kernel of size $`(Q_i,C_v)`$, exactly as in the cited proof. The product in the final slot of (1), after two are fixed, has subpower many factorizations by a nonzero component.

At a given $`j`$ the vectors counted by $`P_i(j)`$ span either a space of rank at least two or a line, ignoring empty cases. The pointwise exponents are bounded respectively by

```math
1-h+2b_i,\qquad b_i+[K_w], \tag{3}
```

using (6) and (7) of the cited estimates. Here $`w`$ is the primitive generator on the line and $`K_w`$ its maximum positive multiplier in the coordinate box. When the slot is off the axis, $`K_w\le X^{t_2+o(1)}`$ and $`\sum_w K_w^2\le X^{1+o(1)}`$ by shrinking the first two sides.

These arguments also give the two-slot assertion

```math
\#\{\text{two-slot tuples at }v\}\le H^2 X^{1/2+o(1)}. \tag{4}
```

A nonzero $`j`$ requires $`h=1`$, and at least one denominator of exponent one, since the length bound is $`X^{o(1)}Hm/\min c_i`$ with $`m=[c_1,c_2]`$. In fact $`m/\min c_i`$ has exponent one. Thus $`j`$ has subpower choices, and the slot with private modulus $`m/\min c_i`$ costs at most $`X^{1/2+o(1)}`$ by (3). The last product is fixed.

## 3. Reduction to three nearly full moduli

Suppose a dyadic group contributes $`NH^3X^{2-o(1)}`$. At fixed $`v`$ and denominators the needed exponent on average is

```math
2+B_0+\alpha_*. \tag{5}
```

All bounds through the first part of this section are individual.

Choose the two indices $`i,l`$ with the smallest $`b`$ values. First suppose both are off the first axis. For either such index with $`b=b_i`$ the exponent of the unnormalized $`\ell^2`$ norm of $`P_i(j)`$ is bounded by

```math
\max\left(e+1-h+2b,\ (e+1)/2+b,\ 1+b-(h-b)/2\right)
  \le 1+b-(B_0-b)/2. \tag{6}
```

The first term is for rank two, by [the plane estimate and (9)](../slope-cubic/aliases.md#3-estimates-for-a-single-slot), valid also in higher dimension. Use $`Q_i\ge X^{e-o(1)}`$, absorbing subpower losses. The second term uses the line bound of §2 and sums $`K_w^2`$. For rank at least three the third term follows from the first-moment times supremum estimate there. The inequality uses $`e\le h-B_0`$, $`e\le 1-B_0`$ and $`B_0\le h`$ from $`e\ge0`$. By Cauchy–Schwarz the exponent of the pair count is at most

```math
2+\tfrac32(b_i+b_l)-B_0\le 2+B_0+\alpha_*.
```

For equality all three $`b`$ values must coincide and equal $`(2B_0+\alpha_*)/3`$. Equality in either of the first two terms requires $`h=1`$, and equality in the third requires $`h=B_0`$, hence $`h=B_0=1`$ by $`e\ge0`$. With $`h=B_0=1`$ the entire $`j`$ box has subpower size, and (6) of the cited estimates gives the sharper exponent $`1-2(1-b)+b`$ for rank at least three. This requires $`b=1`$ for equality. In the line term of (6) equality requires $`b=0`$, and in the plane term it requires $`b=B_0`$. Consequently either $`B_0=\alpha_*=0`$ or all $`b_i=B_0=\alpha_*>0`$.

In the latter case equality in $`\sum b_i\le2B_0+\alpha_*`$ requires $`\sum\alpha_i=\alpha_*`$ and full use of the overlap loss $`\omega`$, since $`\sum b_i=\sum\alpha_i+\sum[c_i/Q_i]`$ with $`\sum[c_i/Q_i]\le2\omega`$. Thus one denominator is shorter and its entire private loss comes from its size. The other two have size exponent one and overlap exponent $`B_0`$ with each other.

If among $`i,l`$ there is an axis slot, call it $`i`$. Of the two remaining slots let $`k`$ have smaller denominator and let $`l`$ now denote the other slot. After fixing the axis product use

```math
Q'_l=[c_l,c_k]/c_k,\qquad b'_l=h-[Q'_l],\qquad
b_i+b'_l=B_0+\alpha_*-\alpha_k,\qquad b'_l\le B_0.
```

Indeed after dividing (1) by $`g m/[c_l,c_k]`$ in the two remaining slots, the slot $`l`$ has a single product residue modulo $`Q'_l`$. The last inequality uses $`\alpha_k=\alpha_*`$ or $`\alpha_i=\alpha_*\le b_i`$. The count has exponent at most

```math
e+t_1+b_i+\max(t_2+b'_l,1-h+2b'_l).
```

The first branch is at most (5), with equality only if $`e=1`$ and $`\alpha_k=0`$. These imply $`h=1`$, $`B_0=0`$ and then $`\alpha_*=0`$ since $`b_i\le B_0`$. The second branch is at most (5) as well, with equality requiring

```math
h=1,\qquad t_1=1,\qquad b'_l=B_0,\qquad \alpha_k=0.
```

In particular the two longer denominators have size exponent one and share gcd of exponent $`B_0`$. The remaining denominator has size exponent $`1-\alpha_*`$ and $`b_i=\alpha_*`$.

Besides $`h=1`$, $`B_0=\alpha_*=0`$, we have only to exclude the following configuration. Call the shorter slot $`i`$, where $`b_i=\alpha_*\le B_0`$, and the other two $`l,k`$. Then

```math
[c_l]=[c_k]=1,\qquad [(c_l,c_k)]=B_0>0,\qquad e=1-B_0. \tag{7}
```

In the case coming from two off-axis slots, all $`b`$ values coincide, so we may choose the shorter slot first. If it is on the axis, the previous axis argument applies. Otherwise we may assume all three slots are off-axis, since when one is on the axis we could have chosen that slot among the tied smallest $`b`$ values.

For (7) choose $`l`$ first. Given $`j`$ and its product, reducing the two remaining terms modulo $`[c_i,c_k]/c_i`$ prescribes the product in slot $`k`$ modulo a number of exponent one. Indeed $`[(c_i,c_k)]=0`$ by (7) and $`[c_i/Q_i]=0`$. At fixed $`j`$ this slot thus costs at most $`X^{o(1)}`$ for rank at least two. If $`i`$ is on the axis then $`t_2=0`$, so slot $`k`$ again costs $`X^{o(1)}`$ for a line, by (3). Slot $`l`$ costs at most $`X^{2B_0+o(1)}`$, and the $`j`$ choices have exponent at most $`e`$ from the axis slot $`i`$. This gives exponent at most $`1+B_0`$, strictly below (5).

When all three are off-axis, $`B_0=\alpha_*>0`$. Slot $`l`$ has norm exponent at most $`1+B_0`$ by (6). For slot $`k`$ take at each $`j`$ the maximum count over the new prescriptions arising from slot $`l`$, retaining the original restriction modulo $`Q_k`$. At rank at least two the contribution to the norm has exponent at most $`1+B_0/2`$ by the first moment on the original restriction and the new subpower pointwise bound. Indeed each fixed pair $`(a_k,x_k)`$ permits subpower many $`j`$. In the line case choose one maximizing line per $`j`$. Its count is $`\le X^{o(1)}K_w`$ by (3) at the new modulus. Each such line still permits only $`X^{e+o(1)}`$ choices of $`j`$ by the original prescription. Summing $`K_w^2`$ gives norm exponent at most $`(e+1)/2`$. Cauchy–Schwarz therefore saves at least $`B_0/2`$ against (5). This finishes the reduction to

```math
h=1,\qquad [c_i]=[Q_i]=1\quad(1\le i\le3). \tag{8}
```

## 4. Small directions at a moving speed

Let $`v'=v+bu`$ for $`u\in\mathbb Z^d`$ with $`|Bu|\le c_0`$, where $`c_0>0`$ is sufficiently small in terms of the constants in $`v\asymp M`$, $`\|a\|\ll M`$. Then $`v'\asymp M`$, $`(v',b_0)=(v,b_0)`$ and

```math
S=I-\nu_{v'}(Bu)^\top,\qquad
S\Lambda_v^*=\Lambda_{v'}^*,\qquad
S\nu_v=\nu_{v'},\qquad S B^{-\top}j=B^{-\top}j-(j\cdot u)\nu_{v'}.
\tag{9}
```

Indeed $`\Lambda_v^*=B^{-\top}\mathbb Z^d+\mathbb Z\nu_v`$ and the inverse has the same form with the speeds exchanged and $`u`$ negated. Both norms are bounded. There are $`\asymp N`$ available shifts, by covering with translates of $`B[0,1)^d`$ and using $`\|B\|=o(1)`$. At each resulting reference speed $`v'`$ we can fix one dual basis with the preceding bounds since the lengths change by bounded factors. Use primes on $`P',y'`$ for that basis, even if $`v'`$ is outside the list.

Fix $`0<\tau<1/(10d)`$. For a fixed uniform subpower allowance we may discard at most $`NX^{-1+(d+1)\tau+o(1)}`$ labels and assume there is no primitive $`j_0`$ and positive integer $`L`$ with

```math
0<|j_0|\le X^\tau,\qquad |B^{-\top}j_0|\le X^{3+\tau},\qquad
L\ge X^{2-o(1)},\qquad B^{-\top}j_0\in L\Lambda_v^*. \tag{10}
```

To prove it, such an $`L`$ divides $`C_v`$ by primitivity, since $`C_v B^\top\Lambda_v^*\subseteq\mathbb Z^d`$. By (9) it divides every component of $`P'j_0-(j_0\cdot u)y'`$, hence also of the exterior product $`P'j_0\wedge y'`$. This product is nonzero. Otherwise $`j_0`$ is parallel to $`b^\top`$, which gives a nonzero integral vector of length $`O(X^\tau)`$ in the kernel of $`b`$ by using two coordinates of $`j_0`$. Its image under $`B`$ tends to zero. Each component of the exterior product is polynomially bounded in $`X`$ because the coordinates cost $`O(\max T_i)`$ times Euclidean length. Thus at fixed $`v',j_0`$ the number of choices of $`L`$ is subpower even for arbitrary $`N`$. Also $`g_{v'}=g_v`$ is coprime to $`C_v`$, so $`j_0\cdot u`$ has a single prescribed residue modulo $`L`$.

For a prescribed residue the number of shifts is

```math
O_d\left(N |j_0|\left(\frac1L+\frac1{|B^{-\top}j_0|}\right)\right)
  \le N X^{-2+\tau+o(1)}.
```

Indeed in each cell $`B(u+[0,1)^d)`$ the functional $`B^{-\top}j_0`$ differs from $`j_0\cdot u`$ by $`O_d(|j_0|)`$. Slice the fixed enlarged ball at these intervals, using $`|B^{-\top}j_0|\ge X^{2-o(1)}`$. Sum over $`j_0`$ and the $`O(NX)`$ possible reference speeds, then divide by the $`\gg N`$ shifts per original speed. This proves the claimed deletion. It is legitimate by the individual upper bounds of §3.

## 5. Multiplicity at fixed denominators

In (8), count pairs of products for the two off-axis slots $`1,2`$, using slot $`3`$ as the determined product. Group $`j`$ by dyadic counts $`P_1(j),P_2(j)`$, taking exponents $`p_1,p_2`$. By (6) an exponent of two for the total at fixed $`v,g,r,c_1,c_2,c_3`$ requires $`p_1=p_2=p`$, since the number of $`j`$ has exponent at most $`2-2\max(p_1,p_2)`$. All counts and dyadic choices here are polynomially bounded in $`X`$ by the stated box estimates. This argument applies to groups summed over the speeds as well by taking common dyadic ranges before passing to limits.

We show $`p=0`$. Otherwise at any $`j`$ under consideration both slots span lines by (3). If the third slot has rank at least two, its count is subpower and fixing its product and the first product leaves the second determined. This costs exponent $`p`$ per $`j`$. If the third slot spans a line and the three lines do not coincide, fix one of the first two products so that the remaining two lines are distinct. Their products are then determined by (1), again giving exponent at most $`p`$. Neither case can attain two after summing in $`j`$.

In the remaining case let $`w`$ generate the common line. Thus $`Pj+r m y`$ lies on this line over the reals. All such integral $`j`$ for fixed $`w`$ lie on an affine line of direction the primitive $`j_0`$ parallel to $`P^{-1}w`$. If there are two such $`j`$, their difference is a nonzero integral multiple of $`j_0`$ and so $`|B^{-\top}j_0|\le X^{3+o(1)}`$ by (2). Moreover $`Pj_0`$ is an integral multiple of $`w`$. The corresponding physical vector of $`w`$ has length $`\le X^{o(1)}`$, so the absolute multiple is at least $`X^{2-o(1)}`$. By (10), $`|j_0|>X^\tau`$. There are at most $`X^{1-\tau+o(1)}`$ choices of $`j`$ for this line. By (3) the cost per $`j`$ is at most $`X^{o(1)} K_w^2`$, giving a saving upon summing over the common lines.

Consequently it remains only to rule out (8) with **at most $`X^{o(1)}`$ tuples per $`j`$ at fixed $`v,g,r,c_1,c_2,c_3`$**. In particular one may count only the existence of a tuple, retaining any chosen subfamilies of these data. The [incidence argument](higher.md) rules out this final case and completes the lemma.
