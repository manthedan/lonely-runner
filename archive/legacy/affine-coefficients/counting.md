# Counting with arbitrary restrictions on other forms

[Main results and proof index](README.md)

Use the class given by [polynomial tests](coefficients.md), including in [the planar setting](planar.md). Write $`\Phi(j)`$ for its central speed form and $`U_N`$ for its actual centered selections. The following inequality permits arbitrary restrictions on proper subspaces of the variables and keeps a single multiplier bound for all finite systems of nonproportional forms. We prove a version with power dilates and control of winning fractions.

## 1. Several requirements at a single index

Fix $`0<\eta<1`$, positive integers $`q,h,L`$ and $`\zeta>0`$. There exist $`\alpha>0`$ and a positive integer $`T`$ with the following property. Color $`U_N`$ in any $`q`$ colors. Write $`A_N^*(j)=1`$ if there are integers $`c,e`$ with

```math
1\le |c|\le T,\qquad h\mid c,\qquad 1\le e\le T
```

such that

```math
b^e c\Phi(j)\in U_N
  \qquad (1\le b\le L). \tag{1}
```

Require all these speeds to be of one color and to win at most a fraction $`\zeta`$ of their centers within that color alone. Otherwise put $`A_N^*(j)=0`$. Then, writing $`D_N`$ for any of the nonnegative tests in [the polynomial theorem](coefficients.md#1-the-statement),

```math
\limsup_N\frac1N
\sum_{\|Pj\|\le\alpha}D_N(j)(1-A_N^*(j)-\eta)\le0. \tag{2}
```

The bound is uniform in the coloring. The multiplier and color can vary with the index.

To see this, start with the ordinary supply indicator $`A_N(j)`$ in the polynomial theorem at failure rate $`\eta/2`$, with initial multiplier bound $`T_0`$. Use [the power-multiplier construction](../rado-speeds/multiples.md#2-a-finite-family-of-indicators) with $`\kappa=1`$, $`T_0`$ in place of its $`T`$ and our $`\zeta`$ as the bound on the winning fraction. This part of that argument is pointwise. It gives a fixed finite nonempty list of integers $`l=h m_E m(a)`$ and a finite bound on $`|c|,e`$ such that if

```math
B_N(j)=\operatorname{avg}_l A_N(lj)>1/2,
```

then $`A_N^*(j)=1`$ for that bound. In fact the average of the **numbers** of successes used there dominates this average of indicators. The cost of excluding large winning fractions is at most $`1/4`$ for the counts, leaving a color and multiplier of positive density on the fixed prime exponent box as required in that proof. Thus

```math
1-A_N^*(j)\le2(1-B_N(j)).
```

For each $`l`$ use the polynomial theorem on $`j'=lj`$ with the extra fixed residue test $`j'\equiv0\bmod l`$, shrinking $`\alpha`$ to put all resulting real windows inside the initial ball. Polynomial maps pull back by $`j'\mapsto j'/l`$ with arbitrary real coefficients still allowed. The profinite division is continuous on the specified open and closed subgroup. The new cutoff sphere is null by the horizontal mesh, so continuous approximation there is legitimate. Averaging gives (2).

## 2. Restrictions and counting

Choose $`\alpha,T`$ as in §1. **After** these choices take the following fixed data.

* Use $`r\ge1`$ horizontal indices $`\mathbf j=(j_1,\ldots,j_r)`$. Take $`m\ge1`$ nonzero integer rows $`v_i`$ of length $`r`$. Write $`v_i\mathbf j=\sum_k v_{ik} j_k`$ with the same coefficients on all horizontal coordinates.
* Group the $`v_i`$ by proportionality over $`\mathbb Q`$. For each group $`G`$ put $`\lambda_G=\max(1-|G|\eta,0)`$.
* Take any finite collection of integer matrices $`M_l`$ with $`r`$ columns such that **no** $`v_i`$ lies in the rational row span of any $`M_l`$.

Use reduced bases in the horizontal class, with reciprocal lengths $`L_k'\to\infty`$, $`\prod_k L_k'\asymp N`$ and $`\|Pj\|\asymp\max_k |j_k|/L'_k`$. Use a product box $`\mathcal B_N`$ for the $`r`$ indices, with each scalar coordinate in the corresponding range $`[-C L_k',C L_k']`$ for fixed $`C`$. Choose any translations $`a_{i,N}\in\mathbb Z^d`$ such that

```math
\|P(v_i\mathbf j+a_{i,N})\|\le\alpha
  \qquad(\mathbf j\in\mathcal B_N,\ 1\le i\le m).
```

Select any functions $`F_{l,N}`$ with values in $`[0,1]`$ on the integral tuples $`M_l\mathbf j`$ and put $`D_N(\mathbf j)=\prod_l F_{l,N}(M_l\mathbf j)`$.

**Theorem.** Uniformly in the coloring, functions, translations and boxes,

```math
\sum_{\mathbf j\in\mathcal B_N} D_N(\mathbf j)
\prod_{i=1}^m A_N^*(v_i\mathbf j+a_{i,N})
\ \ge\
  \left(\prod_G\lambda_G\right)
\sum_{\mathbf j\in\mathcal B_N}D_N(\mathbf j) -o(N^r). \tag{3}
```

The error can depend on the fixed data, including every coefficient matrix. When all pairs are nonproportional the factor is $`(1-\eta)^m`$, positive for **every** fixed $`m`$ with the original bound $`T`$.

For example take one row $`(1,\ldots,1)`$ and put an arbitrary constraint on every proper subset of the $`r`$ indices. Among tuples satisfying all those constraints, if they have positive limiting density, the proportion with (1) at the sum of the indices has lower limit at least $`1-\eta`$. For another example take all nonempty subset sums as the rows with no constraints. The same finite menu for (1) works for tuples of every fixed length, using an appropriately smaller input box. This last assertion allows different menu entries at the different sums.

## 3. Proof of the counting bound

It suffices to show that in any one term the indicator of failure at the distinguished form $`v\mathbf j+a`$ costs at most $`\eta`$ times the sum of the other weights plus $`o(N^r)`$, provided those weights are supported on matrices whose row spans avoid $`v`$. Indeed fix one proportionality group, put every other indicator in the weight as a separate function of its row, and use the union bound inside the group. Repeat for the remaining groups. We may therefore consider a single distinguished failure indicator with arbitrary other weights of the indicated kind.

Pass to a further subsequence of any subsequence. On a fixed enlarged horizontal box $`\mathcal C_N`$ containing all $`y=v\mathbf j`$ at issue use the function

```math
f_N(y)=1_{\{\|P(y+a)\|\le\alpha\}}
(1-A_N^*(y+a)).
```

For every $`[0,1]`$-valued bounded-complexity polynomial nilmanifold test $`D_N'(y)`$,

```math
\limsup_N \frac1N
\sum_{y\in\mathcal C_N}D_N'(y)(f_N(y)-\eta)\le0. \tag{4}
```

Indeed apply (2) to $`j'=y+a`$. The shift in the polynomial coefficients is allowed, including when $`a`$ varies. Restriction to the translated box costs only continuous approximation of its real boundary. For a nonempty input box $`\|Pa\|`$ is bounded, so we may pass to limits of this vector, the box endpoints in scaled coordinates and the matrices $`P\operatorname{diag}(L_k')`$, which have bounded inverses. The limiting boundary is null. We can omit empty input boxes.

Apply [approximation on a box](../ray-colors/colors.md#2-approximation-on-the-box), as used in [counting partition-regular systems](../rado-speeds/counting.md#1-the-structured-functions-cover-a-box), to write $`f_N=g_N+r_N`$ with $`0\le g_N\le1`$. The residual is orthogonal up to $`o(1)`$ to every nilmanifold test of bounded complexity. The functions $`g_N`$ admit approximation to every fixed precision in limiting $`L^2`$ by such tests with values in $`[0,1]`$. The measure assigns mass $`1/N`$ per index.

Using the positive part of an approximation minus $`\eta`$ as the test in (4), we get

```math
\frac1N\sum_{y\in\mathcal C_N}
(g_N(y)-\eta)_+^2\to0.
```

Indeed first replace $`f_N`$ by $`g_N`$ by orthogonality, then send the approximation error to zero by Cauchy–Schwarz. Every value of $`v\mathbf j`$ occurs $`O(N^{r-1})`$ times by solving for one input. Thus the structured part $`g_N`$ costs at most the claimed amount in the weighted sum.

For the residual use [the mixed-radix encoding and repeated Cauchy–Schwarz](../ray-colors/colors.md#3-cancellation-on-a-line). If a column cutoff belongs to a coordinate proportional to $`v`$, absorb it into $`r_N`$ as a box and fixed congruence restriction on $`y`$, allowed by that proof. The encoded function on $`\mathbb F_p`$ for a sufficiently large prime $`p\asymp N`$ then has all fixed Gowers norms of order at least two tending to zero. Each remaining weight is now a bounded function of a tuple of linear forms over $`\mathbb F_p`$, encoding the coordinates separately on large enough boxes and extending by zero. This is exact on the product of input boxes. An absorbed cutoff recovers its input by the integrality condition there.

For each matrix $`M_l`$ there is a rational column $`u_l`$ with $`M_lu_l=0`$ and $`v u_l=1`$, since its row span avoids $`v`$. These identities persist modulo every sufficiently large $`p`$. Averaging over translations by multiples of $`u_l`$ therefore fixes the **entire** weight and all its current translates, exactly as for a single linear form. Cauchy–Schwarz drops these bounded factors and creates one more multiplicative difference in the residual with uniform increment. The remaining column cutoffs work in the same way. After all steps, allowing dummy constants if necessary, one fixed Gowers norm bounds the normalized sum. This makes the contribution $`o(N^r)`$, proving (3). The subsequence argument gives uniformity because all moving choices could be made along any sequence of violations.
