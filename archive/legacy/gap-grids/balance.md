# A conditional three-count inequality

[Statement](README.md) · [Conditional bounds](pairs.md) · [Exact check](check.py)

## 1. The lower bound

Assume $`1/2\le p\le1`$, $`H_0\ge H_1\ge H_2\ge0`$, $`\sum H_i=p+3/5`$, $`s_i\ge0`$, $`s=\sum s_i=2/5`$ and $`H_i+s_i\le p`$. Use [the conditional estimates](pairs.md) throughout. Probabilities and expectations here are conditional on the initial miss of the short grids.

Set $`U(x)=x-x^2/2+x^3/(6p)`$, $`U_i=U(H_i)`$ and $`f_i=U(H_i+s_i)-U_i`$. Write

```math
z_i=H_i-h_i,\quad
e_i=h_i-h_i^2/2+H_i^3/(6p)-q_i,\quad
D_i=U_i-q_i=(1-H_i)z_i+z_i^2/2+e_i.
```

Thus $`0\le z_i\le H_i`$, $`0\le e_i\le H_i^3/(6p)`$. By definition

```math
Q_i^*-q_i\le f_i+s_i z_i+e_i.
```

For the mesh charge we can separately use the bound $`s_i`$ since at least one interval was lost on that event.

Choose symmetric edge weights $`0\le T_{ij}\le1`$ summing to two over $`i<j`$. As in [the tree bound](../three-masks/balance.md#1-three-counts),

```math
\Pr\left(\sum X_i=0\right)\ge
  1-\sum_i q_i+\sum_{i<j}T_{ij}\,\mathbb E[b_i b_j].
```

Insert the pair lower bound. For $`i<j`$ its value at $`z=e=0`$ is

```math
W_{ij}=U_i H_j+U_j H_j-H_j^2-(H_i-H_j)H_j^2/(2p).
```

Its change from this value is

```math
-H_j(D_i+D_j)+(H_j-U_i)z_j+D_i z_j.
```

We can drop the final nonnegative term in a lower bound.

## 2. The difference

Choose no saving in the mesh bound, or choose a single ordered pair $`(r,k)`$ of different indices. Put $`P_0=0`$ and $`y_i=0`$ with no saving. With a pair put

```math
P_0=H_{\max(r,k)} s_r^2/6-H_k^3/(72p),\qquad
y_i=1_{\{i=k\}}s_r^2/6.
```

The saving in the mesh bound is $`P_0-\sum_i y_i z_i`$. Put $`R_i=\sum_{j>i}s_j`$ and define

```math
\begin{aligned}
  B&=1-s^2(1-p)/p-\sum_i U_i-\tfrac12\sum_i s_i^2-\sum_i R_i f_i
    +\sum_{i<j}T_{ij}W_{ij}+P_0,\\
  a_i&=1-\sum_{j\ne i} T_{ij}\min(H_i,H_j),\\
  c_i&=\sum_{j<i}T_{ji}(H_i-U_j)-y_i.
\end{aligned}
```

For each $`i`$ choose a flag $`l_i\in\{0,1\}`$. Price the directed costs with first index $`i`$ using $`s_i`$ at zero and by $`f_i+s_i z_i+e_i`$ at one. Put $`t_i=c_i-l_i R_i s_i`$. Subtracting the resulting mesh upper bound from the preceding lower bound gives at least

```math
B+\sum_i\left(
  -(1-l_i)R_i(s_i-f_i)
  +(a_i-l_iR_i)e_i
  +(a_i(1-H_i)+t_i)z_i+a_i z_i^2/2
\right).
```

Use the endpoints for $`e_i`$. If $`a_i\ge0`$ drop the quadratic and take endpoints in $`z_i`$. Otherwise use concavity. A sufficient contradiction is

```math
\begin{aligned}
  0<&\ B+\sum_i\Big(
    -(1-l_i)R_i(s_i-f_i)+\min(0,(a_i-l_iR_i)H_i^3/(6p))\\
  &\qquad+\min\big(0,(a_i(1-H_i)+t_i)H_i,
    (a_i(1-H_i/2)+t_i)H_i\big)\Big).
\end{aligned}
\tag{12}
```

## 3. Verification

The [integer check](check.py) establishes (12) with one choice of edge weights, saving and flags throughout each retained simplex. Weights are listed in `WEIGHTS` in units of $`1/12`$ in the order $`01,02,12`$. They obey the edge constraints. Allow no saving or any of the six pairs, and fix $`l_2=1`$ since $`R_2=0`$.

Use [degree-four polarization and subdivision](../three-masks/balance.md#3-exact-verification). In the three $`H`$ coordinates set $`p=\sum H_i-3/5`$. Keep only $`H_0\le p`$ from the three mass constraints for now. In units of $`1/60`$ put

```math
\begin{aligned}
  A&=(30,30,6),& B&=(22,22,22),&C&=(30,18,18),&O&=(36,36,0),\\
  E&=(60,36,0),& F&=(48,48,0),&G&=(32,32,32),&H&=(60,18,18).
\end{aligned}
```

Cone from $`O`$ over the faces not containing it. These are the triangle $`ABC`$ at $`p=1/2`$, the quadrilateral $`EFGH`$ at $`p=1`$ and the quadrilateral $`BCHG`$ at $`H_1=H_2`$, directly by the linear inequalities. Indeed the remaining planes $`H_0=H_1`$, $`H_2=0`$, $`H_0=p`$ contain $`O`$. Use diagonals $`EG,BH`$. The $`s_i`$ triangle has the three permutations of $`(24,0,0)`$ in the same units. Each tetrahedron times this triangle is covered by the ten shuffles of three steps and two steps, by sorting cumulative barycentric coordinates as in the cited verification. Discard a simplex if for a fixed index $`H_i+s_i>p`$ at all vertices. Use longest-edge bisection otherwise when a certificate has not yet been found.

For the arithmetic in `evaluate`, let $`d=5\sum s_i/2`$ and $`p'=\sum_i(H_i+s_i)-d`$ at the integer input. Homogenize each polynomial or rational expression by multiplying its value on that input divided by $`d`$ (thus at $`p=p'/d`$) by $`72 p'd^3`$. This gives homogeneous polynomials of degree four. The first coordinate is the part of $`B`$ without the saving. For each index the next six entries are the homogenizations of

```math
a_iH_i^3/(6p),\quad
(a_i(1-H_i)+c_i)H_i,\quad (a_i(1-H_i/2)+c_i)H_i,\quad
R_i(s_i-f_i),\quad R_i H_i^3/(6p),\quad R_i s_i H_i,
```

using $`y_i=0`$ here. The final six pairs record $`P_0`$ and $`y_k H_k`$ for the optional savings. The routine `polar` applies the alternating sum at the nonempty subsets of the four slots, with repeated vertices allowed. Then `positive` applies the chosen saving, flags, additions and minima to these entries. Early rejection only narrows the set of certificates used.

The same choices must pass strictly at all vertex quadruples. Thus for each fixed selection of terms from the minima every corresponding polynomial has strictly positive polar coefficients. Expanding convex combinations proves (12) on that simplex. This finishes the contradiction on the entire domain.
