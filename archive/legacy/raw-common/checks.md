# An exact certificate for the global comparisons

[Criterion and notation](README.md) · [Probability bounds](laws.md) · [Replay](check.py)

## 1. The two preliminary tests

All inequalities use rational arithmetic. In (5) of the [criterion](README.md#2-counts-and-a-preliminary-bound) subtract $`(1+a-r)^3`$ from each lower bound. Multiply only the first difference by $`Y+(1-Y)Z`$, which is positive in the required range. Use $`\ell=2X/5`$ for the first box and $`\ell=(2+3X)/5`$ for the second, with $`m,r,a`$ as in the criterion. These are polynomial comparisons since $`m-1+r=a(Y+(1-Y)Z)`$ and $`\ell/a`$ is either one or $`8\ell/3`$. The routine `edges` verifies strict positivity of at least one resulting polynomial over the unit cube, omitting the face $`X=0`$ in the first box.

For (7), on each stated interval $`[l,u]`$ use $`t=l+(u-l)X`$, $`g=tY`$, $`h=1-s+(1-t)Z`$. The routine `basic` verifies strict positivity of its left side.

## 2. Two uses of the same local inequality

In (8) put $`d=\mathbb E\sum_i p_i^2`$ in the [midpoint law](laws.md#1-the-midpoint-and-the-earlier-indicator), so $`0\le d\le r`$. We use the [profile certificate](../positive-grid/profiles.md#2-a-sufficient-system), specifically its local inequalities (4) and (5). For any row of [the supplied coefficients](../positive-grid/common.txt) whose closed $`h`$ interval contains our $`h`$, take the quadratic interpolation $`z`$ in the Bernstein basis and the constants $`\alpha,\beta,\omega`$ from that row. Its local inequalities hold at every probability sequence and at this $`h`$. The other two box parameters in that file occur only in its global test, which we replace. The [local replay](../positive-grid/check_common.py) is unchanged.

For a sequence of probabilities let $`\lambda,G_2,G_3,G_4`$ be the sums of their first four powers. Put

```math
U=(1,\lambda,\lambda^2-G_2,G_2,(\lambda-1)G_2-G_3,G_2^2-G_4).
```

Given the probability record and $`e`$, write $`Y_*`$ for the sum of the corresponding indicators. The local inequalities give

```math
\mathbb E\left[
  1_{\{x+Y_*=0\}}+\alpha(x)_3+\beta(x)_2Y_*-\omega 1_{\{Y_*=0\}}
\ \middle|\ Z,e\right]\ \ge\ z\cdot U.
```

Indeed (3) of the cited profile certificate holds with the first indicator distinguished, by the conditional first and second moments and independence on up to three lines. No unconditional third moment of $`\lambda`$ is needed. We can use the original sequence or append the known probability $`e`$, reordering it with ties resolved deterministically.

For the original sequence $`\mathbb E U=U_0=(1,r,r^2,d,(r-1)d,d^2)`$ by the weighted pair law. Its distribution is unchanged given $`e`$. For the appended sequence $`\mathbb E U`$ is

```math
U_1=(1,t,t^2-g^2,d+g,(t-1)(d+g)-g^2,(d+g)^2-g^2),
```

by adding $`e`$ to all four power sums and using independence of the original probabilities from $`e`$.

Set $`q=2(h-1)_+`$. On $`e=1`$, the conditional expectations of $`(x)_3`$ and $`(x)_2 y`$ are at least $`hq`$ and $`rq`$, respectively. This follows from nonnegativity, $`(x)_3\ge2(x)_2-2x`$, $`(x)_2\ge2x-2`$ and (3) in the common counts. Take

```math
D_*=\alpha(K-t)^3+\beta h^2 t+L.
```

Using the original sequence on $`e=0`$ with the preceding bounds on $`e=1`$, and then the appended sequence everywhere, gives respectively

```math
\begin{aligned}
  (1-g)z\cdot U_0+g\big(\alpha hq+\beta(h^2+rq)\big)+\omega B-D_*&\le0,\\
  z\cdot U_1+\omega B-D_*&\le0.
\end{aligned}\tag{9}
```

The extra $`g\beta h^2`$ in the first line cancels the added term in $`D_*`$. In particular there is no conditioning of the mixed cubic identity on $`e`$. As one additional option, apply the [integer polynomial](../positive-grid/basic.md#3-a-lower-bound-on-the-common-structural-mean) on $`e=0`$ and the same elementary bounds on $`e=1`$. This gives

```math
(1-g)(1-h-r+7h^2/20+9hr/10-3hr^2/40)
  +gq(h/20+r/4)-(K-t)^3/20-h^2r/4-L\le0.
\tag{10}
```

## 3. Covering the parameters

The routine `profiles` splits the two $`h`$ intervals in (8) at the following endpoints in thousandths, in order.

~~~text
875 940 1000 1050
1025 1125 1300
~~~

Use linear interpolation in $`X`$ on each successive interval. For the low and high ranges of $`t`$ use respectively

```math
(t,g)=((11+Y)/20,tZ),\qquad
(t,g)=(3/5+(K-h-3/5)Y,3Z/5).
```

Use $`r=t-g`$ and $`d=rV`$. This covers the required range, with harmless extra polynomial tests when $`K-h<3/5`$. For each eligible row and each of the two lower bounds in $`B`$ use both left sides of (9). Together with (10) at least one resulting polynomial is strictly positive on each certified cell. This contradicts the inequalities.

## 4. Arithmetic

The script constructs each polynomial by sparse addition and multiplication, obtaining its degrees directly. A monomial $`x^j`$ of degree at most $`n`$ has Bernstein controls $`\binom{i}{j}/\binom{n}{j}`$ for $`0\le i\le n`$. Apply this transformation successively in each coordinate, clearing common denominators by positive factors. The resulting integers give sign bounds on the closed box since the product basis is nonnegative and sums to one.

Accept a cell when one polynomial has all controls positive. Where the face $`X=0`$ may be omitted, nonnegative controls with strictly positive controls on the opposite face also suffice, since that face carries positive total weight for every $`X>0`$. Discard polynomials with no positive control. If necessary bisect, using adjacent sums in place of averages and powers of two to give all controls of a child the same scaling. Both children must pass. The depth guard rejects unresolved cells.
