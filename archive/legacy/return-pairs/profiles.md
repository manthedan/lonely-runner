# Verifying the conditional inequalities

[Main results and proof index](README.md)

The [profile checker](check_profiles.cpp) verifies (17) of [the price argument](price.md#4-a-sufficient-collection-of-inequalities), with $`\delta=0`$, over every parameter box. The [integer checker](integer.md) verifies that every selector it can choose satisfies (16). We explain why the accepted tests work for *all* decreasing probability sequences with finite sum, including sequences of unbounded length.

## 1. The polynomial that is tested

Fix one parameter box and one selector $`(v,(v_{hk}))`$ from its [coefficient list](schema.md). Index $`v`$ from zero to twelve. Write $`p=p_1`$, $`r=\sum_{i>1}p_i`$. For $`r>0`$ take $`x=p_i`$ with probability $`p_i/r`$ for $`i>1`$, using brackets for expectation over this distribution. If $`r=0`$, set $`x=0`$. We always have $`0\le x\le\min(p,r)`$.

Let $`\mathcal I=\sum_{hk}v_{hk}A_{hk}`$. The left side minus the right side of (17) is

```math
C_0+C_1\langle x\rangle+C_2\langle x^2\rangle+
  C_3\langle x^3\rangle+H\langle x\rangle^2.
```

Writing $`z=z(m,b)`$, the coefficients obtained by expansion of (11) and $`U`$ are

```math
\begin{aligned}
  C_0={}& v_0+mv_1+m^2v_2+p(v_8+mv_{11})-z_0-z_1p-z_3p^2+z_4t_0p^2\\
  &+r(v_3+mv_6+p(v_9+mv_{12})-z_1-2z_2p-z_4p^2)\\
  &+r^2(v_4+mv_7+pv_{10}-z_2)+r^3v_5+\mathcal I,\\
  C_1={}&r[-v_4-mv_7+z_2-z_3+z_4t_0+(-v_{10}-z_4)p-2z_5p^2]
    +r^2(-3v_5-z_4),\\
  C_2={}&r(2v_5+z_4),\qquad C_3=r z_5,\qquad H=-r^2 z_5.
\end{aligned} \tag{1}
```

For example the last coordinate of $`U`$ is

```math
g^2-f=2p^2r\langle x\rangle+
  r^2\langle x\rangle^2-r\langle x^3\rangle.
```

Choose a scale $`q=p`$ or $`q=r`$ on each profile rectangle. Put $`x=qy`$ with $`0\le y\le1`$, setting $`y=0`$ when $`q=0`$. We test the stronger inequality allowing **every** probability law of $`y`$ on this interval. The five coefficients for this test are

```math
(C_0,q C_1,q^2 C_2,q^3 C_3,q^2 H).
```

The routine `control` implements (1) with these factors included.

## 2. Covering the two profile coordinates

The checker begins with $`0\le p\le1`$, $`0\le r\le128`$. It splits $`p`$ at $`4/9`$ and $`12/17`$, the transition points of

```math
H_h(p)=\min\{h,1/2+1/(2(1-p))\}
```

at $`h=7/5,11/5`$, and uses additional cuts for efficiency. At $`p=1`$ use $`H_h(1)=h`$.

For each $`k`$ we can discard both corresponding terms in $`\mathcal I`$, or use

```math
H_h(p)\left[b(1-p)(1-r)-c_k b^2\right],
  \qquad c_1=1,\quad c_2=2/3,\quad c_\infty=1/2,
```

in place of $`A_{hk}`$. Either choice gives a lower bound because the multiplier is nonnegative. Keep the same choice throughout each rectangle, including both $`b`$ endpoints. The displayed function is affine in $`r`$ and concave in $`b`$. It is concave in $`p`$ on each clipping piece. Indeed where the minimum equals $`h`$ it is affine, and on the other piece it is

```math
b(1-p/2)(1-r)-c_k b^2 H_h(p).
```

Separate concavity gives a lower bound by interpolation from the corner values, first in $`b`$, then in $`p`$. The resulting lower polynomial is affine in each of $`p,r,b`$.

For $`r\ge128`$, take $`q=p`$ and require $`v_5=0`$. Discard all impulse terms. Multiply the expression by $`1/r^2`$ and put $`u=1/r`$ in the interval $`[0,1/128]`$. The powers $`1,r,r^2`$ in (1) now contribute $`u^2,u,1`$, respectively. The only cubic term in $`r`$ vanishes. The extra endpoint $`u=0`$ is included in the test.

For each starting rectangle and each child obtained by bisection the checker tries selectors and choices of scale and impulse lower bounds. If a test succeeds with one selector the whole rectangle is accepted. Otherwise it must verify both children or reject the certificate. The starting rectangles cover both closed ranges, including their common edge $`r=128`$.

## 3. Bernstein coefficients

Use the product Bernstein basis in $`m,b,p,r`$ or $`m,b,p,u`$. For any fixed law of $`y`$ this is a scalar polynomial test. It suffices that each Bernstein coefficient be nonnegative for every law of $`y`$, since the basis functions are nonnegative and sum to one. This argument allows the law of $`y`$ to depend arbitrarily on the parameters.

Use degrees two and one in $`m,b`$. The six [controls](schema.md#2-the-controls-in-each-box) are used directly for $`z`$. The degree-two controls for $`m`$ are $`m_0,(m_0+m_1)/2,m_1`$ and for $`m^2`$ are $`m_0^2,m_0m_1,m_1^2`$. The impulse terms are interpolated in $`b`$ as above. No product between $`z`$ and $`m`$ is required in (1).

In the two profile coordinates the respective degree bounds from (1) are

```math
\begin{array}{c|cc}
  &p&r\text{ or }u\\ \hline
  q=p,\ r\le128 &3&3\\
  q=r,\ r\le128 &2&4\\
  q=p,\ r\ge128 &3&2
\end{array}
```

For a power $`X^\ell`$ on $`[a,a+w]`$ the control of index $`i`$ in degree $`n\ge\ell`$ is

```math
\sum_{j=0}^{\ell}\binom{\ell}{j}a^{\ell-j}w^j
  \frac{(i)_j}{(n)_j}.
```

This follows by taking a binomial random variable $`i`$ of parameters $`n,t`$ and using $`\mathbb E(i)_j=(n)_j t^j`$. In particular at degree four the fourth power has controls $`a^{4-i}(a+w)^i`$. The routine `powers` uses these formulas. For the affine interpolation in $`p`$, elevate to degree $`n`$ by mixing the left and right endpoint values in proportions $`1-i/n,i/n`$. The affine dependence on $`r`$ uses its degree-elevated control directly.

## 4. Testing a single coefficient

Let $`a,b,c,d,h`$ now denote lower bounds on the five scaled coefficients of §1 at the current Bernstein index, in the order shown there. Since every moment used is nonnegative we need only prove

```math
a+b\langle y\rangle+c\langle y^2\rangle
  +d\langle y^3\rangle+h\langle y\rangle^2\ge0.
```

If $`h\le0`$, use $`\langle y\rangle^2\le\langle y^2\rangle`$ and add $`h`$ to $`c`$. If $`h>0`$, choose a rational $`t`$ and use

```math
h\langle y\rangle^2\ge 2ht\langle y\rangle-ht^2.
```

Subtract an upper bound on $`ht^2`$ from $`a`$ and add a lower bound on $`2ht`$ to $`b`$. Either rule leaves the expectation of a cubic. For the updated coefficients its degree-three controls on $`[0,1]`$, multiplied by three, are

```math
3a,\quad 3a+b,\quad 3a+2b+c,\quad 3(a+b+c+d).
```

Check nonnegativity of all controls, using midpoint subdivision of the cubic if necessary. Under subdivision every new control is obtained from the old ones by successive adjacent averages. Rounding each average down preserves a lower bound. A negative endpoint or an unresolved interval at the subdivision limit causes this particular test to fail.

## 5. Arithmetic and acceptance

The input prices are integers in units of $`10^{-8}`$. The type `R` encloses rationals by intervals in units of $`10^{-11}`$. Sums and differences use the appropriate endpoint combinations. Products use all four endpoint products and division by the common scale with outward rounding. Division by a positive integer uses the same floor and ceiling convention. For $`H_h(p)`$ the checker uses monotonicity to evaluate the endpoint enclosures separately, taking the clip itself at an upper endpoint at or above one.

All interval endpoints stay strictly below $`2^{110}`$ in absolute value by construction or an explicit check. The small integer constants and input conversions satisfy this directly. Additions and subtractions therefore fit signed 128-bit arithmetic. The products before division by the common scale are checked for overflow. In the clipped expression the numerator is $`10^{22}`$ and the denominator is positive whenever division is used. The tangent adjustments and the cubic controls in §4 use only bounded linear combinations of these endpoints after the checked products, with absolute coefficient sum below 64. Adjacent averaging does not increase this bound. Negative floor and ceiling rounding uses the signed remainder, with no negation of a potentially minimal signed product.

The rational endpoints of the profile rectangles, including the clipping points, are enclosed throughout the midpoint recursion. Their exact values define the rectangles and their common edges, even where an enclosing interval straddles an edge. Concavity is applied on those exact rectangles. Clipping is evaluated by interval bounds on the actual function at the edges, so rounding through a clipping point is allowed.

Floating-point arithmetic ranks the candidate selectors, chooses subdivisions and supplies a proposed tangent, which is rounded to an integer multiple of $`10^{-8}`$. It can also discard a candidate. In the standard executable every accepted rectangle must pass all the directed tests described above. Every rational tangent gives a valid lower bound. Arithmetic failure or a subdivision limit without verification leads to rejection. No success of a numerical optimization routine is required.
