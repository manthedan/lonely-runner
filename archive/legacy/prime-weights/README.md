# A prime-count criterion for arbitrary progression coefficients

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

This extends [the prime-count criterion](../prime-counts/README.md)
to progressions with arbitrary common divisors. For example it proves
the mixed third moment for sparse speeds whose limiting divisibility
profiles are independent Bernoulli variables of means at most $`0.35/p`$.
No assumption on the exponents, on shared centers or on the size of
the coefficients' common divisor is needed beyond polynomial heights.

## 1. The count and profiles

Use [the mixed count and progression setting](../prime-counts/README.md#1-statement).
Thus $`W`$ has at most $`N`$ distinct positive integer speeds, additive
energy $`o(N^3)`$ and a polynomial height bound. At every center $`n/w`$
the least speed in $`W`$ wins. Count ordered pairs $`Y`$ on distinct
centers satisfying two tests $`N(wt-n)\in I_{i,w}`$, with arbitrary
intervals in a fixed bounded range. Use time uniform modulo $`N!`$
and take joint limiting laws, with $`m_1,m_2`$ the limits of the two
single means.

Take a [progression presentation](../free-colors/README.md#1-substitution-lemma)
of horizontal dimension at least two with polynomial speed bounds on
fixed windows. In one layer the speed at index $`j`$ has form
$`v_N(j)=s_N j+h_N`$ with integral coefficients. Let $`T`$ be the raw
count of hits at selected positive labels in a fixed horizontal
window there. Use uniformly bounded horizontal weights and arbitrary
intervals in a fixed bounded range for $`N(v_N(j)t-l)`$, optionally
requiring $`m\mid l`$ with fixed $`m\ge1`$.

Take weak limits $`\mu`$ of the measures assigning mass $`1/N`$ to
the profile $`(1_{\{p\mid w\}})_p`$ of each sparse speed. These use
all primes in a compact product. Write
$`b_y(\xi)=\sum_{p\le y}\xi_p`$ for the count on such a profile.

**Theorem 1.** Suppose along the subsequence in use that $`\mu`$,
if nonzero, is proportional to a product of Bernoulli laws with
success probabilities at most $`0.35/p`$ for all sufficiently large
$`p`$. Then in every joint limiting law,

```math
\mathbb E[YT]=m_1m_2\,\mathbb E T. \tag{1}
```

One can also take an arbitrary mixture of such probability laws or
a finite measure absolutely continuous with respect to such a mixture.
An arithmetic realization of a product law is given by
[the square construction](../prime-counts/README.md#1-statement)
with the probabilities adjusted.


## 2. A criterion allowing dependence

Take a subsequence on which the profiles have limiting measure
$`\mu`$ and at each fixed prime the coefficients stabilize modulo $`p`$.
Denote by $`\mathcal B`$ the primes where **all** the coefficients
stabilize to zero modulo $`p`$. Set

```math
\begin{split}
H_{\mathcal B}(y)&=\sum_{p\in\mathcal B,\ p\le y}1/p,\qquad
b_{\mathcal B,y}(\xi)=\sum_{p\in\mathcal B,\ p\le y}\xi_p,\\
c_*&=\sup_{0<t<1}\frac{1-t}{\log(1+1/t)},\qquad
c_{\mathcal B}=\frac{4\log(11/6)-2}{\log(36/11)}.
\end{split} \tag{2}
```

Here $`c_*>0.48`$ and $`c_{\mathcal B}>0.35`$.

**Theorem 2.** Formula (1) holds if for $`\mu`$-almost every $`\xi`$,

```math
\limsup_{y\to\infty}\frac{b_y(\xi)}{\log\log y}<c_*,
  \qquad
  \limsup_{y\to\infty}
  \frac{b_{\mathcal B,y}(\xi)}{H_{\mathcal B}(y)}
  < c_{\mathcal B}. \tag{3}
```

Use the second condition only if $`H_{\mathcal B}(y)`$ tends to
infinity. Both theorems hold with a structural election on finitely
many layers if the hypotheses hold for each. They hold in approximation
by deleting at most $`\epsilon N`$ sparse labels on a further subsequence
of every subsequence for each $`\epsilon>0`$, keeping the original
election in (1).

Theorem 1 follows from Theorem 2. On a further subsequence choose
the stabilized coefficients. The two upper limits in (3), when used,
are at most $`0.35`$ almost surely under each product law. Indeed the
corresponding count has mean bounded by $`0.35`$ times the denominator
plus $`O(1)`$, and variance at most its mean. Apply Chebyshev and
Borel–Cantelli at the first integer arguments where the denominator
reaches $`n^2`$, then monotonicity. This argument applies to the
particular fixed set $`\mathcal B`$ on this subsequence, and the
almost sure assertions persist under the stated mixtures and
absolute continuity.

The conclusion is an instance of
[(5) of the mixed subcover setup](../mixed-subcover/setup.md#2-counts-and-conditioning).
The usual limiting law with independent divisibilities of means
$`1/p`$ is outside (3). The result leaves both that case and the
pure sparse third moment open.


## 3. Proof of Theorem 2

When the reciprocal sum of primes in $`\mathcal B`$ is
$`O(\sqrt{\log\log x})`$ along a sequence, the prime-count theorem
already suffices. For the remaining case use two steps.

* [The score](score.md) uses a matrix with eigenvalues $`11/6`$ and
  $`1/6`$ at two active projection outcomes. Its diagonals are both
  one. Thus after compression the exponential moment at parameter
  one has no main cost on the higher sparse valuations. A triangular
  factorization and the prime product bound control the off-diagonal
  terms.
* [The application](application.md) uses the resulting exponential
  estimates to separate disjoint real frequency intervals for a
  sparse pair against one selected structural layer. The second
  count bound in (3) ensures a strict excess in the threshold
  obtained from the primes in $`\mathcal B`$.

The same [real dilation and final passage](../prime-counts/README.md#2-proof)
as in the prime-count theorem now gives (1). It uses first bit
selections on the progression and fixed intervals on three sublists,
with any fixed numerator divisibility in the progression. Linearity,
mesh approximation and testing proportional competitors give the
general interval, weight and structural election assertions. The
conditional error from $`\epsilon N`$ deleted sparse labels is
$`O(\sqrt\epsilon)`$ on the ordered pair, before multiplying by the
ordinary enclosing progression count. Letting $`\epsilon`$ decrease
to zero justifies (10) and the approximation assertion.

## 4. Checks

Run `python3 -IB check.py` with Python 3.10 or later. The
[script](check.py) checks $`4,031`$ sites for both kinds of local
projection and $`2,091`$ matrix compressions at rational cosines,
including the two active outcomes and both the low and first high
shell. It also tests $`4,096`$ weighted geometric comparisons and
$`3,069`$ damping inequalities on masks, and verifies the strict
constants in (2) by rational logarithm bounds. These finite tests
supplement the estimates and the limiting arguments above.

OpenAI Codex and collaborating AI agents developed this argument
and the checks under human direction. The project [license](../../../LICENSE)
covers code and excludes the written mathematics.
