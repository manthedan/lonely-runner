# Neighboring intervals at short lattice vectors

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

In a stationary interval process of mean multiplicity one, conditioning on arbitrarily short vectors in several recurrent lattices could conceivably lead to a tiling in the limit. We give a uniform lower bound for the uncovered length in such a conditioning. The argument compares pairs of nearly touching intervals with intervals forced to overlap after a rational dilation. It controls the second test by counting **one endpoint** of a pair even when a point could have many partners.

## 1. Conditional gaps

Use the [stationary process](../pair-criteria/README.md#1-the-pair-criterion) on

```math
G=\mathbb R\times F,\qquad F=\mathbb A_f,\qquad
K=\widehat{\mathbb Z},\qquad |K|=1.
```

There is translation invariance and simultaneous scale invariance $`D_t`$ for positive rational $`t`$. We write $`\omega`$ for the full sample. Use an equivariant list $`Z`$ of points with real times $`s_x`$, labels $`z_x\in F`$ and attached interval lengths $`\ell_x\in[a,b]`$, where $`0<a\le b<\infty`$. A point with label in $`K`$ covers the closed interval of length $`\ell_x`$ centered at its time. Write $`N(s)`$ for the number covering $`s`$. Allow overlaps and gaps.

We need two intensity assumptions.

* Given the field $`\mathcal I_F`$ invariant under finite translations, the first intensity of $`Z`$ is $`ds\,dz\,\alpha_\omega(d\ell)`$ with $`\alpha_\omega`$ invariant, of mass at most $`C`$. Write $`z=\int\ell\,d\alpha_\omega`$.
* The unconditioned intensity of ordered distinct pairs is bounded by the square of $`ds\,dz\,\alpha(d\ell)`$ for some fixed measure of mass at most $`C`$.

In particular an equivariant selection from a process with product factorial pairs on the full marks has these properties by [the component identity](../pair-criteria/observations.md#2-components-and-translates-of-residue-observations) and pair domination. We do not assume conditional pair domination.

Let $`h>0`$ be an auxiliary width with measure $`dh/h`$. Allow a positive restriction $`E`$ in $`(\mathcal I_F,h)`$ invariant under

```math
(\omega,h)\mapsto (D_t\omega,th)
  \qquad(t\in\mathbb Q_{>0}). \tag{1}
```

It has the same probability $`e>0`$ at almost every width, by invariance under a dense subgroup of log shifts. Use $`\mathbb E_h^E`$ for normalized expectation on this restriction at width $`h`$. We keep the interval process unchanged as $`h`$ varies.

On $`E`$ take the centered [finite frames](../finite-frames/README.md#1-a-product-law) from a fixed finite list of indices in distinct finite blocks, with fixed ranks $`r_1,\ldots,r_m\ge2`$. Use any $`m\ge1`$. The hypotheses on frames can equivalently be replaced by the [explicit conditions](frames.md#1-the-frame-data) below. The normalized ordinary lattices $`\Lambda_i`$ have covolume one. Take $`\delta=(\delta_i)`$ with positive entries and set

```math
B_{\delta}
  =\{\lambda_1(\Lambda_i)<\delta_i\text{ for every }i\},
  \qquad \nu_{\delta}=\prod_i\delta_i^{r_i},
```

where $`\lambda_1`$ denotes the length of the shortest nonzero vector. The probability of this event is comparable to $`\nu_{\delta}`$ at each typical width when the entries are small.

**Theorem 1.** Put $`\gamma=a/(16b)`$. There is an $`\eta>0`$ depending only on $`a,b,C,e`$ and the ranks with the following property. Assume $`z\le1+\eta`$ on $`E`$. Then for every $`H>0`$ and all sufficiently small $`\max_i\delta_i`$,

```math
\int_{\gamma H/2}^{2H}
\mathbb E_h^E\left[
  1_{B_{\delta}}
\int_{-5b}^{5b}1_{\{N(s)=0\}}\,ds\right]\frac{dh}{h}
  \ge\eta\,\nu_{\delta}. \tag{2}
```

The thresholds can decrease at different rates. If a further list completes the cover, its probability of having a point near the test interval cannot vanish on all these restrictions at once.

**Corollary 2.** Suppose the intervals of $`Z`$ together with intervals of length at most $`b`$ centered at points from the selected finite blocks cover the real line almost surely on $`E`$. The extra points can range over all cosets in those blocks. Then $`z\le1+\eta`$ almost surely on $`E`$ is impossible.

For the application to an entire complementary list of finite recurrences there is already a [numerical weight bound](../recurrence-weight/README.md). The new estimate concerns conditional gaps, including when the remaining points have no prescribed recurrence type.

## 2. Proof

* [Frames](frames.md) records the rational changes of lattice and establishes bounds for short-vector counts.
* [Lines](lines.md) compares upper and lower probabilities for obtaining fresh short vectors. A count in a product of intervals accommodates unequal successive minima.
* [Transfer](transfer.md) changes a prime divisor of an actual label difference and controls the reverse weights on both pairs and roots.
* [Neighbors](neighbors.md) gives the comparison of nearly touching pairs to roots with a close neighbor and concludes both statements.

## 3. Checks

With assertions enabled and Python 3.10 or later run [the finite diagnostics](check.py).

~~~sh
python3 -IB check.py
~~~

* At 20 frame changes in ranks two to four, 13,685 local tuples give 655 members of the transformed lattice and 295 in the old sublattice.
* In 686 boxes, 61,299 tuples meet 51,791 lines. The 87,585 ordered coincidences include 26,286 off the diagonal tested against (7).
* For 156 prime transfers the script compares 21,008 root images and 183,820 ordered pair images, with a further check of 7,758 target partner choices.
* Among 17,496 interval lists, 93 meet the small-error hypothesis used in (18). The script finds 38,556 roots with intervals nearly touching a successor and 31,104 with close neighbors.

These checks test finite arithmetic and the interval inequalities. The asymptotic estimates, Haar laws and transfers for point processes rely on the proofs.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
