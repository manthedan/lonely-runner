# Mixed third moments up to a prime-count coefficient of one

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

The number of distinct small primes on a typical sparse label can
approach the ordinary benchmark $`\log\log y`$ from below. We prove
the mixed third moment when the shortfall dominates
$`\sqrt{(\log\log y)\log\log\log y}`$. The argument works with
arbitrary shared centers. For instance it covers limiting independent
Bernoulli divisibilities of means $`\kappa/p`$ for every fixed
$`\kappa<1`$ with primitive progression coefficients.

## 1. Statement

Use [the mixed count setting](../prime-counts/README.md#1-statement).
Thus $`W=W_N`$ consists of at most $`N`$ distinct positive speeds with
additive energy $`o(N^3)`$. At every rational center $`n/w`$ elect the
least speed in $`W`$ giving that center. Take intervals for the scaled
errors $`N(wt-n)`$ separately at each label, all within a fixed bounded
range. Denote by $`Y`$ the ordered pair count at distinct centers for
two such tests and by $`m_1,m_2`$ the limiting single means.

On one layer of a [progression presentation](../free-colors/README.md#1-substitution-lemma)
of horizontal dimension at least two let $`v_N(j)=s_N j+h_N`$ have
integral coefficients. Use $`T`$ for the raw count on an arbitrary
selection of positive labels in a fixed horizontal window, with
uniformly bounded horizontal weights. Allow arbitrary intervals in
a fixed bounded range for $`N(v_N(j)t-l)`$ and an optional condition
$`m\mid l`$ for fixed $`m\ge1`$. Take time uniform modulo $`N!`$, and
assume polynomial bounds on the speeds in $`W`$ and on fixed windows
in the progression.

Let $`\mathcal P`$ be a set of primes such that for each fixed
$`p\in\mathcal P`$ at least one coefficient of $`v_N`$ is eventually
a unit modulo $`p`$, allowing the unit coefficient to vary with $`N`$.
Assume along a sequence $`x\to\infty`$ that

```math
\sum_{\substack{p\le x\\p\notin\mathcal P}}1/p
  =O(\sqrt{\log\log x}). \tag{1}
```

All primes work if the coefficients have gcd one.

Use any subsequence in $`N`$ such that the measures giving mass $`1/N`$
to each sparse divisibility profile
$`(1_{\{p\mid w\}})_{p\in\mathcal P}`$ have a weak limit $`\mu`$ in
the compact product. For a profile $`\xi`$ set

```math
b_y(\xi)=\sum_{p\in\mathcal P,\ p\le y}\xi_p,\qquad t=\log\log y.
```

**Theorem 1.** Suppose that for $`\mu`$-almost every $`\xi`$,

```math
\frac{t-b_y(\xi)}{\sqrt{t\log t}}
  \longrightarrow +\infty
  \qquad(y\to\infty). \tag{2}
```

Then in every joint limiting law along this subsequence with
converging means,

```math
\mathbb E[YT]=m_1m_2\,\mathbb E T. \tag{3}
```

One may include a structural election on finitely many layers
if each satisfies the hypotheses. The conclusion persists under
approximation by deleting at most $`\epsilon N`$ sparse labels on
a further subsequence of every subsequence for every $`\epsilon>0`$,
keeping the original election in (3).

In particular $`\limsup b_y(\xi)/t<1`$ almost surely suffices.
For an example approaching one, take independent Bernoulli profile
entries on all primes with means, for all sufficiently large $`p`$,

```math
\frac1p\left(1-\frac{\log u}{\sqrt u}\right),
  \qquad u=\log\log p.
```

By the reciprocal prime estimate, already the primes in $`t/2\le u\le t`$
give a deficit $`\gg\sqrt t\log t`$ in the expected count relative
to $`t`$. The probability of losing half this deficit is
$`O(\exp(-c\log^2 t))`$ for some $`c>0`$, since the centered exponential
moment at $`0<v<1`$ is at most $`\exp(O(v^2 t))`$ by independence.
Use $`v`$ a small multiple of $`(\log t)/\sqrt t`$ and apply
Borel–Cantelli at integer $`t`$, then monotonicity. This proves (2)
and also proves it with smaller means. One can take mixtures or
absolutely continuous changes of these laws, or use
[the square construction](../prime-counts/README.md#1-statement)
with adjusted frequencies to realize the example.

Independent Bernoulli entries of means $`1/p`$ on all primes do not
satisfy (2), by Chebyshev's inequality. The theorem leaves that
case, unrestricted profiles and the pure sparse cubic open. It
concerns [(5) of the mixed setup](../mixed-subcover/setup.md#2-counts-and-conditioning).
For arbitrary common divisors of the structural coefficients see
[the weighted score](../prime-weights/README.md).

## 2. Strategy

The [earlier prime-count theorem](../prime-counts/README.md) uses
one exponential test across all the primes. Its estimate at parameter
one requires the limiting prime-count coefficient below about $`0.481`$.
Here we allow (2) by stopping that test.

* [Scores on successive prime ranges](scores.md) separates small
  parameters on the original tests from an operator norm bound
  on the subspace with few nonintegral coordinates.
* [The sum over candidate frequencies](rows.md) uses the exponential
  moment at parameter one only on a very short range at a time.
  Its error is small in angular mean square. The earlier ranges
  use the cap preceding the first crossing, together with (2).
* [The matched input](input.md) shows that a randomly chosen
  crossing level gives a continuous test with positive response.
* [The application](application.md) transfers the tests through
  the marked incidence and proves (3).

## 3. Finite checks

Run [the checks](check.py) with Python 3.10 or later and assertions
enabled.

~~~sh
python3 -IB check.py
~~~

The script tests 960 lowering bounds and 4,800 factors in nilpotent
exponentials. It checks 5,524 capped exponents, 20,150 mesh
cancellations and 972 sampling inequalities. It compares the
integrated first-crossing expansion with the final maximum on
729 paths and 29,160 cells, with 6,180 cells accounting for a
positive length of crossing levels. These finite identities
supplement the limit arguments.

OpenAI Codex and collaborating AI agents developed this argument
and the checks under human direction. The project [license](../../../LICENSE)
covers code and excludes the written mathematics.
