# Returning to the original labels

[Main results and proof index](README.md)

## 1. Two applications

For a centered rank two progression $`Q`$ denote by $`Q[B]`$ the progression with the same steps and both side lengths multiplied by $`B`$, retaining integer coordinates.

By [Proposition 3](projection.md), a set $`X\subset 2V-V`$ with $`|X|\gtrsim N`$ lies in such a $`Q`$ with volume $`\lesssim N`$. Since $`|X+V|\lesssim N`$, take a maximal collection of disjoint translates $`X+v`$, $`v\in V`$. There are only $`\lesssim1`$ translates and the corresponding sets $`v+Q[2]`$ cover $`V`$.

Partition by these translates. By [Reduction §2](reduction.md#2-additive-growth), there is a saturated sublist

```math
V'\subset c+Q[2].
```

It has $`\gtrsim N`$ elements and $`|V'+V'|\lesssim N`$. It inherits the contradiction hypothesis. Apply Proposition 3 again, to $`V'`$. We obtain a centered progression $`Q'`$ of rank at most two and volume $`\lesssim N`$ with

```math
|Q'\cap(c+Q[6])|\gtrsim N \tag{6}
```

from the captured elements of $`2V'-V'`$.

Both $`Q`$ and $`Q'`$ have both side lengths growing by positive powers, since otherwise the captured elements of $`2V-V`$ lie in a union of $`\lesssim1`$ translated progressions of length $`\lesssim N`$, excluded in Reduction §2. Both have nonzero steps and remain proper on every subpower enlargement. Indeed, write $`A,B`$ for the steps of either, $`I,J`$ for the side lengths, $`g=\gcd(A,B)`$. A collision gives

```math
|B|/g\lesssim I,\qquad |A|/g\lesssim J.
```

The original progression then lies in the multiples of $`g`$ in an interval of length $`\lesssim g I J`$, again prohibited.

## 2. Containment after a change of lattice

Write $`a,b`$ for the steps and $`I',J'`$ for the lengths of $`Q'`$. Let $`e`$ be either step of $`Q`$ and $`T`$ its length. In (6) fix the other coordinate of $`Q`$ by pigeonholing. There are $`\gtrsim T`$ values of the $`e`$ coordinate left. Subtract the representation of one intersection point from those of all the others, including the point itself. This gives a set $`\mathcal S`$ of $`\gtrsim T`$ triples, including zero, with distinct $`n`$, satisfying

```math
n e=a x+b y,\qquad |n|\le12T,\quad |x|\le2I',\quad |y|\le2J'. \tag{7}
```

These triples lie on a line. Otherwise triangulate their planar convex hull using all points. There are at least $`|\mathcal S|-2`$ triangles. For an integer $`m\ge4`$, each triangle supplies $`\binom{m-1}2`$ distinct sums of $`m`$ triples in its dilated interior by positive integral multiplicities of its three vertices. Different triangles give disjoint sets. For $`m\lesssim1`$, the first coordinate determines every sum by properness of $`Q'[2m]`$, so there are at most $`24mT+1`$ sums. Taking $`m=\lceil 1000(1+T/|\mathcal S|)\rceil`$ gives a contradiction for large $`N`$.

Thus $`e=a\xi+b\zeta`$ with rational coordinates of common denominator $`\lesssim1`$. Indeed take the difference at a nearest pair of $`n`$ values in (7), separated by $`\lesssim1`$. The ratios are the same at a farthest pair, giving

```math
T|\xi|\lesssim I',\qquad T|\zeta|\lesssim J'.
```

Do this for both steps. From one point of (6) it follows that $`c`$ also has rational coordinates of sizes $`\lesssim I',\lesssim J'`$ with the same common denominator $`D\lesssim1`$ after clearing both steps. Hence every element of $`V'`$ is of the form

```math
(a x+b y)/D,\quad |x|\le U,\quad |y|\le W,\quad
(x,y)\in\Lambda=\{(x,y)\in\mathbb Z^2:D\mid a x+b y\}
```

for $`U\lesssim I'`$, $`W\lesssim J'`$ with $`U,W\ge1`$.

Scale the axes by $`1/U,1/W`$ and use the [lattice basis estimate](../spectral-rows/README.md#2-a-lattice-fact) for the scaled $`\Lambda`$. For orthogonalized lengths $`l_1,l_2`$ all the needed basis coefficients are bounded by $`O(1/l_i)`$. If both lengths are at most one, the volume of the resulting coefficient box is $`\ll1/(l_1 l_2)\le UW`$. If one exceeds one, the remaining length is $`\gg1/\max(U,W)`$ by the basis bounds and the minimum nonzero length. The volume is again $`O(UW)\lesssim N`$. Undo scaling and apply $`(x,y)\mapsto(a x+b y)/D`$, which is integer valued on this lattice. This gives a centered progression of rank at most two and volume $`\lesssim N`$ containing $`V'`$.

This contradicts the starting hypothesis, proving [Cluster Heights, Proposition 2](../cluster-heights/samples.md) in the enlarged range.
