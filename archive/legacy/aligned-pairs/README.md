# Product bounds after suppressing recurrent points

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

We change the sampling law so that all recurrent lists are almost absent in a prescribed box. The remaining points keep their first intensities. Their ordered pairs at separated times satisfy the product upper bound for any finite collection of bounded tests, with truncation of the pair sums. This sharpens the [comparison of almost touching intervals](../aligned-neighbors/README.md#1-the-test) to a comparison at general positive gaps with constant one.

## 1. Finite tests

Take the [stationary model](../mixed-neighbors/README.md#1-the-result) on

```math
G=\mathbb R\times\mathbb A_f,\qquad K=\widehat{\mathbb Z}\subset\mathbb A_f
```

with invariance under translations and simultaneous positive rational dilations, finite positive mark rate $`\alpha`$ and product ordered factorial pairs including marks. The mark space is standard Borel. No intervals or coverage are needed for the finite tests.

Use the ordered extension with countably many admissible charts and the selections

```math
Y=Y_R\cup Y_*,\qquad Z=X\setminus Y
```

as in that reference. Let $`\mathcal I`$ denote the affine-invariant data. For each selection $`W`$ use its [invariant mark rate](../pair-criteria/observations.md#1-mark-rates-and-invariant-data) $`\alpha_W`$ and put $`\mu_W=dg\,\alpha_W(dx)`$ for position and mark. Write $`c=\alpha(\text{mark space})`$. Let $`E\in\mathcal I`$ have positive probability and use $`\mathbb E_E`$ for expectation given this event.

Fix a box $`W_0=[-D,D]\times K`$ with $`D>0`$. Write $`s_x`$ for the time of a marked point $`x`$. Use bounded nonnegative Borel tests $`f(x,y)`$ supported on $`W_0^2`$ in position and on

```math
|s_y-s_x|\ge a
```

for some $`a>0`$. The two marks and finite labels may both enter. For $`L>0`$ write

```math
S_{f,L}=\min\left(L,\sum_{x,y\in Z,\ x\ne y} f(x,y)\right).
```

**Theorem 1.** Given $`\epsilon>0`$ and finitely many such tests, there is a probability $`Q`$ absolutely continuous with respect to the original law on $`E`$ with the following properties.

1. The distribution on $`\mathcal I`$ differs from its original distribution given $`E`$ by at most $`\epsilon`$ in total variation. Under $`Q`$, given $`\mathcal I`$, the first intensities of $`Z,Y,X`$ are exactly $`\mu_Z,\mu_Y,\mu_X`$ on the full space.
2. We have $`Q\{Y(W_0)>0\}<\epsilon`$.
3. For every specified pair test,

```math
\mathbb E_Q S_{f,L}
  \le \mathbb E_E\int f\,d(\mu_Z\otimes\mu_Z)
  +\epsilon. \tag{1}
```

We impose no stationarity or dilation symmetry on $`Q`$. The lower cutoff $`a`$ can be arbitrarily small, fixed before choosing $`Q`$. In particular every finite collection of residue conditions may be used in (1).

## 2. Proof

[The averaging law](means.md) uses a common prime $`l`$ on a tuple of short lattice vectors. It averages three scales, the width, the size of the time translation and the short-vector threshold. We split pairs according as their labels agree modulo $`l`$.

* [Common residues](common.md) treats the entire sequence of gaps to later points in the same residue. A change of the common prime transports this sequence at the new scale. Infinitely many disjoint tests of the same gap would violate the bound from the first intensity. Here we need the separation of the two times.
* [Different residues](distinct.md) replaces a much larger prime by one in a short relative interval and a fixed arithmetic progression. A vector surviving the replacement would force agreement also at $`l`$ by [the alignment property](../aligned-neighbors/alignment.md#3-positive-agreement-forces-full-agreement). For the remaining choices a primitive-vector count gives the product bound, with one possible exception in rank two. Its cost is controlled by the tail of the lengths of the lines selected by alignment.

## 3. Finite checks

Run the [script](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

* The script checks 9,028 residue changes and 648,324 ordered pairs, including 331,676 pairs differing at the auxiliary prime. It verifies the reverse weight for clipped sums in three cases with clipping active and three without.
* On 108 lists the script tests 39,150 ordered gaps including missing successors. Among 8,225 finite gaps, 3,258 enter one of four disjoint ranges.

* There are 810 normalization tests, using 1,620 shifted factors, and 115,154 nonzero residue tests for the hyperplane probabilities.
* In 10,750 rank-two tests with 6,680 contributing residue lines in total, 2,128 cases lie below the first-minimum threshold in [§3](distinct.md#3-conditional-and-empirical-fractions). Above or at that threshold, 1,090 cases admit several lines.

These calculations test finite identities and counts. The limits and conditioning are proved in the text.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
