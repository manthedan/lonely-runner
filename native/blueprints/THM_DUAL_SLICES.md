# THM_DUAL_SLICES

[THM_DUAL_SLICES](../claims.jsonl) · AI-assisted proof for independent review.

The exclusion at $`7/50`$ also follows from [Yi, Gill, Kim and Bu, Corollary 12.3](https://arxiv.org/pdf/2610.40694v3#page=50) and [Giri and Kravitz, Proposition 8.1](https://arxiv.org/pdf/2304.01462#page=14). The direct verification below uses width and parity.

1. **Step 1 [uses OBJ_DUAL_SLICES].** Let $`T\subset(\mathbb R/\mathbb Z)^n`$ be a connected proper subtorus of codimension two. Write $`T=\ker A`$ for a two-row integer matrix with columns $`a_i`$ generating $`\mathbb Z^2`$, using a basis of its saturated annihilator. Conversely such matrices give connected kernels by integer basis change. Properness means deleting any one column leaves rank two. Put

```math
Z=\sum[-a_i,a_i],\qquad d=2D(T)=1-2L(T).
```

Lifting the center to $`(1/2,\ldots,1/2)`$ gives

```math
d=\min\{t:t\ge0,\quad tZ\cap (\textstyle\sum a_i+2\mathbb Z^2)\ne\varnothing\}.
```

Discard zero columns for the bounds below. If $`d>0`$, each such parity point in $`dZ`$ lies on its boundary.

2. **Step 2 [uses 1].** Assume $`d>0`$. Let $`W=\min_{0\ne u\in\mathbb Z^2}\sum |u\cdot a_i|`$. By a unimodular coordinate change make a minimizer the last coordinate. Changing column signs preserves Step 1. Write the nonhorizontal columns as $`(x_i,y_i)`$ with $`y_i>0`$, so $`\sum y_i=W`$, and let $`H`$ be the total positive horizontal length. Make a sorted list $`r_1\le\cdots\le r_W`$ repeating $`x_i/y_i`$ exactly $`y_i`$ times. Write $`X=H+\sum r_j`$. The extremes at ordinate $`v`$, $`|v|\le dW`$, are

```math
d(X-2H-2\,\mathrm{hi}_m),\qquad d(X-2\,\mathrm{lo}_m),
  \quad m=(W-v/d)/2,
```

where $`\mathrm{lo},\mathrm{hi}`$ sum the smallest and largest $`m`$ entries including a fractional last entry. Indeed, beginning at the upper vertex, reducing the ordinate by $`2dm`$ costs least or most horizontal displacement in this order, with the horizontal interval added independently.

3. **Step 3 [uses 2].** Take $`v=0`$ for $`W`$ even, $`1`$ for $`W`$ odd, so $`v\le dW`$ by Step 1. If $`v<dW`$, the slice length is at most two, since its interior misses $`X+2\mathbb Z`$. The central half-length is $`dC`$, where

```math
C=H+\min_{t\in\mathbb R}\sum |r_j-t|\ge W/2.
```

The minimum is at a median by Step 2. Rounding this median to the nearest integer increases the sum by at most $`W/2`$, and every integer gives at least $`W`$ by minimality. By convexity toward the upper vertex the slice at $`v`$ thus has length at least $`dW-v`$. Consequently $`dW\le 2+v`$. For $`v<dW`$ we also have

```math
H+\min(1,m)(r_W-r_1)\le H+\mathrm{hi}_m-\mathrm{lo}_m\le1/d.
```

4. **Step 4 [uses 3].** For $`0<d=p/q<1`$ reduced this decides membership in any dimension. If $`1/d=w`$ is an odd integer, the two-speed pair $`1,w-1`$ with a free coordinate and a repeated speed realizes $`d`$ already in four coordinates. For three coordinates simply repeat a speed, and higher dimensions add free coordinates. Indeed an odd relation of length $`w`$ gives $`d\ge1/w`$ and the time $`(w-1)/(2w)`$ gives equality. Otherwise $`v<dW`$, $`m\ge1/(2p)`$. Shearing by an integral multiple of $`y`$ gives $`0\le r_1<1`$, leaving $`H`$ unchanged. Thus only

```math
W\le 3/d,\quad H\le1/d,\quad
0\le x_i\le W(1+2q)
```

need be tested. Try Step 1 on this finite set of matrices, padding with zero columns to the requested size. Across all dimensions the nonzero columns number at most $`4/d`$. For $`d=0`$ take all coordinates free except two copies of one coordinate.

5. **Step 5 [uses 3, exclusion at $`d=7/25`$].** We answer the question after [Giri–Kravitz Proposition 8.1](https://arxiv.org/pdf/2304.01462#page=14). Even $`W`$ would satisfy $`W\le7`$, so the only possible ordinate is zero. Thus $`dC=1`$ by parity and first contact. Only the median group can be split at a cumulative length $`W/2`$, so $`C`$ has denominator at most $`W\le6`$ by the median formula for even $`W`$, whereas $`25/7`$ does not. Hence $`W=5,7,9`$. The only possible ordinates are $`\pm1`$. By central symmetry and reflecting the horizontal coordinate if necessary, the right endpoint $`(z,1)`$ is a parity point.

6. **Step 6 [uses 5].** Write $`b/k`$ reduced for $`r_{\lceil m\rceil}`$, with $`j`$ preceding strictly smaller entries. Its multiplicity is at least $`k`$, so no positive consecutive gap to its right can occur before index $`j+k`$. By Step 2

```math
kz-b=dP,\qquad P=k(H+\textstyle\sum|r_i-b/k|)\in25\mathbb N.
```

A gap $`r_{i+1}-r_i`$ has coefficient $`\min(i,W-i,m)`$ in $`\mathrm{hi}_m-\mathrm{lo}_m`$ and coefficient $`i`$ on the left or $`W-i`$ on the right in the deviation sum. Hence

```math
7\le dP\le k\max(1,(W-k-j)/m).
```

For $`W=5,7,9`$ this last bound is at most $`9`$, so $`P=25`$. At $`W=9`$, $`k\ge7`$ is impossible by $`C\ge W/2>25/k`$. The displayed bound then leaves only

```math
(W,k)=(5,2),(5,3),(7,3),(7,4),(7,7),(9,4),(9,5)
```

all with $`j=0`$. Thus $`kz=b+7`$ and $`kX=Wb+25`$. In particular $`k\mid 25-7W`$, leaving $`(5,2),(7,3),(7,4)`$. In the first case $`k(X-z)=4b+18`$ contradicts $`X\equiv z\bmod 2`$.

7. **Step 7 [uses 6].** The other two cases have equality in Step 6, with $`(W-k)/m>1`$. Therefore $`H=0`$ and the only positive gap is at $`i=k`$. All columns are on two lines. Split each column into copies of its primitive vector, which can only enlarge the generated lattice. The first direction has one copy, with last coordinate $`k`$. The second has at most $`W-k\le4`$ copies. Their count times the absolute determinant with the first is $`P=25`$. Thus the count is one and the determinant 25, impossible by Step 1. In particular **no connected proper subtorus of codimension two has distance $`7/50`$**, whereas the finite subgroup generated by $`(12/25,9/25)`$ does. Independent exhaustive checks are [verify_dual_slices and verify_seven_fifty](../oracle.py).
