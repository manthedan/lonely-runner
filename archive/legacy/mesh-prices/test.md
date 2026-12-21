# A common interval and two exposed ends

[Main results and proof index](README.md)

Take the [interval targets](README.md#1-statement) and suppose on a subsequence $`p_N\to p\le10^{-6}`$. Their total measure $`m`$ satisfies $`1-p_N\le m\le2`$ by the union bound.

## 1. A deterministic time mesh

Put $`s=8/25`$. Choose the least $`\tau>0`$ with

```math
F(\tau)=s,\qquad F(u)=\sum_v\min(vu,m_v).
```

This exists eventually by continuity. We have

```math
\tau\le\max_v m_v/v\le N^{-1-\mu+o(1)},\qquad
v\tau\le N^{-1+o(1)}.
```

Thus for each label we encounter at most one translate of its interval in moving from $`t`$ to $`t+\tau`$, counting real lifts.

Take the two disjoint tests in [the moment calculation](harmonics.md#2-filtering-two-disjoint-tests) to be

```math
A_{1,v}=A_v\mathbin\triangle(A_v-v\tau),\qquad
A_{2,v}=A_v\cap(A_v-v\tau).
```

Write $`X_1,X_2`$ for the counts and $`Z_1,Z_2`$ for the associated filtered fields. Then $`d_1=2s,d_2=m-s`$. The event $`X_2=0`$, $`X_1\le1`$ requires a miss at one or both endpoints, so its probability is at most $`2p_N`$.

For $`J=256`$ we also have

```math
\Pr(X_2=0)\le \frac{s^2(J+1)}{2J}+(J+1)p_N+o(1). \tag{4}
```

Indeed, as in the [last departure argument](../positive-grid/basic.md#2-a-bound-on-the-probability-of-no-common-interval), take $`0=u_0<\cdots<u_J=\tau`$ with $`F(u_j)=js/J`$. If every time $`t+u_j`$ is covered but $`X_2=0`$, use the first step $`j`$ by which all initial hits have departed. One initial hit left on that step and one hit at $`t+u_j`$ was absent initially. Thus the indicator in (4) is bounded by the sum of the mesh miss indicators and the sum over $`j`$ of

```math
\#\{\text{initial hits leaving on step }j\}\,
\#\{\text{new hits at }t+u_j\text{ relative to }t\}.
```

At each label these two tests are disjoint single subintervals. Their total measures over all labels are $`s/J`$ and $`js/J`$. The expected product therefore equals $`js^2/J^2+o(1)`$ by (3), proving (4) by summation.

## 2. A scalar field

Adjoin an independent Poisson variable $`P`$ of mean $`\lambda=2-m`$ and put

```math
X=X_1,\qquad Y=X_2+P,\qquad U=Z_1/8+Z_2+P-\lambda.
```

Thus $`X,Y`$ are nonnegative integers with means $`a=2s`$, $`b=2-s`$. The bounds (4) and $`\Pr(Y=0,\ X\le1)\le2p_N`$ continue to hold with $`Y`$ for $`X_2`$.

Equations (3) and the second and third centered Poisson moments give

```math
\begin{aligned}
  \operatorname{Var} X&=a+o(1),\qquad
    \operatorname{Var} Y=b+o(1),\qquad
    \operatorname{Cov}(X,Y)=o(1),\\
  \mathbb E U&=0,\qquad \mathbb E X U=a/8+o(1),\qquad
    \mathbb E Y U=b+o(1),\\
  \mathbb E U^2&=r(a/64+b-\lambda)+\lambda+o(1)
    \le d+o(1),\qquad d=\tfrac98(a/64+b)<2,\\
  \mathbb E X U^2&=a\,\mathbb E U^2+a/64+o(1),\qquad
    \mathbb E Y U^2=b\,\mathbb E U^2+b+o(1).
\end{aligned} \tag{5}
```

## 3. An integer inequality

For nonnegative integers $`x,y`$ and real $`z`$ define

```math
\begin{aligned}
  Q(x,y,z)={}&-4423-1529x+3226y+736x^2-997xy+3312y^2\\
  &+26926\mathbf1_{y=0}+2(11877-1173x-9469y)z\\
  &+(2029x+2749y)z^2.
\end{aligned}
```

We have $`Q\ge0`$ unless $`y=0,x\le1`$, and at those two states $`Q\ge-23754|z|`$ by inspection.

Indeed, on the other 62 states with $`x,y<8`$, the [integer check](check.py) gives

```math
Q(x,y,0)(2029x+2749y)-(11877-1173x-9469y)^2\ge9107.
```

When $`x\ge\max(y,8)`$, the increment from $`x-1`$ is at least

```math
(1472-997)8-736-1529-2346 z+2029 z^2>0.
```

For $`y\ge\max(x,8)`$ the increment from $`y-1`$ is at least

```math
(6624-997)8-3312+3226-18938 z+2749 z^2>0.
```

This proves the assertion by induction.

## 4. The comparison

By Cauchy–Schwarz,

```math
\liminf \mathbb E Q(X,Y,U)
  \ge -23754\sqrt{4p}\ge-47.508.
```

On the other hand (4) and (5) give

```math
\begin{aligned}
  \limsup\mathbb E Q(X,Y,U)
  \le{}& -4423-1529a+3226b+736(a+a^2)-997ab+3312(b+b^2)\\
  &+26926\left(\frac{s^2(J+1)}{2J}+(J+1)10^{-6}\right)
    -2346a/8-18938b\\
  &+2029(a d+a/64)+2749(b d+b)<-90.
\end{aligned}
```

The [rational check](check.py) verifies this last substitution. The contradiction proves the theorem.
