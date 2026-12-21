# A list on one grid

[Main results and proof index](README.md)

## 1. Normalization

In the theorem write $`H=N^\alpha`$ and use the notation

```math
G=(x,y,z),\qquad D_0=\max(x,y,z)/G\asymp_* N^{1+\beta}.
```

Parentheses here and on tuples of integers denote greatest common divisor. We first fix $`G`$ and divide all labels by it. For given $`G`$ let $`n_G`$ be the maximum of the three counts of labels divisible by $`G`$. Since labels have polynomial size, $`\sum_G n_G\lesssim N`$. By [Raw Normals, (2)](../raw-normals/README.md#1-a-raw-count), the number of records for this $`G`$ is $`\lesssim n_G^2 H`$. Indeed $`D_0`$ exceeds $`n_G H`$ by a power, and we may count all multiples of a normal and both signs. The loss is uniform up to a subpower in $`N`$ by that result with list size bound $`\max(n_G,\lceil\log N\rceil)`$, at most a subpower multiple of $`n_G`$ when $`n_G>0`$.

If we have $`\gtrsim N^2 H`$ records, some $`G`$ thus contributes $`\gtrsim n_G N H`$, so $`n_G\gtrsim N`$. Keep that $`G`$. Divide by it, now imposing $`(x,y,z)=1`$ throughout. A common progression for the divided labels pulls back by multiplying both steps by $`G`$.

Partition by dyadic label sizes $`Y_i`$ and signed dyadic coefficient sizes $`U_i`$. We retain $`\gtrsim N^2 H`$ records with signs and scales fixed, on lists $`V_i\subset [Y_i/2,Y_i]`$, with $`U_i\asymp_* H`$. Then $`Y=\max_i Y_i\asymp_* N^{1+\beta}`$. At least two $`Y_i`$ have this same exponent since the three terms in the relation sum to zero and the coefficients have the same exponent.

## 2. A grid in any one role

Suppose $`\gtrsim N^2 H`$ of these records have their $`x`$ on a grid $`g[1,L]`$ for a positive integer $`g`$ and $`L\lesssim N`$. We may choose any role as $`x`$. This argument does not use any restriction on the content of the coefficients.

Fix $`y,z`$. From $`Ax+By+Cz=0`$ we get

```math
g\mid By+Cz,\qquad 0< |By+Cz|\lesssim H N g. \tag{3}
```

The number of records for fixed $`y,z,B,C`$ is $`\lesssim1`$ by divisors. The lattice of $`(B,C)`$ in (3) has index $`g`$ since $`(g,y,z)=1`$ on a participating pair. Intersect the coefficient box of side $`\lesssim H`$ with the closed strip including zero. The area is $`\lesssim H^2 N g/Y`$ since $`\max(y,z)\asymp_*Y`$.

Whenever the coefficient pairs at $`y,z`$ span two dimensions, their count is $`\lesssim H^2 N/Y`$. Indeed include the origin and triangulate the hull using all these points. Each triangle has area at least $`g/2`$ and there are at least the number of coefficient pairs minus one triangles. Since $`\beta>\alpha`$, such pairs of labels give a power saving in the total.

Otherwise write $`(B,C)=t(u,v)`$ for a primitive integral direction, with $`u>0`$ and $`uv\ne0`$. There are $`\lesssim H/\max(|u|,|v|)`$ records at this pair. Also

```math
f=\frac{g}{(g,uy+vz)}\mid t,
```

so there are $`\lesssim H/(f\max(|u|,|v|))`$ records. By dyadic partition we may therefore keep $`\gtrsim N^2 H`$ with $`f,|u|,|v|\lesssim1`$, then fix all three by pigeonhole. Since $`|t|\asymp_* H`$, we have on all remaining edges

```math
uy+vz\in g'[-L',L'],\qquad
g'=g/f,\qquad L'\lesssim N. \tag{4}
```

At a fixed $`x,y`$, there are $`\lesssim H`$ records of this kind. Indeed for each $`A`$ one has $`t\mid Ax`$, and $`t`$ fixes $`z`$. Thus $`\gtrsim N`$ values of $`x`$ participate.

There are $`\gtrsim N^2`$ edges $`y,z`$ by the fixed-pair upper bound. Delete vertices of degree less than one quarter of the initial number of edges divided by $`N`$ until none remain. We can take any remaining edge $`y_0,z_0`$. Each neighbor $`y`$ of $`z_0`$ satisfies $`u(y-y_0)\in g'[-2L',2L']`$. Each neighbor $`z`$ of $`y_0`$ satisfies $`vz\in -u y_0+g'[-L',L']`$. These two neighborhoods and the participating $`x`$'s all lie in

```math
\{(g' j+y_0 k)/|uv|:\ |j|\lesssim N,\ |k|\lesssim1\}.
```

Here and below the indices in a progression are integers. The integer points in this set lie in a centered integral progression of volume $`\lesssim N`$ by the [two-dimensional basis argument](../cut-harmonics/expansion.md#1-the-scales). Explicitly the divisibility condition on $`(j,k)`$ has a basis $`(c,0),(b,d)`$ with $`1\le c,d\le |uv|`$, $`0\le b<c`$. Its two basis coefficients at these points have sizes $`\lesssim N`$ and $`\lesssim1`$ respectively. This proves the conclusion for one grid.

## 3. Removing grids

Suppose the common progression conclusion fails, with a fixed power tolerance in its length and population bounds. Then there exist fixed $`\lambda,\delta>0`$ such that every grid of length at most $`N H^\lambda`$ in any one position contributes at most $`N^2 H^{1-\delta}`$ records. Otherwise a sequence of counterexamples with $`\lambda,\delta\downarrow0`$ gives exactly §2. In particular all $`Y_i>N`$ eventually, since otherwise a whole role lies on the unit grid.

Take $`0<\kappa<\min(\lambda,\delta)/3`$ small enough to keep the common progression exclusion with bounds $`N H^\kappa`$ and $`N H^{-\kappa}`$. In each role successively remove labels lying on grids of length $`N H^\kappa`$ whenever at least $`N H^{-\kappa}`$ remaining labels lie on that grid. At most $`3 H^\kappa`$ removals occur. By the bound just proved their total cost is negligible. We therefore have

```math
|V_i\cap a[1,N H^\kappa]|<N H^{-\kappa}
  \qquad (a\text{ any positive integer},\ 1\le i\le 3). \tag{5}
```

Every common progression exclusion persists on the remaining lists.
