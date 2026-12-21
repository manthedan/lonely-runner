# Arbitrary selections on a rational plane

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Consider integer points in a moving lattice, with a color assigned by any rule on their original horizontal indices. The rule may vary arbitrarily with the size parameter. Viewed from a new lattice basis, the colors of the three columns

```math
b,\qquad c,\qquad b+c
```

can be related even after one knows the lattice at every congruence level. For example a rounded irrational linear phase can couple the three. We show that a countable collection of polynomial nilmanifold observations suffices to make the colors on **all different rational lines of a plane mutually independent**. The same observations work on every such plane.

## 1. The law

Use finitely many noncomparable presentations in the [pair incidence theorem](../pair-incidence/README.md). In one of them take horizontal dimension $`d\ge2`$. At uniform time modulo $`N!`$ the original frame is

```math
M_N(t)(j,n,k)=(Bj,N((aBj+h^Tk)t+n),k).
```

Here $`\det B=1/N`$, its columns shrink, $`aB`$ and $`h`$ are integral and the minimum size of $`(Bj,k)`$ in a nonzero relation tends to infinity. No condition on the rate is needed. Retain ordinary observations at all principal levels. We use local frames throughout, so their integral columns are indexed by fixed integer vectors on each chart.

In the zero layer $`k=0`$ consider every rational line through zero in frame coordinates, with a choice of sign for its primitive column. Associate to that column a countable family of bits $`f_N(j)`$, arbitrary deterministic functions of its original horizontal index. One may include all fixed rational multiples on the line, extending by any fixed convention on nonintegral indices. Conditions on vertical integrality at those multiples are read separately from the ordinary levels. We can also handle compact metrizable marks by including countably many finite quantizations with mesh tending to zero.

**Theorem.** Along a further subsequence we can retain countably many [coefficient observations](../nil-marks/coefficients.md#2-the-observation) and take a joint limit. Write $`\mathcal Z`$ for the ordinary and coefficient observations together. We may include any previously specified countable collection of polynomial nilmanifold tests of bounded complexity per test. Let $`P`$ be any rational plane in the zero layer and $`\ell_1,\ldots,\ell_s`$ any distinct rational lines in $`P`$. In the limiting law, for bounded functions $`F_i`$ of the bits on the respective lines,

```math
\mathbb E\left[\prod_{i=1}^s F_i\ \middle|\ \mathcal Z\right]
  =\prod_{i=1}^s\mathbb E[F_i\mid\mathcal Z]. \tag{1}
```

The plane and lines can also be chosen measurably using $`\mathcal Z`$. The assertion concerns the conditional law of the colors, with no assumption on additive energy, speed height or covering.

The proof in [§2 of Conditional distributions](limits.md#2-passing-to-the-conditional-law) also gives this conclusion for planes on affine layers and for horizontal dimension one when the plane is not contained in the zero layer.

For example, let a hit in a prescribed window on a line be decided by its colors and $`\mathcal Z`$, with conditional probability $`p_\ell`$. For a finite or countable family of such lines in one plane,

```math
\Pr(\text{no hit on these lines}\mid\mathcal Z)
  =\prod_{\ell}(1-p_\ell).
```

This follows first for finitely many lines, then by decreasing limits. Nothing in (1) asserts joint independence on three lines spanning dimension three. Also, the coefficient observations depend on the sequence of colorings. Ordinary congruences by themselves are sufficient for **two** lines by the pair theorem.

## 2. Proof and checks

* [Cancellation on the plane](cancellation.md) reduces a whole product of colors to a single deterministic weight on two horizontal indices. A polynomial on the plane can be recovered from finitely many restrictions avoiding one distinguished line. This leaves that line free for a Gowers norm estimate.
* [Conditional distributions](limits.md) constructs the observations and proves (1). It also gives examples of a dependence before conditioning and an application to rational multiples.

Run the [plane checks](check_plane.py), [quotient checks](check_quotients.py) and [index checks](check_cutoffs.py) using Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_plane.py
python3 -IB check_quotients.py
python3 -IB check_cutoffs.py
```

The checks treat interpolation with levels, the translation directions for the Gowers norm estimate and an example using a linear phase. The equidistribution and limit arguments are proved in the text.
