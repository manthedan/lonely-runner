# Conditional comparison using the line mean

[Statement and proof index](README.md)

Use [the laws of the counts](counts.md#3-the-limiting-law), [the prime and interval tests](change.md) and [the bounds for small remaining mean](small.md#3-remaining-ranges).

## 1. Large remaining mean

We show $`r<9/5`$. Suppose otherwise, putting $`u=2-r\le1/5`$. If $`u=0`$ then $`a=t=g=0`$ and $`Y\ge2`$ almost surely, so $`Y=2`$ almost surely, contradicting $`\mathbb E(Y)_2=4`$. Thus $`u>0`$.

At $`e=0`$ use the integer inequality

```math
(1-X-T)(2-Y)
  \le \tfrac12 Y\big((X)_2+(T)_2\big)
  +(Y-2)_+1_{\{XT>0\}}.
```

At $`X=T=0`$ this follows from $`Y\ge2`$. Otherwise $`X+T-1`$ is at most the sum of the two binomial coefficients of order two plus $`1_{\{XT>0\}}`$.

Take the expectation conditional on $`e=0`$. The left side gives $`(1-a-t)u`$. On the right use (3), (4) and Cauchy–Schwarz with $`\mathbb E[(Y-2)^2\mid e=0]=r+u^2`$ and $`\Pr(XT>0\mid e=0)\le at`$. Since $`w+R\le2-g-t`$ and $`R\ge r\ge9/5`$,

```math
w^2 R/\ell\le r(u-g-t)^2/\ell\le r(u-t)^2.
```

Indeed $`R(2-g-t-R)^2`$ is decreasing over the permitted range, and $`u-g-t\le\ell(u-t)`$. Using $`a+t\le u`$ and $`b=\sqrt{t(u-t)}/u\le1/2`$ we get

```math
\begin{aligned}
  1-u &\le ru(1/2-b^2)+\sqrt{r+u^2}\,b\\
  &\le ru/4+\sqrt{r+u^2}/2
    \le 9/100+\sqrt{2}/2 <4/5.
\end{aligned}
```

The second inequality uses monotonicity in $`b`$ since $`ru<\sqrt{r+u^2}`$. This is impossible.

## 2. A lower bound at fixed line probabilities

Write $`p=t+g`$. We are left with

```math
3/20\le r\le9/5,\qquad a+r/2\ge1,\qquad (1-a)(a+r)\le r^2,
  \qquad l\le p\le 2-r-a,
```

where we may use $`l=11/20`$ for $`r\le1/4`$, $`l=7/20`$ for $`1/4\le r\le3/8`$, and $`l=0`$ for $`r\ge3/8`$. At shared endpoints either bound is allowed. The third inequality follows from (5) for $`a\le1`$ and holds automatically otherwise.

Let $`J`$ be the indicator that $`(X,Y,T)`$ is outside the set $`I`$ at the end of [the interval test](change.md#2-a-test-on-the-graph-of-counts). We use nonnegative coefficients $`\alpha,\beta,\gamma,\theta`$ with $`\gamma\le3\alpha`$, using $`\theta>0`$ only at $`r\ge3/8`$. Define

```math
C=\alpha (X)_3+\beta(X)_2 T+\gamma(X)_2Y,\qquad
q=2(a-1)_+.
```

For each $`a,r`$ in the remaining range the [certificate](checks.md#2-the-parameter-boxes) supplies these coefficients and two real numbers $`z_0,z_1`$.

Given the line probabilities $`Z=(p_i)`$ and $`e=0`$, put

```math
\lambda=\sum_i p_i,\qquad D=\sum_i p_i^2,\qquad E=\sum_i p_i^3.
```

The sum $`\lambda`$ is almost surely finite since its mean is $`t`$. We will have

```math
\mathbb E[C-\theta J\mid Z,e=0]\ge z_0+z_1\lambda. \tag{8}
```

The same coefficients must work at every $`\lambda`$, but the inequality used to prove (8) may change with $`\lambda`$.

For $`\lambda\ge12`$ observe that

```math
\mathbb E[C\mid Z,e=0]\ge q(\alpha a+\beta\lambda+\gamma r).
```

Indeed $`(X)_3\ge2(X)_2-2X`$ and $`(X)_2\ge2X-2`$, so this follows from the conditional formulas of [the limiting law](counts.md#3-the-limiting-law) and nonnegativity. The certificate requires

```math
z_1\le\beta q,\qquad
z_0+12z_1+\theta\le q(\alpha a+12\beta+\gamma r). \tag{9}
```

These prove (8) here.

For $`\lambda\le12`$ take

```math
\begin{aligned}
  M={}&\big(1,X,Y,T,(X)_2,(Y)_2,(T)_2,XY,XT,YT,\\
  &\hspace{45mm} X(T)_2,Y(T)_2,(T)_3\big),\\
  U={}&\big(1,a,r,\lambda,a^2,r^2,F,ar,a\lambda,r\lambda,
    aF,rF,H\big),\\
  F={}&\lambda^2-D,\qquad H=\lambda^3-3\lambda D+2E.
\end{aligned}
```

Then $`\mathbb E[M\mid Z,e=0]=U`$ by independence of up to three line indicators and the two-line sparse mean. All entries are finite at these profiles. The certificate partitions $`[0,12]`$ into intervals. On each it supplies a vector $`v`$ with

```math
v\cdot M+\theta J\le C,\qquad
v\cdot U\ge z_0+z_1\lambda. \tag{10}
```

Here the first test uses every allowed integer triple and the second every permitted profile on this interval. This proves (8). In particular we never need finiteness of the unconditional third moment of the line sum.

## 3. Combining the bounds

Integrate (8). The mean of $`\lambda`$ on $`e=0`$ is $`t`$ by independence of $`Z`$ and $`e`$. On $`e=1`$ the same elementary bounds used in the tail give the lower bound $`q(\alpha a+\beta t+\gamma r)`$ for the conditional mean of $`C`$. Thus, with [the interval change](change.md#2-a-test-on-the-graph-of-counts) when $`\theta>0`$,

```math
\mathbb E C\ \ge\
(1-g)(z_0+t z_1)+\theta(1-2g)/8+gq(\alpha a+\beta t+\gamma r).
```

On the other hand, (4) and $`w+R\le2-p`$ imply, with $`w_*=2-p-r`$,

```math
\mathbb E C\le \alpha w^3+\beta a^2t+\gamma w^2R
  \le \alpha w_*^3+\beta a^2t+\gamma w_*^2r.
```

Indeed $`\alpha w^3+\gamma w^2(2-p-w)`$ is nondecreasing in $`0\le w\le2-p`$ because $`\gamma\le3\alpha`$. Subtracting gives

```math
\begin{aligned}
  0\ge{}& (1-g)(z_0+t z_1)+\theta(1-2g)/8\\
  &+\beta t(gq-a^2)+\gamma r(gq-w_*^2)+\alpha(gqa-w_*^3).
\end{aligned} \tag{11}
```

For fixed $`p`$ the right side is concave in $`t`$ for $`g=p-t`$ by $`z_1\le\beta q`$. Take $`t=0,p`$ in turn. In either case the right side is now concave in $`p`$, since the only nonlinear terms are $`-\gamma r w_*^2-\alpha w_*^3`$. It therefore suffices to check strict positivity at $`p=l,2-r-a`$ and $`t=0,p`$. The [exact verification](checks.md#4-local-and-global-comparisons) gives these four strict signs everywhere in §2. This contradicts (11), completing the proof.
