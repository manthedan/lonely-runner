# A conditional triple estimate

[Main theorem](README.md) · [Self-difference estimates](estimates.md) · [Checker](check.py)

Keep the notation and hypotheses of [estimates.md](estimates.md).
Write $`C\subseteq G`$ and let $`H\le G`$ be arbitrary.
Take independent uniform $`x\in H`$ and $`y\in G`$, and write $`z=x+y`$.
Set

```math
\begin{gathered}
U=\Pr[x,y,z\in C],\qquad
B_x=\mathbb E[1_C(x)\phi(x)],\qquad B_y=\mathbb E[1_C(y)\phi(y)],\\
S=\phi(x)+\phi(y)+\phi(z),\qquad e=\Delta_+.
\end{gathered}
```

We prove for each row of the table that

```math
\begin{gathered}
U\le X B_x+Y B_y+\tfrac{45}2 D e^2 ,\\
\begin{array}{c|rrr}
  &X&Y&D\\\hline
  1&8.64&41.5&9.8\\
  2&5.12&102&71
\end{array}
\end{gathered} \tag{1}
```

In the second row the price paid on the restricted variable $`x`$
is smaller, at the expense of the other two prices. This trade
allows the same estimate to be used after several additional
divisibility conditions on $`x`$.

## 1. When all three values are small

For any $`s\ge0`$ put $`\eta=e+2s`$. We claim

```math
\Pr[S\le s]\le\tfrac{45}2\eta^2. \tag{2}
```

For every fixed $`x`$, let $`d`$ be the conditional probability
over $`y`$ of $`S\le s`$. For $`d>0`$ the
[unrestricted estimate (4)](estimates.md#1-three-estimates)
gives

```math
s-\phi(x)\ge d/6-\Delta/2-3\phi(x)/4,\quad d\le3\eta.
```

This suffices when $`\eta\ge2/15`$ and when $`\eta=0`$.

Now take $`0<\eta<2/15`$. Let $`G`$ act by translation on a disjoint
union of copies of itself, using the weights of the family in
[estimates.md](estimates.md). Write $`W`$ for the union of its
given sets, of measure $`b_*`$. The function

```math
\rho(u)=\mu(W\setminus(W+u))=b_*-\phi(u)
```

is symmetric and subadditive by the triangle inequality for
symmetric differences.

Write $`z'=-x-y`$. For $`S\le s`$, all three differences of $`x,y,z'`$
satisfy

```math
\rho(x-y)\le1-3b_*+2\phi(x)+2\phi(y)+\phi(z')
  \le\eta. \tag{3}
```

Indeed $`W+x,W+y`$ together have measure $`b_*+\rho(x-y)`$.
The complement of $`W\cup(W-z')`$ has measure $`1-2b_*+\phi(z')`$,
and each of the first two sets meets this union in at most
$`\phi(x)+\phi(y)`$. We used evenness of $`\phi`$.
Consequently

```math
\rho(3x)\le2\eta,\qquad
\rho(x)\ge b_*-s\ge1/3-\eta/2>4/15,
```

since $`3x=(x-y)+(x-z')`$.

By the [near-period count](../sum-free-stability/collisions.md#52-triangles-with-three-small-values)
applied within $`H`$, the probability of these two conditions for
$`x`$ is at most $`2\eta/(4/15)`$. To recall the argument, let $`E`$
be the set in $`H`$ given by the conditions. Put
$`j=\lceil(4/15)/(2\eta)\rceil-1`$ and $`V=\{0\}\cup3\cdot E`$ using
tripling. The $`j`$-fold sumset of $`V`$ misses $`E`$ by subadditivity.
If its period has index $`m`$ and $`V`$ meets $`k`$ period cosets,
Kneser gives at least $`j(k-1)+1`$ occupied cosets. The period
itself is filled. Tripling is invertible in the quotient, so $`E`$
meets exactly $`k-1`$ other cosets, disjoint from the occupied ones.
This gives $`m\ge(j+1)(k-1)+1`$ and hence the stated bound.

Combining the probability for $`x`$ with $`d\le3\eta`$ proves (2).

## 2. Allocating the count to the three labels

When $`S+e/2>0`$ put

```math
a_x=\frac{\phi(x)}{S+e/2},\qquad
a_y=\frac{\phi(y)}{S+e/2},\qquad
a_z=\frac{\phi(z)}{S+e/2}.
```

The remaining case has probability zero by (2) at $`s=0`$.
For $`t>0`$ let

```math
f_t(a)=\left(1-\frac{1-a}{ta}\right)_+
  \quad(a>0),\qquad f_t(0)=0.
```

The following estimates use the uniform measure on the variable
being averaged, with the indicated label fixed:

```math
\begin{aligned}
  \mathbb E[f_t(a_x)\mid x]&\le c_x(t)\phi(x),&
  c_x(t)&=\min\left(\frac{3(t+3/4)^2}{2t},\frac52+\frac73 t\right),\\
  \mathbb E[f_t(a_y)\mid y]&\le c_y(t)\phi(y),&
  c_y(t)&=\frac{3(t+3/8)^2}t.
\end{aligned} \tag{4}
```

The second estimate holds also with $`z`$ in place of $`y`$.

To see this, first note a consequence of
[estimates (3) and (4)](estimates.md#1-three-estimates). For a
fixed label of value $`u`$ under $`\phi`$, let $`V`$ be the sum of
the other two values. For the remaining randomness we have

```math
\mathbb E[V\mid D]\ge\beta d-\gamma\Delta-\sigma u
```

on every event $`D`$ of positive probability $`d`$. For a fixed $`x`$
use $`(\beta,\gamma,\sigma)=(1/6,1/2,3/4)`$, since the remaining
variable is uniform in $`G`$. For a fixed $`y`$ or $`z`$ use
$`(1/12,1/4,3/8)`$. Indeed then $`x`$ is uniform in $`H`$, and the
other value is $`\phi(x+y)`$ or $`\phi(x-z)`$, respectively. Here
$`x,z`$ are independent since $`y`$ was uniform in $`G`$.

If $`tu-e/2\le0`$ the score is zero. Otherwise take $`D`$ to be its
positive domain. The expected score is at most

```math
\frac{d(tu-e/2+\gamma\Delta+\sigma u-\beta d)}{tu}
  \le\frac{(t+\sigma)^2}{4\beta t}\,u,
```

by maximizing a quadratic. This gives the quadratic bounds in (4).
For a fixed $`x`$, we can instead apply
[estimate (2)](estimates.md#1-three-estimates) at threshold $`tu-e/2`$.
Then the expected score is at most

```math
\left(1-\frac{e}{2tu}\right)
  \left(\frac52u+2e+\frac73(tu-e/2)\right)
  \le \left(\frac52+\frac73t\right)u.
```

This proves (4).

## 3. Two rational tables

For $`1\le j\le23`$ use $`t_j=(24-j)/j`$.
Each table in [check.py](check.py) gives three rows of
nonnegative rational numbers $`A_j,B_j`$ and $`R_i`$, where
$`0\le i\le24`$. Divide the stored integers by $`100000`$,
padding the ends of the rows with zeros. Let $`R`$ be piecewise
linear with $`R(i/24)=R_i`$. It is nonincreasing, with
$`R_{23}=R_{24}=0`$.

The checker establishes the inequalities

```math
\begin{aligned}
  \sum_j A_j f_{t_j}(a_x)
    +\sum_j B_j(f_{t_j}(a_y)+f_{t_j}(a_z))
  +R(a_x+a_y+a_z)&\ge1,\\
  \sum_j A_j c_x(t_j)&\le X,\\
  2\sum_j B_j c_y(t_j)&\le Y,\\
  \sum_{i=0}^{22}\frac{24^2(R_i-R_{i+1})}{(24-i)(23-i)}&\le D.
\end{aligned} \tag{5}
```

The first holds for all nonnegative $`a_x,a_y,a_z`$ of sum at
most one. For this it suffices to check all triples of multiples
of $`1/24`$. Cut the simplex along the grid for each coordinate
and for their sum. On each resulting cell, every score is concave
since $`f_{t_j}`$ vanishes through $`j/24`$ and is concave from there
on. The penalty is affine there. Each vertex has grid coordinates,
since at least two coordinates are at grid boundaries and the
third coordinate or the sum must be at a grid boundary. This
proves the reduction to a finite check.

Integrate the first inequality on the event $`x,y,z\in C`$.
For each score keep only membership of its own label in $`C`$
and apply (4). Since $`z`$ has the law of $`y`$, (5) bounds the
score terms by $`X B_x+Y B_y`$.

When $`e=0`$ the penalty vanishes almost surely. Otherwise write
$`U_0=S/(S+e/2)`$. For $`0\le v<1`$, (2) gives

```math
\Pr[U_0\le v]\le \tfrac{45}2 e^2/(1-v)^2.
```

Thus the expected penalty is at most

```math
\tfrac{45}2 e^2\int_0^{23/24}\frac{-R'(v)}{(1-v)^2}\,dv
  \le\tfrac{45}2 e^2 D,
```

where the integral on each grid interval is precisely the
corresponding summand in (5). This proves (1).
