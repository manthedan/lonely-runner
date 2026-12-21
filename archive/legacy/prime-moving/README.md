# A mixed third moment with moving prime powers

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

We prove a product formula for two sparse winners at different centers and an arbitrary selection from a progression. There is **no speed height bound**. The hypothesis counts only those primes at which a sparse label has strictly larger valuation than every common power in the progression coefficients. In particular all common powers can vary with the list size.

## 1. The count

Let $`N\to\infty`$ and take time uniform modulo $`N!`$. Let $`W=W_N`$ consist of at most $`N`$ distinct positive integer speeds with additive energy $`o(N^3)`$. At every rational center $`n/w`$ elect the least speed of $`W`$ giving that center. In each of two positions use an arbitrary sublist with this election and count hits with scaled error $`N(wt-n)`$ in an interval depending on the label, position and $`N`$, in a fixed bounded range. Let $`Y`$ be the ordered pair count at **distinct** centers, and $`m_1,m_2`$ the limits of the single means.

Take a [progression presentation](../pair-incidence/README.md#1-presentations-and-observations) with horizontal dimension $`d\ge2`$. At one fixed layer write the speeds in the original integral indices as

```math
v_N(j)=s_N j+h_N.
```

Take a bounded horizontal box of positive volume. Count raw hits on any selection of positive labels in this box, with uniformly bounded horizontal weights, intervals in a fixed bounded range for $`N(v_N(j)t-l)`$ depending arbitrarily on the label, and a fixed optional divisibility $`m\mid l`$. Denote the result by $`T`$. We work in joint limiting laws.

For each prime $`p`$ set

```math
e_{N,p}=\min\big(\nu_p(h_N),\min_i\nu_p(s_{N,i})\big),\qquad
a_p(w)=1_{\{\nu_p(w)>e_{N,p}\}},
```

using valuation infinity at zero. Pass to any subsequence with a weak limit $`\mu`$ for the profile measures assigning mass $`1/N`$ per label in $`W`$ at $`(a_p(w))_p`$ in the compact bit product.

For $`t\ge 2`$ set $`b(t)=t^3/(\log t)^4`$.

**Theorem 1.** Suppose for $`\mu`$-almost every $`a`$,

```math
\limsup_{y\to\infty}
  \frac{\sum_{p\le y} a_p}{b(\log\log y)}<\infty. \tag{1}
```

Then

```math
\mathbb E[YT]=m_1m_2\,\mathbb E T. \tag{2}
```

One may also use an election within a selection of finitely many layers of the presentation satisfying these hypotheses. The result holds as well in approximation by deleting arbitrarily small proportions of the sparse list on further subsequences, using the original election in the conclusion.

This includes arbitrary common divisibility in the speeds and coefficients, even with unbounded losses of common prime powers on some labels. Ordinary limiting independent divisibilities with probabilities $`O(1/p)`$ satisfy the hypothesis by [the prime-count calculation](../prime-telescope/README.md#1-statement), also when they describe just the bits above the moving levels. It also allows counts $`O((\log\log y)^a)`$ for every fixed $`a<3`$. For example take independent bits of probabilities $`(\log\log p)/p`$ at all sufficiently large primes. Their count through $`y`$ is almost surely asymptotic to $`(\log\log y)^2/2`$ by partial summation in Mertens' theorem and Chebyshev at integer values of $`\log\log y`$, followed by monotonicity.

The case of arbitrary prime counts and the pure sparse cubic remain open here.

## 2. A necessary condition without (1)

For the next result take fixed intervals in both sparse positions and a fixed vertical interval for the progression, with a bit selection. Rank the labels of $`W`$ separately at each prime by increasing $`\nu_p(w)`$, breaking ties by speed. Use the rank divided by $`N`$, starting at $`1/N`$. Write $`u_p(w)`$ for that number. Take limits $`\mu_1,\mu_2`$ of the two sublist measures of mass $`1/N`$ per label on $`(u_p)_p\in [0,1]^{\{\text{primes}\}}`$. Record also

```math
c_p(w)=1_{\{\nu_p(w)<e_{N,p}\}}.
```

The bits $`c_p`$ and $`a_p`$ are determined almost everywhere by the limiting ranks after extraction. Indeed every marginal of either rank law is bounded by Lebesgue measure, and the bits are cuts at ranks with converging endpoints.

Extract jointly for all rectangular restrictions on finitely many ranks with rational endpoints. Let $`\Delta(A_1,A_2)`$ be the difference in (2) on such restrictions in the sparse positions, retaining the original election and recomputing both means.

**Theorem 2.** There exists a bounded measurable kernel $`K`$ such that

```math
\Delta(A_1,A_2)=\int_{A_1\times A_2}
K\,d(\mu_1\otimes\mu_2).
```

Almost everywhere for product measure where $`K\ne0`$, each sparse profile satisfies

```math
\sum_p c_p/p<\infty. \tag{3}
```

This extends [the fixed exponent restriction](../prime-broad/README.md#2-the-support-condition). The proof will also show how to choose a normalization on any rectangle with a discrepancy.

## 3. Proof guide

* [The height-free inputs](height.md) verify the substitution for marked means at two columns and the consequences for the fixed-power arguments.
* [A gap of many digits](digits.md) proves (2) when the clipped sparse valuations in the two tests separate at a single prime. The shifts can vary from label to label. We split the exponents into congruence classes to restore uniqueness at each transformed center.
* [Ranks and medians](ranks.md) reduce the moving powers on a rectangle giving a discrepancy to fixed residual powers after a common division. This proves Theorem 2.
* [The remaining powers](fixed.md) starts the proof of Theorem 1. At each prime the integral shift projection retains a space with a radial coordinate. We omit the prime on the complementary space.
* [Scores](scores.md) and [moments](moments.md) handle the higher prime counts. In the triangular factorization it suffices to use a controlled number of Taylor coefficients on the input. The sum over the shift projections can be taken before applying the estimate on products.
* [Completion](completion.md) subdivides each late prime block to keep the cost of a single step bounded, then removes the initial terms using two column marks.

## 4. Finite checks

Run [the finite checks](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

There are 93,844 digit comparisons with 57,119 retained hits and 747,216 monotonicity tests, 44,010 common division comparisons with 280 changed elections, 5,445 first-shell replacements, 6,480 projected coefficients with 43 zeros, 486 weight checks and 792 Taylor entries. These checks are independent of the limiting estimates.

OpenAI Codex and collaborating AI agents developed the argument and checks under human direction. The truncation of the moment calculation and subdivision of the stages incorporate suggestions from a collaborating AI agent. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
