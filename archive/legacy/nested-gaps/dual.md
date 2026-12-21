# A sharp density bound

[Main results and proof index](README.md)

## 1. A density inequality

Let $`\beta\in\{1/4,1/2\}`$ and $`0<c<1`$. Set $`a=2\beta`$. For $`j\ge1`$ put

```math
I_j=(2^{-j},2^{1-j}],\qquad
S_j=\sum_{i=0}^{j-1}a^i,\qquad
R_j=\sum_{i=0}^{j-1}(2a)^i.
```

Use the function

```math
K(t)=(R_j t-c S_j)_+\quad(t\in I_j),\qquad
K(t)=0\quad(t>1),\qquad
C_\beta(c)=(1-\beta)\sum_{j\ge1}\int_{I_j}K(t)\,dt. \tag{7}
```

Only finitely many terms are nonzero. For $`a=1`$, $`R_j 2^{1-j}<2`$ and $`S_j=j`$. For $`a=1/2`$, $`R_j 2^{1-j}=j 2^{1-j}\to0`$ and $`S_j\ge1`$. The function obeys

```math
K(t)=[t-c+aK(2t)]_+\qquad(0<t\le1).
```

In fact iterating this expression on $`I_j`$ amounts to the maximum of
$`\sum_{i=0}^{k-1}a^i(2^i t-c)`$ over $`0\le k\le j`$. The increments change sign at most once, from negative to positive, so one of the two endpoints gives the maximum.

For every nonnegative density satisfying [the two moments and the adjacent inequality](process.md#3-adjacent-pairs), multiply (6) by $`R K(s/R)`$ and integrate. Changing variables on the scaled term gives

```math
\int_0^\infty R[K(s/R)-aK(2s/R)] f(s)\,ds
  \le C_\beta(c)R^2.
```

At $`s\le R`$ the integrand factor is at least $`s-cR`$. At $`s>R`$ it is zero and

```math
s-cR\le \max\!\left(1,\frac{(1-c)R}{R-Q}\right)(s-Q)
  \qquad (0<Q<R).
```

Adding the tail allowance and applying (5) proves Theorem 2.

If $`f`$ is supported on $`[0,m]`$, take $`R=m`$ with no tail allowance. Then

```math
1\le cm+C_\beta(c)m^2. \tag{8}
```

## 2. Exact optimization

On the respective parameter intervals in the table, (7) gives $`C_\beta(c)=A-Bc+Dc^2`$.

| $`\beta`$ | range of $`c`$ | $`A`$ | $`B`$ | $`D`$ |
| --- | --- | --- | --- | --- |
| $`1/4`$ | $`[38/100,39/100]`$ | $`69/128`$ | $`81/64`$ | $`103/128`$ |
| $`1/2`$ | $`[2/5,41/100]`$ | $`139/256`$ | $`11/8`$ | $`129/140`$ |

Indeed $`I_1`$ contributes fully. The other contributing intervals start at $`c S_j/R_j`$ and end at $`2^{1-j}`$, for $`2\le j\le3`$ in the first row and $`2\le j\le4`$ in the second. Higher indices contribute zero by the bounds in §1. Define $`c_\beta`$ as the unique root in the indicated range of

```math
A-Dc^2=(B-2Dc)^2,\qquad
m_\beta=\frac1{B-2Dc_\beta}. \tag{9}
```

The difference of the two sides increases strictly there, since $`2(B-2Dc)>c`$, and has opposite signs at the endpoints. Rational bisection gives the [stated enclosures](README.md#1-a-finite-conclusion). At this root the right side of (8) is one for $`m=m_\beta`$. It is strictly increasing in $`m>0`$. This proves $`m\ge m_\beta`$ and also the positivity assertion after (3) by taking $`Q<R<m_\beta`$.

For simple bounds, $`c=2/5`$ gives $`C_{1/4}=517/3200`$ and $`C_{1/2}=31449/224000`$. These already exclude $`m\le77/50`$ and $`m\le8/5`$ respectively by (8).

## 3. Sharpness for the relaxed problem

In (7) use $`c=c_\beta`$ and put

```math
F(t)=(1-\beta)\sum_{i\ge0}\beta^i
\mathbf1_{\{K(t/2^i)>0\}} \qquad (0<t\le1)
```

with $`F(t)=0`$ for $`t>1`$. Then $`0\le F\le1`$ and $`F(t)\le1-\beta+\beta F(t/2)`$. When integrating over $`0<t\le1`$, the change of variables from $`t`$ to $`t/2^i`$ gives contributions from an argument in $`I_j`$ for exactly $`0\le i\le j-1`$. Consequently

```math
\begin{aligned}
  \int F(t)\,dt
  &=(1-\beta)\sum_j S_j |I_j\cap\{K>0\}|=B-2Dc,\\
  \int t F(t)\,dt
  &=(1-\beta)\sum_j R_j\int_{I_j\cap\{K>0\}}t\,dt=A-Dc^2.
\end{aligned}
```

For the first identity one can differentiate (7), and for the second use the first identity in (7). By (9), $`f(s)=F(s/m_\beta)`$ has mass and first moment one. Thus **no stronger bound follows from (6), nonnegativity, the two moments and the support alone**. The next argument uses the process itself.
