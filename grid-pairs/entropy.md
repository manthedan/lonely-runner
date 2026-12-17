# Concentration of random divisor logarithms above a density threshold

[Results and proof index](README.md)

Given a list of primes, choose each independently with probability one half and multiply the chosen entries. How much of this distribution can lie in a single interval of fixed ratio? We bound the expected maximum when the original primes are sampled independently in bins. The interval can be chosen after seeing the primes. Section 2 converts the bound to a sum over factorizations for [the row sieve](sieve.md).

All logarithms are natural. In this chapter $`W`$ denotes a fixed cutoff for logarithms, unrelated to the sparse set of speeds.

## 1. Random digits

Fix $`a>1/\log 2`$ and $`A>a`$. Choose $`W`$ a sufficiently large constant depending only on $`a,A`$. For $`U\to\infty`$ put $`m=\lfloor\log(U/W)\rfloor`$ and

```math
\mathcal P_s=\{p\ {\mathrm{prime}}: U e^{-s}<\log p\le U e^{1-s}\},
  \qquad 1\le s\le m.
```

Choose either $`1/p`$ or $`1/(p-1)`$ as the prime weight. In each bin take $`n_s`$ independent samples $`p_i`$ with replacement, with probabilities proportional to that weight. Use independent samples across bins as well. Assume that for some $`B\ge0`$ the fixed counts obey

```math
a t-B\le\sum_{s\le t} n_s\le A t+B
  \qquad(1\le t\le m,\ t\text{ integral}). \tag{1}
```

Given the samples, put independent fair bits $`\epsilon_i`$ on them. Then

```math
\mathbb E_{\mathbf p}\sup_{z\in\mathbb R}
\Pr_{\epsilon}\left(\sum_i\epsilon_i\log p_i\in[z,z+1]\right)
  \le C\exp(C B)/U. \tag{2}
```

Here $`C`$ depends only on $`a,A,W`$, uniformly in $`B`$ and the count profile. For any fixed interval length the same estimate holds with a corresponding factor by covering. This is an expected supremum, so the interval can depend on the realized digits.

### Elementary prime estimates and Fourier decay

For $`x_i=\log p_i/U`$, let $`\rho`$ be the conditional probability law of $`\sum_i\epsilon_i x_i`$. It is supported on $`[0,C_A(1+B)]`$ since $`\sum_i x_i\le\sum_{s\ge1}(As+B)e^{1-s}`$. Denote the law of one $`x_i`$ in bin $`s`$ by $`\sigma_s`$. Use $`\widehat\sigma(t)=\int e^{-2\pi i t x}\,d\sigma(x)`$.

We give the prime estimates also used in the other chapters. For every integer $`n\ge1`$, all primes in $`(n,2n]`$ divide $`\binom{2n}{n}\le4^n`$. Summing over powers of two gives $`\sum_{p\le y}\log p\ll y`$. In

```math
\log(\lfloor y\rfloor!)=\sum_{p^a\le y}\left\lfloor\frac{y}{p^a}\right\rfloor\log p
```

the rounding error for $`a=1`$ is therefore $`O(y)`$, and the higher powers contribute at most $`y\sum_p\log p/(p(p-1))=O(y)`$. The integral estimate $`\log(\lfloor y\rfloor!)=y\log y+O(y)`$ now yields

```math
\sum_{p\le y}\frac{\log p}{p}=\log y+O(1),\qquad
\sum_{p\le y}\frac{\log p}{p-1}=\log y+O(1).
```

Partial summation of the first identity gives $`\sum_{p\le y}1/p=\log\log y+c+O(1/\log y)`$, since the integral of the bounded error against $`du/(u\log^2u)`$ has tail $`O(1/\log y)`$. In particular $`\prod_{p\le y}(1-1/p)^{-1}\asymp\log y`$ for $`y\ge2`$ by summing logarithms.

Set $`w=Ue^{-s}\ge W`$. On the logarithm coordinate $`u=\log p\in(w,ew]`$ the unnormalized harmonic sum up to any $`x\in[w,ew]`$ differs from $`\int_w^x du/u`$ by $`O(1/w)`$. Using $`1/(p-1)`$ changes this by $`O(e^{-w})`$ at most. The total mass is $`1+O(1/w)`$. Integration by parts in the integral at frequency $`t/U`$ costs $`O(U/(w|t|))`$, and partial summation of the discrepancy costs $`O((1+w|t|/U)/w)`$, including the endpoints. Thus for either normalized law and $`t\ne0`$,

```math
|\widehat\sigma_s(t)|
  \le C_* (e^s/|t|+1/w+|t|/U). \tag{3}
```

### Choice of constants and smoothing

First choose $`\varepsilon_0>0`$ with $`\lambda=(1-\varepsilon_0)a>1/\log 2`$. Then choose an even integer $`b`$ so large that

```math
(\lambda-1/\log 2)b_0>7,\qquad
b_0=-\log\left(2^{-b}\binom b{b/2}\right).
```

Such a choice exists since $`b_0=\tfrac12\log b+O(1)`$ by Stirling's formula. Let $`\mathcal W_b=\{\max(d\log 2,b_0):0\le d\le b,\ d\in\mathbb Z\}`$. Take $`M_b,W`$ sufficiently large and then $`0<c_b<1/W`$ sufficiently small to have

```math
C_*(1/M_b+1/W+2b c_b)
  <\min_{w_*\in\mathcal W_b}
  \left(e^{-(1-\varepsilon_0)w_*}-e^{-w_*}\right).
```

The minimum is positive. All choices are independent of $`U`$. Finally choose a fixed positive integer $`C'_b`$ so large that $`2M_b e^{-C'_b}<e^{-1}`$.

Fix a real Schwartz function $`\psi`$ with smooth Fourier transform equal to one on $`[-1,1]`$ and zero off $`[-2,2]`$. Use $`\psi_R(y)=R\psi(Ry)`$. Put $`K=\lfloor\log(c_b U)\rfloor\le m`$. It suffices to prove

```math
\mathbb E\|\psi_{\exp K}*\rho\|_\infty\ll\exp(C B). \tag{4}
```

Indeed take a nonnegative Schwartz function $`\phi`$ with Fourier support in $`[-1,1]`$ and positive lower bound on $`[-1,1]`$, by squaring the absolute value of a sufficiently slowly varying band-limited function nonzero at zero. At $`R=e^K\asymp_{c_b}U`$ one has $`\phi_R*\rho=\phi_R*\psi_R*\rho`$. Since $`\phi_R`$ is at least a constant times $`R`$ on $`[-1/U,1/U]`$, evaluating at the left endpoint gives

```math
\sup_z \rho([z,z+1/U])
  \ll R^{-1}\|\phi\|_1\|\psi_R*\rho\|_\infty.
```

Scale back from the $`x_i`$ to the original logarithms to obtain (2) from (4).

### A high even moment

Write

```math
F_k=(\psi_{\exp k}-\psi_{\exp(k-1)})*\rho,\qquad 1\le k\le K.
```

We claim uniformly in $`z`$ that

```math
\mathbb E|F_k(z)|^b\ll_b \exp(C_b B-5k). \tag{5}
```

The subscript on constants also permits the fixed parameters of the lemma. The Fourier integrals for the left side use $`b`$ variables with

```math
e^{k-1}\le|\xi_i|\le 2e^k.
```

The function is real and $`b`$ is even. Expand the Fourier integral for $`F_k(z)^b`$ using $`\widehat\rho(t)=\prod_i\frac{1+e^{-2\pi i t x_i}}2`$. Integrate over the independent prime draws **before** taking absolute values. All integrals are over bounded frequency sets with bounded integrands. Up to a constant depending on $`b,\psi`$, the resulting majorant is a product. For each digit in bin $`s`$ include a factor

```math
2^{-b}\sum_{\varepsilon\in\{0,1\}^b}
|\widehat\sigma_s(\varepsilon\cdot\xi)|. \tag{6}
```

Each factor is at most one.

In (6) we have $`|t|=|\varepsilon\cdot\xi|\le2b c_b U`$. Whenever $`|t|>M_b e^s`$, (3) is bounded by the small quantity in the choice of constants. Put $`k'=k-C'_b`$, so that $`2M_b e^{k'}<e^{k-1}`$. We may assume $`k'>0`$, since the remaining finitely many increments have bounded sup norms.

For $`s\le k'`$ let $`r_s`$ be the rank of the subset of the binary cube satisfying $`|\varepsilon\cdot\xi|\le M_b e^s`$, and set $`d_s=b-r_s`$. Its cardinality is at most $`2^{r_s}`$ by projection on independent coordinates. It is also at most $`\binom b{b/2}`$ by the elementary antichain bound. Indeed flip the bits corresponding to negative $`\xi_i`$ and use coefficients $`|\xi_i|`$. The sums all change by the same constant. Distinct comparable subsets then have sums differing by at least $`e^{k-1}`$, impossible in the indicated interval. A uniform maximal chain, obtained by inserting the $`b`$ coordinates in random order, meets this family at most once. It visits each fixed subset of size $`i`$ with probability $`\binom bi^{-1}\ge\binom b{b/2}^{-1}`$. This proves the cardinality bound. The rank is always computed before flipping bits. Consequently the proportion in question is at most

```math
\exp(-w_s),\quad
w_s=\max\{d_s\log 2,\ b_0\},\qquad
b_0=-\log\left(2^{-b}\binom b{b/2}\right)
  =\tfrac12\log b+O(1).
```

Bound the terms from these rows by one and the others by (3). Our choice of constants bounds (6) by $`\exp(-(1-\varepsilon_0)w_s)`$ simultaneously for every possible $`w_s`$. The spans are nested, so the $`w_s`$ are nonincreasing. Summation by parts in (1) loses at most $`B w_1\le B b\log 2`$, giving

```math
\sum_{s\le k'} n_s w_s
  \ge a\sum_{s\le k'}w_s-B\,b\log 2.
```

To bound the frequency volume, record a basis for each of the successive spans by adding binary rows as soon as they first increase the rank. There are at most $`C_b(1+k)^b`$ such records, including the scales of addition. Complete the final independent integer rows to $`b`$ independent rows with coordinate rows. The determinant has absolute value at least one. The resulting coordinates of $`\xi`$ have bounds $`M_b e^s`$ on rows first chosen at $`s`$, and $`2 e^k`$ on the completion. The volume in this record is therefore

```math
\ll_b \exp\left(\sum_{s=1}^{k'}d_s\right).
```

Indeed with $`r_0=0`$ the exponent in the volume bound is, up to a bounded additive constant,

```math
\sum_{s=1}^{k'}s(r_s-r_{s-1})+k(b-r_{k'})
  =\sum_{s=1}^{k'}d_s+r_{k'}+(k-k')d_{k'}.
```

The last two terms are bounded since $`b`$ and $`k-k'`$ are fixed. Combining volume and integrand, the exponent per scale satisfies

```math
d_s-\lambda w_s\le -(\lambda-1/\log 2)b_0<-7.
```

The polynomial number of records and the fixed difference $`k-k'`$ are absorbed by replacing $`-7k'`$ by $`-5k`$ and increasing the constant. This proves (5).

### The supremum

The derivative of $`F_k`$ has uniform bound $`O(e^{2k})`$ by convolution with a probability measure. Outside the unit neighborhood of the supporting interval of $`\rho`$ it has size $`O(e^{-k})`$ by rapid decay, as does $`F_k`$ itself. Take a mesh of spacing at most $`e^{-3k}`$ with $`O_A((1+B)e^{3k})`$ points in this deterministic neighborhood. The interpolation error is $`O(e^{-k})`$. By (5), bounding the $`b`$th power of the maximum by a sum over the mesh gives

```math
\mathbb E\|F_k\|_\infty
  \ll e^{-k}+\exp(C_b B-2k/b).
```

Sum in $`k`$ and add the bounded initial convolution. This proves (4), hence (2).

## 2. A harmonic sum over patterns

Use $`\mathcal P=\bigcup_{s=1}^m\mathcal P_s`$. A pattern $`d`$ is a product of primes of $`\mathcal P`$ with exponents $`0,1,2`$. Write $`d=d_1 d_2^2`$ with $`d_1,d_2`$ squarefree and coprime. Let $`\omega`$ be the number of distinct prime factors. For squarefree $`d_1`$ let $`\mathcal C(d_1)`$ be the maximum probability in (2), with the primes dividing $`d_1`$ used once each, and $`\mathcal C(1)=1`$. For any fixed $`B_0\ge0`$ restrict to patterns for which the counts of primes of $`d_1`$ in the bins satisfy (1) with $`B=B_0+2\omega(d_2)`$. Then

```math
\prod_{p\in\mathcal P}(1-1/p)
\sum_{\mathrm{patterns}}
  \frac{2^{\omega(d_1)}\mathcal C(d_1)}{d}
\prod_{p\mid d}(1-1/p)^{-1}
  \ll_{B_0}1. \tag{7}
```

Fix $`d_2`$. For each bin take Poisson counts of mean
$`\sum_{p\in\mathcal P_s} 2/(p-1)`$, independently. Given the count, sample with replacement with probabilities proportional to $`1/(p-1)`$. Let $`\Lambda=\sum_{p\in\mathcal P}2/(p-1)`$. Multiplying the Poisson probabilities by the multinomial probabilities within the bins shows that an unordered list of distinct primes forming $`d_1`$ has unconditional probability

```math
e^{-\Lambda}\prod_{p\mid d_1}\frac{2}{p-1}.
```

Hence at fixed $`d_2`$ the sum over $`d_1`$ with weights $`\prod_{p\mid d_1}2/(p-1)`$ equals $`e^\Lambda`$ times the expectation of the concentration restricted to the specified counts, distinct primes and disjointness from $`d_2`$. Drop the last two restrictions for an upper bound, retaining (1) for the sampled counts. Repetitions are allowed in (2), with independent bits for the different draws. Conditioning on the bin counts now bounds the restricted expectation by $`C\exp(C(B_0+2\omega(d_2)))/U`$.

The lower log endpoint of the bins lies in $`[W,eW)`$, and the upper endpoint is $`U`$. The prime estimates give $`e^\Lambda=O_W(U^2)`$ and $`\prod_{p\in\mathcal P}(1-1/p)=O_W(1/U)`$. Together with $`1/U`$ from concentration these factors are bounded in product. Each prime in $`d_2`$ has remaining weight $`1/(p(p-1))`$, so the residual sum converges uniformly by comparison with

```math
\prod_p(1+C'/(p(p-1))).
```

This proves (7). It also holds with any larger fixed additive profile slack, with a constant depending on that slack.
