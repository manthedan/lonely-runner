# Disclosed counts

[Main result](README.md) · [Prime products](dictionary.md) · [Reconstruction](reconstruction.md)

Use the dictionary independently of the process and its independent disclosure bits. Fix a rational offset $`t`$, a rational subset parameter $`\alpha`$ as in [the subset averages](dictionary.md#2-averages-over-subsets-of-independent-draws) and $`B>|t|+b+1`$. Use the resulting subprobabilities $`\mu_n^\alpha`$ on subsets at dyadic $`n`$. All statements may be required on one event for countably many such parameters.

## 1. Counts for a candidate

For every $`\lambda\in K`$ and product $`d=d(S)`$ in the average, test the points $`y`$ with

```math
\lambda_y\equiv\lambda\bmod d,\qquad
|s_y/d-t|\le\ell_y/2. \tag{7}
```

There is at most one [exceptional point](dictionary.md#4-large-agreement) for the candidate at each sufficiently large scale. Remove it from all tests at that scale if present. Write $`N_S(\lambda)`$ for the number passing and $`D_S(\lambda)`$ for the number passing that are disclosed. We use no normalization of the times by an observed root here. The root will have bounded time for each application, with vanishing effect in (7).

For each rational $`z\in(0,1)`$ set $`r=1-\theta+\theta z`$. Almost surely

```math
\sup_{\lambda\in K}
  \left|\int\big(z^{D_S(\lambda)}-r^{N_S(\lambda)}\big)
\,d\mu_n^\alpha(S)\right|\to0. \tag{8}
```

This assertion is uniform even when the reference label is chosen after the disclosures are seen.

To prove it, condition on the process and dictionary, and fix an integer $`M\ge1`$. For each term with $`N_S>M`$ keep just the first $`M`$ tested points in time order when computing $`z^{D_S}`$ for an upper bound, and replace the term by zero for a lower bound. Leave the remaining terms unchanged. The conditional expectations of the two integral bounds differ from $`\int r^{N_S}\,d\mu_n^\alpha`$ by at most $`r^M`$, by independent disclosure.

For either bound, changing one disclosure bit at a point $`y`$ changes the integral by at most the total subset mass $`u_y`$ where this bit is used. We have

```math
\max_y u_y\le n^{-3},\qquad
\sum_y u_y\le M,\qquad
\sum_y u_y^2\le M n^{-3}.
```

Indeed all points passing (7) are in the time window of the exception test. Its only possible exception has already been removed. There are finitely many relevant bits. Thus a deviation by any fixed $`v>0`$ from either expectation has probability at most $`2\exp(-2v^2 n^3/M)`$, by the bounded differences inequality. Equivalently expose the bits one by one, and use the exponential moment bound $`\exp(t'^2 u_y^2/8)`$ at parameter $`t'`$ for a centered difference with range of length $`u_y`$, then optimize in $`t'`$.

In (7) and in the exception test the dependence on $`\lambda`$ is only through its residue modulo the product of the first $`n`$ draws omitting the one removed in [the truncation](dictionary.md#3-the-dictionary). This holds because the exception test itself uses the retained subprobability. There are consequently at most $`\exp(C n\log n)`$ choices. A union bound is summable. Take a countable sequence $`v\downarrow0`$ and then $`M\to\infty`$ to obtain (8).

## 2. What equality of the observations implies

Take a coupling of the two disclosed experiments, with the same observed sequence up to a shift. Use a common dictionary independent of this coupling. Almost surely the following holds at every actual point $`x`$ of the first process. Put $`\lambda=\lambda_x`$, and compare counts in the two completions. For the moment **remove only a point of this exact label** from each process if present. Write $`D_S^1,D_S^2`$ for the two disclosed counts so obtained in (7). Then

```math
\int 1_{\{D_S^1\ne D_S^2\}}\,d\mu_n^\alpha(S)
  \longrightarrow0. \tag{9}
```

The same statement holds if we replace $`s_y`$ by $`s_y-s_x`$ in (7) in the first process.

Indeed in either experiment the times of the disclosed points in order satisfy

```math
s_i=i/(\theta c)+o(|i|)\qquad(i\to\pm\infty).
```

This follows from the first and product pair intensities of the disclosures, using variance on intervals of square integer lengths, then monotonicity and inversion. For any fixed $`B'>0`$, the time difference between corresponding disclosed points divided by $`d`$ tends to zero uniformly where either time has absolute value at most $`B'd`$. The constant indexing shift makes no difference, nor does subtracting $`s_x`$ in the first process. The exact-label deletion on the two observed lists also agrees, since all disclosed labels on the first appear on the second and vice versa.

For each fixed rational $`\delta>0`$ and all sufficiently large scales, disagreement can therefore occur only if a point $`y\ne x`$ in the first process with matching residue has

```math
\left|\,|(s_y-s_x)/d-t|-\ell_y/2\,\right|\le\delta.
```

Here $`d\ge2^{\alpha n}`$, and the interval lengths are known for the disclosed points. This boundary event, allowing all other points in the first process, tests $`T_d`$ applied at the root $`x`$. In the original Palm law its probability is at most $`4c\delta`$ by product pairs. By (2) of [Prime products](dictionary.md#2-averages-over-subsets-of-independent-draws) the upper limit of its subset mass is at most its expectation conditional on $`\mathcal I`$. These conditional bounds decrease to zero almost surely as $`\delta\downarrow0`$. This proves (9).

## 3. Binomial inversion

Suppose two sequences of empirical counts $`N_S^1,N_S^2`$ on the subset spaces satisfy

```math
\int\big(r^{N_S^1}-r^{N_S^2}\big)\,d\mu_n^\alpha(S)\to0
```

for all $`r=1-\theta+\theta z`$, $`z\in(0,1)`$ rational. Then for each fixed integer $`j\ge0`$ the difference of the masses at $`j`$ tends to zero. Indeed from any subsequence take a further one on which the two masses converge at each nonnegative integer. Each resulting sequence of masses sums to at most one. Its power series at every $`r\in(0,1)`$ is the limit of the integrals there by the geometric tail bound. The two analytic functions agree on a set with an accumulation point in the open disk. Thus all coefficients agree, as claimed. In particular the assertion does not require tightness at high counts.
