# Separating a color on one rational line

[Main results and proof index](README.md)

## 1. The form of a test

In the [chart notation](frames.md#2-unfolding-a-chart) it is enough to consider products of a continuous compact frame weight and finitely many terms

```math
f_N(T u), \tag{1}
```

of modulus at most one. Here $`u`$ is a fixed nonzero primitive integral column, one representative per rational line within the factor, and $`f_N`$ is an arbitrary function on $`\mathbb Z^d`$. Indeed a finite family of rational multiples of $`u`$ uses evaluations at corresponding multiples of the same horizontal index, with fixed layers. Combine them into one function. The zero column uses a constant. Finite sums of products suffice by uniform approximation on compact charts, including for compact metrizable color spaces.

Take the support of $`f_N`$ in $`|x_i|\le C L_i`$ for a fixed $`C`$ large enough, since only such indices occur in the chart. We allow subsequences throughout. We split each function as

```math
f_N=g_N+r_N,\qquad
|g_N|\le1,\quad |r_N|\le2. \tag{2}
```

We will prove two properties.

1. In the test one can approximate $`g_N`$ in unweighted $`L^2`$ to any fixed precision by uniformly bounded nilmanifold tests at that index. Thus products with only $`g_N`$ terms are covered by [the marked first moment](../nil-marks/prime.md) and [the marked pair theorem](../marked-pairs/README.md).
2. In an unweighted expectation at a fixed ordinary principal level, a term $`r_N(Tu)`$ makes the integral tend to zero if every other index form in that factor is nonproportional to $`u`$. We allow the [rational changes of chart](frames.md#4-forms-on-the-index-matrices) there, so the distinguished form itself may be rational in the common source frame. Its value must be integral where it is evaluated.

Other colors in the second assertion can be arbitrary bounded functions, with no uniformity assumption. The assertion includes conjugates. We only use fixed finite systems when passing to the limit. In particular the prime blocks used later are always fixed before $`N\to\infty`$.

The [clipping statement for the first moment](../nil-marks/prime.md#4-completing-the-first-moment-argument) uses $`[-1,1]`$. For $`K>1`$ apply the same proof starting with radius $`K/N`$. The prime averaging error bound with numerator $`4`$ uses $`4K`$ instead, the centered count at scale $`p`$ has second moment at most $`2K/p+4K^2/p^2`$, and the small-window estimate uses radius $`K/(pN)`$ on the sparse side. These changes only affect constants. The subtractions and endpoint approximation then allow all the intervals here.

## 2. Approximation on the box

On $`B_C=\{x\in\mathbb Z^d:|x_i|\le C L_i\}`$ use the measure with mass $`1/N`$ at each point. Its total mass is bounded above by a constant $`M`$. Use an increasing sequence of complexity bounds for nilmanifold functions of $`x`$, always of modulus at most one. We allow fixed rational nilmanifolds, bounded degree polynomial coordinates with arbitrary real coefficients, and continuous output functions of bounded Lipschitz norm in these fixed spaces. One can enumerate the rational structure data and bound the degree and Lipschitz constant by integers. The union includes phases of integral linear forms with arbitrary real frequencies, constants and periodic tests of any fixed modulus. Fixed finite products, convex combinations and linear combinations followed by projection to the unit disc have complexity bounded in terms of the input bounds and the fixed scalars. Use product spaces and the Lipschitz property of projection. The cyclic inverse theorem used below lies in this convention by the [nilsequence comparison](../nil/inputs.md#2-cyclic-groups).

Let $`d_{N,j}`$ be the infimum of the $`L^2`$ error in approximating $`f_N`$ on $`B_C`$ at bound $`j`$. Pass to a subsequence on which each $`d_{N,j}`$ converges to $`d_j`$ and put $`d_*=\inf_j d_j`$. Use approximations $`g_{N,j}`$ within $`1/N`$ of the infima. By the parallelogram identity and the lower error bound for their midpoint,

```math
\limsup_N\|g_{N,j}-g_{N,k}\|_2^2
  \le 2d_j^2+2d_k^2-4d_*^2.
```

Choose $`k(N)\to\infty`$ sufficiently slowly that $`g_N=g_{N,k(N)}`$ has error tending to $`d_*`$ and

```math
\limsup_N\|g_N-g_{N,j}\|_2^2
  \le 2(d_j^2-d_*^2)
```

for every fixed $`j`$. This is a diagonal choice using finitely many of the previous bounds at each stage. Take $`g_N,r_N`$ zero off $`B_C`$.

The residual is orthogonal to every sequence of fixed complexity in this convention,

```math
\frac1N\sum_{x\in B_C} r_N(x)\psi_N(x)=o(1). \tag{3}
```

Otherwise, after a phase adjustment there is a positive lower bound $`\tau`$ on the real part along a subsequence. The same bound with $`\tau/2`$ holds replacing $`r_N`$ by $`f_N-g_{N,j}`$ for each sufficiently large fixed $`j`$. Adding $`\tau\overline{\psi_N}/(2M)`$ to $`g_{N,j}`$ and projecting onto the unit disc improves the squared error by at least $`\tau^2/(4M)`$ while retaining fixed complexity. This contradicts the definition of $`d_*`$ for large fixed $`j`$.

We can multiply the summand in (3) by indicators of subboxes in the scaled variables $`x_i/L_i`$. Approximate their indicators on the real coordinate box by bounded Lipschitz cutoffs outside strips of arbitrarily small width. These use bounded-complexity phase tests at fixed precision by embedding the real box in the interior of a torus chart. The total normalized number of indices in the strips tends to zero with the width since every $`L_i\to\infty`$. Likewise we may use fixed congruence restrictions. All the assertions hold along further subsequences.

For a fixed chart, the $`L^2`$ error of replacing $`g_N(Tu)`$ by $`g_{N,j}(Tu)`$ with a bounded continuous frame cutoff has upper limit tending to zero as $`j`$ increases. Indeed in [the matrix formula](frames.md#2-unfolding-a-chart) any given value of $`Tu`$ occurs for only $`O(N^{k-1})`$ matrices in the box. One nonzero coefficient lets us solve for an entire column. In applying the nilmanifold moment theorems for fixed $`j`$, one can extract a fixed group and a uniformly convergent subsequence of Lipschitz output functions by compactness. This proves the first property.

## 3. Cancellation on a line

By [the chart reduction](frames.md#4-forms-on-the-index-matrices) it is enough to bound the normalized sums on product boxes of integer matrices with fixed congruences. Fix one factor with a distinguished residual. Use a common denominator $`b`$ on the right so the forms are $`T v/b`$ with fixed nonzero integer columns $`v`$. Keep any integrality or other residue requirements by splitting into residue classes for $`T`$. The distinguished column $`v_*`$ is nonproportional to every other color column. The box and congruence cutoffs on the individual columns of $`T`$ add forms given by the coordinate vectors. If any such form is proportional to $`v_*`$, include its restrictions on the distinguished value $`x=T v_*/b`$. These are just subbox and fixed congruence restrictions, including the requirement that the recovered column be integral. All other restrictions remain as factors of modulus at most one on their own columns. A fixed bound different from one is harmless by scaling.

We encode an integer column $`x`$ as

```math
\iota(x)=x_1+D_1x_2+\cdots+D_1\cdots D_{d-1}x_d
\pmod P.
```

Here the integer radices $`D_i\asymp L_i`$ and the prime $`P\asymp N`$ are chosen so that the map is injective on $`|x_i|\le C' L_i`$, for any needed fixed $`C'`$. Use radices bigger than $`2C'L_i`$ and a prime between a sufficiently large bound of order $`N`$ and twice that bound. Take $`C'`$ large enough to include all column boxes, the integer sums $`Tv`$ there and $`bB_C`$. The encoding is linear. Let the distinguished function $`R_N`$ on $`\mathbb F_P`$ be supported at $`\iota(x)`$ for $`x\in B_C`$ and equal there to $`r_N(x)`$ with any restrictions just described.

Every fixed Gowers norm $`U^l`$ of $`R_N`$ with $`l\ge2`$ tends to zero. Otherwise [Manners, Theorem 1.1.2](https://arxiv.org/pdf/1811.00718#page=2) applied to $`R_N/2`$ gives a test of fixed nilsequence complexity with correlation bounded away from zero. Its pullback under $`\iota`$ is allowed in (3). Indeed the lift of the cyclic sequence to the integers is polynomial of bounded degree in rational nilmanifold coordinates by the [cyclic comparison](../nil/inputs.md#2-cyclic-groups), and we substitute the displayed integral linear form. This contradicts (3) since $`P\asymp N`$.

Sum now over $`k`$ independent scalar variables in $`\mathbb F_P`$, the encoded columns of $`T`$. Use the distinguished function at the linear form $`v_*/b`$ and encode the other weights at their forms, using the numerators $`Tv`$ to define the functions when needed. Extend by zero off the specified ranges. The column cutoffs and injectivity ensure exact agreement with the matrix sum up to the bounded change of normalization. In particular, if a column cutoff was absorbed into $`R_N`$, the distinguished value forces that encoded column to come from its required box by the recovered-column condition.

The normalized scalar average is $`o(1)`$ by repeated Cauchy–Schwarz. For each other form take a direction in its kernel on which the distinguished form takes value one, possible for all large $`P`$ by nonproportionality. Average the current product over translations in that direction. The designated other weight and its existing translates are unchanged. Apply Cauchy–Schwarz in the outer variables, dropping these bounded factors, and expand the square. The distinguished function acquires a multiplicative difference with an independent uniform increment. Repeating for all other forms bounds the average in absolute value by the corresponding Gowers norm of $`R_N`$, using dummy constant factors if necessary to take at least two differences. This proves the second property.

## 4. Reading coefficient tests as column colors

We will also use the converse passage from a continuous coefficient test at level $`m`$ to arbitrary column colors. The [coefficient group](../nil-marks/coefficients.md) before taking lower central quotients consists of polynomial maps on the frame vector space with values in a fixed simply connected nilpotent group $`H`$. We may work before any quotient by pulling the test back. For a physical coefficient $`u_N`$ in an ordinary chart with frame $`M`$, the relevant element is

```math
z=\pi(M)^{-1} u_N.
```

Its value $`z(q)`$ at each fixed integral column $`q`$ is a deterministic function of the original horizontal index $`Tq`$ alone, by the formula for the actual observation. In fact it is the original horizontal polynomial evaluated there. Test functions of these values modulo any fixed lattice in $`H`$ are allowed as colors.

Choose a fixed finite set of integral columns determining every polynomial of the degree bound in the coefficient Lie algebra, for instance a sufficiently large product grid. Pointwise evaluation on this set is a homomorphism. Use a lattice $`\Lambda_H`$ in $`H`$ given by sufficiently divisible logarithmic coordinates in a fixed rational basis. Such lattices exist by the same rational multiplication formula as in the coefficient construction. The subgroup $`D`$ in the coefficient group of maps taking lattice values on the grid satisfies

```math
\Lambda(m')\subset D\subset\Lambda(m)
```

for a sufficiently divisible $`m'`$. The right inclusion follows by rational interpolation of logarithmic coordinates in the adapted rational bases, choosing the divisibility of $`\Lambda_H`$ to clear all fixed denominators. For the left inclusion evaluate the logarithmic coordinate polynomials directly and choose $`m'`$ accordingly.

Thus the observations of these finitely many colors determine $`z\bmod\Lambda(m)`$ continuously. Indeed they embed the compact right-coset space modulo $`D`$ into the product of the $`H/\Lambda_H`$ by evaluation, and we then project to the desired level. On compact charts continuous functions of these data can be uniformly approximated by sums of products as in §1. The same applies after a fixed change or restriction of the offset coordinates.
