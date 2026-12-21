# A criterion forcing a sole winner

[Statement and proof index](README.md)

This chapter uses integer counts $`X,Y`$ and an indicator $`e`$ in a limiting law. Suppose

```math
0\le g=\Pr(e=1)<1,\quad \ell=1-g,\qquad
0\le a\le w,\quad 0\le r\le R,\quad w+R+g\le2.
```

Write $`(X)_k=X(X-1)\cdots(X-k+1)`$ for falling factorials. Assume

```math
\begin{aligned}
  &X+Y+e\ge1\quad\text{almost surely},\\
  &\mathbb E[X,Y,(X)_2,(Y)_2,XY\mid e]=(a,r,a^2,r^2,ar),\\
  &\mathbb E(X)_3\le w^3,\qquad
    \mathbb E[Y(X)_2]\le Rw^2.
\end{aligned} \tag{1}
```

The conditional expectation in the second line is taken coordinatewise. The third line is unconditional.

**Lemma 1.** If

```math
\Pr(e=0,X=0,Y=1)=0,
```

then

```math
g<1/2,\qquad R<b:=3/8-g/2,\qquad w>2-g-b. \tag{2}
```

Moreover $`a+r/2\ge1`$.

## 1. Basic consequences

Condition on $`e=0`$ and denote this probability and expectation by $`\Pr_0,\mathbb E_0`$. Thus $`X=0`$ requires $`Y\ge2`$. In particular

```math
a+r/2\ge1,\qquad
h:=\Pr_0(X=0)\le r^2/2,\qquad r\le2\ell. \tag{3}
```

The last inequality follows from $`a+r\le1+\ell`$. We also have $`r<2`$, since equality would give $`g=0`$, $`a=0`$, $`Y\ge2`$ almost surely and $`\mathbb E Y=2`$, impossible by $`\mathbb E(Y)_2=4`$.

An integer inequality gives $`(X)_3\ge 2(X)_2-2X`$, by expanding $`X(X-2)(X-3)\ge0`$. Thus

```math
\ell\mathbb E_0(X)_3\le w^3-2ga(a-1).
\tag{4}
```

## 2. Large $`g`$

Suppose $`g\ge1/2`$. By Cauchy–Schwarz,

```math
a^4\le \mathbb E_0 (X-1)_+\,
\mathbb E_0[X^2(X-1)_+]
  =(a-1+h)\big(\mathbb E_0(X)_3+2a^2\big).
```

Using (3), (4) and $`w\le 1+\ell-r`$ gives

```math
a^4-\frac{a-1+r^2/2}{\ell}
  \left((1+\ell-r)^3-2ga(a-1)+2\ell a^2\right)\le0.
\tag{5}
```

But the left side is positive on

```math
0<\ell\le1/2,\qquad 0\le r\le2\ell,\qquad
1-r/2\le a\le 1+\ell-r.
```

Here and below we give the [short rational checks](checks.md) separately.

## 3. A small winning mean

We can now take $`g<1/2`$. Suppose $`a<1/2`$. For all the allowed pairs on $`e=0`$ we have

```math
2(1-X)\le Y(1-X+(X)_2/2).
```

Indeed the quadratic is $`(X-1)(X-2)/2`$, nonnegative on nonnegative integers. Thus

```math
\ell(2-r)(1-a)\le Rw^2/2.
```

Yet $`r\ge2-2a>1`$ by (3). Hence $`w\le 2-r-g\le(2-r)\ell`$, and $`Rw\le1`$ by $`R+w\le2`$. This contradicts $`a<1/2`$ since $`2-r>0`$.

## 4. A mixed test

For $`a\ge1/2`$ use the polynomials

```math
P(x)=\frac{(1-x)(4-x)(5-x)}{20}
  =1-x+\frac7{20}(x)_2-\frac1{20}(x)_3,\qquad
Q(x)=\frac{(x-1)(x-4)}4=1-x+\frac14(x)_2.
```

On $`e=0`$,

```math
2P(X)-\frac45 YQ(X)-\frac15(Y)_2\le0. \tag{6}
```

At $`X=0`$ this uses $`Y\ge2`$. At $`X=2,3`$ the first term is at most $`-2/5`$ and the sum of the others is $`(3Y-Y^2)/5\le2/5`$. At all other positive integers $`P(X)\le0`$ and $`Q(X)\ge0`$.

Take expectations, multiply by $`10\ell`$, and use (1), (4). This gives

```math
\ell(20-20a+7a^2-8r(1-a)-2r^2)
  -w^2(w+2R)+2ga(a-1)\le0.
```

Write $`d=2-g`$. Since $`w+R\le d`$ and $`w\le d-r`$, we have $`w^2(w+2R)\le(d-r)^2(d+r)`$ by monotonicity of $`w^2(2d-w)`$. Weakening the inequality further by $`gr^2`$, we obtain

```math
D(a,r):=\ell(20-20a+7a^2-8r(1-a)-2r^2)
  -(d-r)^2(d+r)-gr^2+2ga(a-1)\le0. \tag{7}
```

This excludes $`r\ge b`$. Indeed $`D`$ is concave in $`r\ge0`$ since its quadratic coefficient is zero and its cubic coefficient is $`-1`$. On $`b\le r\le d-a`$ check the endpoints. At $`r=b`$ the quadratic in $`a`$ is strictly positive by [the discriminant check](checks.md). At $`r=d-a`$ the cubic in $`a`$ has leading coefficient $`1`$ and quadratic coefficient $`-7+6g`$. Put $`L=1/2,\ U=d-b`$. The difference of this cubic from its chord over $`[L,U]`$ is

```math
(a-L)(a-U)(a+L+U-7+6g)\ge0,
```

since $`L+2U-7+6g=-13/4+5g<0`$. At $`a=U`$ we already checked this endpoint by using $`r=b`$, and at $`a=L`$ it passes the [endpoint check](checks.md). Thus (7) is impossible throughout this range.

## 5. The raw mass

Since $`r<b`$, it remains to exclude $`w\le d-b`$, which in particular holds if $`R\ge b`$. Assume this inequality. Since $`1_{\{X=0\}}\ge P(X)`$ and $`1-x+7x^2/20\ge2/7`$ for real $`x`$,

```math
\Pr(e=X=0)\ge \frac27(1-g)-\frac{(d-b)^3}{20}
  >\frac{1+g}{2}b^2. \tag{8}
```

Use (1) for the unconditional cubic and the [last polynomial check](checks.md) for strictness. This contradicts (3). We have proved (2).
