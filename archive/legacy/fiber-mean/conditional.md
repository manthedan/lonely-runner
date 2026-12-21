# A sparse bound from conditional mixed moments

[Main results and proof index](README.md)

Assume the [rank cutoff setup](../rank-cutoff/counts.md#2-moment-proof) with a minimal prefix, winning sparse count $`X`$, and total winning structural count $`T`$ summed over all structural classes, each elected separately. Let $`m=\mathbb E X`$, $`t=\mathbb E T`$, and let $`w`$ be the limit of $`2|W|/N`$. In particular

```math
1<m\le w\le 2-t<13/9,\qquad
\mathbb E(X)_3\le w^3-6(m-1)(w-m).
```

Here the sparse cubic is from [Conditional gap §2](../conditional-gap/README.md#2-winners-holes-and-a-cubic-upper-bound) and we use the two-shift bound $`t>5/9`$. In the limiting law $`X+T\ge1`$ almost surely.

Use the [law of the line probabilities](../line-probabilities/README.md#2-the-law). Write $`Z=(p_i)`$, $`Y=T`$ and $`\lambda=\mathbb E[Y\mid Z]`$.

**Proposition.** Add the conditional mixed identity

```math
\mathbb E[(X)_2Y\mid Z]=m^2\lambda. \tag{1}
```

Then $`m<5/4`$. The proof uses (1) only in an upper direction.

## 1. The conditional structural moments

Put $`a=\sum_i p_i^2`$, $`b=\sum_i p_i^3`$ and $`q=\lambda-a/\lambda`$, with $`q=0`$ if $`\lambda=0`$. By increasing sums,

```math
\begin{aligned}
  \lambda&=\sum_i p_i,\qquad
    \mathbb E[(Y)_2\mid Z]=\lambda q,\\
  \mathbb E[(Y)_3\mid Z]&=\lambda^3-3\lambda a+2b\le\lambda q^2.
\end{aligned}
```

Indeed $`2p_i\le\lambda+a/\lambda`$ when $`\lambda>0`$, by $`(\lambda-p_i)^2\ge0`$. Furthermore for $`j=0,1,2`$,

```math
\mathbb E[X(Y)_j\mid Z]=m\mathbb E[(Y)_j\mid Z],
  \qquad\mathbb E[(X)_2\mid Z]=m^2.
```

These are the first moment, pair moment and mixed identities of the cited law.

## 2. Two integer inequalities

Write

```math
d=m-1,\quad h=1-d,\quad A=6-3d+d^2.
```

For nonnegative integers $`x,y`$ with $`n=x+y`$ set

```math
\begin{aligned}
  Q_1&=(n-4)[(n-1)(n-5)+2xy],\\
  Q_2&=(n-4)[(n-1)(n-3)-4xy/3].
\end{aligned}
```

Both are at least $`2\,1_{\{n=2\}}-20\,1_{\{n=0\}}`$. Check $`0\le n\le5`$ using $`0\le xy\le\lfloor n^2/4\rfloor`$, then use $`xy\le n^2/4`$ for $`n\ge6`$.

Expanding in falling factorials gives

```math
Q_j=(x)_3+(y)_3+u_j(n-1)-v_j[(x)_2+(y)_2]-r_jxy
  +s_j[(x)_2y+x(y)_2]
```

with $`(u_j,v_j,r_j,s_j)`$ respectively $`(20,7,18,5)`$ and $`(12,5,22/3,5/3)`$. Put

```math
G=\mathbb E[(X)_3\mid Z]-m^3-A(h-\lambda).
```

The preceding moments therefore give the two bounds

```math
\begin{aligned}
  G-\mathbb E[Q_1(X,Y)\mid Z]
  &\ge\lambda(h-q)(q+4d-1),\\
  G-\mathbb E[Q_2(X,Y)\mid Z]
  &\ge -2h^2+\lambda[-h(1-2d)/3+(10-5d)q/3-q^2].
\end{aligned}
```

Also $`x(x-2)(x-3)\ge0`$ gives

```math
G\ge 2m^2-2m-m^3-A(h-\lambda)
  =A(\lambda-1)+h(4d-1).
```

## 3. The sparse bound

Suppose $`1/4\le d<4/9`$. For $`\lambda\le5/4`$, use the first inequality if $`q\le h`$ and the second otherwise. In the second case the bracket increases up to $`q=5/4`$ and equals $`2h`$ at $`q=h`$. Thus $`G`$ dominates the chosen conditional expectation in either case. When $`\lambda>5/4`$ the last bound gives $`G\ge A/4>1`$. Combining,

```math
G\ge\Pr(X+Y=2\mid Z)-20\Pr(X+Y=0\mid Z).
```

Average, using $`Y=T`$ and $`\Pr(X+T=0)=0`$. We obtain

```math
\mathbb E(X)_3\ge m^3+A(h-t)+\Pr(X+T=2).
```

By the [two-displacement inequality](../rank-layers/cap.md#1-two-prices-on-the-endpoint-count) at $`s=1/8`$ the last probability is at least $`1/32`$. On the other hand $`w-m\le h-t`$ and

```math
\frac{\partial}{\partial w}[w^3-6d(w-m)]
  \le 3(13/9)^2-3/2<6-3(4/9)+(4/9)^2\le A.
```

This contradicts the sparse cubic upper bound.

In particular it is enough to use (1) integrated against

```math
5\,1_{\{\lambda\le5/4,\ q\le h\}}
  +\tfrac53\,1_{\{\lambda\le5/4,\ q>h\}},
```

with an upper error less than $`1/32`$ after weighting.
