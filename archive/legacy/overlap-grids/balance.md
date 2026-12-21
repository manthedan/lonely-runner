# The asymmetric three-count inequality

[Statement](README.md) · [Probabilistic estimates](pairs.md) · [Exact check](check.py)

## 1. The lower bound

Recall that $`H_0\ge H_1\ge H_2\ge0`$, $`\sum H_i=8/5`$, $`s_i\ge0`$, $`\sum s_i=2/5`$ and $`H_i+s_i\le1`$. Use [the marginal bounds (6)](pairs.md#1-marginal-laws-and-shared-speeds), [the pair bound (9)](pairs.md#2-paying-for-the-overlap) and [the mesh bound (10)](pairs.md#3-the-directed-mesh).

Set $`U(x)=x-x^2/2+x^3/6`$, $`U_i=U(H_i)`$ and $`f_i=U(H_i+s_i)-U_i`$. Write

```math
z_i=H_i-h_i,\quad
e_i=h_i-h_i^2/2+H_i^3/6-q_i,\quad
D_i=U_i-q_i=(1-H_i)z_i+z_i^2/2+e_i.
```

Thus $`0\le z_i\le H_i`$, $`0\le e_i\le H_i^3/6`$. Subtracting $`q_i`$ in (6) gives

```math
Q_i-q_i\le f_i+s_i z_i+e_i.
```

We also have $`Q_i-q_i\le s_i`$ since at least one interval was lost on that event.

Choose symmetric edge weights $`0\le T_{ij}\le1`$ summing to two over $`i<j`$. As in [the tree bound](../three-masks/balance.md#1-three-counts),

```math
\Pr\left(\sum X_i=0\right)\ge
  1-\sum_i q_i+\sum_{i<j}T_{ij}\,\mathbb E[b_i b_j].
```

Insert (9). For $`i<j`$ its value at $`z=e=0`$ is

```math
W_{ij}=U_i H_j+U_j H_i-H_iH_j-(H_i-H_j)H_j^3/6.
```

Its change from this value is

```math
-H_j(D_i+D_j)+(H_j-U_i)z_j+D_i z_j.
```

We can drop the final nonnegative term in a lower bound.

## 2. The difference

Choose no saving in (10), or choose a single ordered pair $`(r,k)`$ of different indices. Put $`P_0=0`$ and $`y_i=0`$ with no saving. With a pair put

```math
P_0=H_{\max(r,k)} s_r^2/6-H_k^3/72,\qquad
y_i=1_{\{i=k\}}s_r^2/6.
```

The saving in (10) is $`P_0-\sum_i y_i z_i`$. Put $`R_i=\sum_{j>i}s_j`$ and define

```math
\begin{aligned}
  B&=1-\sum_i U_i-\tfrac12\sum_i s_i^2-\sum_i R_i f_i
    +\sum_{i<j}T_{ij}W_{ij}+P_0,\\
  a_i&=1-\sum_{j\ne i} T_{ij}\min(H_i,H_j),\\
  c_i&=\sum_{j<i}T_{ji}(H_i-U_j)-y_i.
\end{aligned}
```

For each $`i`$ choose a flag $`l_i\in\{0,1\}`$. Bound $`Q_i-q_i`$ by $`s_i`$ at zero and by $`f_i+s_i z_i+e_i`$ at one. Put $`t_i=c_i-l_i R_i s_i`$. Subtracting the resulting mesh upper bound from the preceding lower bound gives at least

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
    -(1-l_i)R_i(s_i-f_i)+\min(0,(a_i-l_iR_i)H_i^3/6)\\
  &\qquad+\min\big(0,(a_i(1-H_i)+t_i)H_i,
    (a_i(1-H_i/2)+t_i)H_i\big)\Big).
\end{aligned}
\tag{12}
```

## 3. Verification

The [integer check](check.py) establishes (12) with one choice of edge weights, saving and flags throughout each retained simplex. Weights are listed in `WEIGHTS` in units of $`1/12`$ in the order $`01,02,12`$. They obey the edge constraints. Allow no saving or any of the six pairs, and fix $`l_2=1`$ since $`R_2=0`$.

Use [degree-four polarization and subdivision](../three-masks/balance.md#3-exact-verification). Before imposing $`H_i+s_i\le1`$, keep $`H_i\le1`$. The sorted $`H`$ polygon and the $`s`$ triangle in units of $`1/30`$ have vertices

```math
\begin{aligned}
  &(30,18,0),(24,24,0),(16,16,16),(30,9,9),\\
  &(12,0,0),(0,12,0),(0,0,12).
\end{aligned}
```

Take the two triangles from the first vertex of the quadrilateral. Triangulate each product by the six shuffles, as in the cited verification. Use the same strict discard rule and longest-edge bisection.

For the arithmetic in `evaluate`, homogenize each polynomial by multiplying its value on the input divided by $`d=\sum_i(H_i+s_i)/2`$ by $`72d^4`$. The first coordinate is the part of $`B`$ without the saving. For each index the next six entries are the homogenizations of

```math
a_iH_i^3/6,\quad
(a_i(1-H_i)+c_i)H_i,\quad (a_i(1-H_i/2)+c_i)H_i,\quad
R_i(s_i-f_i),\quad R_i H_i^3/6,\quad R_i s_i H_i,
```

using $`y_i=0`$ here. The final six pairs record $`P_0`$ and $`y_k H_k`$ for the optional savings. The routine `polar` applies the alternating sum at the nonempty subsets of the four slots, with repeated vertices allowed. Then `positive` applies the chosen saving, flags, additions and minima to these entries. Early rejection only narrows the set of certificates used.

The same choices must pass strictly at all vertex quadruples. Thus for each fixed selection of terms from the minima every corresponding polynomial has strictly positive polar coefficients. Expanding convex combinations proves (12) on that simplex. This finishes the contradiction on the entire domain.
