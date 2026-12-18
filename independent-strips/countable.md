# Countably many directions

[Main results and proof index](README.md)

We prove the countable conclusion for [the line events](README.md#2-line-events). The finite bound there can deteriorate as the number of lines grows. We instead choose a fixed prime using a finite initial set of lines and keep that prime throughout the proof. The power of the prime can grow arbitrarily fast.

## 1. The obstruction

Use the [nested stages](colors.md#2-nested-coefficient-observations), with $`\mathcal A_j`$ giving the ordinary data $`Z`$ and the degree blocks below $`d-1`$ at stage $`j`$, and $`\mathcal A=\bigvee_j\mathcal A_j`$. Let $`A_i`$ be the line events and $`G_i`$ their conditional probabilities on the full extension $`\mathcal Z`$ used in [the bit approximation](colors.md#1-bit-approximations). Put

```math
w_i=\mathbb E[G_i\mid\mathcal A],\qquad
P=\mathbb E\left[\prod_{i=1}^\infty(1-G_i)
  \,\middle|\,\mathcal A\right].
```

These are the desired conditional hit and joint miss probabilities, by the independence of every finite subfamily on the full extension.

Suppose there is an $`\mathcal A`$-event $`E`$ of probability $`a>0`$ on which

```math
P=0,\qquad \sum_i w_i\le d-6\delta,\qquad
  \sup_i w_i\le1-6\delta \tag{1}
```

for some $`0<\delta<1/8`$. Failure of the countable assertion gives such an event since a summable family of numbers below one has supremum below one.

We use a fixed enumeration of all primitive integral line representatives up to sign in each factor, interleaved among the factors. Take ordinary-measurable frame charts and work in those coordinates. Events on a randomly chosen family are assigned to the corresponding entries of this enumeration, using the empty event elsewhere. Thus the representatives within each factor are fixed integer vectors. An event at one entry may depend on $`\mathcal A`$ and all its colors.

For each $`n`$ choose a sufficiently late finite stage $`j(n)`$, increasing with $`n`$, and functions $`f_{i,n}\in[0,1]`$ for $`i\le n`$, so that

```math
\sum_{i\le n}\left(
  \mathbb E|f_{i,n}-G_i|+
  \mathbb E\left|\mathbb E[f_{i,n}\mid\mathcal A_{j(n)}]-w_i\right|
\right)=o(1). \tag{2}
```

Each function is read from $`Z`$, low blocks at this stage and the restriction of the coefficient point to its own line, all coefficient readings at a fixed finite level for this $`n`$. To see existence first approximate events by finite combinations of $`\mathcal A`$-events and line bits as in [the conditional proof](colors.md#4-conditional-inequalities). The former events can use a finite stage and finite levels up to arbitrarily small error. For bits use the corresponding structured approximations to their full conditional probabilities. Earlier readings remain available at subsequent stages by the projections. This gives the first approximation for each fixed finite prefix. The second follows by contraction and conditional expectation convergence to $`\mathcal A`$, choosing the stages late enough for that prefix.

In particular, writing $`\mathcal B_n=\mathcal A_{j(n)}`$ and

```math
U_n=\mathbb E\left[\prod_{i\le n}(1-f_{i,n})
  \,\middle|\,\mathcal B_n\right],
```

we have $`U_n\to P`$ in $`L^1`$ by (2), bounded convergence of the products and convergence of conditional expectations.

We will construct a random system of cyclic strips at each $`n`$ whose conditional expected missed fraction given $`\mathcal B_n`$ is $`U_n`$, and whose missed fraction exceeds a fixed positive number with probability bounded below **on** $`E`$. In using this comparison we do not assume $`E\in\mathcal B_n`$.

## 2. Keeping a fixed prime visible on early lines

Choose a fixed integer $`K`$ large enough that

```math
\int_E\sum_{i>K} w_i< a^2\delta/1000.
```

This is possible by (1). Fix $`n_0\ge K`$ sufficiently large that (2) for $`n_0`$ has left side less than $`a\delta/1000`$. Call this the coarse stage and abbreviate its functions by $`f_{i,0}`$ for $`i\le K`$. Call $`j(n)`$ for $`n>n_0`$ the fine stage, retaining the definitions in §1.

We detail the sampling for one factor. Use subscript $`0`$ on the coarse coefficient space and subscript $`n`$ on the fine one. The nested construction provides a projection onto the coarse group, with rational surjective maps

```math
\pi_b:V_{b,n}\longrightarrow V_{b,0}
```

in each homogeneous degree. Use coordinate lattices scaled by $`D_0`$ and $`D_n`$ respectively, with $`D_0`$ fixed and $`D_n`$ sufficiently divisible for projection to the coarse lattice and all required readings. A scaling here is the level times the fixed denominator used in forming the lattice. Use the same scalings across the finitely many factors by taking common multiples, treating unused stages of a factor as trivial.

Choose integral linear forms $`a_0,a_1`$ separately on the frame space of each factor with the pairs $`(a_0(c_i),a_1(c_i))`$, $`i\le K`$, nonzero and pairwise projectively distinct across the whole prefix, as in [the coefficient sampling](limits.md#3-freezing-low-degree-polynomial-coefficients). This property holds modulo all sufficiently large primes $`p`$. Keep

```math
Q_l=a_0^{d-1-l}a_1^l,\quad 0\le l<d,\qquad
L_i(z)=\sum_{l=0}^{d-1}z_l Q_l(c_i).
```

The forms $`L_i`$ use the chosen pair in their own factor. The first $`K`$ forms will have nonzero reductions at our prime. Later ones can coincide, reduce to zero or vanish identically.

Take rational right inverses $`\sigma_b`$ of $`\pi_b`$. Choose an integer $`M>0`$ such that $`M D_0\sigma_b`$ sends coarse integer coordinate vectors to the fine lattice scaled by $`D_n`$, simultaneously for all degrees and factors. Set

```math
q=p^{1+\nu_p(M)},\qquad M'=M/p^{\nu_p(M)}.
```

For $`b\ge d-1`$ take a polynomial $`W_b`$ of degree $`b-d+1`$ with values in $`V_{b,0}`$, using independent uniform coefficients in $`\{0,\ldots,p-1\}`$ in the coarse basis. Use independent draws for every degree and factor, independent of the original observation. Put

```math
W'=\sum_{b\ge d-1}M D_0\sigma_b W_b.
```

Thus $`Q_l W'`$ uses the degree-$`b`$ lattice in every degree and the $`Q_l W'`$ commute pointwise.

For $`z\in(\mathbb Z/q)^d`$ use in each factor the sampled point

```math
g_n\exp\left(q^{-1}\sum_l z_l Q_l W'\right)
\Lambda_n,
```

with $`g_n`$ the usual representative in the reduced logarithm cube. This is well-defined as a function of $`z`$ by lattice divisibility and commutation. Each sampled point retains the conditioned law given $`\mathcal B_n`$. Indeed given the low blocks at every level, the remaining blocks at this finite level are jointly uniform in their cubes, independently across factors. One sees this by projecting successively finer levels to the finite one. At a finer level the unfixed blocks are uniform, and each block at the desired level is the reduction of a uniform block of integer multiple side length, plus a shift depending on earlier blocks. Take conditional expectation limits. The sampled right multiplication also fixes low blocks and acts by triangular translations on the others.

The sampled value of $`f_{i,n}`$ depends only on $`L_i(z)\bmod q`$. For a residue $`r`$ evaluate it at the restriction

```math
R_{c_i}(g_n)
\exp\left(\frac r q\sum_{b\ge d-1}
  u^b M D_0\sigma_b W_b(c_i)\right)
\Lambda'_n,
```

where $`u`$ is the one-variable indeterminate. Denote the resulting number by $`Y_{i,r}`$. Make a random set $`A_i^*`$ by independently including each $`r`$ with probability $`Y_{i,r}`$, using conditional independence across rows and entries. Write $`\Gamma_n`$ for the fraction of $`z`$ missed by all strips $`L_i(z)\in A_i^*`$. We have proved

```math
\mathbb E[\Gamma_n\mid\mathcal B_n]=U_n. \tag{3}
```

Let $`b_i`$ be the proportion of the **image** of $`L_i`$ modulo $`q`$ belonging to $`A_i^*`$, including for a constant form with singleton image. The same argument gives

```math
\mathbb E[b_i\mid\mathcal B_n]
  =\mathbb E[f_{i,n}\mid\mathcal B_n]. \tag{4}
```

## 3. Dispersion on the coarse stage

For each $`i\le K`$ evaluate $`f_{i,0}`$ instead on the projection of the sampled restrictions to the coarse level, giving $`\overline Y_{i,r}`$. The forms are surjective modulo $`q`$ on these rows. In particular

```math
\mathbb E\frac1q\sum_r|Y_{i,r}-\overline Y_{i,r}|
  =\mathbb E|f_{i,n}-f_{i,0}|
```

by the sampled Haar law and the compatibility of restrictions under projection. The Bernoulli sampling changes each table average by at most $`1/\sqrt q`$ in mean absolute error.

After projection the coefficient multiplying the coarse $`W_b`$ in the exponential is $`D_0 M' r/p`$. Therefore $`\overline Y_{i,r}`$ uses only $`r\bmod p`$. Uniformly over the fine stages,

```math
\frac1q\sum_r\overline Y_{i,r}
  -\mathbb E[f_{i,0}\mid\mathcal B_{n_0}]
  \longrightarrow0\quad\text{in } L^1
  \quad\text{as }p\to\infty. \tag{5}
```

Here the representative projected from $`g_n`$ need not itself lie in the reduced coarse cube. We spell out the uniformity for this reason.

Condition on $`\mathcal B_n`$. At two distinct residues modulo $`p`$, reduce the two projected restrictions in the coarse one-variable cubes. Given all earlier degree blocks of the fine representative and the random polynomials, the pair of blocks in degree $`b\ge d-1`$, in coordinates divided by $`D_0`$, has the form

```math
A+\frac{r M'}p Z_b+\alpha,\qquad
A+\frac{r' M'}p Z_b+\alpha'\pmod 1.
```

The variable $`A`$ is uniform on the coarse torus. Indeed the fine cube at that degree maps onto this torus by the integral full-rank matrix of the scaled projection and evaluation at the primitive $`c_i`$. The independent $`Z_b=W_b(c_i)`$ is uniform modulo $`p`$ in the coarse coordinates. Both shifts are determined by the earlier blocks and fixed data. All these claims use the unreduced representative through the triangular multiplication law before reducing at the coarse level.

Since $`M'`$ is a unit modulo $`p`$, the highest-frequency-block argument of [the finite sampling proof](limits.md#3-freezing-low-degree-polynomial-coefficients) shows that every fixed nonconstant character of the pair of unfixed coarse cubes has conditional mean zero for all sufficiently large $`p`$. The bound on $`p`$ for any finite polynomial test is independent of $`n`$. Approximate the fixed $`f_{i,0}`$ by bounded trigonometric polynomials in the unfixed restriction coordinates with bounded measurable coefficients in the coarse ordinary and low data. This is possible in $`L^1`$ by finite product approximation, and the error transfers to either member of the pair by the exact single marginals. The mean over the unfixed coordinates is precisely $`\mathbb E[f_{i,0}\mid\mathcal B_{n_0}]`$. Averaging the second moment with a diagonal cost at most $`1/p`$ proves (5).

## 4. Uniformly positive avoidance

Now choose the prime $`p`$ sufficiently large to have the early projective separation, $`K/p<\delta`$, and the sum over $`i\le K`$ of the errors in (5) and the Bernoulli errors less than $`a\delta/1000`$. It stays fixed as $`n`$ grows. By the choices of $`n_0`$ and (2) we have for large $`n`$

```math
\mathbb E\sum_{i\le K}|b_i-w_i|<a\delta/100.
```

Also for $`T_n=\sum_{K<i\le n} b_i`$, equations (2) and (4) give

```math
\int_E\mathbb E[T_n\mid\mathcal B_n]
  < a^2\delta/500.
```

On $`E`$ the conditional expectation exceeds $`a\delta/20`$ only on a set of measure at most $`a/25`$. Where this conditional expectation is at most $`a\delta/20`$, the probability of $`T_n>\delta`$ is at most $`a/20`$ by conditional Markov, without restricting to $`E`$. Hence on a set in $`E`$ of probability at least $`a/2`$ we have

```math
\sum_{i\le K}|b_i-w_i|\le\delta,\qquad T_n\le\delta.
```

Apply [the prime-power estimate](powers.md#3-a-uniform-rank-bound-at-a-fixed-prime) on this set. Constant rows are inactive since none is early and $`T_n<1`$. If both $`a_0(c_i),a_1(c_i)`$ have a common $`p`$-part $`p^b`$ with at least one nonzero after division modulo $`p`$, the coefficients of $`L_i`$ have common $`p`$-part $`p^{b(d-1)}`$. After dividing it out, their projective direction is still a Vandermonde point over $`\mathbb F_p`$. Hence there are at most $`p+1`$ combined directions and every at most $`d`$ of them are independent.

The combined normalized exponent at a direction is exactly the sum of the $`b_i`$ there by [the effective degrees](powers.md#1-effective-degrees). Its maximum is at most $`1-4\delta`$ since at most one early row contributes to each direction. The sum of exponents divided by $`q`$ is at most $`d-4\delta`$. The sum of the truncated corrections is at most $`K/p+T_n\le 2\delta`$, by charging $`1/p`$ on directions with early rows and using the tail mass on all others. We conclude

```math
\Gamma_n\ge\frac1{d!}
  \left(\frac{\delta}{3(p+1)}\right)^d.
```

Thus $`\int_E\Gamma_n`$ is bounded away from zero. But $`E`$ can be approximated in probability by events $`E_n\in\mathcal B_n`$, since the stages increase to $`\mathcal A`$. By (3) and convergence of $`U_n`$,

```math
\int_E\Gamma_n
  =\int_{E_n}U_n+o(1)\longrightarrow\int_E P=0.
```

This contradiction proves the countable threshold.
