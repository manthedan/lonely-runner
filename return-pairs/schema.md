# Integer format of the certificate

[Main results and proof index](README.md)

The [certificate](certificate.txt) consists of whitespace-separated signed decimal integers. The scale is $`D=10^8`$ except at the specified counts and caps. Each scaled entry $`n`$ denotes $`n/D`$. Vector indices start at zero. The [pricing argument](price.md) defines the quantities used below.

## 1. Order of the fields

Read the unscaled number $`K`$ of displacement knots, then $`K`$ scaled pairs $`(b,s)`$. The abscissas increase strictly from zero. At all knots $`0<s\le1/5`$ and $`b\le s`$, with equality $`b=s`$ at the last knot. Interpolate linearly in $`b`$, writing $`u=s-b`$. The two knots in this certificate are $`(0,1/5)`$ and $`(1/10,1/10)`$, hence $`s=1/5-b`$.

Read the unscaled number of boxes. Each box contains the following fields in order.

1. Three unscaled integers $`X_*,Y,N_v`$. The state caps satisfy $`3\le X_*\le256`$ and $`4\le Y\le256`$. There are $`N_v\ge1`$ local selectors. All boxes here use $`X_*=16`$ and $`Y=48`$.
2. Nine scaled parameters $`m_0,m_1,b_0,b_1,d_0,d_1,\Delta_0,\Delta_1,t_0`$. The first eight give the four closed intervals of the box. The last is the reference $`t_0`$ in (17) and (18). Here $`d=\mathbb E\sum_i p_i^2`$ and $`\Delta=2-m-t`$. The interval for $`b`$ must lie in a single knot segment.
3. Six vectors of six scaled coefficients each, the controls $`z^{ij}`$ of §2.
4. A scaled vector of 77 prices. In order these are $`a`$, the 38 entries of $`w`$, the 21 coefficients of $`S`$, then $`-c`$, the 13 values $`-\beta_\gamma`$, the two values $`-w_h`$ and finally $`-w_*`$. This last entry prices the event $`H+D=0`$ in (13), where $`D`$ denotes the common structural count. All 17 entries beginning at $`-c`$ are nonpositive.
5. The $`N_v`$ local selectors. Each consists of 19 scaled entries, first the 13 entries of $`v`$ in the order of $`L`$ in (11), then the six nonnegative $`v_{hk}`$. Use $`h=7/5,11/5`$ in that order, and within each value use $`k=1,2,\infty`$. The two $`w_h`$ use the same order. No local partition is transmitted.

## 2. The controls in each box

Let $`x=(m-m_0)/(m_1-m_0)`$ and $`y=(b-b_0)/(b_1-b_0)`$, using zero on a degenerate interval. Read the controls in order $`i=0,1,2`$ with $`j=0,1`$ inside each $`i`$. Each is a vector of length six in the order of $`U`$ in [the pricing argument](price.md#4-a-sufficient-collection-of-inequalities). Use

```math
z(m,b)=\sum_{i=0}^2\sum_{j=0}^1
\binom2i x^i(1-x)^{2-i} y^j(1-y)^{1-j} z^{ij}.
```

Take $`\delta=0`$ in (17) and (18). All other prices are fixed in the box.

The [global verification](global.md) requires the boxes to cover the domain

```math
1\le m,\quad 0\le b\le b_{\max},\quad 0\le d\le t,\quad
\Delta\ge0,\qquad t=2-m-\Delta\ge5/9,
```

where $`b_{\max}`$ is the last knot abscissa. The boxes may extend past the two oblique faces. The global inequality only needs to hold on the domain.

## 3. Bases and constants

The angular parameters $`\gamma`$ in order are

```math
(5,8,11,14,17,20,24,30,40,50,60,80,100)/200.
```

For $`w`$ use total degrees $`0,1,2,3`$ in order. Within each degree take nondecreasing tuples of labels in lexicographic order over $`0,\ldots,5`$ for $`(H,B,C,D,E,F)`$. At degree three require at least one label from each triple. Skip a tuple if swapping $`1\leftrightarrow2`$ and $`4\leftrightarrow5`$ simultaneously and sorting gives a lexicographically smaller tuple. For the others take the arithmetic mean of the original and swapped factorial monomials. The corresponding entry of $`P_0`$ is just the product of means at those tuple indices, since the two products agree.

For $`S`$ use first

```math
1_{\{x\ne1,2\}}|y-1|+\tfrac12 x(x-3)_+y.
```

Then take the eight indicators of $`(x,y)=(i,j)`$ for $`0\le i,j\le2`$ in lexicographic order omitting $`(0,0)`$. The last twelve entries are

```math
\begin{gathered}
y1_{x=0},\quad x1_{y=0},\quad (x)_2 1_{y=0},\quad y1_{x=1},\quad y1_{x=2},
  \quad x1_{y=1},\quad x1_{y=2},\\
(x)_2 1_{y=1},\quad(x)_2 1_{y=2},
  \quad(y)_2 1_{x=0},\quad(y)_2 1_{x=1},\quad(y)_2 1_{x=2}.
\end{gathered}
```
