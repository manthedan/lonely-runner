# Counting a full-dimensional family

[Main results and proof index](README.md)

## 1. The structured functions cover a box

Keep [the finite types and their indicators](multiples.md#2-a-finite-family-of-indicators). Write $`L_i`$ for the reciprocal lengths of the columns of $`P`$. Thus $`L_i\to\infty`$, $`\prod_i L_i\asymp N`$ and $`\|Pj\|\asymp\max_i |j_i|/L_i`$, with constants fixed along the sequence. Choose $`c>0`$ so small that the boxes

```math
B_N=\{j\in\mathbb Z^d: |j_i|\le cL_i\}
```

map into the ball of radius $`\alpha'/2`$. Restrict all the functions to these boxes.

Use [the approximation on a box](../ray-colors/colors.md#2-approximation-on-the-box) for the finitely many functions $`f_{\tau,N}`$ on a further subsequence. Write

```math
f_{\tau,N}=g_{\tau,N}+r_{\tau,N},
  \qquad 0\le g_{\tau,N}\le1.
```

Use mass $`1/N`$ per index. For every fixed tolerance the $`g_{\tau,N}`$ can be approximated in limiting $`L^2`$ to this tolerance by $`[0,1]`$-valued nilmanifold tests of bounded complexity. The residuals are orthogonal up to $`o(1)`$ to every bounded-complexity nilmanifold test. These are precisely the two conclusions of the cited approximation, using the interval $`[0,1]`$ in place of the complex unit disk. Indeed take real approximations, projecting to this interval in the improvement step, and test separately against real and imaginary parts.

Write $`G_N=\sum_\tau g_{\tau,N}`$. We claim

```math
\frac1N\sum_{j\in B_N}(\kappa'-G_N(j))_+^2
  \longrightarrow0. \tag{1}
```

For a bounded-complexity $`[0,1]`$-valued nilmanifold test $`D_N`$,

```math
\liminf_N\frac1N\sum_{j\in B_N} D_N(j)(G_N(j)-\kappa')\ge0.
```

Indeed we may first use the indicators by residual orthogonality. Apply (2) of [Multiples](multiples.md#2-a-finite-family-of-indicators) with the real cutoff of the box. To justify this, pass to limits of the matrices $`P\operatorname{diag}(L_i)`$, which have bounded inverses. The resulting physical box has null boundary and the difference from the varying box has $`o(N)`$ indices by shrinking mesh. Approximate its indicator by continuous functions supported in the radius-$`\alpha'`$ ball, losing arbitrarily little in normalized sums. The output functions of the nilmanifold tests may be taken fixed by uniform approximation on a subsequence, since bounded complexity here allows a finite choice of spaces with a common Lipschitz bound.

Now take for $`D_N`$ the positive part of $`\kappa'`$ minus the sum of the fixed-tolerance approximations to the $`g_{\tau,N}`$. This is again an allowed test on the product nilmanifold. Sending the tolerance to zero proves (1) by Cauchy–Schwarz, since the positive part is Lipschitz and the total mass of the box is bounded. Thus all but $`o(N)`$ indices of $`B_N`$ have some type with

```math
g_{\tau,N}(j)\ge\kappa'/(2|\mathcal T|).
\tag{2}
```

## 2. Simultaneous colors of linear forms

Take $`R,\mathcal V`$ from [the finite list lemma](coloring.md#1-the-required-rank) for $`u=|\mathcal T|`$. Take a smaller box $`B_N'`$ of the same form as $`B_N`$, replacing $`c`$ by a fixed positive constant small enough that

```math
Jw=\sum_{i=1}^R w_i j_i\in B_N
  \quad\text{for all }w\in\mathcal V,\qquad
J=(j_1,\ldots,j_R),\quad j_i\in B_N'.
```

Each nonzero form has at most $`O(N^{R-1})`$ preimages of any value, by solving for one column. Hence on all but $`o(N^R)`$ choices of $`J`$, every form has at least one type as in (2). Color each $`w`$ by any such type. The lemma gives a matrix of rank $`r`$ with rows in $`\mathcal V`$, all bearing a single type. The number of possible choices of matrix and type is bounded independently of $`N`$. Since $`|B_N'|\asymp N`$, after extraction one fixed $`W`$ and $`\tau`$ give

```math
\sum_{J\in(B_N')^R}\prod_{w\in\mathcal W}
g_{\tau,N}(Jw)\gg N^R, \tag{3}
```

where $`\mathcal W`$ consists of the distinct rows of $`W`$, each used once. Rows are regarded as columns in $`Jw`$.

Every two members of $`\mathcal W`$ are nonproportional. Therefore (3) holds with $`f_{\tau,N}`$ in place of $`g_{\tau,N}`$, by [cancellation on a line](../ray-colors/colors.md#3-cancellation-on-a-line). More explicitly, telescope the product, distinguishing the single residual in each summand. These are sums on a box of $`d`$ by $`R`$ integer matrices, using the fixed coefficient vectors $`w`$. If a column cutoff is proportional to the distinguished form, absorb that restriction into the residual. It is just a subbox and possibly a fixed congruence, for which the same orthogonality holds.

As in the cited proof, mixed-radix encoding puts the columns in a cyclic group of prime order comparable to $`N`$, with enough space for all the sums. The distinguished function has every fixed Gowers norm of order at least two tending to zero by [the inverse theorem used there](https://arxiv.org/pdf/1811.00718#page=2). Repeated Cauchy–Schwarz against the other nonproportional forms bounds the normalized sum by one such norm, costing only a bounded factor from the box normalization. This also works when there is just one form, or follows then directly by orthogonality with the box restrictions. No uniformity as the system grows is required.

## 3. Original speeds and heights

Suppose the [theorem with refinements](README.md#2-simultaneous-refinements) fails. Take a sequence of failures with $`\delta=1/l`$, $`C=l`$ and $`N\to\infty`$ as $`l\to\infty`$, with one violating coloring in each. As in [the reduction in Central layers](../central-layers/README.md#3-quadratic-patterns-and-arbitrary-heights), take an almost-covering sublist of polynomial height after division by its common gcd. In the reduced list only $`o(N^2)`$ pairs have height at most $`N^{\mu-1/l}`$. Otherwise some label has a positive proportion of $`N`$ partners there and grouping by their gcd with this label gives the grid in the first alternative, by the divisor bound at polynomial height. Restore the scale to contradict this alternative's failure.

Keep the inherited colors and use [the profile theorem](../schur/profile.md#1-profile-theorem) and the preceding arguments on the reduced list. For each $`J`$ counted in (3) with $`f`$ in place of $`g`$ set

```math
v_i=c_\tau\Phi(Jw_i)\qquad(1\le i\le s).
```

All requirements on membership, color, divisibility and winning fractions hold with $`e=e_\tau`$, by [the definition of the indicators](multiples.md#2-a-finite-family-of-indicators). Linearity and $`AW=0`$ give $`Av=0`$.

For inequivalent positions and any two prescribed powers, fixing the two resulting speeds determines both $`Jw_i`$ and $`Jw_j`$, by injectivity of $`\Phi`$ in the fixed physical window. Their rows are independent, so fixing the remaining $`R-2`$ columns outside a nonsingular minor determines the two columns inside it. Thus every such height exclusion costs at most $`o(N^2)O(N^{R-2})=o(N^R)`$ choices. There are only finitely many exclusions, none if $`r=1`$. Similarly each output vector has at most $`O(N^{R-r})`$ preimages by the rank of $`W`$. This gives $`\gg N^r`$ distinct vectors satisfying all requirements.

Finally restore the common gcd. This keeps the equations, colors, pair heights and stated divisibility. Multiplying every speed by the same integer preserves winning fractions because the original numerator classes acquire equal numbers of lifts. Adding other speeds in the same color can only reduce the winning fractions. The count and all fixed parameters contradict the failures for large $`l`$, proving the theorem.
