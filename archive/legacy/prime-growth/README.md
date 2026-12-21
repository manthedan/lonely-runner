# Allowing a power of the logarithm in the mixed moment

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

The count of exceptional primes in [Moving prime powers](../prime-moving/README.md#1-the-count) can grow as a small positive power of $`\log y`$ through the primes up to $`y`$. We continue to allow arbitrary speed heights, arbitrary common factors of the progression and shared centers between different sparse elections used in the proof.

## 1. The result

Let $`N\to\infty`$ and take time uniform modulo $`N!`$. In a list $`W=W_N`$ of at most $`N`$ distinct positive integers with additive energy $`o(N^3)`$, elect the least speed at each rational center. Count two hits from arbitrary sublists, retaining that election, with scaled errors $`N(wt-n)`$ in intervals in a fixed bounded range depending on speed, position and $`N`$. Let $`Y`$ count ordered pairs of these hits at distinct centers, with limiting single means $`m_1,m_2`$.

Take one layer $`v_N(j)=s_Nj+h_N`$ of a [progression presentation](../pair-incidence/README.md#1-presentations-and-observations) in horizontal dimension at least two. Let $`T`$ count raw hits on any selection of positive labels in a fixed bounded horizontal box of positive volume. Use uniformly bounded horizontal weights, arbitrary intervals in a fixed bounded range for $`N(v_N(j)t-l)`$ and optional fixed divisibility $`m\mid l`$. Put

```math
e_{N,p}=\min(\nu_p(h_N),\min_i\nu_p(s_{N,i})),\qquad
a_p(w)=1_{\{\nu_p(w)>e_{N,p}\}},
```

taking infinite valuation at zero. Along a subsequence let $`\mu`$ be the weak limit of the profile measures placing mass $`1/N`$ at $`(a_p(w))_p`$ for each label in $`W`$, in the compact bit product.

**Theorem.** With $`\epsilon=10^{-20}`$ suppose

```math
\sum_{p\le y}a_p=O_a((\log y)^\epsilon)
  \quad(y\to\infty),\qquad\mu\text{-almost surely}. \tag{1}
```

Then in joint limiting laws

```math
\mathbb E[YT]=m_1m_2\,\mathbb E T. \tag{2}
```

The same extension to elections within finitely many such layers and approximation by sparse deletions holds as in [the earlier statement](../prime-moving/README.md#1-the-count).

In particular the theorem includes every bound polynomial in $`\log\log y`$, with no universal bound on that polynomial's degree. The exponent in (1) leaves room in the estimates. The unrestricted prime count and the purely sparse third moment remain open here.

## 2. Method

* [Reduction](reduction.md) recalls the limiting incidence and the moving prime levels. It specifies the active primes and normalized coordinates.
* [Scores](scores.md) and [the matched angle](matched.md) give a new normal approximation at the input. The only sum of first-shell lowerings needed on the input is of degree one. A commutator then controls the characteristic function at all bounded arguments. We require a lower bound on the score on each of a sequence of growing blocks.
* [The two initial factors](initial.md) place a second multiplier opposite the signed correction of [the telescoping argument](../prime-telescope/README.md). At separated frequencies they cancel the large row on the first shell and give a strict exponential saving.
* [Frequency comparison](comparison.md) carries this saving through the start of the telescope. Only the initial factors require complex frequency sampling. Later corrections use exactly the centers of their respective intervals.
* [The numerator test](numerators.md) identifies the second multiplier in the original variables with a weighted test of agreement with each column at the selected primes, up to a small error.
* [Concentration and interpolation](conclusion.md) use the law of a single sparse point with all the colors of a plane. This controls the new weighted sums for nonempty corrections. The empty correction gives an analytic function, exponentially small on a short positive interval. Interpolation recovers its value at zero.

## 3. Finite checks

Run [the exact checks](check.py) using Python 3.10 or later with assertions enabled.

~~~sh
python3 -IB check.py
~~~

The script checks 3,745 local identities and 42 row comparisons. There are 63,257 resets of numerator data, 7,855 of which change the election outcome, with 46,262 retained hits. It checks 20,120 shifts with 3,106 matching digits, 10,080 weights from the Chinese remainder theorem, a model of conditioning on one line with 30,720 observations in 3,072 cells and 377 interpolation identities. These finite checks are separate from the limiting estimates.

OpenAI Codex and collaborating AI agents developed the arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
