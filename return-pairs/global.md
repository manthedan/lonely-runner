# Checking the global inequality and the parameter cover

[Main results and proof index](README.md)

Use the [price notation](price.md#4-a-sufficient-collection-of-inequalities) and the [integer format](schema.md). The [global checker](check_global.py) verifies the last strict inequality and the domain cover. Run it with assertions enabled and without the partial-check option.

## 1. Choosing one displacement

The knots give a continuous piecewise affine function $`s=s(b)`$ on $`[0,b_*]`$ with

```math
0<s(b)\le1/5,\qquad s(b)\ge b,\qquad s(b_*)=b_*.
```

At finite size let $`b_N(x)`$ and $`u_N(x)`$ be the expected sparse and structural departures at displacement $`x`$, using the fixed elections at the two times. Both are continuous nondecreasing functions on $`[0,2/N]`$, vanishing at zero. This follows by summing $`\min(x,l)`$ over intervals of length $`l`$ on the circle.

The sum at $`2/N`$ is the full elected mean and is at least $`1-o(1)`$ by almost coverage. Follow $`x`$ until $`2/N`$ or the first attainment of $`b_*`$ by $`b_N`$, whichever comes first. At this endpoint

```math
b_N(x)+u_N(x)-s(b_N(x))\ge0
```

for all sufficiently large $`N`$, while at zero the difference is strictly negative. Choose a zero. After extraction the two departure means have limits $`b,u`$ with $`b+u=s(b)`$. This gives a deterministic displacement of the required kind in [the two-time argument](barrier.md#1-variables), since the total turnover stays bounded away from one. The choice works with no monotonicity assumption on $`s`$.

The remaining three parameters are $`m,d,\Delta`$, with $`t=2-m-\Delta`$. The full domain to cover is

```math
1\le m,\quad 0\le b\le b_*,\quad 0\le d,\quad 0\le\Delta,
  \qquad m+\Delta\le13/9,\qquad m+d+\Delta\le2. \tag{1}
```

## 2. The strict inequality

Use the 38 entries of $`P_0`$ from the products of means, handling the [common interval event](mesh.md) separately with price $`-w_*`$. The [second endpoint estimate](end.md#4-exhaustion-and-constants) gives factors $`1/2,17/25`$ on the two structural costs. In (18) take $`\delta=0`$. Thus the expression checked for strict positivity is

```math
\begin{aligned}
  &z(m,b)\cdot (1,t,t^2,d,(t-t_0)d,d^2)
    +a m^2 t+w\cdot P_0-c(2-m)^3 \\
  &\quad -\frac{9869605}{12000000}\,t^2\sum_\gamma\beta_\gamma\gamma^3
    -\left(\tfrac12 w_{7/5}+\tfrac{17}{25}w_{11/5}\right)bu
    -\tfrac12 w_*s^2\\
  &\quad -(2-t)^3+6(m-1)\Delta.
\end{aligned} \tag{2}
```

Here $`u=s(b)-b`$. The replacement $`\pi^2<9869605/10^6`$ gives a lower bound as all angular prices $`\beta_\gamma`$ are nonnegative. For completeness, writing $`a_0=\arctan(1/5)`$ one has $`\tan(2a_0)=5/12`$ and $`\tan(4a_0)=120/119`$. Since $`0<4a_0<\pi/2`$, this gives $`\pi=16a_0-4\arctan(1/239)`$. The script uses seven and two terms respectively of the alternating arctangent series for an upper bound.

On each box (2) is a polynomial of degrees at most $`(4,3,2,3)`$ in $`(m,b,d,\Delta)`$. Indeed the vector $`z`$ has degrees at most $`(2,1)`$ in $`(m,b)`$ and is multiplied by entries of degree at most two. Each other term has degree at most three and is independent of $`d`$. The box is confined to one affine piece of the displacement function.

In each coordinate of degree bound $`n`$ evaluate at fractions $`i/n`$ of its interval for $`0\le i\le n`$. This gives 240 values. The input integer scale is $`D=10^8`$. Let $`r`$ be the positive difference of the two consecutive knot abscissas **in integer units**. With

```math
F=\operatorname{lcm}(12Dr,48,12\cdot200^3\cdot10^6)
```

the parameters, including $`s`$ at the nodes, are multiples of $`1/F`$. The interpolating weights for $`z`$ have denominator dividing $`48`$ since the two local coordinates are multiples of $`1/4`$ and $`1/3`$. The checker therefore uses integers for the values multiplied by $`DF^3`$. A degenerate parameter interval uses its left endpoint throughout, with interpolation coordinate zero.

Use the Bernstein basis $`\binom nj x^j(1-x)^{n-j}`$ in each unit coordinate. The checker verifies three integer matrices against the exact basis evaluation matrices to confirm that each is a positive multiple of the corresponding inverse. Applying them in turn gives the scaled Bernstein coefficients. If every coefficient is positive, so is the polynomial on the entire closed box, since the basis functions are nonnegative and sum to one.

If necessary use midpoint subdivision along a longest coordinate interval. For controls $`c_0,\ldots,c_n`$ on the original interval the left half has controls

```math
2^{-i}\sum_{j=0}^i\binom ij c_j
  \qquad(0\le i\le n),
```

by the binomial theorem. Reverse the original and resulting orders for the right half. A cell may be discarded if its lower corner violates either oblique inequality in (1), since increasing any coordinate cannot repair that violation. Every other cell must pass a positivity check, possibly after subdivision. Reaching a depth limit without a proof causes rejection.

## 3. Coverage

The last step is separate from verifying (2). Use the ambient box from $`m=1`$ to $`13/9`$ and from $`\Delta=0`$ to $`4/9`$ with the two upper endpoints rounded **up** to multiples of $`1/D`$, together with $`[0,b_*]`$ and $`[0,1]`$ for $`b,d`$. Begin with all price boxes.

On each current cell discard price boxes which do not meet its interior in full dimension. Accept the cell if one remaining box contains it. Ignore cells whose lower corner already satisfies $`m+\Delta\ge13/9`$ or $`m+d+\Delta\ge2`$, since then no interior point satisfies both strict constraints. Otherwise split at an interior face coordinate of a remaining box, using a median for efficiency. Such a cut exists unless no box remains, in which case the check fails. Only finitely many cuts are available on each axis.

It follows that all interior points of (1) off the finitely many face hyperplanes are covered. These are dense in (1), a closed convex polytope with nonempty interior, and the union of the finitely many price boxes is closed. This proves coverage including every boundary point.
