# Moving the first speed in sparse pair estimates

**AI-assisted research preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We improve the shape exponent $`2+\epsilon`$ of [Conditional sparse pairs](../slope-common/README.md) to $`2-\theta_d`$ with $`\theta_d>0`$ for every fixed horizontal dimension $`d\ge2`$. We use the two-speed calculation of that paper. The new input averages a system of three congruences over the speed at its first center. Moving this speed through an integer linear form changes one coefficient in the equations. In the only range where the earlier counting bounds could be attained, the remaining equations give incidences between points and lines in a plane.

## 1. Statement

Keep the hypotheses and notation of [the previous result §1](../slope-common/README.md#1-statement). Thus $`W_N`$ has at most $`N`$ distinct positive integer speeds and meets every generalized arithmetic progression of bounded rank and volume $`O(N)`$ in $`o(N)`$ speeds, uniformly for fixed bounds. At each center $`m/v`$ elect the smallest speed having that center. Election in a given containing list is allowed. Use uniform time modulo $`N!`$. In interval families $`I_v,J_v`$ in a fixed bounded range use the errors $`N(vt-m)`$. Let $`Y_{I,J}`$ count ordered pairs at distinct centers of winning hits with the respective errors in their intervals.

Take a joint limit with first means $`m_I,m_J`$. Observe the ordinary lattices, offsets and fixed principal levels of finitely or countably many pairwise noncomparable presentations as in [the sparse pair criterion](../cusp-pairs/README.md#1-statement), without its extra tail condition (T). The horizontal dimensions are bounded and at least two. Keep its no-bounded-relation assumption with offsets. Write $`Z`$ for the joint limiting observation. At a factor of horizontal dimension $`d`$ the underlying linear lattice is

```math
\{(Bj,N((aB j)t+n)): j\in\mathbb Z^d,\ n\in\mathbb Z\},
```

with $`B`$ shrinking, $`\det B=1/N`$ and $`aB`$ integral.

**Theorem.** There are constants $`0<\theta_d<1/10`$ depending only on $`d`$ with the following property. Suppose $`W_N\subseteq[M/C,CM]`$ for a fixed $`C`$, and set $`X=M/N\to\infty`$. At every factor require

```math
\|a\|\ll M,\qquad X^{2-\theta_d}\|B\|\ll1.
```

Then

```math
\mathbb E[Y_{I,J}\mid Z]=m_I m_J.
```

In particular the conditional variance for one interval family equals the ordinary mean.

The same conclusion holds on general sparse lists under a local condition at each factor. On every subsequence where $`M\ge\|a\|`$ and $`|W_N\cap[M/C,CM]|\gg N`$ for fixed $`C`$, require $`X^{2-\theta_d}\|B\|\ll1`$ for that factor. Constants may depend on the subsequence and range.

For one balanced factor with $`\|B\|\ll N^{-1/d}`$ this covers $`\max W_N\ll N^{1+\alpha}`$ for $`\alpha\le 1/(d(2-\theta_d))`$. In particular it gives a strict improvement over $`\alpha=1/(2d)`$ and includes that endpoint. The proof is qualitative in $`\theta_d`$. Arbitrary relative growth remains open.

## 2. Proof

The [previous high-ratio estimate](../slope-common/beta-high.md#3-averaging-on-a-progression) uses a signed second moment and a third moment with two signed factors. Poisson summation and clearing three denominators introduce an integer vector $`j`$. When $`j=0`$ the earlier estimates suffice. For $`j\ne0`$ we proceed as follows.

1. [Three congruences](reduction.md) gives the counting lemma and the two-frequency bound. The residue of a product in one slot is fixed modulo the part of its denominator absent from the other two. By using one further congruence after a product has been chosen, we can restrict all three moduli to the full exponent. If many tuples share one $`j`$, the vectors must be on one line. Moving the speed rules out the small primitive directions needed for this to matter.
2. [Moving anchors](higher.md) completes the counting lemma. Choose a reference speed in the same list. A linear change of coordinates identifies all the dual lattices in question. Project along the primitive vector in the direction of $`a`$. The projected count and the spacing of parallel hyperplanes force the possible normals into a rational plane. A weighted point-line incidence bound, proved there, gives the saving.
3. [Returning to the signed comparison](inputs.md) verifies all the shape estimates and applies the counting lemma. Although the three-frequency saving is in the mean over first speeds, the signed comparison needs only that mean. The same small-power gain therefore survives the summation over winner restrictions. The witness argument in the previous result proves the two assertions.

## 3. Finite checks

Run [the exact arithmetic checks](check_shift.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_shift.py
```

The checks include 48,099 patterns of denominator losses, 55,986 norm comparisons and 1,034,220 tests involving an axis. They verify 88,399 primal changes of indices and 875,450 dual identities, and test 1,512,256 divisibility conditions including 20,326 surviving instances. The last test groups repeated lines by multiplicity, with 7,740 distinct lines across the examples. The asymptotic conclusions use the proofs above.

OpenAI Codex and collaborating AI agents developed the argument and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
