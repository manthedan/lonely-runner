# Larger steps for a single grid in triple scores

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We extend the one-grid comparison by using the incidence patterns of the rational denominators in the sampling argument. For the original family of sampled points we use common denominators to control high multiplicity. At the Fourier inputs of the character estimates, high overlap forces many short congruences between numerators with a fixed common denominator. A fourth moment and an estimate on character cosets then exclude concentration at this overlap.

## 1. The estimate

**Theorem.** In [One grid §1](../one-grid/README.md#1-the-estimate) and [Grid offsets §§1–2](../grid-offsets/README.md#1-setup-and-marked-estimates), replace the step range by

```math
N^\epsilon\le b\le N^{2/5-\epsilon}
\tag{1}
```

for fixed $`\epsilon>0`$. The assertions remain true, including the marked estimate in the absence of residue concentration, the disjoint family of possible exceptions, the centered sparse comparison and the two mixed estimates.

In detail, the three lists have at most $`N`$ distinct positive integers per position, bounded by a fixed power of $`N`$. Use the interval hits, monotone gcd marks, pair-capped scores at distinct centers and uniformly integrable total score of One grid. The expected score measure on triples is $`\mu`$, and $`\pi`$ is the product of single marked means. Large triples, forming the set $`\mathcal L`$, have all pair heights $`\max(v,w)/(v,w)>N^{1+\delta}`$ for fixed $`\delta>0`$.

Take $`N^{o(1)}`$ disjoint products of sublists forming $`\mathcal P`$. In each product, after a permutation if needed, use the form

```math
G X\times G Y\times G b Z
```

for positive integers $`G,b`$ with (1), and

```math
x=bN^{1+o(1)},\qquad y\le bN^{1+o(1)},\qquad
z\le N^{1+o(1)},\qquad (x,b),(y,b)\le N^{o(1)}
```

uniformly. Then

```math
\mu(\mathcal P\cap\mathcal L)
  \le \pi(\mathcal P)+o(1) \tag{2}
```

if at most $`N^{1-\epsilon}`$ elements of each $`X`$ lie in any one residue modulo $`b`$. In general (2) holds on the left with the additional requirement that, in the coordinates of each product, either $`y\le bN^{1-\lambda}`$ or there is no nonzero pair of integers $`i,j`$ with

```math
|i|,|j|\le N^\lambda,\qquad i x+j y\equiv0\bmod b
```

for fixed $`\lambda>0`$. The other conclusions are those of Theorem 2 and §2 of Grid offsets, under their respective additional hypotheses.

## 2. The sampling change

Let $`H=b`$ in the score transfer. Thus $`\nu=\lim\log_H N`$ can be taken after subsequences in a compact subinterval of $`(5/2,\infty)`$. As before, in the analytic estimates allow $`b\asymp_*H`$ with $`\asymp_*`$ denoting comparison up to factors $`H^{o(1)}`$.

For [Projected sampling §2](../one-grid/projected.md#2-sampling) use the original selection of representatives. For the smaller list use [the coarse selection](../grid-offsets/short.md#2-sampling-and-multiples), and for translated residues use [the paired selection](../grid-offsets/translated.md#3-projected-sampling-with-the-paired-sum).

In all cases the representative count is $`K\lesssim H^2/D_0`$ on a grid-angle mesh of size $`1/(M H)`$ with $`M=N/D_0`$, $`D_0=H^{\omega+o(1)}`$ and $`0\le\omega\le1`$. Use $`D_0=1`$ except for the smaller list. The shorter case uses the strengthened rational alternative of [its §1](../grid-offsets/short.md#1-two-angular-scales) with bounded up to subpower fine offset. Each coarse cell meets at most one such arc because $`H^2/(M H)`$ saves a power. With $`D_0=1`$ the separation of the larger bands $`q U\ge H^{1+\lambda_0}`$ from the scalar rational alternative, for fixed $`\lambda_0>0`$, needs only $`H^3/(N H)`$ to save a power. Here $`U`$ is the size of the normalized real offset and the bands in use have $`q U\lesssim H^2`$.

Use the following two changes.

1. [The rational assignment estimate](rational.md#1-statement-and-scales) gives the second estimate in the original rational calculation, in all three versions, with $`\nu>5/2`$. Its new inputs are the [fixed denominator incidence bound](incidences.md#3-high-multiplicity-on-the-input) and [three multiplier estimates](multipliers.md).
2. [Incidences §2](incidences.md#2-assignments-using-few-denominators) then gives the squared occupancy saving after deletion of $`o(K)`$ points. The original first estimate on a single denominator is no longer needed.

This proves the same sampling assertions. Indeed [Rows](../one-grid/rows.md) and [Directions](../one-grid/directions.md) require just $`\nu>2`$ when $`D_0=1`$. For $`D_0`$ growing as a power, the coarse counting proof uses $`H/M`$ saving a power and the bound $`H^8/N^2`$ saving a power over $`H^4`$, both of which hold for $`\nu>2`$.

## 3. A shorter scalar cutoff

We give the remaining changes to [the tensor proof](../one-grid/tensor.md#2-the-scalar-cutoff). They work whenever $`\nu>2`$ and the needed sampling estimates hold. In §§2–5 there use the smaller scalar cutoff

```math
q\le H^{7/6},\qquad |u|\le W
```

with the same sufficiently large subpower $`W`$. The arcs remain disjoint. We keep the notation there, in particular $`T=H^{o(1)}`$ tending to infinity sufficiently fast for the divisor counts, initial subpower losses and $`W`$ to be $`T^{o(1)}`$.

The sup bound (4) of that proof holds with $`H^{-1/6}`$ in place of $`H^{-3/5}`$, by the same argument. Thus the small divisor range $`d\le T^{20}`$ in §3 there is unchanged, using the sampling estimates of §2 above. For the larger divisors use the stronger bound

```math
\sup_t\sum_{d>T^{20}}|U_d(t)|^2
  \le T^{-18+o(1)}, \tag{3}
```

where the sum uses $`d\le H T^{o(1)},\ (d,b)\le T^{1+o(1)}`$ as in that proof.

To verify (3), set $`d'=d/(d,b)`$. When the points in the scalar cutoff argument span two dimensions we have $`|U_d|\le T^{o(1)}/d'`$, so the sum of squares over those $`d`$ is at most $`T^{2+o(1)}\sum_{d>T^{20}}d^{-2}`$. In the one-dimensional case, apart from the negligible errors, every nonzero term gives a reduced fraction

```math
a/q=a_0/(d' q_0),\qquad H^{7/6}<q\le N T^{o(1)},
  \qquad \|t-a/q\|\le W/(N H)
```

since $`d' q_0`$ divides a retained scalar label $`z`$.

Here $`q_0`$ is the positive generator coordinate in that proof. Counting its multiples gives

```math
|U_d|\lesssim \frac H{d' q_0}
  \le \frac{H(q,d')}{q d'}
```

up to the negligible errors, since $`q\mid d' q_0`$. At fixed $`a/q`$ this costs at most $`\lesssim H^2/q^2`$ in squared sum. Indeed $`d/d'\mid b`$ has subpower many choices and

```math
\sum_{d'\ge1}\frac{(q,d')^2}{d'^2}
  \le \sum_{h\mid q}\sum_{k\ge1} k^{-2}
  \lesssim1.
```

By spacing at most $`\lesssim1+Q^2/(NH)`$ such fractions with $`Q\le q<2Q`$ occur at $`t`$. Summing dyadically therefore saves a fixed power of $`H`$. This proves (3).

Apply Cauchy in $`d`$ and on the circle to bound the large-divisor residual part in (3) of the original proof by

```math
T^{o(1)}\frac{N}{H}
  \left(\sum_d\int |G_X^d|^2\right)^{1/2}
  \left(\int |G_Y|^2\right)^{1/2}
  \left(\sup_t\sum_{d>T^{20}}|U_d(t)|^2\right)^{1/2}.
```

The first two square roots together cost at most $`T^{o(1)}H/N`$ by the same Parseval bounds and harmonic summation. Thus the error is $`\ll T^{-8}`$. This applies also to the stable variant of §5 there since its change in the first square bound is at most $`T^{o(1)}`$ by the bound on $`a_1`$, and it leaves $`U_d`$ unchanged.

For the central terms the common recombination, small moduli, continuum term and means in §4 of that proof are unchanged with the smaller cutoff. In [the nonconstant bound §4](../one-grid/central.md#4-the-direct-bound), the only large exponent test is now

```math
3/8-5\rho/8+\max(0,2\rho-\nu)<0,\qquad
3/5<\rho\le7/6.
```

This holds for $`\nu>2`$, since the branch with positive added term is bounded above by $`3/8+(11/8)(7/6)-\nu`$. Here $`3/8+(11/8)(7/6)=95/48<2`$.

The smaller exponents use §5 of that argument as before, including the case of small second labels. For two translated full-sized lists use also [their §5](../grid-offsets/translated.md#5-nonconstant-components-on-the-scalar-arcs), which changes only the subpower denominator case. This proves the tensor estimates with the new sampling input.

## 4. Returning to scores

The reductions in [One grid §§2–7](../one-grid/README.md#2-two-preliminary-cuts) now give (2). In particular the large gcd cut, the multiplier restriction from the numerator at the grid position and the signed changes of labels need no modifications. In the integration argument the two fixed full-sized positions still give the strip bounds. The analytic savings just proved are uniform for exponents in the compact range following (1), by the same subsequence argument. Thus they absorb the losses in that reduction.

The same reasoning applies to [the offset transfer](../grid-offsets/transfer.md#1-two-additional-classes-of-products), using the two sampling variants of §2. The fixed power gaps under the signed changes there persist, with one small list when that case is in use. This proves the second comparison in §1. The [packing argument](../grid-offsets/packing.md) uses only that comparison, the pair projection bound and the lower power gap on $`b`$. Thus the disjoint accounting and the centered and mixed consequences there follow under (1).

Run the finite arithmetic and incidence checks with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
