# The action on sparse centers

[Main results and proof index](README.md)

We construct a measure space for the sparse counts and prove a weak convergence statement for the adjoint of [the critical prime product](cutoff.md). We use no bound on the size of a group of labels with shared centers.

## 1. Counting measure on centers

Use the [hypotheses and clocks](../clock-cells/README.md#1-counts) and, in this chapter, only numerator tests by divisibility or finite Boolean combinations of divisibility. All moduli tested are fixed before taking the limit in $`N`$. We may specify any countable family of the indicated tests, including label or label-dependent interval restrictions. Include at least all the centered windows of positive integral radius at every positive rational clock.

At finite $`N`$ use

```math
d\nu_N=N^{-1}dy\,da,\qquad y\in\mathbb R,\quad a\in\mathbb A_f,
```

where $`da`$ is additive Haar measure on the finite adeles, giving volume one to $`\widehat{\mathbb Z}`$. At clock $`j>0`$ rational, speed $`v`$ is eligible if $`n=jva\in\widehat{\mathbb Z}`$. Test divisibility on this $`n`$, and apply the required interval test to $`jvy`$, using the least eligible speed within $`W`$. Equalities of tests throughout the chapter may ignore null sets.

For every cell the mass equals its mean count. To verify this take a positive integer $`M`$ such that $`Mjv`$ is integral for the clocks at hand. Every eligible center has $`a\bmod M\widehat{\mathbb Z}`$ represented by a rational $`c`$ modulo $`M\mathbb Z`$, since $`\mathbb Q/M\mathbb Z\to\mathbb A_f/M\widehat{\mathbb Z}`$ is bijective by the Chinese remainder theorem. Enlarge $`M`$ so that $`Mjv`$ is divisible by all tested moduli. The tests on the entire coset then use the ordinary integers $`jvc`$ and the coset has mass $`1/M`$ under $`da`$. The integral in $`y`$ divided by $`N`$ is the length contribution of this center under the substitution $`y=N(t-c)`$, using every lift of $`c`$ when integrating over one period. There are finitely many cosets under consideration and $`M`$ may be taken to divide $`N!`$ eventually.

Use convergent subsequences and the [limiting measure on patterns](../clock-cells/mark.md#4-the-covariance-kernel), denoted by $`\nu`$ on a space $`\mathcal X`$. Close the countable family under the four operations

```math
(y,a)\mapsto (qy,qa),\quad
(y,a)\mapsto (y,qa),\quad
(y,a)\mapsto(qy,a),\quad
(y,a)\mapsto (ry,a)
```

for positive rational $`q`$ and $`r`$ in any required countable dense subgroup of the positive reals containing these rationals. These are changes of clock and rescalings of intervals. Hence they also act on $`\mathcal X`$ by permutations of the tests, preserving the nonzero pattern space, with the same constant changes of measure as at finite $`N`$. Write $`U_q,D_u`$ for the unitaries on $`\mathcal H=L^2(\mathcal X,\nu)`$ given by

```math
U_q f(y,a)=f(qy,qa),\qquad
D_u f(y,a)=e^{u/2}f(e^u y,a).
```

Here and below the finite coordinates in function arguments describe the operations on patterns. The real group extends strongly continuously to all $`u`$. Indeed on each test the symmetric difference costs at most the sum of the changes of the individual intervals divided by $`N`$, tending uniformly to zero with $`u`$. This follows by dropping the election and using

```math
x=jvy,\qquad n=jva,\qquad
d\nu_N=N^{-1}dx\,dn \tag{1}
```

by the product formula. The bound extends to cells by finite addition and these span a dense subspace. The bound $`\|D_u f\|_\infty\le e^{u/2}\|f\|_\infty`$ persists by approximation in $`u`$, as does commutation with $`U_q`$.

## 2. The random multiplier

Fix $`P`$ and $`B,H,\lambda=c/\sqrt H`$ as in [the product estimate](cutoff.md). Take $`Q`$ to be a random squarefree product of $`p\le B`$ in $`P`$, including each prime independently with probability $`\lambda/(p+\lambda)`$. Define

```math
L_B(n)=\prod_{\substack{p\in P\\p\le B}}
  \frac{1+\lambda 1_{\{p\mid n\}}}{1+\lambda/p},
  \qquad n\in\widehat{\mathbb Z}.
```

The change $`n\mapsto Qn`$ on integral Haar, averaged in $`Q`$, gives density $`L_B`$ by the Chinese remainder theorem. Its second moment is at most $`\exp(\lambda^2 H)=e^{c^2}`$. Also $`L_B`$ tends weakly to one in $`L^2`$. Indeed integration against any fixed cylinder leaves only finitely many factors, all tending uniformly to one.

We record how to use this with tests depending on $`N`$. Let $`I_N`$ be a collection of at most $`N`$ labels, and let $`0\le F_{v,N}(x,n)\le1`$ be supported on a fixed bounded interval in $`x`$. Use a subsequence on which $`N^{-1}\sum_{v\in I_N}\int F_{v,N}(x,n)\,dx`$ has a weak $`L^2(dn)`$ limit. Then

```math
\lim_{B\to\infty}\lim_{N\to\infty}\frac1N
\sum_{v\in I_N}\int\mathbb E_Q
\big[F_{v,N}(x,Qn)-F_{v,N}(x,n)\big]\,dx\,dn=0. \tag{2}
```

The inner limit pairs the weak limit with $`L_B-1`$. Make the extractions for all the countably many tests below. In particular they use no advance choice of $`P`$. For $`F`$ monotone in the divisibilities of $`n`$ the same conclusion holds with absolute values inside because the differences have fixed sign.

At a fixed clock $`j`$, let $`E`$ be the cell that some winner has absolute error at most $`K`$, for a positive integer $`K`$. It is preserved in the forward direction by $`a\mapsto Qa`$ with $`y`$ unchanged, because a former eligible speed stays eligible and the new winner can only be smaller. The measure in $`E`$ on which this winner changes, averaged over $`Q`$, tends to zero as $`B\to\infty`$. At finite $`N`$ use (1) on the old winner $`v`$ and apply (2) with $`|x|\le K`$ and the indicator that $`v`$ wins at $`n`$. This indicator is decreasing in divisibilities. These comparisons can always be made by bounds before passage to the limit, without recording equality of labels in the limiting pattern.

On $`E`$ every other fixed test also changes on a set of vanishing averaged measure. To see this, first consider the centered window $`E'`$ of radius $`K'`$ containing the test at its own clock $`j'`$. It can only be gained. Use the old anchor coordinates $`(x,n)`$ of (1) from $`E`$, drop the old election at this anchor, and bound the gain by (2) applied to

```math
|x|\le K,\qquad
\exists w\in W:\
  \frac{j'w}{jv}n\in\widehat{\mathbb Z},\qquad
  \left|\frac{j'w}{jv}x\right|\le K'.
```

The indicator is increasing. Inside the old $`E'`$ a change of its winner costs $`o(1)`$ as above. Otherwise the old and new numerators at that clock differ by the multiplier $`Q`$, which avoids the fixed prime divisors of the tested moduli with probability tending to one. This proves the assertion by passage to the pattern measures. It extends to each finite combination of tests.

## 3. Bounded functions

For every bounded $`h\in\mathcal H`$ and every such $`E`$ we claim

```math
\int_E \mathbb E_Q |h(y,Qa)-h(y,a)|\,d\nu\to0. \tag{3}
```

First note for any bounded simple test $`g`$ on the cells,

```math
\int_E\mathbb E_Q |g(y,Qa)|\,d\nu
  \le (2K)^{1/2} e^{c^2/2}\|1_E g\|_2
  +\epsilon_B\|g\|_\infty,\qquad
\epsilon_B\to0. \tag{4}
```

Indeed remove changes of the anchor winner. With the same winner $`v`$, use (1) and change $`n`$ to $`Qn`$, dropping the old winner test but keeping the new one. By Cauchy–Schwarz the cost is at most the product of the new $`L^2`$ norm on $`E`$ and the square root of

```math
N^{-1}\sum_{v\in W} 2K\int L_B(n)^2\,dn.
```

This proves (4), with the same error bound for all $`g`$. At fixed $`B`$ the dilation operators used on the left are bounded on $`L^2`$, so (4) extends by bounded approximation. Apply this estimate to differences between $`h`$ and cell approximants with the same uniform bound. The simple tests satisfy (3) by §2, proving (3) for $`h`$.

We may tensor with other measure spaces on which these finite-coordinate multiplications act trivially. In that case (3) holds with the integral over $`E`$ times any region of finite auxiliary measure, by dominated convergence.

In particular, on $`\mathcal H`$ tensored with the logarithmic marker variable, use the representation and simultaneous real shifts

```math
\mathcal R_q f(y,a,s)=f(qy,qa,s+\log q),\qquad
\mathcal D_u f(y,a,s)= e^{u/2}f(e^u y,a,s+u).
```

Here $`s=\log |z|`$. Apply [the cutoff estimate](cutoff.md#2-applying-the-maximum-estimate) using $`\mathcal R_{1/q}`$ and $`\mathcal D_{-u}`$. The product operator and adjoint become

```math
\begin{aligned}
  A_B&=\prod_{\substack{p\in P\\p\le B}}
    \frac{1+\lambda V_p}{1+\lambda/p},
    \qquad V_p f(y,a,s)=f(y,a/p,s),\\
  A_B^* f(y,a,s)&=\mathbb E_Q f(y,Qa,s).
\end{aligned}
```

Indeed $`\mathcal R_{1/p}\mathcal D_{\log p}=\sqrt p\, V_p`$ and $`V_p^* f(y,a,s)=p^{-1}f(y,pa,s)`$. If $`\mathcal R`$ includes a fixed unit character, cancel it by the inverse twist. The Haar estimate is unchanged by rotating the spectral coordinates.

Consequently if $`h`$ is bounded and the spectral measure for $`\mathcal R`$ has density in $`L^{1+\epsilon}`$ for some $`\epsilon>0`$, each real smoothing $`h_w`$ of [the cutoff lemma](cutoff.md#2-applying-the-maximum-estimate) satisfies

```math
A_B^* h_w\to h_w,\qquad A_B h_w\to h_w \tag{5}
```

strongly along the indicated sequence. In fact the smoothing is still bounded. Formula (3) gives weak convergence of $`A_B^*h_w`$ on a dense set of tests because the centered clock windows cover $`\mathcal X`$. The norm bound and normality give (5).
