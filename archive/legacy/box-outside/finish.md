# Completion of the mixed estimate

[Theorem](README.md) · [Remaining integral](remainder.md) · [Application](cover.md)

We assemble the main terms [in (20)](arcs.md#2-the-offset-and-its-zero-value) from $`\ell=1`$. Keep the label triple fixed with $`(x,y)\le D_0`$ and the numerator divisors $`q_i`$ fixed. Recall

```math
P=\prod_i q_i,\qquad B_i=P/q_i,\qquad
\phi_i(t)=\psi_i(B_i t),\qquad
  \frac{w_i}{NH}=\frac{q_3}{q_i}\mathbf x_i.
```

## 1. The real section

Fourier inversion along one real direction gives

```math
q_3\int_{\mathbb R}\prod_i\widehat\phi_i(-v w_i/(NH))\,dv
  =\frac1P\int_{\mathbf x\cdot A=0}
\prod_i\psi_i(A_i)\,\frac{dS(A)}{|\mathbf x|},
\tag{31}
```

with $`dS`$ ordinary Euclidean area. Indeed write the section as the density at zero of the linear form $`\sum_i t_i w_i/(NH)`$ with weights $`\prod_i\phi_i(t_i)`$. Changing $`A_i=B_i t_i`$ gives volume factor $`P^{-2}`$. The form becomes $`(q_3/P)\mathbf x\cdot A`$, giving density factor $`P/q_3`$. The outer $`q_3`$ gives (31).

Restore the label factors of the tensors. By [the majorization (8)](transfer.md#2-positive-majorization),

```math
\int_{\mathbf x\cdot A=0} T(\mathbf x,A)\frac{dS(A)}{|\mathbf x|}
  \le \prod_i |I_i|+O(\eta).
```

In fact $`A\mapsto\mathbf x\times A/|\mathbf x|^2`$ is a rotation and dilation by $`1/|\mathbf x|`$ in the plane. Adding the coordinate $`u\mathbf x`$ therefore gives volume element $`dS(A)\,du/|\mathbf x|`$. The section with $`K_{\mathbf x}`$ is exactly the volume of the interval product. The same identity applies to the fixed larger cube.

## 2. Restoring the masks

Use (31) as an **identity** until summing the numerator expansions. At the fixed labels all the recorded gcd and content data for each $`q_i`$ choice are uniquely specified. Thus the coefficient of the section, apart from $`N^{-3}`$, is

```math
\prod_i\left(\sum_{\substack{q_i\mid v_i\\q_i\le B^2}}
  \frac{c_{v_i,q_i}}{q_i}\right)
  =\prod_i\mathbb E_{n\bmod v_i}\widetilde F_{v_i}(n).
```

Each factor is nonnegative and equals $`\mathbb E F_{v_i}+o(1)`$ uniformly, by [the squared masks (4)](pairs.md#1-costs-at-a-fixed-pair). Now use the section bound. The total upper bound on this rectangle with $`(x,y)\le D_0`$, including the initial small-displacement loss, is

```math
\sum_{\substack{x,y\\(x,y)\le D_0}}
m_x m_y \sum_z m_z +O(\eta)+o(1).
```

All errors before the main term evaluation were power savings after the transfer, with subpower costs. The $`o(1)`$ here permits fixed $`\eta`$. Replace $`m_x m_y`$ by $`P(x,y)`$ at cost $`o(1)`$ by (5). Add the large gcd estimate from [Pairs §3](pairs.md#3-large-common-divisors-in-the-ordinary-pair) on the complementary pair range. The estimates for the rectangles using two short rational lifts were already taken separately.

For each fixed interval rounding and fixed exclusion exponent, let $`\eta`$ decrease to zero. Let the excluded small positive exponents have mass tending to zero as in [Pairs §4](pairs.md#4-short-rational-lifts), and finally refine the interval rounding. All comparisons on omitted labels can be restored by nonnegativity. This proves (2) on every subsequence used in the reduction, hence the theorem.
