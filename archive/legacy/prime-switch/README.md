# A prime density threshold for two sparse hits and a marked progression

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

## 1. Theorem

In the [mixed third moment for arbitrary shared centers](../marked-annuli/README.md#1-theorem),
one can weaken the requirement on the common prime divisors to

```math
\limsup_{x\to\infty}
  \frac{\sum_{p\in\mathcal P,\ p\le x}1/p}{\log\log x}
  >\frac{2+\sqrt2}{4}=0.853553\ldots. \tag{1}
```

Here are the hypotheses explicitly. Use at most $`N`$ distinct positive
integer speeds $`W`$ of polynomial size, of additive energy $`o(N^3)`$.
At each rational center retain the least speed of $`W`$ giving that
center. Use two interval tests for $`N(wt-n)`$ with arbitrary intervals
depending on the label in a fixed bounded range. Let $`Y`$ be their
ordered pair count at distinct centers and $`m_1,m_2`$ their limiting
single means.

Use a [progression presentation](../free-colors/README.md#1-substitution-lemma)
of horizontal dimension at least two with polynomial speed bounds on
fixed windows. On the prescribed layer the speed at index $`j`$ is
$`s_N j+h_N`$ with integral coefficients. For every $`p\in\mathcal P`$
assume there is a fixed $`a_p\ge1`$ such that $`p^{a_p}`$ eventually
divides every coefficient. Require

```math
\lim_{\substack{p\in\mathcal P\\p\to\infty}}
  \limsup_{N\to\infty}N^{-1}
\#\{w\in W:p^{a_p}\mid w\}=0.
```

At uniform time modulo $`N!`$ take any raw count $`T`$ on a selection of
positive labels in a fixed horizontal window. This allows bounded
horizontal weights, arbitrary uniformly bounded scaled error intervals,
and any fixed divisibility condition on the numerator. Then in every
joint limiting law with converging means,

```math
\mathbb E[YT]=m_1 m_2\,\mathbb E T. \tag{2}
```

The approximation and election versions of the cited theorem also
hold. Thus one may work after deletion of at most $`\epsilon N`$ sparse
labels for each $`\epsilon>0`$ on a further subsequence of every
subsequence, using the original election in (2). One may also elect
within selections on finitely many layers if each satisfies these
hypotheses.

For example the set of primes in (1) can omit every eighth prime in
increasing order. The omitted reciprocal sum has asymptotic proportion
$`1/8`$ by monotonicity and grouping into eights. This allows the
corresponding progression coefficients to miss a positive proportion
of primes in reciprocal mass, even at every sufficiently large cutoff.
We use no lower bound on the pair heights. The unrestricted mixed
identity and pure sparse cubic estimates remain separate questions.

## 2. Proof

We use the [incidence construction](../marked-annuli/incidence.md) and
the [reduction to a pair of frequency bands](../marked-annuli/profiles.md).
Those arguments use the divisibility assumptions at each large prime
separately. They work unchanged. We explain the substitutions throughout
the remaining estimates.

Choose $`\alpha`$ strictly between the right and left sides of (1).
Take $`x_0\to\infty`$ with the reciprocal sum up to $`x_0`$ at least
$`\alpha L`$, where $`L=\log\log x_0`$. Use the same block as in
[Realization §1](../marked-annuli/realization.md#1-prime-blocks-and-truncations),

```math
R=\exp(L^8),\qquad
\mathcal B=\mathcal P\cap[R,x_0],\qquad
H=\sum_{p\in\mathcal B}1/p\ \ge\ \alpha L-O(\log L).
```

For the two fixed disjoint compact intervals, [the joint row
estimate](rows.md#2-a-joint-row-estimate) yields an operator norm bound

```math
\exp\big((1/2-(2-\sqrt2)\alpha+o(1))L\big) \tag{3}
```

for the sum of the matrix multipliers including their permitted
perturbations. The estimate is uniform on deleting any further subset
of reciprocal mass at most one. By our choice of $`\alpha`$ the
exponent coefficient is strictly negative. Fix $`C_0`$ in the size cutoff
$`b'\le b\le C_0H`$, putting the larger size on the left by taking adjoints
if needed. Choose the parameter $`\epsilon`$ of the matrices sufficiently
small at this fixed $`C_0,\alpha`$. Indeed
$`s_L^{-b}s_R^{-b'}\le (1-\epsilon)^{-2C_0H}`$, so the size multiplier
preserves exponential decay.

The [local annulus formulas](../marked-annuli/annuli.md#3-exact-prime-projections)
and [compression to a common contraction for each subset](../marked-annuli/annuli.md#4-passing-to-one-contraction-per-subset)
use only those matrices. Consequently the completed pairing has
the bound in equation (7) there with the factor $`e^{-.07H}`$ replaced
by $`e^{-cL}`$ for some $`c>0`$. For arbitrary subcollections the rough
bound in equation (8) still holds with $`\exp(O_{\epsilon,C_0}(L))`$.
The [realization in the limiting Gram spaces](../marked-annuli/realization.md#2-realizing-a-change-of-annulus)
uses no further prime distribution hypothesis. In particular in its
§5 use (3) for $`H_J\le1`$. For $`H_J>1`$ the rough bound times the
loss from (24) costs $`O(\exp(O_{\epsilon,C_0}(L))/R)`$, tending to zero.
All sums over sizes still have only polynomial cost in $`L`$.

The [insertion bounds](../marked-annuli/insertions.md) apply with
$`H_0=L`$ unchanged. The truncation error beats $`\exp(O(L))`$ and the
loss $`\exp(O_{\epsilon,C_0}(L+L^5))`$ in summing the inserted terms is
still absorbed by $`\sqrt R`$. Thus the original pairing vanishes between
the two intervals on sending $`C_0`$ to infinity. As in
[the real reduction](../marked-annuli/profiles.md#3-the-real-tests)
this implies invariance under simultaneous real scaling. The
[physical size bound](../marked-annuli/incidence.md#4-a-size-bound-in-the-original-variables)
then forces its vanishing. The final passage to arbitrary selections,
weights, intervals, election and approximation is exactly the one at
the end of [the cited proof](../marked-annuli/README.md#2-proof).
This proves (2).

## 3. Checks

Run the [finite tests](check.py) with Python 3.10 or later and assertions
enabled.

~~~sh
python3 -IB check.py
~~~

There are 12,288 discrete row estimates including 10,240 strict
improvements over summing separate maxima, 6,400 kernel inequalities,
1,024 subset bounds and 5,001 threshold comparisons. These tests
illustrate the estimates. The limit proof is independent of them.

OpenAI Codex and collaborating AI agents developed this argument and
the checks under human direction. The project [license](../../../LICENSE)
covers code and excludes the written mathematics.
