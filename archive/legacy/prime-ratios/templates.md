# Which finite sets of real times can occur?

[Results](README.md)

Fix $`n+1\ge3`$ distinct real numbers. We ask for an affine copy of this prescribed set among the real times of some [all-prime process](../prime-lags/README.md#1-setting) with positive probability, without the covering assumption. The affine map can be chosen after seeing the process, with nonzero slope.

**The criterion is rationality of every four-point cross-ratio.** In the allowed case one can have infinitely many copies almost surely, with positive slopes. For three points the criterion is empty.

## 1. Necessity and parametrization

Normalize and order the template as

```math
0=a_0<a_1<\cdots<a_n=1.
```

An interior point $`a_i`$ forces a link between the endpoint classes at scale $`(a_i-1)/a_i`$ by [the triple theorem (9)](counts.md#4-application-to-real-ratios). Thus for any two distinct interior points,

```math
\frac{a_i/(1-a_i)}{a_j/(1-a_j)}\in\mathbb Q \tag{19}
```

by [uniqueness of the link up to rational factors](maps.md). This is a cross-ratio for the four indicated points.

In fact (19) implies rationality for **all** quadruples. Choose

```math
d_0=\frac{a_1}{1-a_1},\qquad d_n=1,\qquad
d_i=(1-a_i)d_0+a_i d_n,\qquad b_i=\frac{a_i d_n}{d_i}
  \quad(0\le i\le n).
```

Thus $`b_i/(1-b_i)=(d_n/d_0)a_i/(1-a_i)`$ for interior points, so every $`b_i`$ is rational. The formula for $`b_i`$ is an invertible fractional linear map, preserving cross-ratios by subtraction of two such expressions. All cross-ratios are therefore rational. The $`b_i`$ increase from zero to one. Fix a common positive denominator $`B`$ and put $`m_i=B b_i`$.

The relations used below are

```math
\frac1{d_i}=\frac{1-b_i}{d_0}+\frac{b_i}{d_n},\qquad
  \frac{d_i(1-b_i)}{d_0}=1-a_i,\qquad
  \frac{d_i b_i}{d_n}=a_i. \tag{20}
```

## 2. A construction for every allowed template

Use [the marked planar lattice](../prime-triples/examples.md#1-a-lattice-and-three-translates)

```math
E=\mathbb R^2\times K,\qquad
\Lambda=\{(v g,v\beta):v\in\mathbb Z^2\},
  \qquad K=\widehat{\mathbb Z}.
```

Here $`\mathbb Z^2g`$ is a Haar random lattice of covolume one and, in the chosen basis, $`\beta\in K^2`$ is an independent Haar column conditioned to be primitive at every prime. Write $`(s,y,\lambda)`$ for coordinates on $`E`$.

Choose independent uniform cosets $`T,D`$ in the compact group $`E/\Lambda`$ given the lattice, and put $`T_i=T+m_iD`$. Use points of color $`i`$

```math
(d_i s,\lambda)\qquad
((s,y,\lambda)\in T_i,\quad 0\le y<1).
```

The list is locally finite by discreteness. The cosets are pairwise independent uniform cosets. Indeed multiplication by any nonzero integer $`k`$ is onto on $`E/\Lambda`$, since primitive $`\beta`$ lets one adjust a representative to make its last coordinate divisible by $`k`$. Hence given $`T_i`$, which is independent of $`D`$, the coset $`T_j=T_i+(m_j-m_i)D`$ is uniform for each $`j\ne i`$. By [the marked lattice mean formula](../prime-triples/examples.md#2-pair-intensity) each color therefore has intensity $`(1/d_i)\,ds\,d\lambda`$ in output coordinates and the corresponding factorial product pair law. The cross intensities are products by the conditional independence and fixed single intensities given the lattice. This gives all required intensities, also with the colors recorded.

The real translation by $`t`$ uses on $`T_i`$ the change in the first coordinate $`t/d_i`$, affine in $`m_i`$ by (20). It thus translates $`T,D`$ by fixed elements, preserving their joint uniform law. For a projection to residue $`j\bmod p`$ first subtract $`j`$ in the last coordinate of $`T`$ only, shifting all the $`T_i`$ equally. Restrict to last coordinates divisible by $`p`$, then divide the first and last coordinates by $`p`$. By [the marked lattice projection](../prime-triples/examples.md#3-prime-projections), the image lattice has the original law and the operation on the cosets after the subtraction is an isomorphism onto the new quotient group. The image pair $`T,D`$ is still independent uniform conditional on the new lattice, and the equations defining all $`T_i`$ are preserved. This proves the projection laws.

## 3. Realizing the pattern

Choose representatives $`w\in T`$, $`v\in D`$ with hidden coordinates respectively in $`(1/3,2/3)`$ and $`(0,1/(3B))`$. Every $`w+m_i v`$ is visible. Write $`s_i`$ for its output time. The original first coordinates are the affine interpolation at $`b_i`$ between the two original endpoint coordinates. Thus (20) gives

```math
s_i=(1-a_i)s_0+a_i s_n.
```

One can hold $`w`$ fixed and make the first coordinate of $`v`$ arbitrarily large. Almost surely the two hidden coordinates of the lattice generators are irrationally related, by Haar absolute continuity. The projection of the lattice onto the hidden line is dense, giving the initial choices. There are lattice vectors with hidden coordinates tending to zero and first coordinate tending to positive infinity, by discreteness and changing sign if necessary. Add these to $`v`$. This gives infinitely many distinct copies with positive slopes.

If the normalized template has any irrational entry then $`d_0`$ is irrational. Every ratio $`d_i/d_j`$ for distinct colors is then irrational by the first formula in (20) and the distinct rational parameters $`b_i`$. In fact all points of each displayed copy belong to different real classes, as also follows from [the irrational triple conclusion](README.md#1-the-results). To see the distinction directly in the construction, two occurrences of the same real gap from color $`i`$ to $`j`$ would give integer increments $`h,k`$ with $`((d_i h-d_j k)g)_1=0`$. By irrationality and Haar absolute continuity this fails almost surely for every nonzero pair of increments. Thus each cross gap in a fixed order of colors occurs at most once and cannot be a recurring gap, by ergodicity applied to the countably many real atoms in the component with colors recorded.

The examples do not give a covering by intervals of any fixed bounded radius. For each positive integer $`J`$ there is positive probability of a real lattice vector with both entries in absolute value below $`1/J`$. Conditional on such a lattice and its marking, one point of color $`i`$ within output radius $`b`$ of zero would by the first $`J`$ nonnegative translates force at least $`J`$ full coset points with first coordinate in $`[-b/d_i-1,b/d_i+1]`$ and hidden coordinate in $`[-1,2]`$. The expected count there is $`6(b/d_i+1)`$ by uniformity of the translate. Taking $`J>6\sum_i(b/d_i+1)`$ leaves positive probability that no color covers zero.
