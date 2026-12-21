# Conditional triples with one exclusion

[Main theorem](README.md) · [Difference estimates](layers.md) · [Checker](check.py)

Use the group $`F`$, family of sets, mean self-difference
$`\phi`$, deficit $`\Delta`$ and subgroup $`H`$ of [layers.md](layers.md).
Let $`C\subseteq F`$ and let $`P\subseteq F`$ be invariant under shifts
by $`H`$. Take independent uniform $`x\in H,y\in F`$ and put $`z=x+y`$.
Write

```math
\begin{aligned}
  U&=\Pr[x,y,z\in C,\ y\in P],\\
  B_x&=\mathbb E[1_C(x)\phi(x)],\qquad
    B_y=\mathbb E[1_{C\cap P}(y)\phi(y)],\\
  S&=\phi(x)+\phi(y)+\phi(z),\qquad D=\Delta_+.
\end{aligned}
```

The exclusion will keep the two unrestricted labels out of one
specified subgroup. Since $`P`$ is invariant under $`H`$, both $`y,z`$
are in $`P`$ on the event counted by $`U`$.

## 1. Small values

Put $`w=(4-2\lambda)/15`$. For $`s\ge0`$ put
$`\eta=D-\lambda+2s`$. We have

```math
\Pr[S\le s]\le
  \frac{400}{71}\left(s+\frac25D\right)\frac{2\eta_+}{w}. \tag{1}
```

Indeed for any fixed $`x`$, let $`d`$ be the probability of $`S\le s`$
over $`y`$. If positive, [the unrestricted estimate (1)](layers.md)
gives

```math
s-\phi(x)\ge\tfrac{71}{400}d-\tfrac25\Delta-\tfrac12\phi(x).
```

This gives the first factor. For the probability over $`x`$ that
the event is possible at all, we use the
[near-period count](../coprime-rough/weights.md#1-when-all-three-values-are-small)
with the raw density. Write $`b_*=(1+\lambda-\Delta)/3`$ and
$`\rho(u)=b_*-\phi(u)`$. This is symmetric and subadditive.
The argument of that count, using $`z'=-x-y`$, gives

```math
\rho(x-y)\le1-3b_*+2\phi(x)+2\phi(y)+\phi(z')\le\eta
```

on $`S\le s`$, and likewise for the other differences. Thus
$`\rho(3x)\le2\eta`$, while

```math
\rho(x)\ge b_*-s\ge1/3-\lambda/6-\eta/2.
```

For $`\eta\le0`$ the event is impossible because tripling is
invertible in $`H`$. For $`\eta\ge w/2`$ the second factor in (1)
is at least one. In between we have $`\rho(x)>w`$.
The same near-period count in $`H`$, applied with thresholds
$`2\eta,w`$, gives probability at most $`2\eta/w`$ for the two
conditions on $`x`$. This proves (1).

## 2. Scores for each label

Define

```math
a_i=\phi(i)/(S+2D/5)\quad(i=x,y,z),\qquad
f_t(a)=\left(1-\frac{1-a}{ta}\right)_+\quad(t,a>0),\qquad f_t(0)=0.
```

A vanishing denominator occurs with probability zero by (1).
The following bounds hold with each indicated label fixed.

```math
\begin{aligned}
  \mathbb E[f_t(a_x)\mid x]&\le c_x(t)\phi(x),\\
  \mathbb E[f_t(a_i)\mid i]&\le c_y(t)\phi(i)\qquad(i=y,z),\\
  c_y(t)&=\frac{50}{27}\frac{(t+3/8)^2}{t},\\
  c_x(t)&=\frac{100}{71}\frac{(t+1/2)^2}{t}
    \quad\text{with the option of taking the smaller of this and }
    \tfrac52+\tfrac73t\ \text{if }t\le15/2.
\end{aligned} \tag{2}
```

In detail, let $`u`$ be the value of $`\phi`$ at the fixed label and
$`V`$ the sum of its values at the other two. By [layers.md](layers.md),
the conditional mean of $`V`$ on any event of probability $`d>0`$
in the remaining variable is at least $`\beta d-\gamma\Delta-\sigma u`$,
where the constants are

```math
(\beta,\gamma,\sigma)=
\begin{cases}
  (71/400,2/5,1/2)&\text{fixing }x,\\
  (27/200,23/80,3/8)&\text{fixing }y\text{ or }z.
\end{cases}
```

For $`y`$ or $`z`$ fixed, $`x`$ is uniform in $`H`$, and $`V`$ has the form
$`\phi(x)+\phi(x+y)`$ or $`\phi(x)+\phi(x-z)`$ by evenness.
Apply the mean estimate to the positive domain of the score.
If $`tu\le2D/5`$ the score is zero. Otherwise its expectation is at most

```math
\frac{d(tu-2D/5+\gamma\Delta+\sigma u-\beta d)}{tu}
  \le \frac{(t+\sigma)^2}{4\beta t}u.
```

For a fixed $`x`$ we may alternatively use
[the positive part estimate (2)](../coprime-rough/estimates.md#1-three-estimates)
at threshold $`tu-2D/5>0`$. Thus if $`t\le15/2`$ we may bound the
expected score by

```math
\left(1-\frac{2D}{5tu}\right)
  \left(\frac52u+2D+\frac73(tu-2D/5)\right)
  \le\left(\frac52+\frac73t\right)u.
```

The coefficient linear in $`D`$ after expansion is $`2/15-1/t\le0`$.
This proves (2).

## 3. Nine rational tables

In [check.py](check.py) the array `TABLES` has nine entries.
Each consists of three rows of nonnegative integers, divided
by $`10^6`$ and padded on the right with zeros to give

```math
A_j,B_j\quad (1\le j\le23),\qquad R_i\quad (0\le i\le24).
```

Let $`R`$ interpolate linearly between $`R(i/24)=R_i`$. It is nonincreasing
and $`R_{23}=R_{24}=0`$. For $`t_j=(24-j)/j`$, the checker verifies

```math
\sum_j A_j f_{t_j}(a_x)
  +\sum_j B_j\big(f_{t_j}(a_y)+f_{t_j}(a_z)\big)
  + R(a_x+a_y+a_z)\ge1
```

for every triple of nonnegative multiples of $`1/24`$ with sum
at most one. This suffices everywhere on the simplex by the
[grid argument](../coprime-rough/weights.md#3-two-rational-tables).
Cut by the grid boundaries on each coordinate and the sum.
On each cell the left side is concave and all vertices have
grid coordinates.

For each table use the constants

```math
X=\sum_j A_j c_x(t_j),\qquad Y=2\sum_j B_j c_y(t_j),\qquad
W_i=\frac{1200}{71}\frac{24^2(R_i-R_{i+1})}{(24-i)(23-i)}
  \quad(0\le i\le22).
```

For $`D\ge0`$ and $`\lambda\ge0`$ define

```math
\begin{aligned}
  L_i(D,\lambda)
  &=\max_{v\in\{i/24,(i+1)/24\}}
    \big((1-v/5)D-(1-v)\lambda\big)_+,\\
  Z(D,\lambda)&=D\sum_{i=0}^{22} W_i L_i(D,\lambda).
\end{aligned}
```

We obtain

```math
U\le X B_x + Y B_y + \frac{Z(D,\lambda)}{1-\lambda/2}. \tag{3}
```

Integrate the verified inequality on the event counted by $`U`$.
For each score retain only membership in $`C`$ for $`x`$ or in
$`C\cap P`$ for $`y,z`$ and apply (2), using that $`z`$ is uniform in $`F`$.

The term involving $`R`$ vanishes if $`D=0`$. Otherwise
$`a_x+a_y+a_z=S/(S+2D/5)`$. For $`0\le v<1`$ take
$`s=(2D/5)v/(1-v)`$ in (1), giving

```math
\Pr[a_x+a_y+a_z\le v]\le
  \frac{1200D}{71(1-\lambda/2)}
  \frac{\big((1-v/5)D-(1-v)\lambda\big)_+}{(1-v)^2}.
```

Multiply by $`-R'(v)`$ and integrate through $`23/24`$.
On each interval bound the numerator in the fraction by
$`L_i(D,\lambda)`$ and integrate $`1/(1-v)^2`$ exactly. This proves (3).
