# Excluding the four-circuit

[Overview](README.md) · [Arithmetic windows](windows.md) · [Transport](transport.md) · [Affine discrepancy](discrepancy.md)

Use [Affine rows](latent.md) with the marked law and ordinary window $`K`$ of [Arithmetic windows](windows.md). Assume $`\tau_K>0`$. Include in the countable test list all cylinder indicators we use and their translates. The primes, brackets and gap $`\gamma=10^{-3}`$ are as in [Transport](transport.md#1-statement).

## 1. Choosing four smaller affine spaces

By [the circuit weighting](latent.md#4-rows-seen-by-circuits) restrict $`\rho_n`$ to experiments of mass bounded below by a positive constant on which $`T\ge c\max_{i<j<k}m_i m_j m_k`$ for a fixed $`c>0`$. The [four-space lemma](alignment.md) supplies four aligned affine spaces with common direction $`G`$. Use cardinalities for the $`m_i`$ and $`|G|`$, and uniform probability measure for Fourier computations. By that lemma $`|G|`$ is within fixed factors of each $`m_i`$, and with compatible origins in the four spaces the indicators $`f_i`$ of the $`K`$ points there satisfy

```math
\mathbb E_{x,y,z\in G} f_1(x)f_2(y)f_3(z)f_4(x+y+z)
  \ge \eta>0 \tag{1}
```

for a fixed $`\eta`$. Choose the spaces by a fixed tie rule using the joint addition data.

Order the characters of $`G`$ in decreasing order of $`\max_i|\widehat f_i|`$, with fixed ties. Let $`G_s`$ be the common kernel of the first $`s`$ characters and let $`f_i^{[s]}`$ be the projection to its cosets, using all the characters if needed. Then

```math
[G:G_s]\le2^s,\qquad
\|\widehat{f_i-f_i^{[s]}}\|_\infty\le 2/\sqrt{s}.
```

Indeed projection retains the span of the chosen characters and the sum of squared maxima is at most four. In (1), projecting all four functions loses at most $`2/\sqrt{s}`$ by the Fourier formula for the sum equation and Cauchy–Schwarz on two of the remaining factors.

Pass to a subsequence with limits, for every $`s`$, of the integrals under the restricted measures of $`\sum_i\|f_i^{[s]}\|_2^2`$. These limits are increasing and bounded. Fix a small $`\theta>0`$. Choose $`s`$ large enough that $`2/\sqrt{s}<\eta/2`$ and the remaining increase of these limits is at most $`\theta^2`$. Draw four aligned $`G_s`$-cosets $`P_i`$ uniformly, choosing three independently and using their sum for the fourth. The mean of the product of densities $`\alpha_i=\mathbb E_{P_i} f_i`$ is the projected expression from (1), hence is at least $`\eta/2`$. Retain the event that every $`\alpha_i\ge a=\eta/4`$. This keeps a fraction at least $`\eta/4`$ in each experiment. Denote the resulting measure by $`\omega_n`$, with no renormalization. Now use $`A_i`$ for the $`K`$ points in $`P_i`$. Each $`P_i`$ satisfies (1) of [Transport](transport.md#1-statement) with constants allowed to depend on $`s`$.

For each fixed $`t\ge s`$ we have

```math
\limsup_n\int\sum_i\mathbb E_{P_i}
|f_i^{[t]}-\alpha_i|^2\,d\omega_n
  \le\theta^2. \tag{2}
```

This follows by restoring all cosets and using the difference of squared norms of nested projections. On any $`P_i`$, every Fourier coefficient of $`f_i-f_i^{[t]}`$ is at most $`2^{s+1}/\sqrt t`$ in absolute value, by grouping characters with the same restriction. Fix $`t`$ large enough that this is below $`a^3/4`$, and discard experiments in which any of the four norms in (2), before squaring, exceeds $`a^3/4`$. We continue to call the measure $`\omega_n`$. By choosing $`\theta`$ sufficiently small we have

```math
\liminf_n\omega_n(1)\ge\kappa>0 \tag{3}
```

for a constant $`\kappa`$ independent of $`\theta,s`$. Also (2) still holds for every fixed $`t\ge s`$.

All nonconstant Fourier coefficients of $`f_i`$ restricted to $`P_i`$ now have magnitude at most $`a^3/2`$. For **any fixed point** in one of the four spaces the proportion of choices of two other coordinates completing to a solution with all three other entries in their sets $`A_j`$ is at least $`a^3/2`$. Indeed the triple convolution has constant term at least $`a^3`$, and the sum of the absolute values of the other Fourier terms is at most $`a^3/2`$, using Parseval and Cauchy–Schwarz on two factors. The constants $`a,\kappa`$ are chosen independently of how small a $`\theta`$ we need in (2).

## 2. Marks on the smaller spaces

Write $`|U|_{P_i}`$ for the proportion of a subset of $`P_i`$. For the points in $`A_i`$ use just the label tags and numerator coordinates in (3) of [Arithmetic windows](windows.md#3-choosing-offsets-and-taking-limits). Their empirical measure $`\zeta_i`$ gives mass $`1/|P_i|`$ per point, so $`\zeta_i(1)=\alpha_i`$. Pass to a common weak limit of their joint laws under $`\omega_n`$, possible on the compact space of measures of mass at most one on the countable product of finite coordinate spaces. Use $`\omega`$ for this limiting finite law. By [the empirical pair bound (4)](latent.md#4-rows-seen-by-circuits), (1) of Transport and the raw bound $`\lambda`$ in Arithmetic windows there is a constant $`C_s<\infty`$ such that

```math
\int \zeta_i^{\otimes2}\,d\omega
  \le C_s\,\lambda^{\otimes2}. \tag{4}
```

The estimate holds first on cylinders, then for all nonnegative tests. In particular $`\zeta_i`$ has a density $`g_i`$ with respect to $`\lambda`$ of finite integrated squared $`L^2`$ norm. Indeed on a finite cylinder partition the expected sum of $`\zeta_i(B)^2/\lambda(B)`$ over cells of positive mass is bounded by $`C_s\lambda(1)`$, with zero-mass cells carrying no weight almost surely. Take increasing partitions and use convergence of the $`L^2`$-bounded martingale of step densities, or equivalently nested projections.

For a point of $`K`$ with numerator $`n_0`$ and speed $`v`$ define the digit

```math
\lambda_p=-n_0/(v/p^{\nu_p(v)})\pmod p.
```

Under the raw measure $`\lambda`$, conditional on the label tags, these digits are independent and uniform. This gives two estimates. First

```math
\limsup_{Y\to\infty}\limsup_n
\int\int_{A_i\times A_i}
  \left(\frac1{H_Y}\sum_{p\le Y}
  \mathbf1_{\lambda_p(x)=\lambda_p(y)}\right)^2
\,dx\,dy\,d\omega_n
  \le \tau_K. \tag{5}
```

Here $`dx,dy`$ are uniform measures on $`P_i`$. Indeed at fixed $`Y`$ pass to $`\omega`$ and subtract one **inside** the square. The resulting integral tends to zero with $`Y`$ by (4), since the corresponding raw sum has mean $`H_Y`$ and variance at most $`H_Y`$ under the normalized product measure. Use the triangle inequality for the original square root and $`\omega_n(1)\le\tau_K`$.

Second, for any chosen block or union of blocks $`J_p`$ depending on the label tags at $`p`$, write

```math
e_p=\zeta_i(J_p),\qquad
e_{p,c}=\zeta_i(J_p\cap\{\lambda_p=c\}).
```

For deterministic choices of the tests $`J_p`$ we have the limits

```math
\left[\int p\sum_c |e_{p,c}-e_p/p|^2\,d\omega\right]_Y \to0,
  \qquad
  \left[\int |p e_{p,0}-e_p|^2\,d\omega\right]_Y \to0. \tag{6}
```

In fact the spaces of functions of the tags and a single digit, centered given the tags, are orthogonal across primes in $`L^2(\lambda)`$. By Cauchy–Schwarz, $`p\sum_c |e_{p,c}-e_p/p|^2`$ is bounded by $`\lambda(1)`$ times the squared norm of the projection of $`g_i`$ to that space. Use Bessel and the integrated bound after (4). This proves both claims, since the second uses only the summands at $`c=0`$, multiplied by another $`p`$ canceled in the harmonic weight. Permuting the digit names by a nonzero multiplicative constant in the first test is harmless. As before, every fixed finite average in (6) is the limit of the same test under $`\omega_n`$. We can use these conclusions for finitely many choices of block indices or their upper tails simultaneously, including subsequent selections among the choices.

## 3. A large valuation level

Choose constants

```math
\delta=a^3/16,\qquad \xi=\min(\delta,a\gamma)/100,
  \qquad u=\delta/4.
```

Use the partitions of [Arithmetic windows §1](windows.md#1-ordinary-records-and-a-choice-of-prime) for a fixed large block parameter $`j`$. At each boundary let $`d_i`$ be the fraction of $`P_i`$ made up of points of $`A_i`$ below this boundary, and put $`d=\max_i d_i`$.

For fixed $`j`$ the $`\omega_n`$-mass on which any boundary has $`\xi\le d\le\delta`$ tends to zero in the successive upper limits $`n\to\infty`$, $`p\to\infty`$. To see this, consider a maximizing role. By §1, solutions of the sum equation in the four $`A_i`$ with the entry in that role below the boundary number at least $`(a^3/2)d\,|G_s|^3`$. For each other role the number with that role also below the boundary is at most $`d^2|G_s|^3`$, by specifying these two positions and any third. Thus at least $`(a^3/4)\xi|G_s|^3`$ have exactly one entry below.

These are actual four-circuits, because the four rows have independent first three cosets modulo the anchor span with the fourth their sum. The integral under $`\omega_n`$ of their count divided by $`|G_s|^3`$ is at most a constant depending on $`s,c,\eta`$ times the original four-circuit intensity of this violation. Indeed the outer weight is $`T`$ and $`T/|G_s|^3`$ is bounded by such a constant. Restore the unrestricted positions in the rows, then strip off the anchors as in [the calculation of the four-circuit intensity](latent.md#4-rows-seen-by-circuits). By the deterministic cuts of Arithmetic windows, the resulting intensity tends to zero, even summed over the finitely many boundaries. This proves the assertion.

Now take $`j`$ so large that the upper limiting $`\omega_n`$-mass where any **small** block contains a proportion at least $`\delta/2`$ in any one of the four roles is less than $`\kappa/8`$, uniformly in the choice of fixed $`p`$ before taking the limit in $`n`$. Indeed for each role the raw mass of each such block is at most $`2R/j`$, so the maximum limiting empirical mass among these blocks is at most $`\sqrt{2R/j}\,\|g_i\|_2`$ by §2. Use (4), Markov's inequality and the closed inequality for the finitely many coordinates at fixed $`p`$.

Except on these exceptional sets, increase the boundary through the blocks starting at the empty lower segment. Eventually $`d\ge a`$. At the first crossing of $`\delta`$, the preceding $`d`$ is below $`\xi`$, and one role has gained more than $`\delta-\xi`$ in this block. It must be a large singleton level $`e`$. Choose one such role and level using fixed ties. Thus in that role the fractions of $`P_i`$ made up of points of $`A_i`$ below, at and above $`e`$, written as $`\ell,\beta,\beta'`$, satisfy

```math
\ell<\xi,\qquad \beta>\delta-\xi,\qquad
\ell+\beta+\beta'=\alpha_i. \tag{7}
```

All choices are among the fixed finite lists at this $`j`$. Omit from our prime family the finite-reciprocal-sum exceptions of (1) of Arithmetic windows for these indices. All previous prime averages work on this family.

## 4. The contradiction

For each prime and experiment with a role chosen in §3, work in that $`P_i`$. Let $`D_{p,c}`$ be the sets (2) of [Transport](transport.md#1-statement) and $`E_{p,c}`$ the parts exactly at level $`e`$. For any unchosen role put all these sets empty. At level $`e`$ the digit specifying $`c`$ is $`\lambda_p`$ permuted by a nonzero multiplier common to the level. Above $`e`$ the same set with digit zero is included in every $`D_{p,c}`$. Thus the disjoint $`E_{p,c}`$ satisfy the digit implication in [Affine discrepancy](discrepancy.md#1-transferring-an-l2-bound).

In the chosen role, by (6) and Chebyshev, outside errors tending to zero,

```math
\big|p|E_{p,c}|_{P_i}-\beta\big|\le\xi,\qquad
\big|p|D_{p,c}\setminus E_{p,c}|_{P_i}-\beta'\big|\le\xi. \tag{8}
```

Here error mass uses $`\omega_n`$, a uniform $`c\bmod p`$, and the bracket average over $`p`$, first taking upper limits in $`n`$ at fixed $`Y`$, then $`Y\to\infty`$. Indeed the first term in (6) is exactly the averaged mean square for the first inequality, and the second term applies to the upper tail.

Choose the affine $`L_{p,c}`$ of [Transport (3)](transport.md#1-statement), using a sufficiently small tolerance there. On a further subsequence, the upper limiting error mass of

```math
p|D_{p,c}\triangle(A_i\cap L_{p,c})|_{P_i}>\xi
```

is at most $`\kappa/8`$ by Markov. We can sum over the fixed number of choices. The additional random choice of cosets in §1 is allowed because all the transport bounds hold for arbitrary choices of $`P_i`$ obeying the size bounds, by maxima and marginal domination. Take empty $`L_{p,c}`$ on unchosen roles.

Whenever these tests succeed, $`U_{p,c}=E_{p,c}\cap L_{p,c}`$ has $`p|U_{p,c}|_{P_i}\ge\delta-3\xi\ge u`$ by (7)–(8). Also

```math
\big|p|A_i\cap L_{p,c}|_{P_i}-\alpha_i\big|
  \le4\xi\le a\gamma/4.
```

Thus (2) of [Affine discrepancy](discrepancy.md#2-the-discrepancy-on-one-affine-space) holds. By (3), §3 and the error bounds, the successive lower limits of

```math
\int\sum_{i=1}^4\left[
  \frac{\#\{\text{good }c\text{ in role }i\}}p
\right]_Y d\omega_n
```

are at least $`\kappa/2`$.

At each fixed $`Y`$ take $`t=t(Y)\ge s`$ so large that $`2^{s+1}/\sqrt t\le a\gamma u/(8Y)`$. Apply (3) of Affine discrepancy on $`P_i`$ with $`F=f_i^{[t]}`$ restricted there, using the coefficient bound in §1. Sum over roles and integrate. By Cauchy–Schwarz and (2), then (1) of Affine discrepancy and (5) here, taking the successive limits gives

```math
\frac{a\gamma u^2\kappa}{16}
  \le \theta\,\sqrt{4\tau_K}.
```

The constants on the left are independent of $`\theta`$. Choosing $`\theta`$ sufficiently small contradicts this inequality. Thus $`\tau_K>0`$ was impossible.
