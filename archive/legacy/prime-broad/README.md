# A divisibility requirement on the sparse pair and its progression

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

We prove the mixed third moment for every progression in the setting below when the number of small primes on a typical sparse label is at most a finite multiple of $`\log\log y`$. This includes limiting independent divisibilities with probabilities $`1/p`$. We also prove a support condition on discrepancies without imposing this count bound.

## 1. The mixed count

Use the [prime-count setting](../prime-telescope/README.md#1-statement), dropping the hypotheses on the coefficients and sparse profiles. Thus $`W=W_N`$ consists of at most $`N`$ distinct positive integer speeds of additive energy $`o(N^3)`$. At each rational center $`n/w`$ elect the least speed in $`W`$ giving that center. Use two tests of elected hits with $`N(wt-n)`$ in intervals depending on the speed, in a fixed bounded range. Write $`Y`$ for the ordered count on **distinct** centers and $`m_1,m_2`$ for the limits of the single means.

Take one layer of a [progression presentation](../free-colors/README.md#1-substitution-lemma) of horizontal dimension at least two. The speed at index $`j`$ is $`v_N(j)=s_Nj+h_N`$, in integral horizontal coordinates with integral coefficients. Let $`T`$ count raw hits on any selection of positive labels in a fixed horizontal window. Allow uniformly bounded horizontal weights, arbitrary intervals in a fixed bounded range for $`N(v_N(j)t-l)`$ at each label and a fixed divisibility $`m\mid l`$. Take polynomial height bounds on the speeds in $`W`$ and in fixed presentation windows. Use time uniform modulo $`N!`$ and work in joint limiting laws.

Pass to any subsequence with a weak limit $`\mu`$ of the measures assigning mass $`1/N`$ to each profile $`(1_{\{p\mid w\}})_p`$ in the compact bit product over primes.

**Theorem 1.** Suppose that for $`\mu`$-almost every profile $`\xi`$,

```math
\limsup_{y\to\infty}\frac{\sum_{p\le y}\xi_p}{\log\log y}<\infty.
\tag{1}
```

Then

```math
\mathbb E[YT]=m_1m_2\,\mathbb E T. \tag{2}
```

The conclusion also holds with an election within a selection on finitely many layers of the presentation. Approximation by deletion of arbitrarily small proportions of the sparse list on further subsequences is allowed, retaining the original election in (2).

For example (1) holds for independent bits of probabilities $`O(1/p)`$ by [the prime-count example](../prime-telescope/README.md#1-statement). We allow all dependencies consistent with (1), all shared centers in the sparse list, arbitrary prime powers on the labels and arbitrary common divisors of the progression coefficients within the polynomial bounds. This is an instance of [(5) in the subcover calculation](../mixed-subcover/setup.md#2-counts-and-conditioning). The mixed identity at unrestricted prime counts and the pure sparse cubic remain separate questions.

## 2. The support condition

For this statement use two sparse sublists with the original election and take fixed intervals on each sublist and a fixed vertical interval $`J`$ for the progression. Use a bit selection on that layer in a bounded horizontal box, including any sign requirement in the selection.

Take any set of primes $`\mathcal P`$. For each $`p\in\mathcal P`$ take a fixed integer $`k_p\ge1`$ such that $`p^{k_p}`$ divides every coefficient of $`v_N`$ eventually. Record on each sparse sublist

```math
\beta_p(w)=\min(\nu_p(w),k_p)
  \quad(p\in\mathcal P).
```

Pass to limits of their profile measures $`\mu_1,\mu_2`$ with mass $`1/N`$ per label and of the counts for all cylinder restrictions. For two cylinders $`A_1,A_2`$ let $`\Delta(A_1,A_2)`$ be the difference in (2), recomputing the means with those restrictions.

**Theorem 2.** There exists a bounded measurable kernel $`K`$ with

```math
\Delta(A_1,A_2)=\int_{A_1\times A_2}
K\,d(\mu_1\otimes\mu_2).
```

Almost everywhere for the product measure on the set where $`K\ne0`$, **each** of the two profiles satisfies

```math
\sum_{\substack{p\in\mathcal P\\
\beta_p<k_p}} \frac1p<\infty. \tag{3}
```

Thus a discrepancy requires that both sparse labels meet essentially all the indicated common divisibilities in the sense of (3). This adds a requirement even on profiles with the same shortfall at each prime, which pass the [earlier comparison between two profiles](../marked-profiles/README.md#2-the-restriction).

## 3. Deducing Theorem 1

Take a further subsequence on which all coefficients stabilize modulo each fixed prime. Use $`\mathcal P`$ consisting of the primes where every coefficient stabilizes to zero. If $`\sum_{\mathcal P}1/p`$ is finite, [the primitive coefficient case](../prime-telescope/README.md#1-statement) with the complementary set gives (2), since the restricted counts in (1) can only decrease.

Otherwise apply Theorem 2 with $`k_p=1`$ throughout $`\mathcal P`$. Each profile satisfying (1) has $`\sum_{p:\xi_p=1}1/p<\infty`$, for example by dyadic summation. The limiting profile of either sublist projected on $`\mathcal P`$ is dominated by the projection of $`\mu`$. Thus (3) fails almost everywhere and $`K=0`$. This proves (2) for fixed intervals and sublists.

Linearity, mesh approximation and the same [passage to structural winners and small deletions](../marked-annuli/README.md#2-proof) give all the assertions. That argument uses conditional moments before the selection to dominate interval errors, and tests finitely many proportional competitors by horizontal restrictions and divisibilities before exhaustion. The change from a deletion of at most $`\epsilon N`$ sparse labels costs $`O(\sqrt\epsilon)`$ in conditional $`L^1`$ on the pair before multiplication by the ordinary enclosing progression count.

## 4. Proof of Theorem 2

* [A common center](shared.md) has constant conditional mean even after observing two column marks. We approximate the intersection of two elections by differences of decreasing masks, cutting off the number of comparable candidates at a center.
* [Broad windows](average.md) gives two summable bounds on dyadic prime blocks. For two enlarged sparse windows we use conditional concentration along parallel lines of the structural lattice. With one smaller sparse list the common-center lemma permits averaging across the different lists.
* [Projection](shifts.md) tests the incidence form with a shift average at a prime. After changing time, this produces just the counts estimated on the prime blocks.
* [Support](support.md) proves that on any rectangle of profiles giving a discrepancy, the sum of the same projections must grow with the reciprocal sum of primes where a typical exponent is too small. This proves (3).

## 5. Finite checks

Run [the diagnostic script](check.py) with assertions enabled on Python 3.10 or later.

~~~sh
python3 -IB check.py
~~~

It checks 38,250 shared-center decisions including 4,566 retained and 281,520 comparisons for monotonicity. The projection checks cover 8,676 low labels, 4,668 first shells and 9,036 higher shells, with 8,076 nonzero projected high tests. The remaining checks cover 6,480 local forms, 1,620 commutator coordinates, 200 ordered estimates, 6,724 simultaneous divisibility counts and 56 gcd sums. The computations test finite identities. The assertions on limiting incidences and summability use the proofs.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
