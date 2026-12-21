# Mutual independence of index colors across a progression layer

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

When a lattice from a generalized arithmetic progression is seen at random time, a color on its original horizontal indices need not become independent noise. Polynomial phases are one obstruction. Once we observe suitable polynomial data, we prove independence across *all* rational directions of a layer, with no restriction on the dimension of their span. This upgrades the [independence on a plane](../plane-colors/README.md) for a single layer.

## 1. Setting and theorem

Use [one progression presentation](../pair-incidence/README.md#1-presentations-and-observations). Put $`D=d+1`$. We use either

* $`r=0`$, horizontal dimension $`d\ge2`$, the zero layer, or
* $`r=1`$, horizontal dimension $`d\ge1`$, the layer $`k=1`$.

Thus the frame, in the original integer indices, has columns given by

```math
M_N(t)(j,n,k)=(Bj,N(v_N(j,k)t+n),k),\qquad
v_N(j,k)=s_N j+h_N k.
```

Here $`k`$ is absent for $`r=0`$, $`\det B=1/N`$, the columns of $`B`$ shrink, the coefficients of $`v_N`$ are integral and the minimum size of $`(Bj,k)`$ in a nonzero relation tends to infinity. Time is uniform modulo $`N!`$. We observe the ordinary lattice including all principal levels. In a local integral frame we consider

* the signed primitive representatives of different rational lines for $`r=0`$, or
* any distinct columns at layer one for $`r=1`$.

One sign per line suffices, as each column carries a countable family of arbitrary bits $`f_N(j)`$ evaluated at its original horizontal index. These can include the decisions at any fixed rational multiples on the line, by taking functions of $`j`$ with fixed conventions off the integral domain. Any vertical integrality restrictions are read from the ordinary levels separately.

**Theorem.** Along a further subsequence we can retain countably many [polynomial coefficient observations](../nil-marks/coefficients.md#2-the-observation), allowing any previously specified countable collection of polynomial nilmanifold tests of bounded complexity per test. In the joint limit, let $`\mathcal Z`$ consist of the ordinary and coefficient observations. The bit vectors on all the indicated columns are mutually independent given $`\mathcal Z`$. In particular for bounded functions $`F_i`$ of the respective vectors at distinct indicated columns on a chart,

```math
\mathbb E\left[\prod_{i=1}^s F_i\mid\mathcal Z\right]
  =\prod_{i=1}^s\mathbb E[F_i\mid\mathcal Z]. \tag{1}
```

The choice of columns may use $`\mathcal Z`$. The assertion concerns a single presentation with the indicated layers and conditioning. We make no joint assertion here across separate presentations.

For example take any $`\mathcal Z`$-measurable finite set of $`n`$ of these columns and on each test a bit. For the sum $`R`$ of their centered values, all $`b\ge1`$ satisfy

```math
\mathbb E[|R|^b\mid\mathcal Z]\ll_b n^{b/2}. \tag{2}
```

This follows from (1) by the even integer moment expansion and interpolation. Choices among countably many bits are allowed. To count many multiples on the same zero-layer line, group the decisions there and use the square sum of the individual line bounds in place of $`n`$.

## 2. Strategy

Use the same extraction, decompositions and observations as in [the plane theorem](../plane-colors/limits.md). We change time by a prime factor $`p\asymp P`$ in a way that preserves every horizontal index. The $`p`$ possible translates produce a matching, with each relevant column used at most once in each slot. All these matchings for the different primes can be viewed in one frame on $`O(P)`$ vertices. Its levels are independent over the primes. The colors on its vertices may depend on the whole collection of levels.

1. [A matching estimate](matchings.md) lets us use the expected matchings with the colors held fixed. Its uniformity over colorings is essential here.
2. [Changing the frame](frames.md) carries this out, including arbitrary common factors of the speed coefficients and offsets. We are left with a matrix average in a box with weight $`O(\log P)`$. The restriction to prime determinant stays in the weight.
3. [One free row](row.md) estimates this average using Cauchy–Schwarz in a row, then conditional independence on a suitable plane. The power saving absorbs the weight. This proves (1).


## 3. Checks

Run [the exact checks](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

The script checks 2,772 subset rows with 2,952 clipped entries and all 12,288 sign evaluations. It tests the change of basis and levels at 180 prime bases with 3,180 columns, 2,628 retained matches and 8,954 random-row possibilities. Finally 504 adaptive sign tests of the row inequality cover 983,928 cubes with 153 exceptional shift pairs across the weight and field choices. The finite checks support the identities. The limiting claims are proved in the text.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
