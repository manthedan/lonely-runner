# Packing rational matrices with square evaluations

[Main results and proof index](README.md)

## 1. Estimate

Let $`r\ge1`$, $`k\ge r+2`$ be fixed integers and take $`\alpha,C,\epsilon>0`$. For each $`N`$ take a list of at most $`N^{\alpha+o(1)}`$ labels supplying positive integer squares $`h\le N^C`$, with at most $`N^{o(1)}`$ labels per square. Repeated choices from the list are allowed.

Consider $`K`$-tuples admitting rational rows $`v_i`$ of length $`r`$ and a single rational column $`b`$ such that

* every $`r`$ rows are independent, and $`v_i b=h_i`$ for every $`i`$,
* all row entries have numerator and denominator of magnitude $`\le N^C`$,
* on every $`k`$ rows, the vector of $`r`$-minors, put in primitive integral form, has largest absolute entry $`\le N^{2\alpha-\epsilon}`$.

For some sufficiently large fixed $`K`$ and some $`\epsilon'>0`$, there are at most

```math
N^{K\alpha-\epsilon'} \tag{1}
```

such ordered tuples. All rows may depend on the whole tuple.

For example the last test holds, with a slightly smaller $`\epsilon`$, if on every $`k`$ rows there are $`k-r`$ independent integral dependencies whose sup norms have product $`\le N^{2\alpha-\epsilon}`$. Indeed their maximal minors are proportional, up to complementary indexing and sign, to the row minors by orthogonality. This can also be seen by choosing $`r`$ rows as basis and expanding both sets of minors in these coordinates. The primitive integral minors divide out an integer scalar from the complementary minors of the dependencies.

We give the proof, including the case that the possible rows left by the congruences lie in a lower-dimensional space.

## 2. The places to record

Make the first $`r`$ rows the standard basis by a rational change of basis. This preserves the test on primitive minors, fixes $`b`$ from the first $`r`$ squares and leaves all heights polynomial with exponent bounded in terms of $`r,C`$. Work on the remaining indices $`I`$. For $`|J|=r`$ and a place $`w`$ of $`\mathbb Q`$ write

```math
D_w(J)=\log_N|\det(v_j)_{j\in J}|_w,
```

where at $`p`$ the absolute value is $`p^{-\nu_p}`$. Then

```math
\sum_w\max_{J\subset R,\ |J|=r}D_w(J)
  \le 2\alpha-\epsilon,\qquad |R|=k, \tag{2}
```

by the product formula. We have $`\sum_w |D_w(J)|\le C_1`$ for an absolute constant here and below meaning one depending on $`r,k,C,\alpha`$. Put $`v_i=u_i/d_i`$ with $`u_i`$ integral, $`d_i>0`$ integral and joint gcd one. Also write

```math
t_{ip}=\log_N(p^{\nu_p(d_i)}),\qquad
s_p(J)=\log_N(p^{\nu_p(\det(u_j)_{j\in J})}).
```

Thus $`D_p(J)=\sum_{i\in J} t_{ip}-s_p(J)`$, with the sums over primes of $`t_{ip}`$ and $`s_p(J)`$ bounded by $`C_1`$ on increasing that constant.

Given any fixed $`\zeta>0`$ we select a bounded number of rows. Record them in full. Let $`F`$ consist of infinity, primes in the denominators of the selected rows and primes in any nonzero maximal minor of their integral numerators. Put

```math
q_i=\prod_{p\notin F}p^{\nu_p(d_i)},\qquad
Q_i=\log_N q_i.
```

We claim that for uniform $`k`$-subsets $`R`$ of $`I`$ the choice can ensure

```math
\mathbb E_R\sum_{p\notin F}\left(
  \sum_{i\in R}t_{ip}-\max_{J\subset R,\ |J|=r}D_p(J)
\right)\le\zeta. \tag{3}
```

All terms are nonnegative. The selection size depends on $`\zeta`$ but is independent of $`K,N`$, once $`K`$ is sufficiently large.

To prove (3), take $`m`$ independent uniform $`r`$-subsets of $`I`$, selecting all their rows. Write $`\theta_p`$ for the probability a uniform single row has $`p\mid d_i`$, and $`\phi_p(t)=\Pr_J(s_p(J)\ge t)`$ at $`t>0`$, where $`J`$ is a uniform $`r`$-subset. For $`p\notin F`$, each of these denominators and determinant tests failed throughout the selections. In particular its probability of omission from $`F`$ is at most

```math
(1-\theta_p)^m,\qquad(1-\phi_p(t))^m
```

separately for any $`t>0`$.

For a fixed $`R,p`$, the loss inside (3) is at most

```math
\min_{J\subset R,\ |J|=r}s_p(J)
  +\sum_{i\in R} t_{ip}\,1_{B_i},
```

where $`B_i`$ means that among the other $`k-1`$ rows either some denominator is divisible by $`p`$ or the integral numerators fail to span the full space modulo $`p`$. Indeed when $`t_{ip}>0`$ outside $`B_i`$, the vector $`u_i`$ is nonzero modulo $`p`$ and can be completed by $`r-1`$ other rows with unit determinant there. Then the loss vanishes. Otherwise take a minor minimizing $`s_p`$.

Conditional on one row, the chance of $`B_i`$ is bounded by $`O_k(\theta_p+\phi_p(\log_N p))`$ by testing any fixed $`r`$ of the other positions and using uniform sampling without replacement. Since $`x(1-x)^m\le1/m`$ on $`[0,1]`$, the expected sum of the second terms outside $`F`$ is $`O_k(C_1/m)`$.

For the first term,

```math
\Pr_R(s_p(J)\ge t\text{ for every }J\subset R,\ |J|=r)
  \le O_k(1)\phi_p(t)^{k/r}.
```

Indeed count ordered distinct tuples. Every projection onto $`r`$ positions lies in a set of size $`\le |I|^r\phi_p(t)`$. The logarithm of the number of tuples is at most the sum of the logarithms of these projection bounds divided by $`\binom{k-1}{r-1}`$. This follows from the chain rule for entropy on the uniform tuple law, since in each projection one conditions on fewer earlier positions. Divide by the number of ordered distinct tuples. Thus after multiplication by the omission probability, integration over $`t`$ and summation in $`p`$, the cost is $`O_k(C_1 m^{-(k-r)/r})`$ using $`\sup_{[0,1]}x^a(1-x)^m=O_a(m^{-a})`$ for $`a>0`$. This proves (3) for some selection.

## 3. Comparing with fixed rows

Write $`D_F(J)=\sum_{w\in F}D_w(J)`$. Partition the unselected rows by boundedly many intervals of length at most $`\gamma`$ in $`Q_i`$, where $`\gamma>0`$ is fixed small compared to $`\epsilon`$ and $`k`$. Retain the largest part $`I'`$, with

```math
Q_i\in[Q,Q+\gamma].
```

Take $`\zeta`$ sufficiently small after fixing this partition and then take $`K`$ large. The probability of $`R\subset I'`$ is bounded below by a constant depending only on the partition and $`k`$.

By (2), (3) and averaging over the $`r`$-subsets in $`R`$,

```math
H=\mathbb E_{J\subset I',\ |J|=r} D_F(J)
  \le 2\alpha-\epsilon-kQ+\epsilon/10. \tag{4}
```

Now record a large fixed number $`m'`$ of additional rows from $`I'`$ as anchors, at positions $`A`$. They can be chosen so that, writing

```math
H_A=\mathbb E_{B\subset A,\ |B|=r}D_F(B),\qquad
H_i=\mathbb E_{B'\subset A,\ |B'|=r-1}D_F(B'\cup\{i\})
  \quad(i\in I'\setminus A),
```

we have

```math
|H_A-H|+\left|\mathbb E_{i\in I'\setminus A} H_i-H\right|
  \le \epsilon/(100r). \tag{5}
```

Indeed both averages for a random selection of anchors have mean $`H`$ by symmetry, with variances $`O_{r,C_1}(1/m'+1/(|I'|-m'))`$. Each second moment uses two bounded tests which involve disjoint positions except with the indicated probability. In that case their arguments are a uniform pair of disjoint tuples, differing from independent sampling in total variation by $`O_r(1/|I'|)`$.

For each remaining $`i\in I'\setminus A`$ specify $`q_i`$, and give the following additional data. For every $`(r-1)`$-tuple from $`A`$ and the remaining slot $`i`$ specify all valuations of its determinant in $`F`$ and a dyadic range of the absolute real determinant. This additional data has $`N^{o(1)}`$ choices. Indeed all the selected rows are known, giving a polynomial-size integer supporting the primes in $`F`$. It has $`O(\log N/\log\log N)`$ prime divisors by the factorial bound. Each valuation list has total absolute sum $`O(\log N)`$, so weak compositions and signs suffice. The number of lists is fixed.

## 4. Volume on the actual span

For this data consider rational row vectors $`u`$ with $`q_i u`$ integral outside $`F`$ with the stated lower bounds on all the recorded valuations, imposing these on determinants with $`u`$ in place of $`v_i`$. They form a full lattice after embedding in the real space. Indeed any one $`r`$-tuple of anchors gives denominator bounds by Cramer's rule, and large enough integral multiples of all integral vectors are admitted. Intersect with the symmetric convex body imposing only the upper bounds at the real place. These are again determinant tests, and bound the body by any one basis from $`A`$. Write $`L_i`$ for the finite set obtained, $`s_i`$ for the dimension of its span. We have $`v_i\in L_i`$, so $`1\le s_i\le r`$.

We claim

```math
\log_N |L_i|
  \le s_i H_i-(s_i-1)H_A+r(Q+\gamma)+O_{r,C_1}(1/m')+o(1). \tag{6}
```

Put $`s=s_i`$, and choose $`s`$ vectors $`w_1,\ldots,w_s`$ in $`L_i`$ of largest $`s`$-dimensional volume. Let $`B`$ be a uniform ordered sample of $`r`$ distinct anchors, with $`T`$ the first $`r-s`$ entries and $`U`$ the last $`s`$. With probability $`1-O_r(1/m')`$ the vectors of $`T`$ complete the $`w`$ vectors to a basis. Indeed each successive failure would put a new row in a fixed proper subspace containing at most $`r-1`$ anchors by independence. For any completion consider the nonzero determinant

```math
R=\det(v_T,w_1,\ldots,w_s).
```

At the controlled places Cramer's rule gives

```math
\sum_{w\in F}\log_N|R|_w
  \le \sum_{j\in U}D_F((B\setminus\{j\})\cup\{i\})
  -(s-1)D_F(B)+o(1). \tag{7}
```

Indeed expand in coordinates of the basis $`B`$. Only the $`s`$ complementary coordinates of the $`w`$ vectors enter. At every controlled place each entry in the column corresponding to $`j\in U`$ has absolute value at most the ratio of the absolute determinant with $`i`$ replacing $`j`$ to the original one, up to a factor two at infinity. Each term uses each column once. This proves (7).

We claim that

```math
\log_N |L_i| \le \sum_{j\in U}D_F((B\setminus\{j\})\cup\{i\})
  -(s-1)D_F(B)+r(Q+\gamma)+o(1). \tag{8}
```

To see this, take the lattice restricted to the span of the $`s`$ chosen vectors and a lattice basis $`b_1,\ldots,b_s`$ there. The index $`D`$ of the lattice generated by the chosen vectors is a positive integer and

```math
R=\pm D\det(v_T,b_1,\ldots,b_s).
```

By maximality of volume, $`L_i`$ lies in the box of coefficients $`[-1,1]^s`$ on the chosen vectors. Each of the $`D`$ cosets contains at most $`3^s`$ points there. For the determinant with lattice basis $`b_j`$ instead of $`w_j`$, use the same Cramer bounds as in (7) at finite places in $`F`$. This is valid because the $`b_j`$ satisfy all lattice conditions regardless of their real sizes. At infinity use the bound for $`R`$ with $`\log_N D`$ subtracted. Outside $`F`$ the sum of the logarithms is at most $`\sum_{j\in T}Q_j+s Q_i\le r(Q+\gamma)`$. Apply the product formula to the basis determinant and use $`|L_i|\le 3^s D`$ to obtain (8).

Average (8) over $`B`$, ignoring the $`O_r(1/m')`$ fraction of unsuccessful completions. The right side has bounded magnitude uniformly since $`|D_F|\le C_1`$, proving (6).

## 5. Recovering many labels

For convenience write $`M_i=\log_N |L_i|+2(Q+\gamma)`$. By (6) and $`k\ge r+2`$,

```math
\frac{M_i}{s_i}\le H_i-H_A+
  \frac{H_A+k(Q+\gamma)}{s_i}+O_{r,C_1}(1/m')+o(1).
```

Choose $`\gamma<\epsilon/(100k)`$ and take $`m'`$ sufficiently large. Average over the remaining positions using (4), (5) and $`1\le s_i\le r`$. We obtain

```math
\mathbb E_i\frac{M_i-2\alpha+\epsilon/2}{s_i}
  \le-\epsilon/(5r).
```

Thus a positive fraction of the remaining positions have $`M_i\le 2\alpha-\epsilon/2`$.

For each such position the place data and $`q_i`$ supply a set $`L_i`$ with $`|L_i|\le N^{2\alpha-\epsilon/2-2(Q+\gamma)}`$, so only

```math
N^{\alpha-\epsilon/4-Q-\gamma+o(1)}
```

choices of label are possible given that data. Indeed $`|L_i+L_i|\le 5^r |L_i|`$ for a lattice intersected with a symmetric convex body. For instance group the sums by their residue modulo five times the lattice. Subtracting one sum in a class and dividing by five injects that class into $`L_i`$. Each vector sum specifies the sum of two evaluated squares by multiplication by $`b`$, and each positive integer through $`2N^C`$ has at most $`N^{o(1)}`$ ordered representations by two positive squares by the divisor bound in the Gaussian integers. The label multiplicity is subpower as well. Take square roots.

The choices of $`q_i\le N^{Q+\gamma}`$ and the additional place data of §3 therefore leave a gain $`\epsilon/4`$ in the exponent per such position. The choices of positions and of the interval for $`Q`$ cost a constant. The first $`r`$ labels and all fully recorded rows and labels cost $`N^{O(1)}`$ with exponent independent of $`K`$, and all other unexamined labels cost $`N^{\alpha+o(1)}`$ apiece. For sufficiently large fixed $`K`$ this proves (1).
