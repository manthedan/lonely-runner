# All finite orders of Poisson correlations

[Main results](README.md)

Fix an integer $`r\ge2`$ and use $`0<x_1<x_2<\cdots`$. Generalize the [pair problem](algorithm.md) by asking, in addition to $`x_n/n\to1`$, that for every $`2\le d\le r`$ and all bounded intervals $`I_j`$,

```math
\frac1n\sum_{\substack{1\le i_1,\ldots,i_d\le n\\\text{all distinct}}}
\prod_{j=2}^d \mathbf1_{x_{i_j}-x_{i_1}\in I_j}
  \longrightarrow \prod_{j=2}^d |I_j|.
```

Let $`G_r`$ be the corresponding infimum of limsup gaps. Thus $`G_2=\nu`$. For context, [the finite-order note at Solved conjectures](https://itsdavis.com/solved-conjectures/results/poisson-correlations-bounded-gaps/finite-order/) studies the growth of $`G_r`$ with $`r`$, by sliding a test interval and correcting the law of counts in overlapping windows.

**Theorem.** $`G_r`$ is computable uniformly in $`r`$. It is attained by a computable sequence of positive rationals. One can approximate it arbitrarily well with bounded numbers of points per unit interval. The local bound may depend on the requested accuracy.

We prove this by extending the pair algorithm. Two difficulties are retaining high moments under truncation and forcing points at joins without disturbing any of the lower moments.

## 1. A supply of marks

For an integer $`c\ge0`$ write $`(c)_j=c(c-1)\cdots(c-j+1)`$ and $`(c)_0=1`$. We need a finite positive integer random variable $`C`$ with

```math
\mathbb E(C)_j=\lambda^j\qquad (0\le j\le r),\qquad \lambda=r+1.
```

Take the least odd $`s\ge\max(3,r)`$ and put

```math
p(z)=\sum_{j=0}^s\frac{(z-1)^j}{j!},\qquad
P(z)=p(z)^\lambda-p(0)^\lambda(1-z)^{r+1}.
```

The coefficient of $`z^i`$ in $`p`$ is the alternating exponential sum up to degree $`s-i`$ at $`-1`$, divided by $`i!`$, hence nonnegative. Also $`p'(0)\ge p(0)>0`$. For $`0\le i\le\lambda`$ the coefficient in $`p^\lambda`$ is at least $`\binom{\lambda}{i}p(0)^\lambda`$, using just constant and linear terms. Thus $`P`$ is a probability generating polynomial with $`P(0)=0`$. Its derivatives at one through order $`r`$ agree with those of $`\exp(\lambda(z-1))`$.

Assign $`C`$ marks independently and uniformly among $`b`$ sites with replacement. The joint factorial moments of the counts through total order $`r`$ are those of independent Poisson variables of mean $`\lambda/b`$, by assigning the requested distinct marks.

## 2. A finite test and its tolerance

Take integers $`q\ge\lambda`$, and put

```math
L=q^2,\quad m=2L,\quad \mu=1/q,\quad \eta=1/(4m).
```

For a random word $`W\in\mathbb Z_{\ge0}^m`$, use

```math
F_W(z)=\mathbb E\prod_i (1+z_i)^{W_i}
```

as a formal polynomial through total degree $`r`$. In all operations discard terms of higher degree. Its coefficients encode the joint factorial moments divided by the corresponding multi-index factorials. Write

```math
E_a(z)=\sum_{j=0}^r\frac{(a\sum_i z_i)^j}{j!}.
```

This is the target $`F`$ for independent Poisson counts of mean $`a`$. For independent sums the polynomials multiply.

Compute a rational $`\epsilon\in(0,1)`$ such that if each **raw** moment of $`W`$ of total degree $`1,\ldots,r`$ differs from the corresponding independent Poisson moment at $`\mu`$ by at most $`\epsilon`$, then

```math
H(y)=\left.\frac{E_{\mu+\eta}(z)}{F_W(z)}
\right|_{z_i=y_i-1} \tag{1}
```

has all coefficients nonnegative. Perform the substitution **after** the truncated division. Indeed at the exact moments the quotient is $`E_\eta`$ and the coefficient of $`y^\alpha`$ for $`|\alpha|\le r`$ is

```math
\frac{\eta^{|\alpha|}}{\alpha!}
\sum_{j=0}^{r-|\alpha|}\frac{(-m\eta)^j}{j!}>0.
```

All coefficients in (1) are explicit polynomials in the raw moments with rational coefficients, using $`1/F_W=\sum_{j=0}^r(1-F_W)^j`$. One may repeatedly halve $`\epsilon`$, starting at $`1/2`$, until rational interval evaluation on the moment box gives strictly positive lower endpoints throughout. This terminates by continuity of finite arithmetic. Since $`H(\mathbf1)=1`$, (1) gives a law on words of total count at most $`r`$. Adding an independent draw from this law produces $`F=E_{\mu+\eta}`$ exactly and preserves the absence of empty runs.

Let $`A`$ be one plus the largest moment of a Poisson variable of mean $`\mu`$ through degree $`r`$. Choose an integer

```math
T\ge\max(s\lambda,\ 10m A(A+2^r)/\epsilon).
```

All these parameters are effective. For $`1\le k\le2\lambda q`$ test by rational linear programming whether some law on $`\{0,\ldots,T\}^m`$ avoids $`k`$ consecutive zeros and satisfies the raw moment tolerances just specified. The last $`k`$ is feasible by using independent blocks of $`\lambda q`$ sites with marks from Section 1, restricting to the first $`m`$ sites. Every $`2\lambda q`$-window contains a whole block. Let $`k_q`$ be the least feasible $`k`$. We claim

```math
\frac{k_q-1}q\le G_r\le(k_q+1)(\mu+\eta+\lambda/L). \tag{2}
```

For fixed $`r`$ the width is $`O_r(1/q)`$ with the explicit bound obtained by replacing $`k_q`$ in the width by $`2\lambda q`$.

## 3. From a sequence to the test

If an admissible sequence has limsup gap below $`k/q`$, use $`m`$ consecutive bins of width $`\mu`$ with origin uniform on $`[A_0,x_n-m\mu]`$ as in [Section 1 of the pair proof](algorithm.md#1-a-real-sequence-supplies-a-finite-law). Fix $`A_0`$ far enough out that no $`k`$ bins can be empty in succession.

For a joint factorial moment of order $`d`$ assign the $`d`$ distinct ordered points to their required bins. Before truncating the origin interval, the weight of the tuple is the common length of the $`d`$ translated origin intervals. It is a continuous, compactly supported function of the $`d-1`$ differences from the first point and has integral $`\mu^d`$, by integrating first the position of the anchor in its bin and then all other positions. The correlation hypotheses give convergence on this test by rectangle approximation. For $`d=1`$ use the point density. Cutting off the left end loses a bounded amount. At the right end the number of tuples touching a fixed-length terminal strip and having all differences bounded by $`m\mu`$ is at most

```math
\delta n(2m\mu)^{d-1}+o(n)
```

for every fixed $`\delta\in(0,1)`$, by subtracting the counts in the prefix of $`\lfloor(1-\delta)n\rfloor`$ points. Thus the loss is $`o(n)`$. This proves convergence of all the factorial moments and hence all the raw ones.

Take $`n`$ so large that the raw errors are below $`\epsilon/4`$. For a word $`w`$ with maximum $`R>T`$ replace its entries by $`\lceil Tw_i/R\rceil`$ and multiply its mass by $`(R/T)^r`$. Zeros are preserved. For a raw monomial of degree $`1\le d\le r`$ the increment per unit original mass is nonnegative. If $`d<r`$ the new weighted value is at most $`R^r/T`$. For $`d=r`$ the increment is at most

```math
R^r\big((1+1/T)^r-1\big)\le 2^r R^r/T
```

by rounding the scaled factors. Since $`\mathbb E R^r\le m A`$, the excess mass is at most $`m A/T^r`$, and after renormalization each moment changes by at most

```math
2^r m A/T+m A^2/T^r<\epsilon/2.
```

Here every original mixed moment is at most $`A`$ by weighted AM–GM, since $`w^\alpha\le\sum_i(\alpha_i/d)w_i^d`$ for $`d=|\alpha|\ge1`$. Thus the test succeeds. Apply this at $`k=k_q-1`$ if $`k_q>1`$ to get the lower bound in (2). Otherwise it is automatic.

## 4. From the test to a sequence

Take a feasible law at $`k_q`$ and correct its moments by (1). Preassign fresh independent draws from the corrected law to all possible piece starts, independently of all marks. Use the prefix of the draw at each actual start. Use the [joining procedure](algorithm.md#3-joining-the-words) with independent blocks of $`L`$ sites and the marks of Section 1. Cut before every marked site and at zero. Conditional on all the mark counts including multiplicities, the fresh corrected words in the pieces have the same joint factorial moments on any finite set of sites through total order $`r`$ as independent Poisson counts of mean $`\mu+\eta`$, since every piece has length at most $`m`$. These conditional moments are independent of the marks. On adding in the marks, the final factorial moments are therefore the independent Poisson moments at

```math
\rho=\mu+\eta+\lambda/L,
```

by expanding each falling factorial of a sum. Each $`k_q`$-window contains a point and all site counts are bounded by $`T+r+s\lambda`$.

Give sites width $`\rho`$ and jitter all points independently and uniformly within sites. For any $`d\le r`$ the expected measure of ordered distinct $`d`$-tuples on the half-line has density one. Indeed on a given product of $`d`$ sites with repetitions allowed the expected count is $`\rho^d`$, canceling the joint uniform density. Thus the expected count anchored at a site far from the origin and tested on the prescribed differences is $`\rho\prod_{j=2}^d |I_j|`$. The same finite-range strong law as in the pair proof applies, grouping anchor sites in residue classes of a large multiple of $`L`$. Boundary effects are bounded for each fixed test since local counts are bounded. This proves the required limits almost surely and all gaps are strictly smaller than the upper endpoint of (2).

## 5. Effective attainment

The [tile argument for pairs](algorithm.md#4-attaining-the-infimum) works verbatim with the following specifications. Use one effective enumeration of all rational open box tests through order $`r`$, retaining the point density test at every stage. Use $`q=j`$ for $`j\ge\lambda`$. Require every tile's internal gaps to be strictly below the rational upper endpoint of (2). Use the same tests of internal count per length, allowing error strictly below $`1/j`$. Use closed edge strips long enough for the first $`j`$ tests. Impose a strict inequality in the edge budget and replace the two squares there by $`2^{r-1}`$ times the two $`r`$th powers, and replace $`M_{j+1}^2`$ in the prefix budget by $`M_{j+1}^r`$. Indeed for $`2\le d\le r`$ the number of $`d`$-tuples meeting a given join is at most $`(a+b)^d\le 2^{r-1}(a^r+b^r)`$ for integer facing counts $`a,b`$. Each tuple tested on anchor differences of magnitude at most $`R`$ lies in an interval of length at most $`2R`$. Accordingly take edge widths twice the maximum absolute endpoint and tile lengths larger than these widths. The same estimates prove convergence on every prefix. A final squeeze yields all interval tests.

Such tiles can always be found by enumerating finite lists of increasing positive rationals, with first point $`1/j`$ and tile length equal to the final point plus $`1/j`$. Indeed use a long prefix of a realization from Section 4, translated to the specified first point. Almost surely all differences of distinct points avoid all rational endpoints. A sufficiently small perturbation preserves all test counts and strict inequalities and cannot increase the closed edge-strip counts. Hence a rational choice exists. The multiplicities use only one tile of lookahead. This gives a computable rational sequence attaining $`G_r`$.
