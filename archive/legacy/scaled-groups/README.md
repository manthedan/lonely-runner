# Mixed third moments for intervals of multipliers at polynomial height

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

In a sparse list built from long groups of consecutive multiples, shared centers can have two real scales. We recover the **sum** of their spectral frequencies from rational dilations. The resulting change of scale makes the selected progression window broad while keeping the sparse single means fixed. This supplies the mixed third moment without a lower bound on pair heights. The method also handles a combination of long groups and groups with bounded multipliers.

## 1. The theorem

Let $`W=W_N`$ consist of at most $`N`$ distinct positive polynomially bounded integers, with additive energy $`o(N^3)`$. Partition it into groups as follows, with positive integral bases $`b_i`$.

* In a short group the labels are $`b_i A_i`$, with $`A_i`$ a subset of a fixed finite set of positive integers.
* In a long group they are $`b_i[1,L_i]`$, using all integral multipliers from one through $`L_i`$. The least of these lengths tends to infinity when such groups are present.

Use [negligible loss across groups](../escaping-fiber/README.md#1-statement),

```math
\frac1N\sum_{v\in W}\frac1v
\#\{0\le n<v:\exists w<v\text{ in a different group with }v\mid nw\}
  \longrightarrow 0. \tag{1}
```

At a center $`n/v`$ elect the least label of $`W`$ having that center. Take time $`t`$ uniform modulo $`N!`$. Count elected hits with $`N(vt-n)`$ in bounded intervals. In the two positions the intervals may be different and may be empty. On short groups they can vary arbitrarily within a fixed bounded range. In long groups, at $`v=b_i a`$, choose the interval according to

* a group type from a fixed finite set, assigned arbitrarily to each group,
* a fixed finite interval partition of $`a/L_i`$ and
* the residue class of $`a`$ modulo a fixed integer $`M\ge1`$.

One can take a common refinement across the two positions. Write $`X_1,X_2`$ for these counts and $`Y`$ for their product on distinct centers only. Use $`m_1,m_2`$ for the limiting means along a joint extraction.

Take the [observed presentation and selection](../marked-profiles/README.md#1-counts-and-profiles) in horizontal dimension $`d\ge2`$. Thus on one fixed layer the speeds are given by $`s_N j+h_N`$ at horizontal indices $`j`$, with polynomial bounds in fixed windows. Use a raw count $`T`$ with arbitrary horizontal selection in a fixed bounded window, any uniformly bounded scaled intervals varying by label, and optionally $`m\mid n`$ on the numerator for a fixed $`m\ge1`$. Use a subsequence with profinite limits $`s,h`$ for the coefficients. Let $`\mathcal B`$ be the primes where every coefficient of $`(s,h)`$ vanishes modulo $`p`$. Assume

```math
\liminf_{B\to\infty}
  \frac{\sum_{p\le B,\ p\in\mathcal B}1/p}{\sqrt{\log\log B}}
  <\infty. \tag{2}
```

One can first divide the sparse speeds and the coefficients of this layer by any common divisor, scaling all group bases by this division when it divides them. In this use keep just the indicated layer, treating its offset as a single offset when the layer is nonzero. The group hypotheses apply after the division. Indeed the absence of bounded relations persists, and changing time by the common integral multiplier preserves the count laws.

**Theorem.** In each such joint limiting law,

```math
\mathbb E[YT]=m_1m_2\mathbb E T. \tag{3}
```

For the two sparse tests, modifications on $`o(N)`$ labels are harmless with the election unchanged. The group description of $`W`$ itself may also hold in approximation, as described in §2.

The theorem applies, for example, to the common centered width

```math
[-a_v,a_v],\qquad a_v=(1-\gamma_N v)_+,\quad \gamma_N\ge0
```

in either role. We explain this below. There is no hypothesis on the prime factors of the bases. The theorem concerns the third product in a limiting law. It gives no general model for the higher moments of sparse counts.

## 2. Proof and extensions

1. [The group representation](groups.md) realizes the conditional covariance under rational dilations. We include the allowed fixed residues in the long groups.
2. [Real frequencies](frequencies.md) uses the [two-frequency calculation](../escaping-fiber/spectrum.md) to recover one frequency on short groups and the unordered pair on long groups. The two cases have disjoint spectral supports.
3. [Changing the widths](widths.md) applies this to the covariance on the marked incidence. In the long groups the resulting real action, together with [concentration of the broad residual count](../marked-profiles/broad.md), proves (3).

Here are details of the approximations. In a group description after deletion, elect on the retained list. Suppose for every $`\epsilon>0`$ we can pass to a further subsequence of any subsequence, delete at most $`\epsilon N`$ sparse labels and satisfy the hypotheses there. Allow the fixed bounds and partitions to depend on $`\epsilon`$. We may also change interval endpoints on the retained labels with total change in lengths of symmetric differences at most $`\epsilon N`$. Keep a uniform enclosing interval throughout and impose (2) on each such extraction. The original count in (3) still uses its initial election.

Indeed a change in an election at a center requires loss of its original winner. A new winner hitting in the enclosing interval implies this removed label also hits at that center in the enclosing interval, by nesting. Thus each single count changes by at most twice the number of deleted original winners hitting in the enclosing interval, plus the number of hits on the symmetric differences in the new election. Each bounding count has conditional second moment $`O(\epsilon)`$ in the limiting law given the ordinary observations, by [the unmarked pair theorem](../slope-colors/README.md#1-statement), splitting the symmetric differences into a bounded number of intervals. The original counts and the new counts have bounded conditional second moments there. Conditional Cauchy–Schwarz, also using that the diagonal is the count with intersected intervals, bounds the conditional expected change of the pair by $`O(\sqrt\epsilon)`$. Multiply by the full ordinary bounding count for $`T`$, with bounded expectation. This proves (3) by sending $`\epsilon`$ to zero. If common division is used, estimate the deletion errors first on the original lists and presentation, then apply (3) to the new count law after division.

For the centered widths on the long groups use the type parameter $`\gamma_N b_i L_i`$. Above a large cutoff $`K`$ all nonzero intervals in that group use $`a\le L_i/K`$, so this tail costs $`O(N/K)`$ in total interval change. Below the cutoff, fixed meshes for the parameter and for $`a/L_i`$ give arbitrarily small uniform errors in endpoints. The same proof works for any finite number of such families by refining their types.

## 3. Checks

Run [the finite test](check.py) with Python 3.10 or later and assertions enabled. It tests the denominator transport including the unit residues, the covariance for finite long groups, and the two scales of the real action. The limiting proof is independent of the test.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
