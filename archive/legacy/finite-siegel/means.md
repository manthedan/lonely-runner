# Identifying the mean values

[Results](README.md) · [Frequency estimates](frequency.md) · [Shared primes](primes.md)

## 1. Dual rows

Fix $`E`$ as in [Theorem 2](README.md#2-exact-mean-values), and begin with the additional invariant restriction $`h\Delta\le M`$ for some positive integer $`M`$. Denote the restricted event by $`E'`$. For a real ball about zero of radius $`B>0`$ let $`V_B`$ be its volume. In the dual count take

```math
\psi=1_{E'}1_{\{|a|_h\le B\}}.
```

Add a further restriction $`b_R>\delta`$, with $`R\ge\max(1,2B)`$ an integer and $`\delta>0`$ rational. By [(7)](frequency.md#3-the-exact-frequency-dependence) the expected measure of the physical frequency is proportional to Haar for almost every $`h>0`$, and it is locally finite by (6).

Use the physical sets $`L_n=(n!)^{-1}K`$ of volume $`n!`$. In each component,

```math
\lim_{n\to\infty}\frac1{n!}
\#\{0\ne a\in\Lambda^\vee(L_n): |a|_h\le B\}
  =\Delta V_B. \tag{8}
```

To see this, the lattices on the left are increasing, containing $`\Lambda^\vee(K)`$ with index $`n!`$ by [(3)](lattices.md#2-physical-restrictions). The cosets are equidistributed in the real torus modulo $`\Lambda^\vee(K)`$. Indeed a nonconstant character is indexed by a nonzero $`v\in\Lambda(K)`$. It eventually averages to zero since $`\lambda(v_f)\ne0`$ and $`\bigcap_n n!K=\{0\}`$, so $`v`$ eventually lies outside $`\Lambda(n!K)`$. Trigonometric approximation gives convergence on continuous functions. Apply continuous upper and lower approximation to the periodization of the ball indicator, whose boundary has measure zero. The torus integral is $`\Delta V_B`$. Removing zero costs $`1/(n!)`$ in (8).

For domination, split the physical set into $`n!`$ translates of $`K`$. In each nonempty part subtract one row in that part. The normalized count is thus bounded by the number of rows in $`\Lambda^\vee(K)`$ of norm at most $`2B`$, counting zero. This is integrable on the overlap cut by (6). Consequently the proportionality factor is

```math
V_B\,\mathbb E[1_{E'}1_{\{b_R>\delta\}}\Delta].
```

Decrease the threshold to zero to prove the first identity of (1) for the ball test and all physical sets, with event $`E'`$. Using all rational radii and a countable set of compact open physical tests identifies the locally finite measures on $`[0,\infty)\times F`$. This proves the first identity for arbitrary nonnegative tests on the same full-measure set of $`h`$ for this restriction.

## 2. Original vectors

Keep $`E'`$. Let $`S=z+L`$ with $`L=bK`$ for any positive rational $`b`$. The original vectors including zero with $`Pv_f\in M_f`$ and $`\lambda(v_f)\in S`$ form one coset $`v_0+\Lambda(L)`$, nonempty by rational density. For $`a\in\Lambda^\vee(L^\perp)`$,

```math
\exp(2\pi i a v_0)=e_f((a u)z).
```

In fact $`a v_0`$ is rational and the finite test on $`a`$ makes the hidden factor one. For $`g(x)=\exp(-\pi t |x|^2)`$ with $`t>0`$ use Gaussian Poisson summation in the Euclidean metrics. Writing $`g(v),\widehat g(a)`$ with those metrics, we obtain

```math
\Delta\sum_{v\in v_0+\Lambda(L)}g(v)
  = |L|\sum_{a\in\Lambda^\vee(L^\perp)}
\widehat g(a)e_f((a u)z). \tag{9}
```

The absolute sums on the right have finite expectation on $`E'`$ by §1, using $`\widehat g(x)=t^{-r/2}\exp(-\pi |x|^2/t)`$. The nonzero rows contribute, after restriction and expectation,

```math
|L|\mathbb E[1_{E'}\Delta]\int_{L^\perp}e_f(\eta z)\,d\eta
  =\mathbb E[1_{E'}\Delta]1_{\{0\in S\}},
```

since $`\int\widehat g=1`$. This cancels the zero vector on the left. The zero row gives $`|L|\Pr(E')\int g`$, proving the second identity of (1) for these tests.

Weight the two radial measures for each such $`S`$ by $`\exp(-\pi|x|^2)`$ to make them finite. Pushing forward by $`|x|\mapsto\exp(-\pi|x|^2)`$ gives measures on $`[0,1]`$ with identical moments by (9) at positive integer $`t`$. Polynomial approximation identifies the measures. Invert the pushforward and weighting. The countable family of finite cosets $`S`$ determines the joint locally finite measures and proves the second identity for arbitrary nonnegative Borel tests. Now increase $`M`$ through the integers, completing both identities by monotone convergence.
