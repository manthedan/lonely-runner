# The main term and translated intervals

[Main results and proof index](README.md)

This chapter uses only the counting bound in [Factoring the multipliers](powers.md). It gives a coefficient-one main term by slicing a lattice. The [completion argument](completion.md) sharpens the error on long intervals.

Let $`p`$ be prime, $`1\le H<p`$, and $`I=\{s+1,\ldots,s+H\}\bmod p`$ for any integer $`s`$. For a complex function $`\alpha`$ supported on at most $`M`$ units, with $`1\le M\le p-1`$, put

```math
S=\sum_{u\in\mathbb F_p^*}\alpha(u),\qquad
F_I(z)=\sum_{u\in\mathbb F_p^*}\alpha(u)1_I(z/u)
  \quad(z\in\mathbb F_p).
```

The full-field variance in counting measure is

```math
V_I(\alpha)=\sum_{z\in\mathbb F_p}|F_I(z)-HS/p|^2
  =\sum_{z\in\mathbb F_p}|F_I(z)|^2-\frac{H^2}{p}|S|^2.
```

In particular for $`\alpha=1_{\mathcal M}`$, $`|\mathcal M|=M`$, it is the number of solutions of $`au\equiv bv\pmod p`$ with $`a,b\in I`$ and $`u,v\in\mathcal M`$, minus $`H^2M^2/p`$. If $`0\in I`$ this counts the $`M^2`$ solutions with $`a=b=0`$.

**Theorem 2.** Use $`m=\log_p M`$, $`h=\log_p H`$ and [the exponent $`\Delta`$](powers.md). Uniformly in $`I`$ and $`\alpha`$,

```math
V_I(\alpha)\le p^{o(1)}
  \left(Hp^{\Delta(m,h)}+M\,1_{\{H<\sqrt p\}}\right)\|\alpha\|_2^2. \tag{1}
```

For $`I=[1,H]`$ the term involving the indicator can be omitted. Thus

```math
J(H,\mathcal M)=\frac{H^2 M^2}{p}+O\left(HM p^{\Delta(m,h)+o(1)}\right). \tag{2}
```

The additional term in (1) is necessary in general. For $`I=\{0\}`$ and indicator weights the variance is $`M^2(1-1/p)`$.

## 1. A lattice count

Fix $`u,v\in\mathbb F_p^*`$ and put

```math
\Lambda=\{(a,b)\in\mathbb Z^2:au\equiv bv\pmod p\}.
```

Choose a nonzero vector $`(c,d)`$ of minimal sup norm $`\lambda=\lambda(u,v)`$ in $`\Lambda`$. Two points in $`\{0,\ldots,\lfloor\sqrt p\rfloor\}^2`$ have equal values of $`au-bv\bmod p`$, so $`\lambda\le\sqrt p`$. Both $`c`$ and $`d`$ are nonzero. They are coprime since a larger common factor would be a unit modulo $`p`$ and could be cancelled.

Let $`N_I(u,v)`$ count the lattice points in the half-open square $`(s,s+H]^2`$. If $`H<\lambda`$, two distinct points would give a shorter nonzero difference. Hence there is at most one point, and

```math
|N_I(u,v)-H^2/p|\le1 \qquad (H<\lambda). \tag{3}
```

If also $`s=0`$, there is no point since every point of this square has sup norm at most $`H`$.

For $`H\ge\lambda`$, the identity $`cu\equiv dv\pmod p`$ gives an equivalent congruence $`da\equiv cb\pmod p`$. Thus $`\Lambda`$ consists of the integer points on the lines $`da-cb=kp`$ for integers $`k`$. Since $`c,d`$ are coprime, the integer points on each such line are a translate of $`\mathbb Z(c,d)`$.

Let $`\ell(w)`$ be the length of the section of the square on $`da-cb=w`$, measured in units of $`(c,d)`$. The substitution

```math
(a,b)=(cz,dz-w/c)
```

has absolute Jacobian one. It expresses $`\ell(w)`$ as the length of overlap of two intervals in $`z`$, one sliding linearly with $`w`$. Thus $`\int\ell(w)\,dw=H^2`$, and $`\ell`$ first increases and then decreases, possibly with a flat maximum. It is bounded by $`H/\lambda`$, so its total variation is at most $`2H/\lambda`$. Comparing the integral on each interval $`[kp,(k+1)p]`$ with $`p\ell(kp)`$ gives

```math
\left|\sum_{k\in\mathbb Z}\ell(kp)-H^2/p\right|\le 2H/\lambda.
```

On each intersecting line the number of integer points differs from its section length by at most one. There are at most $`1+2H\lambda/p\le3H/\lambda`$ such lines since $`\lambda^2\le p`$ and $`H\ge\lambda`$. Hence

```math
|N_I(u,v)-H^2/p|\le5H/\lambda \qquad (H\ge\lambda). \tag{4}
```

## 2. Summing over the shortest vectors

For each integer $`T\le\min(H,\sqrt p)`$, consider $`u,v`$ with $`T/2<\lambda(u,v)\le T`$. After absorbing signs into the endpoints, the chosen vector gives a solution

```math
|c|\,(\operatorname{sgn}(c)u)\equiv |d|\,(\operatorname{sgn}(d)v)\pmod p.
```

Put $`\beta(z)=|\alpha(z)|+|\alpha(-z)|`$ on the units. The sum of $`|\alpha(u)\alpha(v)|`$ over the band is bounded by

```math
\|T_{[1,T]}\beta\|_2^2
  \le T p^{\Delta(m,h)+o(1)}\|\alpha\|_2^2.
```

For the first bound, each selected solution is counted with the corresponding signs in the expansion of the product of the two $`\beta`$ weights. For the second use [the short-interval weighted estimate (14)](powers.md), $`\|\beta\|_2\le2\|\alpha\|_2`$ and monotonicity of $`\Delta`$. We can use the support bound $`\min(2M,p-1)`$, increasing $`m`$ by at most $`\log_p 2`$. This is harmless by the Lipschitz bound. Taking successive halvings starting at $`\lfloor\min(H,\sqrt p)\rfloor`$ and rounding down covers all positive lengths and gives

```math
\sum_{\lambda(u,v)\le H}
  \frac{|\alpha(u)\alpha(v)|}{\lambda(u,v)}
  \le p^{\Delta(m,h)+o(1)}\|\alpha\|_2^2.
```

The variance is

```math
V_I(\alpha)=\sum_{u,v\in\mathbb F_p^*}
\alpha(u)\overline{\alpha(v)}\left(N_I(u,v)-H^2/p\right).
```

The last two displays and (4) control the pairs with $`\lambda\le H`$. The remaining pairs occur only for $`H<\sqrt p`$, and by (3) cost at most $`\|\alpha\|_1^2\le M\|\alpha\|_2^2`$. For $`I=[1,H]`$ and $`H<\sqrt p`$, simply use $`V_I(\alpha)\le\|T_{[1,H]}\alpha\|_2^2`$ and the short-interval weighted estimate. This proves both assertions.

## 3. Averages over the units and complementary lengths

On the units put $`H_0=|I\setminus\{0\}|`$. The actual mean of $`F_I`$ there is $`H_0S/(p-1)`$. Consequently

```math
V_I^\times(\alpha)=\sum_{z\ne0}
  \left|F_I(z)-\frac{H_0}{p-1}S\right|^2\le V_I(\alpha).
```

Indeed the actual mean minimizes the sum of squares on the units, and removing the summand at zero can only decrease the previous sum. For $`I=[1,H]`$ the case $`\alpha=1_{\mathcal M}`$ gives $`J(H,\mathcal M)-H^2M^2/(p-1)`$.

Complementation in the full field gives $`V_I=V_{\mathbb F_p\setminus I}`$ because the two functions add to the constant $`S`$. For $`I=[1,H]`$, complementation on the units and reflection give

```math
V_{[1,H]}^\times=V_{[1,p-1-H]}^\times.
```

For an empty interval the variance is zero. Thus all available estimates on those complementary lengths apply as well.
