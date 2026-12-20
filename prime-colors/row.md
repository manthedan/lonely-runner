# Cancellation using one row

[Statement](README.md) · [Matrix average](frames.md#4-the-averaged-weight)

## 1. Fixing all other rows

We prove that (9) tends to zero in $`L^1`$ on the restricted chart. Fix all but the first row of $`A`$, denoting the fixed rows by $`A'`$. For $`r=0`$ discard the choices with $`A'v_1=0`$, of fraction $`O(L^{1-D})`$ among all choices in the enclosing box since $`v_1\ne0`$. This costs $`O(L^{1-D}\log P)`$.

At every remaining choice the possible columns of the first factor,

```math
(u,A'v_1) \quad\text{or}\quad (u,A'v_1,1),
  \qquad u\in\mathbb Z,
```

are on different rational lines in a single rational plane. In the second case this plane is outside the zero layer. Thus on the relevant range the first factor as a function of $`u`$ consists of jointly independent centered variables given $`\mathcal Z`$. This is precisely the [plane theorem](../plane-colors/README.md) and the [residual cancellation](../plane-colors/cancellation.md) applied in the target frame. For nonprimitive columns include the corresponding multiples on the primitive lines. At fixed $`P`$ this concerns a finite range in a chart chosen using ordinary data, and the conclusions hold almost surely. We may extend the variables by zero. Also $`W_A`$ is measurable given $`\mathcal Z`$ for each $`A`$.

## 2. Removing all other factors

Let the first row vary over a box of size $`O(L)`$ per coordinate. Embed it in $`G=\mathbb F_l^{n_0}`$ where $`l`$ is a prime comparable to $`L`$ large enough to distinguish all integer values of all the fixed forms $`x\mapsto x v_i`$ on the box. Give the weight value zero off this box, and extend the functions by zero on unused values. After dividing the weight by a constant times $`\log P`$ and up to a bounded normalization the row average is

```math
B=\mathbb E_{x\in G} W(x)\prod_{i=1}^s g_i(x v_i),
  \qquad |W|, |g_i|\le1. \tag{10}
```

Given $`\mathcal Z`$, $`W`$ is fixed and the family $`(g_1(u):u\in\mathbb F_l)`$ is independent centered. We require nothing about the dependence of the other functions.

For each $`i=2,\ldots,s`$ take a row $`y`$ with $`yv_i=0`$, $`yv_1=1`$. This is possible over the field for large $`l`$ by nonproportionality. If there are no other factors, add a dummy constant factor at a nonproportional direction so at least one step is used. Write $`y_1,\ldots,y_b`$ for these rows. By Cauchy–Schwarz once per row,

```math
|B|^{2^b}
  \le \mathbb E_{x\in G,\ h\in\mathbb F_l^b}
\prod_{\nu\in\{0,1\}^b}
\mathcal C^{|\nu|}
  \left(W\left(x+\sum_j\nu_j h_j y_j\right)
g_1\left(xv_1+\sum_j\nu_j h_j\right)\right), \tag{11}
```

where $`\mathcal C`$ is complex conjugation. Indeed at each step average the current integrand after translating $`x`$ by a uniform multiple of the chosen row. All copies of the factor to be removed are unchanged by this translation. Pull them outside the new average, take Cauchy–Schwarz in $`x`$ and all previous shift variables, and open the square using the difference of two independent uniform translates.

Take expectation given $`\mathcal Z`$. Unless two of the scalar arguments of $`g_1`$ coincide, the expected product vanishes. The exception has probability at most $`\binom{2^b}2/l`$ by the nonzero differences of the subset vectors. Thus $`\mathbb E[|B|\mid\mathcal Z]\ll_s L^{-1/2^b}`$. This absorbs the factor $`O(\log P)`$ in (9) for every fixed $`s`$, uniformly in the other rows. Averaging those rows and restoring the discarded choices proves the claim.

## 3. Conclusion

Equation (5) has limiting integral bounded by $`\eta+o(1)`$ as $`P\to\infty`$, from the target chart restriction, (3), (9) and the $`O_s(1/P)`$ column deletion. Taking $`\eta\to0`$ proves vanishing. The reduction in [the test construction](frames.md#1-the-test-to-be-averaged) now proves (1) by bounded approximation and monotone classes. We can take common null sets on the countable atlas for the cylinder tests and column choices.
