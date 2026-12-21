# Small relations with polynomially bounded ratios

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

We extend the [subpower relation estimate](../harmonic-projections/README.md) to integer labels of unbounded size. For weights we assume a restriction on the prime factors of three relative gcds. For the probability of simultaneous hits at distinct centers we can dispense with that restriction.

## 1. Weights

Use three sets of at most $`N`$ distinct positive integers each, and on every participating triple a primitive integral equation

```math
\sum_{i=1}^3 a_i x_i=0,\qquad
a_1>0,\quad a_2 a_3\ne0,\qquad h=\max_i |a_i|.
```

For all permutations $`i,j,k`$ put

```math
G=(x_1,x_2,x_3),\qquad u_i=(x_j,x_k)/G,\qquad
D_{jk}=\max(x_j,x_k)/(x_j,x_k).
```

Here parentheses denote a gcd. Then $`u_i\mid a_i`$ since $`(u_i,x_i/G)=1`$. Require $`N^{1+\delta}\le D_{jk}\le N^C`$ on the participating triples, with fixed $`\delta,C>0`$.

**Theorem 1.** Give each such record weight $`0\le w\le1/h`$. At fixed $`x_j,x_k`$ require for each positive integer $`m`$ that

```math
\sum_{m\mid a_i/u_i} w\le1/m. \tag{1}
```

Suppose uniformly that

```math
\tfrac12(\log N)^{1/2000}\le\log h=o(\log N),\qquad
\prod_{p\notin\mathcal P}p^{\nu_p(u_i)}\le h^{o(1)}
  \quad (1\le i\le3), \tag{2}
```

where $`\mathcal P`$ is any common set of at most $`(\log N)^6`$ primes and can vary with $`N`$. Then $`\sum w=o(N^2)`$.

The equation is unique in this range, since the cross product of independent coefficient rows would have subpower entries and be parallel to the label vector. Fixed common factors in the weight bounds are harmless by rescaling. We use no additional cap at a prescribed slope.

The proof works on two scales.

* [Preparation](preparation.md) bounds the information in the three relative gcds, keeping all denominators that can carry substantial weight.
* [Paths](paths.md) increases the coefficients to arbitrary small fixed powers, controlling the variation of the reduced denominators at each vertex.
* [Fixed powers](powers.md) divides the labels by a common integer for the Fourier arguments. It retains the full family at the earlier scale for propagation of concentration, and transfers the resulting bounds on exceptional angles to the divided sets.

## 2. Expected scores

Assume the same pair height bounds and primitive equations with $`h=N^{o(1)}`$. Suppose either the minimum $`h`$ in use tends to infinity, or one of the three lists has additive energy $`o(N^3)`$, counting ordered equal sums of two labels.

Use time $`t`$ uniform modulo one and hits $`|x_i t-n_i|\le T/N`$ at a common real lift, with integer $`n_i`$ and fixed $`T>0`$. At each time use nonnegative measurable periodic scores per triple, supported on simultaneous hits at three distinct centers $`n_i/x_i`$ modulo one. Require for every pair of fixed labels a bound by a constant on the sum over all completions, at every time and in all three orders of the roles.

**Theorem 2.** If the prime condition in (2) holds whenever $`\log h\ge\tfrac12(\log N)^{1/2000}`$, the expected total score is $`o(1)`$.

Indeed $`a\cdot n=0`$ by integrality at these hits. The weights given by $`N^2`$ times the expected scores satisfy the individual bound and (1) up to fixed constants, by [the pair congruences](../rank-menus/hits.md#1-the-two-bounds-on-completions). For these bounds and for applying [the theorem for small relations](../rescaled-triples/README.md#1-statement) we may use $`N'=\lfloor N/(1+T)\rfloor`$, splitting the sets into boundedly many pieces to ensure list size $`\le N'`$ and radius $`\le1/N'`$. Theorem 1 in the original normalization handles $`\log h\ge\tfrac12(\log N)^{1/2000}`$. The remaining heights obey $`\log h\le(\log N')^{1/2000}`$ and the small relations theorem applies for growing minimum.

Under the energy alternative, each fixed equation has $`o(N^2)`$ solutions. Put the sparse list first and apply Cauchy to the representation counts of the third label by the first two. Their squared sum is at most the geometric mean of the additive energies of the first two lists, by another application of Cauchy to scaled difference counts. Thus bounded $`h`$ costs $`o(1)`$ in expectation. Let the cutoff grow sufficiently slowly before using the growing-minimum conclusion.

**Anchored form.** Suppose that for a reference integer $`v_0`$, the reduced ratios $`v/v_0=A_v/B_v`$ on the participating lists have $`A_v,B_v\le N^{C'}`$ for any fixed $`C'`$. Put $`L=\log N`$ and define

```math
\eta_p=N^{-1}\#\{v:\nu_p(v)\ne\nu_p(v_0)\},\qquad
\mathcal F=\{p:\eta_p\ge L^{-3}\},\qquad
b_v=\prod_{p\notin\mathcal F}p^{\nu_p(B_v)}. \tag{14}
```

Use the union of the three lists here. The same test works with any ambient list of $`O(N)`$ labels satisfying the same ratio bound and containing the participating labels. It suffices in Theorem 2 that $`b_v\le\exp((\log L)^2)`$ for each label of the triples above the indicated log height cutoff. Indeed $`\sum_p\eta_p\ll L`$, so $`|\mathcal F|\ll L^4`$. Pairs sharing any change at $`p\notin\mathcal F`$ number at most $`O(N^2 L^{-2})`$ by summing the squares. Discard these pairs by (1) at $`m=1`$. At the remaining triples the part of $`u_i`$ outside $`\mathcal F`$ is exactly $`b_{x_i}`$ by the valuation formula. Thus the prime condition holds with $`\mathcal P=\mathcal F`$.

## 3. Probability

**Theorem 3.** Keep the assumptions of §2 on the pair heights, equations and growing minimum or energy. Without any prime condition, the probability that some participating triple has hits at three distinct centers is $`o(1)`$.

See [the probability reduction](probability.md). Consequently the expected conclusion holds without the prime condition when the total scores are uniformly integrable. A fixed cap on the sum at each ordered pair of distinct centers suffices by [the distinct center estimate](../distinct-tails/README.md). This argument for arbitrary denominators uses probability, so it does not establish the unrestricted expected estimate for a cap per pair of labels alone.

These estimates leave open the single-grid question and the Lonely Runner conjecture.

## 4. Checks

With Python 3.10 or later and assertions enabled run

```sh
python3 -IB check.py
```

The [script](check.py) tests the denominator menus with a common scale $`2048!`$, compares 438,688 valuation losses with (11), and checks 38,490 corrected determinant identities. In 2,571 of those the extra factor in (13) is necessary for the stated divisibility. It also tests the conditional activation estimate on 82 nonempty projected rows. The replay supplies the counts. The asymptotic claims use the proofs.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
