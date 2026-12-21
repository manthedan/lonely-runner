# Mixed paths and an exponent margin above four elevenths

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

## 1. Results

Write $`[w]=\lim\log_N|w|`$ along subsequences as $`N\to\infty`$, and use $`\lesssim`$ and $`\asymp_*`$ for upper bounds and two-sided comparisons allowing factors $`N^{o(1)}`$.

**Theorem 1.** There exists an absolute $`\epsilon>0`$ such that the following statement holds for $`\alpha=4/11+\epsilon`$. Let

```math
P,h\ge1,\qquad [P],[h]\le\alpha,\qquad
Y=Nh,\qquad X=YP,\qquad K=hP^2.
```

Take $`\asymp_*K`$ rows $`x`$ on the circle with spacing $`\gtrsim1/X`$. Assume [the assignment bound](../dense-completion/assignments.md#1-an-assignment-ratio) with some fixed exponent $`c_0>0`$. This means that for every finite family of pairs $`(e,U)`$ with $`e`$ a positive integer and $`U\ge1`$, the arcs of radius $`U/X`$ about all fractions with denominator $`e`$, taken over the family, cover at most

```math
\lesssim N^{-c_0}\left(K+\sum e U\right) \tag{1}
```

rows. Choose $`\lesssim h\ell^2`$ bins from a partition of the circle into equal intervals of width $`\asymp_*1/Y`$, where $`1\le\ell\lesssim P`$. Join a row $`x`$ to the bin containing $`p x`$ modulo one for $`\gtrsim\ell`$ distinct positive integer labels $`p\asymp_*P`$ there, using only chosen bins. Then $`\ell\lesssim1`$.

We give two consequences with the same $`\alpha`$, decreasing $`\epsilon`$ if needed and taking $`\alpha<.37`$.

**Corollary 2.** Both [theorems of Double Angles](../double-angles/README.md#1-results) hold for $`H^{1/\alpha}\le N\le H^C`$, for fixed $`C>3`$. In particular if $`V\subseteq[1,N^{1+\alpha}]`$ has at most $`N`$ positive integers with

```math
E(V)=\#\{(a,b,c,d)\in V^4:a+b=c+d\}\le N^{3-\kappa}
```

for fixed $`\kappa>0`$, take uniform $`t\bmod1`$ and count hits $`(v,n)`$ with $`v\in V`$, $`n\in\mathbb Z`$ and $`|vt-n|\le1/N`$. The expected number of ordered triples of hits at three distinct centers $`n/v\bmod1`$ equals $`(2|V|/N)^3+o(1)`$. In particular the probability of no hit is bounded below by a positive constant for all sufficiently large $`N`$.

Indeed apply the [transfer in Double Angles](../double-angles/transfer.md). Its strict scale comparisons continue to hold as in [Four Elevenths §1](../four-elevenths/README.md#1-result) since $`1/\alpha>2.6`$. Its graph lemma uses $`1\le h,P\le H`$ and assumes a squared occupancy estimate implying (1), by Cauchy–Schwarz as in [Four Elevenths Scales §2](../four-elevenths/scales.md#2-putting-a-small-divisor-first). Explicitly, failure of (1) for every power would give $`\gtrsim K`$ rows near reduced fractions with $`\lesssim K/(Q U)`$ denominators of size $`\asymp Q`$, at error $`\lesssim U/X`$, with $`Q U\lesssim K`$. This contradicts the squared bound. For the example take $`H=N^\alpha`$.

**Corollary 3.** In the [weighted relation setting of Branch Parity](../branch-parity/README.md#1-results) with coefficient exponent $`\gamma`$ and reduced height exponent $`\mu`$, if

```math
0<\gamma,\qquad 1+\gamma<\mu\le 1+\alpha,
```

the total weight is at most $`N^{2-\xi}`$ eventually for some fixed $`\xi>0`$. Indeed [the reduction to one list](../prime-paths/README.md#2-graph-form) requires Theorem 1 only with $`[h]\le\mu-1`$ and $`[P]\le\gamma`$.

These results leave the general single-grid and exact Lonely Runner questions open. No numerical value for the exponent margin is asserted.

## 2. Proof guide

1. [Normalization](normalize.md) reduces to multipliers that are primes and to two possible ranges of row degree. This uses the estimates in [Branch Parity](../branch-parity/README.md) inside the proof for paths of length four.
2. [Two preimages](systems.md) describes the same finer cells for two types of edges. A selected pair uses two labels from one row. An unrestricted pair keeps the first label, allowing the other prime to be arbitrary at the row.
3. [Four steps](candidates.md) counts paths with selected edges in the middle and possibly unrestricted edges at the ends. In the main range it gives exact rational values on many selected edges. There is also an equality case with many residues at a single vertex.
4. [High row degree](dense.md) uses only selected edges. Transferring the assignments through both preimages gives either a shared class or a family contradicting (1).
5. [At the limiting degree](mixed.md), mix selected and unrestricted pairs at a common coarser cell. [The path count](counts.md) identifies the cases in which the unrestricted endpoints suffice on their own and those in which we use the selected middle edges.
6. In the equality case, [transport of residues](residues.md) along selected edges gives many rich affine maps. An inverse theorem of Murphy and a count of loops give a rational prescription on the same set of labels that the initial selection ruled out.

The argument combines the assignment and entropy bounds in [Dense Completion](../dense-completion/README.md) with an inverse theorem for rich affine maps.

## 3. Checks

With Python 3.10 or later and assertions enabled, run

~~~sh
python3 -IB check.py
~~~

The [finite checks](check.py) exercise 7,680 lifted branches, 12,280 projected fractions, 13,824 path records, 160 counts of common neighbors and 2,156 comparisons of terminal residues. They also test 783 choices of scale parameters. The proof treats arbitrary scales and lists.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
