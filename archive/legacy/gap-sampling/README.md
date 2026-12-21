# A Fourier test for filling gaps

**AI-assisted research note for independent review, 19 December 2026.** [Repository index](../../../README.md)

Take at most $`N`$ distinct positive integer speeds split into $`A`$ and $`B`$. For each $`v`$ a hit at time $`t`$ means $`\|vt\|\le1/N`$, where time is uniform on the circle and the norm is distance to an integer. On the times $`F`$ missed by $`A`$, can $`B`$ fill almost every gap? We give a finite sampling inequality using a matrix formed from the intervals of the individual speeds. A sparse example shows a difference between this test and polynomials in the number of hits, of every fixed degree.

## 1. The test

Assume $`N\ge3`$ and $`\gamma=|F|>0`$. On $`F`$ count hits by $`B`$ at **distinct** centers $`m/v`$, retaining the widest interval at each center. Write $`X`$ for this count, $`\mu=\mathbb E_F X`$, $`b=\mathbb E_F X(X-1)`$ and $`p=\Pr_F(X=0)`$, using normalized measure on $`F`$. The whole list misses measure $`\gamma p`$. For any finite frequency set $`D\subseteq\mathbb Z`$ containing zero take

```math
S_D=\sup_f\frac{|\mathbb E_F f|^2}{\mathbb E_F[(1+X)|f|^2]},
```

over nonzero trigonometric polynomials supported in $`D`$. The denominator is a sum of one integral on $`F`$ and one on each retained hit interval restricted to $`F`$. The optimum is a single entry of an inverse matrix when $`F`$ is the whole circle, and a quadratic form in the Fourier coefficients of $`F`$ in general.

**Theorem 1.** We have

```math
S_D\le\frac{28-8\mu+b}{40}+\frac3{10}p.
```

For another upper bound let $`B\subseteq[1,M]`$, $`H(v,w)=\max(v,w)/\gcd(v,w)`$, and

```math
\epsilon=\frac4{N^2}\sum_{\substack{v,w\in B\\v\ne w}}
\min\left(3,\frac{N}{H(v,w)}\right).
```

Let $`W`$ be $`2/(NM)`$ times the number of retained intervals whose closed $`1/(NM)`$ neighborhoods lie in $`F`$. Then

```math
S_D\le\frac{34-9\mu+b}{50}+\frac{33}{100}p
  -\frac{(W-\epsilon)_+^2}{3200\gamma}.
```

Moreover $`S_D`$ for $`D=[-K,K]\cap\mathbb Z`$, $`K\ge1`$, differs from $`\mathbb E_F(1+X)^{-1}`$ by at most $`C\sum_{v\in B}v/(\gamma K)`$ with $`C`$ absolute. This band bound does not involve any moments.

[The sampling inequality](certificate.md) proves the first bound, gives the matrix, treats general regularization $`1+X\mapsto\lambda+X`$ and raw counts, and allows sparse Fourier sets adapted to progressions. [One displacement](motion.md) proves the second bound and gives conditions for a positive $`W`$.

For instance when $`\gamma`$ is bounded below, $`\mu=2+o(1)`$ and $`b=4+o(1)`$, a value above $`2/5`$ by a fixed amount certifies a positive missed measure. If $`W`$ is bounded below by a positive constant and $`\epsilon=o(1)`$, reaching $`2/5-o(1)`$ suffices.

## 2. A misleading example

**Theorem 2.** Fix $`0\le\alpha<1/2`$. Along some sequence take $`A=[1,\lfloor\alpha N\rfloor]`$ and $`|A|+|B|=N`$. It is possible to have all the following.

* The speeds in $`B`$ are comparable, with $`\max B/\gcd B=o(N^2)`$ and $`\epsilon=o(1)`$. They have additive energy $`o(N^3)`$.
* On $`F`$, the distinct-center count $`X`$ converges in law to a Poisson variable of mean $`\mu_0=2(1-\alpha)`$, with convergence of the first two moments. Its third moment tends to infinity.
* In the definition of $`S_D`$, if the test space is replaced by polynomials in $`X`$ of **any fixed degree**, the optimum tends to $`1/(1+\mu_0)`$, below the first threshold $`(28-8\mu_0+\mu_0^2)/40`$. Constants alone attain this limit.
* The Fourier test with $`K`$ a sufficiently large fixed multiple of $`\sum_{v\in B}v`$ exceeds the first threshold by a fixed positive amount. At $`\alpha=0`$, for every $`0<\zeta\le2`$ all dictionaries of cardinality at most $`N^{2-\zeta}`$ again do no better than constants, uniformly even at arbitrarily high frequencies.

[The construction and proof](misleading.md) put a small list with large counts at many scales inside an otherwise random list. The example uses actual integer speeds and distinct centers, including when the initial list $`A`$ leaves a nontrivial set of gaps.

## 3. Relation to the single-grid question

For the constants $`\xi,c`$ of [the many-grids criterion](../many-grids/README.md#2-a-criterion-in-measure), take $`A`$ to consist of all speeds having at least $`N^{1-\xi}`$ other speeds of reduced ratio height at most $`N^{1+\xi}`$. Then automatically $`\epsilon=O(N^{-\xi})`$ by summing over the remaining labels. It suffices to rule out an almost cover with $`\gamma\ge c`$ along a subsequence. Indeed if this can be done, then for any prescribed $`H_N\to\infty`$ an almost cover has a sublist still almost covering on a single grid of length $`NH_N`$.

Thus one possible sufficient estimate would be a uniform lower bound on $`S_D`$ strictly above one of the two thresholds at $`p=0`$ for those lists, allowing a choice of $`D`$ per list. The matrix uses the known hole set of $`A`$ and individual intervals of $`B`$. We do not have this lower bound. In general the two moment conditions $`\mu=2+o(1)`$ and $`b=4+o(1)`$ need not hold after conditioning on $`F`$, and a positive lower bound on $`W`$ also requires justification. None of the results here proves the unrestricted single-grid statement.

## 4. Exact checks

Run the three scripts below with Python 3.10 or later, assertions enabled.

~~~sh
python3 -IB check_sampling.py
python3 -IB check_motion.py
python3 -IB check_spikes.py
~~~

The [sampling checks](check_sampling.py) cover scalar inequalities, finite Fourier matrices and kernel comparisons. The [displacement checks](check_motion.py) sweep interval endpoints on the circle. The [large-count checks](check_spikes.py) test sample congruences and distinct primitive centers at the smaller multiplier. These check finite identities used in the mathematical arguments.

OpenAI Codex and collaborating AI agents developed this note and the checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
