# A restricted multiplier estimate for single grids

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

In the sampling argument for a single grid in triple scores, a frequency near several reduced fractions has useful congruences at each denominator. We bound a multiplier operator on these residue sets by counting short lattice vectors. A real interval restriction at the output then controls its constant part. This increases the range of the comparison at a single grid.

## 1. Result

**Theorem.** The assertions of [Larger steps §1](../width-source/README.md#1-the-estimate) hold in the range

```math
N^\epsilon\le b\le N^{3/7-\epsilon}
\tag{1}
```

for fixed $`\epsilon>0`$.

More explicitly, use [the marked comparison setup](../one-grid/README.md#1-the-estimate) for three lists of at most $`N`$ distinct positive integers each, bounded by a fixed power of $`N`$. Write $`\mu`$ for the expected measure of the scores there, $`\pi`$ for the product of the three single marked means and $`\mathcal L`$ for triples with all three pair heights

```math
\frac{\max(v,w)}{(v,w)}>N^{1+\delta}
```

for fixed $`\delta>0`$. Let $`\mathcal P`$ be the union of $`N^{o(1)}`$ disjoint products of sublists. In each product, up to permuting the positions, we have the form

```math
G X\times G Y\times G b Z
```

with positive integers $`G,b`$ satisfying (1) for $`b`$, and

```math
x=bN^{1+o(1)},\qquad y\le bN^{1+o(1)},\qquad
z\le N^{1+o(1)},\qquad (x,b),(y,b)\le N^{o(1)}
```

uniformly.

If at most $`N^{1-\epsilon}`$ elements of each $`X`$ lie in any one residue modulo $`b`$, we have

```math
\mu(\mathcal P\cap\mathcal L)
  \le\pi(\mathcal P)+o(1). \tag{2}
```

Without this hypothesis (2) holds with the extra restriction on the left that either $`y\le bN^{1-\lambda}`$ or there is no nonzero integer pair $`i,j`$ satisfying

```math
|i|,|j|\le N^\lambda,\qquad i x+j y\equiv0\bmod b,
```

for fixed $`\lambda>0`$. The disjoint accounting for the possible exceptions and the centered sparse and two mixed consequences of [Grid offsets](../grid-offsets/README.md#1-setup-and-marked-estimates) hold in the same extended range under their additional hypotheses.

## 2. Proof

In the sampling notation use $`H=b`$ and subsequences giving

```math
N=H^{\nu+o(1)},\qquad 7/3<\nu<\infty.
```

As before the analytic estimates allow $`b\asymp_* H`$, up to factors $`H^{o(1)}`$. Apply [the rational assignment argument](application.md#1-the-assignment), in the ordinary, translated and smaller-speed cases there. This replaces step 1 of [the earlier sampling proof](../width-source/README.md#2-the-sampling-change). The new ingredients are [the multiplier counts](witness.md) and [the restriction to selected output intervals](blocks.md).

For step 2 we check that [the occupancy bound](../width-source/incidences.md#2-assignments-using-few-denominators) still applies. There $`K\lesssim H^2/D_0`$, the reciprocal spacing is $`X=M H=N H/D_0`$, $`1\lesssim D_0\lesssim H`$ and $`P=Q U\lesssim H^2`$. The proof uses the following fixed power savings:

```math
P/X\lesssim H^2/N,\qquad
QK^2/X^2\lesssim H^4/N^2,\qquad
K^3P^2/X^3\lesssim H^7/N^3.
```

All hold for $`\nu>7/3`$. The other sampling steps cited in that proof need only $`\nu>2`$. Thus the sampling assertions follow.

Now use [the scalar cutoff and score transfer](../width-source/README.md#3-a-shorter-scalar-cutoff) there unchanged. They require just $`\nu>2`$ once the sampling assertions hold. Their uniformity argument applies since (1) restricts the exponent $`\nu`$ to a compact subinterval of $`(7/3,\infty)`$. This proves the theorem.

## 3. Finite checks

The included script tests the residue counting identities, the constant projection in the Gram kernel and the exponent bounds on rational vertices. Run with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
