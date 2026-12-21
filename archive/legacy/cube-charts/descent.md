# Recovering a parameter from alternating cube ratios

[Main results and proof index](README.md)

This chapter is algebraic. We give an infinitesimal argument over ordered fields. In applications $`E`$ is a field of polynomial-height rationals in an ultraproduct, and $`K`$ is its relatively algebraically closed subfield of subpower height. The letter $`E`$ here corresponds to $`F`$ of [the rational calculation](fraction.md).

## 1. Statement

Let $`K\subset E`$ be ordered fields and let $`V_i`$, $`1\le i\le3`$, be geometrically integral varieties over $`E`$, with rational functions $`x_i\ne0`$ on the respective factors. Write $`V=V_1\times V_2\times V_3`$. Suppose three nonzero rational functions $`G_i`$ on $`V`$ satisfy

```math
\sum_i x_iG_i=0. \tag{1}
```

Assume the following rigidity condition. If rational functions $`d_i`$ on the respective factors satisfy $`\sum_i x_iG_i d_i=0`$, then all three $`d_i`$ are the same constant in $`E`$.

On $`W_i=V_i\times\mathbb A^1`$ use the additional coordinate $`a_i`$ and write $`t_i=a_i/x_i`$. On $`W=\prod_i W_i`$ define

```math
F=\sum_i a_iG_i=\sum_i t_i x_iG_i.
```

Use affine opens where the coordinates of the individual factors and the $`x_i`$ are regular, with $`x_i`$ invertible. For this chapter we take the $`G_i`$ regular on the product of these opens, as is automatic for the polynomial presentations used here.

Take Zariski dense sets $`S_i\subset W_i(E)`$. For two choices $`P_i^0,P_i^1`$ in each set write $`P^\epsilon=(P_i^{\epsilon_i})_{i=1}^3`$. Suppose that whenever all eight values of $`F`$ are nonzero, the alternating ratio

```math
\prod_{\epsilon\in\{0,1\}^3}
F(P^\epsilon)^{(-1)^{|\epsilon|}} \tag{2}
```

is in $`K`$. Factors depending only on pairs of points cancel from this test.

**Proposition.** Suppose $`K`$ is relatively algebraically closed in $`E`$. There are nonempty open subsets $`O_i\subset W_i`$ such that all cross ratios of four distinct values among

```math
\{t_i(P):P\in S_i\cap O_i,\ 1\le i\le3\}
```

belong to $`K`$.

The mechanism is that an infinitesimal change preserving (2) must preserve the moving zero set of $`F`$. On the simultaneous diagonal $`t_1=t_2=t_3`$ this forces a common motion of the three parameters. The full zero set and a Lie bracket show that the common motion is projective.

## 2. Rational interpolation of velocities

Fix any $`K`$-derivation $`\partial:E\to E`$. At each point $`P`$ of a sample $`S_i`$ take its velocity to be the tuple $`\partial P`$ in the chosen affine coordinates. Differentiation always includes the action on coefficients. Thus the velocities respect the equations of $`W_i`$, and the derivative of (2) is zero on all admissible sample cubes.

We construct derivations $`D_i`$ of the fields $`E(W_i)`$ extending $`\partial`$. Their simultaneous action $`D`$ on the product differentiates coefficients once and uses the prescribed action on each individual coordinate. Such an action is well defined by the product rule on tensor products and extends to fractions. We require that $`D`$ annihilate the alternating ratio on the product of six variable copies, applying the same rule to both copies of a factor.

Here is the interpolation. First vary one of the six points, say the point in copy zero of mode $`i`$. Let $`P`$ be an indeterminate point of $`W_i`$ with unknown velocity $`v`$. Include the affine linear equations in $`v`$ obtained by differentiating defining polynomial equations of $`W_i`$ at $`P`$. For every choice of the other five sample points use their original velocities and include the linear equation obtained by differentiating (2), clearing denominators. Ignore tests where the product of the eight factors is identically zero as a function of $`P`$. Include both placements of the variable point.

Choose a maximal independent set of coefficient rows of this system over $`E(W_i)`$. There are finitely many. They and their pivot minor can be chosen independently of $`\partial`$, since only the right sides depend on it. Solve these equations by the minor with the other velocity coordinates set to zero. The rational solution satisfies the whole system. Indeed for any additional row, on a dense set of sample points the original velocity solves that row and the chosen ones and the pivot is nonzero. Hence the right side respects the dependence of the coefficient rows on this set and therefore in the function field. Differentiated equations for generators of the defining ideal suffice to obtain a derivation on the coordinate ring with values in its fraction field, then on that field.

Restrict to a nonempty open in each mode where the selected equations and solutions are defined, their selected cube products are nonzero, and the pivot does not vanish. At every sample point there the difference between the new velocity and the old annihilates the derivative in this single point of every admissible sample cube, with coefficients held fixed. Indeed both velocities give zero total derivative when the other five velocities are the original ones. Thus changing all six velocities together still gives zero derivative by linearity. Zariski density proves the required identity with all six points variable. The opens are independent of $`\partial`$.

We will need one more consequence at the sample points. Shrink these opens independently of $`\partial`$ so each $`G_j`$ with one point fixed remains nonzero as a rational function in the other two points. This is possible by extracting one nonvanishing coefficient for each such function. For a fixed remaining sample point in mode $`i`$ let $`v`$ be the difference of its two velocities. It is tangent at that point. Then

```math
dt_i(v)=0. \tag{3}
```

To see this, hold that point fixed and use it in copy zero. The single-point derivative of the logarithm of (2), meaning its derivative divided by (2), vanishes identically in the other five points by density. Of its four terms involving $`v`$, only the first can have the denominator $`F(P_i^0,P_j^0,P_k^0)`$, where $`j,k`$ are the other modes and the arguments are placed in mode order. Over the field of the remaining base coordinates this is a nonconstant linear polynomial in the two free parameters $`t_j^0,t_k^0`$, involving both. Every other denominator misses at least one of these parameters. Multiply by the first denominator and restrict to its zero set. We find that the corresponding derivative of $`F`$ vanishes there. Its numerator is regular in the two free parameters, so we may set both equal to the fixed $`t_i`$. By (1) the contribution from differentiating the $`x_lG_l`$ with all parameters equal vanishes. The remaining term is $`x_iG_i\,dt_i(v)`$, proving (3).

## 3. The common parameter

Consider **any** simultaneous derivation on the three modes, with a common derivation on $`E`$, which annihilates the alternating ratio in the six variables. This includes the interpolated derivations. Differentiating and dividing by (2) gives

```math
\sum_\epsilon (-1)^{|\epsilon|}
  \frac{DF(P^\epsilon)}{F(P^\epsilon)}=0.
```

In particular $`DF`$ vanishes on the generic divisor $`F=0`$. Work over the field of the six underlying base points in $`V_i`$ and consider the linear equation in $`t_i^0`$ at $`\epsilon=000`$. Each other denominator coming from $`F`$ is missing at least one of these three parameters. Denominators of the velocities involve only one point. Thus no other term can have a pole there, proving the assertion just as for (3).

Restrict further to $`t_i=t`$ on this divisor. Single-point denominators stay nonzero for generic $`t`$. Since $`\sum_i D(x_iG_i)=0`$, we obtain

```math
\sum_i x_iG_i (D_i t_i)(v_i,t)=0,
```

where $`v_i`$ denotes the base point in $`V_i`$. By rigidity there is one $`f\in E(t)`$ with

```math
D_i t_i=f(t_i) \quad (i=1,2,3). \tag{4}
```

Indeed specialize at infinitely many values of $`t`$ in $`E`$ outside the finitely many exceptions for the denominators. Rigidity gives a constant common to all three factors at each such value. The rational functions must therefore be identical on the product with a free parameter, and evaluation at a suitable base point in $`V_1(E)`$ writes the common function over $`E`$. Such points exist by density of the samples.

Put $`r=-x_1G_1/(x_3G_3)`$, so $`1-r=-x_2G_2/(x_3G_3)`$, both nonzero. Suppress the copy indices and write $`u=t_1,v=t_2,w=t_3`$. The divisor equation is $`w=ru+(1-r)v`$. Differentiating this equation by tangency gives

```math
\frac{f(w)-r f(u)-(1-r)f(v)}{u-v}
  =P(u)+Q(v)+S(w),\qquad w=ru+(1-r)v. \tag{5}
```

In fact the right side is $`Dr`$ restricted to the divisor. In base coordinates $`r`$ is independent of the three parameters. Its derivative is the sum of the coefficient derivative and three contributions from the coordinates, each involving only one parameter. Here $`P,Q,S`$ are rational functions over $`E(V)`$.

## 4. A projective infinitesimal motion

Set $`v=t,u=t+s`$ in (5). Compare terms of degrees $`1,2,3`$ in $`s`$, multiplying by the corresponding factorials. This gives

```math
\begin{aligned}
  P'+rS'&=(r^2-r)f''/2,\\
  P''+r^2 S''&=(r^3-r)f'''/3,\\
  P'''+r^3 S'''&=(r^4-r)f^{(4)}/4.
\end{aligned}
```

All functions here are evaluated at $`t`$. Subtracting the derivative of the first from the second gives $`S''=(2r-1) f'''/6`$. Subtracting the second derivative of the first from the third and substituting for $`S'''`$ now gives

```math
(r^2-r+1) f^{(4)}=0.
```

The first factor cannot vanish. We may evaluate $`r`$ at a point of definition over the ordered field $`E`$ by density. Thus $`f`$ is a polynomial of degree at most three.

These derivations are closed under commutators, also when they act nontrivially on the coefficient field. The simultaneous translation $`T`$ of the three parameters with $`Tt_i=1`$, killing the base fields and $`E`$, belongs to the same class since it annihilates $`F`$ by (1). The commutator $`[T,D]`$ acts on the parameters by $`f'`$ and kills $`E`$. The further commutator $`[D,[T,D]]`$ acts by

```math
f f''-(f')^2+\partial_{\mathrm{coeff}} f',
```

where the last term differentiates only the coefficients by the restriction of $`D`$ to $`E`$. A nonzero cubic term $`c t^3`$ would give a quartic term $`-3c^2 t^4`$, which is impossible. Hence the degree in (4) is at most two.

For every derivation $`\partial`$ of $`E`$ over $`K`$, the interpolation of §2 now shows that on the fixed opens there,

```math
\partial(t_i(P))=f_\partial(t_i(P)),\qquad
P\in S_i\cap O_i,
```

for a common polynomial of degree at most two. Indeed (3) permits replacing the interpolated velocity by the original one and the polynomial in (4) is regular everywhere on the parameter line. For $`f_\partial(t)=c_0+c_1t+c_2t^2`$ and distinct parameters $`s,t`$ among these values we have

```math
\frac{\partial(s-t)}{s-t}=c_1+c_2(s+t).
```

The four contributions to the logarithmic derivative of every cross ratio cancel. Hence these cross ratios are algebraic over $`K`$. Otherwise include a transcendental ratio in a transcendence basis of $`E/K`$, differentiate with respect to it and extend across the separable algebraic extension, contradicting the cancellation. Relative algebraic closure proves the proposition.
