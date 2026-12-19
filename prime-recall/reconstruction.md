# Reconstruction

[Main result](README.md) · [Prime products](dictionary.md) · [Disclosed counts](counts.md)

## 1. Comparing completions

Take a coupling as in [Disclosed counts §2](counts.md#2-what-equality-of-the-observations-implies). Almost surely the following argument holds for every active point $`x`$ in the first process. Choose $`t,\alpha`$ as in [(5)](dictionary.md#3-the-dictionary) with the discarded mass bound (4) less than $`1/2`$. Put $`\lambda=\lambda_x`$.

In the first process the exceptional point for this reference label is exactly $`x`$ at every sufficiently large scale. Indeed its time lies in the growing window, its label matches every product and (6) has at most one solution there. Thus the unthinned count $`N_S^1`$ of [§1](counts.md#1-counts-for-a-candidate) omits $`x`$. We have

```math
\liminf_n\int 1_{\{N_S^1=0\}}\,d\mu_n^\alpha(S)>0. \tag{10}
```

This follows directly from (5) with $`s_y-s_x`$ in the test, and remains true with $`s_y`$ itself. Indeed the same boundary estimate as for (9) applies to undisclosed as well as disclosed points.

Suppose first there are infinitely many dyadic scales without an exceptional point for $`\lambda`$ in the second process. This also means it has no point with this exact label, since any fixed point of that label would be exceptional eventually. Thus on these scales the disclosed counts of (8) and (9) agree in their deletion conventions, in each process. By (8) on both sides and (9),

```math
\int\big(r^{N_S^1}-r^{N_S^2}\big)\,d\mu_n^\alpha(S)\to0
```

along this subsequence, for all $`r`$ as in [binomial inversion](counts.md#3-binomial-inversion). Therefore the two masses at zero approach one another. But $`N_S^2\ge1`$ on every term by the cover in that projection. This contradicts (10).

Hence the second process has an exceptional point at every sufficiently large dyadic scale. By [uniqueness on adjacent scales](dictionary.md#4-large-agreement) it is the very same point at all these scales. Write $`y`$ for it. Its label is exactly $`\lambda`$ by the last assertion there. This is why the dictionary uses both a long range of indices and repeated draws at each fixed prime.

Now (8) and (9) again use precisely the same deletions, omitting $`x`$ in the first process and $`y`$ in the second. Applying binomial inversion as above, we get positive mass at zero in the second process at every sufficiently large scale. In such a test, by the projected coverage, $`y`$ alone covers the test time. It is then active. Indeed the other closed intervals are locally finite with bounded lengths and therefore miss a neighborhood of the test time. Coverage forces $`y`$ to cover that entire neighborhood. In particular equality with an endpoint causes no problem.

This proves the matching of the active labels in both directions by symmetry. All statements are almost sure jointly with the independent dictionary, so also in the coupling alone.

## 2. Measurable recovery

Take two conditionally independent copies given the observed sequence, allowing first an independent integer shift of its indexing with positive probability on every integer. These are standard Borel observations and the equality of the two countable sets of labels is a measurable event, by enumerating the points in each process. By §1 the event has probability one.

For an explicit measurable enumeration, let $`\mathcal O`$ be the observation field. On $`K`$ form the finite random measure

```math
H=\mathbb E\left[
  \sum_{x\text{ active}}e^{-|s_x|}\delta_{\lambda_x}
\,\middle|\,\mathcal O\right].
```

Its total mass has finite expectation, at most $`2c`$. For almost every first copy, almost every conditional second copy has exactly its set of active labels. Integrating the second copy gives $`H`$ supported on this countable set, with positive mass at each of its members. The atom set of $`H`$ can be enumerated measurably by decreasing mass with ties broken by the usual coordinate order in the countable sequence of residues. For instance at any fixed positive mass threshold the finite set can be read by following the nested residue cylinders of masses above that threshold, using a weak inequality throughout.

The recovery holds for each fixed integer shift of the observations because the random shift gives each positive probability. Their countable intersection permits any shift on the same realization. This proves [Theorem 1](README.md#2-what-can-be-recovered).
