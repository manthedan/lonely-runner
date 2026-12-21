# Mixed third moments for a finite prime-count coefficient

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

We prove the mixed identity for a sparse pair and a selected progression
when the number of small primes on a typical sparse label grows at
most as a constant times $`\log\log y`$. This allows the ordinary
independent profile of divisibility probabilities $`1/p`$, and any
fixed multiple in the prime-count bound. We work with a progression
whose coefficients are primitive at sufficiently many primes.

## 1. Statement

Use [the mixed count setting](../prime-counts/README.md#1-statement).
Thus $`W=W_N`$ consists of at most $`N`$ distinct positive integer speeds
of additive energy $`o(N^3)`$. At each rational center $`n/w`$ elect the
least speed of $`W`$ giving that center. Take two tests of elected hits
with $`N(wt-n)`$ in intervals depending on the speed, within a fixed
bounded range. Write $`Y`$ for the ordered pair count at distinct centers
and $`m_1,m_2`$ for the limiting single means.

On one layer of a [progression presentation](../free-colors/README.md#1-substitution-lemma)
of horizontal dimension at least two, write $`v_N(j)=s_Nj+h_N`$ for the
speeds in integral coordinates with integral coefficients. Let $`T`$
count raw hits on an arbitrary selection of positive labels in a fixed
horizontal window. Allow uniformly bounded horizontal weights,
intervals in a fixed bounded range for $`N(v_N(j)t-l)`$ chosen separately
at each label, and an optional fixed divisibility $`m\mid l`$. Assume
polynomial bounds on the speeds in $`W`$ and in fixed presentation
windows. Take time uniform modulo $`N!`$.

Use a set $`\mathcal P`$ of primes such that at each fixed $`p\in\mathcal P`$
at least one coefficient of $`v_N`$ is eventually a unit modulo $`p`$.
The unit coefficient may vary. Require

```math
\sum_{\substack{p\le y\\p\notin\mathcal P}}
  \frac1p=O(\sqrt{\log\log y})\quad(y\to\infty). \tag{1}
```

For example all primes qualify if the coefficient gcd is one.

Pass to any subsequence in $`N`$ with a weak limit $`\mu`$ of the measures
placing mass $`1/N`$ at each sparse divisibility profile
$`(1_{\{p\mid w\}})_{p\in\mathcal P}`$ in the compact bit product.
For a profile $`\xi`$ write $`b_y(\xi)=\sum_{p\in\mathcal P,\ p\le y}\xi_p`$.

**Theorem 1.** Suppose that for $`\mu`$-almost every $`\xi`$,

```math
\limsup_{y\to\infty}\frac{b_y(\xi)}{\log\log y}
  <\infty. \tag{2}
```

Then in every joint limiting law along the subsequence with converging
means,

```math
\mathbb E[YT]=m_1m_2\,\mathbb E T. \tag{3}
```

One can use a structural election within a selection of finitely
many layers if each satisfies the hypotheses. Approximation by
deleting an arbitrarily small proportion of the sparse list on
further subsequences is allowed, keeping the original election in (3).

For example independent Bernoulli bits with probabilities $`O(1/p)`$
satisfy (2). The mean and variance of $`b_y`$ are both $`O(\log\log y)`$.
Apply Chebyshev and Borel–Cantelli at $`\log\log y=k^2`$, then use
monotonicity. There is no independence assumption in the theorem.
The result leaves more general prime profiles, arbitrary structural
coefficients and the pure sparse cubic as separate questions.


## 2. Strategy

The [earlier estimate](../prime-prefixes/README.md) with a condition
on the sparse prime count alone uses a strict deficit from coefficient
one. At coefficient one even the operator norm, physical size bound
and affine commutations used in that approach
[admit a positive pairing](../prime-swap/README.md). Here we use
an additional estimate on actual counts, involving a product of two
column marks.

* [Incidence](incidence.md) introduces the left and right inputs on
  disjoint real frequency intervals, with local prime dilations.
  At a prime $`p`$ the operator $`L_p`$ takes the first nonintegral
  valuation shell to the integral ball. On designated vectors each
  such replacement has an interpretation by reduced sparse labels.
* [Scores](scores.md) tests a proposed frequency with a weighted sum
  of real parts of the prime dilations. When testing the left input
  we apply a product of corrections involving $`L_p`$. These cancel the
  first-order terms between the integral ball and the first shell
  in an exponential moment.
* [Matched input](input.md) uses an upper tail on the right, and
  requires a lower bound on each earlier partial score after an
  initial range. At each fixed starting scale $`B`$, with
  $`\log\log x=L\to\infty`$, the terminal test alone converges weakly
  to a positive scalar on the original input. The restrictions on
  partial scores cost exponentially little in $`B`$.
* [The last changed block](rows.md) expands the correction by the
  largest prime range where a replacement occurred. Oscillation at
  this range pays for sampling the proposed frequency. The earlier
  corrections and partial score restriction now give exponential
  decay. This eliminates all but the initial ranges.
* [Pairings](pairings.md) passes these estimates through the
  contraction using the Cauchy formula. The weights on the first
  ranges were chosen sufficiently small that the cost of the
  partial score restrictions stays negligible even after expanding
  the remaining corrections. Taking $`L`$ to infinity first returns
  us to the original inputs.
* [Early terms](early.md) estimates each remaining insertion using
  the conditional first moment of an enclosing sparse count given
  two marked columns. Summation leaves only the original pairing.
  Sending $`B`$ to infinity proves its vanishing.


## 3. Finite checks

Run [the checks](check.py) with Python 3.10 or later and assertions
enabled.

~~~sh
python3 -IB check.py
~~~

The script checks the last-block identity on 768 vectors with
49,152 coordinates and verifies 49,152 triangular cancellations.
It checks 2,187 index patterns with 12,288 subset contributions
to the weight estimate, 1,088 instances of polynomial interpolation
and 10,949 candidate comparisons including 816 winners in the
reduced elections. These diagnostics supplement the proofs of
the estimates and limiting operations.

OpenAI Codex and collaborating AI agents developed this argument
and the checks under human direction. The project [license](../../../LICENSE)
covers code and excludes the written mathematics.
