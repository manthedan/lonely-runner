# Coarse cells in graphs of multipliers

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

A set of angles with many integer multiples in a short list of arcs can saturate an elementary second moment estimate. We give two restrictions on saturation. The first uses the number of source angles alone. The second applies to the products of two labels from the original graph. In that setting the product angles must fill the circle, up to subpower factors, at all resolutions below the square of the multiplier scale.

## 1. A graph of angles

Use the circle $`\mathbb T=\mathbb R/\mathbb Z`$ with Haar probability and distance $`\|\cdot\|`$. Let $`P\to\infty`$ and write $`\lesssim,\gtrsim,\asymp_*`$ allowing factors $`P^{o(1)}`$, uniform throughout. All size parameters are polynomial in $`P`$. A fixed power saving means a factor $`P^{-\epsilon}`$ for some fixed $`\epsilon>0`$. Take

```math
1\lesssim L\lesssim P,\qquad D\ge1,\qquad
R=D(L/P)^2\gtrsim1,\qquad X=P Q,
```

where $`R/Q`$ saves a power. Use $`\asymp_*D`$ rows $`x`$ separated by $`\gtrsim 1/X`$, each with $`\gtrsim L`$ positive integer labels $`m\asymp_*P`$ such that

```math
\|m x-z\|\lesssim 1/Q
```

for some $`z`$ in a common target set $`\mathcal Z`$ of $`\lesssim R`$ points separated by $`\gtrsim 1/Q`$.

A **cover** at $`(X,D)`$ means a family of pairs $`(b,U)`$ with $`b\ge1`$ integral and $`U\ge1`$, of cost $`\sum b U\lesssim D`$, covering $`\gtrsim D`$ rows. Each pair covers all the arcs $`\|x-a/b\|\le U/X`$ for $`a`$ modulo $`b`$. This uses the [cost of Dense Completion](../dense-completion/assignments.md#1-an-assignment-ratio).

**Theorem 1.** If $`D/P^2`$ saves a power and $`LR^{-1}Q/P`$ grows by a power, there is a cover at $`(X,D)`$.

Here and below conclusions about covers may pass to a subsequence. We also give a spectral restriction in [the proof](frequencies.md#1-a-frequency-band). Under the same assumptions except for the upper bound on $`D`$, for a smooth positive majorant $`G`$ of the target arcs at their scale, unless there is a cover some dyadic band of its Fourier coefficients carrying $`\gtrsim R/Q`$ squared mass has

```math
\gtrsim Q P^2/D
```

frequencies and these frequencies have absolute value $`\gtrsim Q P^2/D`$ as integers.

There is no hypothesis on how the labels are selected from the integer range. We use all the integers only after placing a positive test on the images.

## 2. Projecting again

Here use new parameters

```math
K=P^{k+o(1)},\quad Q=P^{k-\beta+o(1)},\quad
R=P^{k-2t+o(1)},\quad Y=P Q,\quad X=P Y,\qquad
0<\beta<2t,\quad 3t<1+\beta,\quad 0<t<1,\quad k>2t.
```

Take $`\lesssim K`$ original rows $`x`$ separated by $`\gtrsim1/X`$, and $`\lesssim R`$ bins $`b`$ separated by $`\gtrsim1/Y`$. At each bin suppose there are $`\gtrsim P^{1+t}`$ edges from original rows, with prime label $`p\asymp_* P`$ and $`\|p x-b\|\lesssim1/Y`$. Each row has $`\lesssim P^{1-t}`$ such edges in all. Count each triple $`(x,p,b)`$ at most once.

Take $`\lesssim R`$ product cells $`z`$ separated by $`\gtrsim1/Q`$, with links

```math
(b,q,z),\qquad q\asymp_*P
\text{ a positive integer},\qquad \|q b-z\|\lesssim1/Q.
```

Suppose there are $`\gtrsim RP`$ links and each $`(q,z)`$ occurs $`\lesssim1`$ times.

**Theorem 2.** Retain any $`\gtrsim RP`$ links. For every $`0<s\le k-\beta`$ the $`z`$ occurring on these links meet at least

```math
P^{\min(s,2)-o(1)}
```

intervals of the equal partition into $`\lceil P^s\rceil`$ cells. In particular $`k\ge2+2t`$.

This is a cardinality assertion at every fixed power scale, including after arbitrary restrictions retaining the link count exponent. It does not say that the occupancy of a given interval is close to the uniform prediction.

[Products](products.md) proves Theorem 2 and gives the precise use in the mixed graph of [Finer Rows](../finer-rows/graphs.md#1-two-sets-of-neighbors).

## 3. Finite checks

Run [the diagnostics](check_projection.py) from this folder with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_projection.py
```

* For 7,905 frequency tests the script evaluates squared norms on an exact cyclic grid via character sums grouped by order. The 163,840 terms give 4,106 tests with repeated frequencies.
* In 11,264 choices of frequency set and threshold it checks the denominator cost, using 29,696 denominators and 101,376 arcs with multiplicity.
* At 8,318 grid points and radii with product hits, 614 have one center and 2,796 have repeated products at the chosen center. There are 93,206 remaining hits. In 2,278 cases the chosen center admits the final prime reduction.
* For 240 pairs of resolutions it tests 32,444 links grouped into 23,453 triples of a source interval, a label and a target interval. In 9,265 triples the smaller occupancy is attained.

These are finite checks. The spectral and covering estimates above use asymptotic arguments.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
