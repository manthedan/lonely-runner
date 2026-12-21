# Short primitive relations above the critical scale

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

A bound of order $`N^2 H`$ up to subpower factors is available for short relations among three integer lists when the reduced label height exceeds $`NH`$. We show that many primitive records at three comparable coefficient sizes then force a common centered progression of rank at most two. No energy condition, pair gcd condition, divisor bounds on the family or exclusions on individual lists are needed.

## 1. The result

Use $`\lesssim,\gtrsim,\asymp_*`$ for comparisons allowing uniform subpower factors in $`N`$, and $`[b]`$ for a limiting exponent $`\lim\log_N|b|`$ on a subsequence. Let $`\sigma`$ be the absolute exponent in [Active Lifts](../active-lifts/README.md#1-results), with $`4/11<\sigma<.37`$. Fix $`0<\alpha<\beta`$ satisfying one of the following rows.

| Coefficient exponent | Height exponent above one |
| --- | --- |
| $`\alpha<\sigma`$ | $`\beta\le\sigma`$ |
| $`\alpha<4/11`$ | $`\beta\le5/11`$ |
| $`\alpha<5/14`$ | $`\beta\le11/14`$ |
| $`\alpha<6/17`$ | $`\beta<1`$ |

Take three lists, each of at most $`N`$ distinct positive integers of polynomial size. Let $`H=N^\alpha`$ and use records

```math
(x,y,z,A,B,C),\qquad A x+B y+C z=0,\qquad
|A|,|B|,|C|\asymp_* H,\qquad
  \frac{\max(x,y,z)}{\gcd(x,y,z)}\asymp_*N^{1+\beta}, \tag{1}
```

where $`x,y,z`$ come from the respective lists and $`A,B,C`$ are integers. A coefficient vector is primitive when $`\gcd(A,B,C)=1`$.

**Theorem 1.** If there are $`\gtrsim N^2 H`$ records (1) with primitive coefficient vectors then there is a single progression

```math
\{a j+b k:\ j,k\in\mathbb Z,\ |j|\le I,\ |k|\le J\},
  \quad a,b\in\mathbb Z,\quad (2I+1)(2J+1)\lesssim N \tag{2}
```

containing $`\gtrsim N`$ labels of each list. The nonnegative integer bounds $`I,J`$ may include zero. No properness is imposed.

Equivalently, if no such progression with volume at most $`N^{1+\kappa}`$ contains $`N^{1-\kappa}`$ labels of each list for a fixed $`\kappa>0`$, the count is at most $`N^{2-\delta}H`$ for some fixed $`\delta>0`$ eventually. Indeed failure of any power saving gives a subsequence with the subpower lower bound, and failure of the subpower conclusion can likewise be taken at fixed tolerance.

**Corollary 2.** The same conclusion holds allowing any coefficient content at most $`H N^{-\epsilon}`$ for fixed $`\epsilon>0`$. Take a dyadic band of contents $`s`$ contributing $`\gtrsim N^2 H`$ in (1), then one $`s`$ contributing $`\gtrsim N^2 H/s`$. On division by $`s`$ these are primitive records with common coefficient exponent $`\alpha-[s]\ge\epsilon`$ after taking a subsequence. The row of the table still applies. This argument also gives the fixed power formulation by the preceding subsequence criterion.

## 2. Location of the records

**Theorem 3.** Under the hypotheses of either result, start with any designated family of $`\gtrsim N^2 H`$ such records, without repetitions. A single progression (2) contains all three labels of $`\gtrsim N^2 H`$ records of the designated family, and each list supplies $`\gtrsim N`$ different labels on these records.

On any such progression containing a record, the map $`(j,k)\mapsto a j+b k`$ is injective even with both lengths enlarged by $`N^{\beta-o(1)}`$, with suitable subpower slack. On every captured record the two rows of coordinates separately satisfy the given relation, and any two of the three vectors of coordinates are linearly independent.

The count threshold is sharp up to subpowers, as shown by [an example](example.md). The conclusions concern raw records. A population of order $`N^{1-o(1)}`$ need not have positive limiting density.

## 3. Unequal coefficients and actual hits

[Lemma 4](unequal.md#1-the-count) gives a power saving without any structural exclusion when the coefficient exponents are unequal. It also holds for all multiples, in the larger range (19) there.

For the next result retain the same lists, $`\alpha,\beta`$ and table as in Theorem 1. A simultaneous hit uses a real lift of uniform time $`t\bmod1`$ and integers $`n_i`$ with

```math
|v_i t-n_i|\le K/N,\qquad (v_1,v_2,v_3)=(x,y,z),
```

where $`K>0`$ is fixed. Use nonnegative measurable periodic scores on the ordered triples of hits, with the usual simultaneous shifts of the numerators when the time lift changes. Require the following on their support.

* The first two centers differ, $`n_1/x\ne n_2/y`$. For each time and each fixed $`x,y`$ the total score over completions is at most $`K`$.
* With $`G=\gcd(v_1,v_2,v_3)`$ the reduced height satisfies $`D_0=\max_i v_i/G\asymp_*N^{1+\beta}`$.
* The label vector has a primitive integral normal $`m`$ with no zero entry and $`\max_i|m_i|\asymp_* H`$.

**Theorem 5.** The expected total score is at most $`N^{-\delta}`$ for some fixed $`\delta>0`$ eventually. The position pair for the cap may be chosen by any fixed permutation. One may partition the scores into a bounded number of families using different choices.

There is no requirement of comparable individual coefficients, a lower bound on pair heights, an upper bound on pair gcds relative to $`G`$, or an energy saving. In particular this applies when the normal is the primitive part of $`(v/G)\times n`$. The strict gap $`\alpha<\beta`$ is important.

## 4. Proof guide

* [Grids](grids.md) fixes the triple gcd and extracts a progression directly when any one list has many records on a grid.
* [Centers](centers.md) expands the primitive cutoff and controls terms with at least two selected centers. [High counts](high.md) and [Assignments](assignments.md) bound the remaining large values.
* [Cutoffs](cutoffs.md) estimates the low contribution and proves Theorem 1.
* [Location](location.md) captures many designated records, proving Theorem 3. [The example](example.md) gives a matching lower count.
* [Unequal coefficients](unequal.md) and [hit scores](scores.md) give Lemma 4 and Theorem 5.

These results leave the single-grid question and the Lonely Runner conjecture open.

## 5. Checks

Run the [finite diagnostics](check.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check.py
```

The replay includes 13,824 cube-root averages, 1,200 cutoff identities, 19,526 Ramanujan sums and 11,664 overlap comparisons. It tests the lattice bound and scalar divisibility on 549 congruences and constructs 6,042 primitive records with 24,168 displacements, including 6,064 with a shared factor in (24). The checks address finite formulas. The asymptotic estimates use the proofs.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
