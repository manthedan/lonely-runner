# A single large Fourier value on a rational assignment

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

## 1. Pullback of a family of arcs

Write $`\lesssim`$ and $`\asymp_*`$ for bounds up to factors $`N^{o(1)}`$ as $`N\to\infty`$. Let all scales be polynomial in $`N`$ with

```math
1\le h,\ M,\qquad h M\le N^{1-\epsilon},\qquad
Y=Nh,\quad X=YM,\quad K=h M^2 \tag{1}
```

for a fixed $`\epsilon>0`$.

**Lemma 1.** Let $`\mathcal B`$ be a set of $`\lesssim h`$ equal partition bins of width $`\asymp_*1/Y`$ on the circle. Take a collection of denominators $`\mathcal D\subset[Q,2Q]`$ and $`U\ge1`$ with

```math
QU\lesssim K,\qquad
\#\mathcal D\lesssim K/(QU).
```

Suppose that on a set of angles $`t`$ of measure $`\gtrsim M/N`$ there are representations

```math
t=a/q+u/X\bmod1,\qquad q\in\mathcal D,\quad |u|\lesssim U, \tag{2}
```

and at least one integer $`m`$ with $`|m|\asymp_* M`$ and $`mt`$ belonging to a bin in $`\mathcal B`$. No coprimality of $`a,q`$ is required. Then $`QU\lesssim h M`$. There exist $`\lesssim\#\mathcal D/M`$ positive integers $`e\lesssim Q/M`$ such that the arcs of radius $`\lesssim U/Y`$ about all fractions of these denominators cover $`\gtrsim h`$ bins of $`\mathcal B`$. In particular the total cost $`\sum eU`$ is $`\lesssim h`$.

**Proof.** Keep one sign of $`m`$, reflecting $`t`$ and (2) if needed. Take a bin in $`\mathcal B`$ with center $`s`$. The preimages in question have

```math
t=(s+j)/m+O(N^{o(1)}/X)\pmod1
```

for some $`j\bmod m`$. Each such preimage interval has measure $`\lesssim1/X`$, and the bin offers $`\lesssim M^2`$ pairs $`m,j`$. The measure hypothesis therefore gives $`\gtrsim h`$ bins each with $`\gtrsim M^2`$ pairs whose intervals meet (2).

Fix one of these bins. For any witnessing $`q,m,j`$, multiply the two expressions for $`t`$ by $`q m`$. This gives an integer $`n`$ with

```math
|q s-n|\lesssim Q U/Y,\qquad
q j\equiv-n\bmod m. \tag{3}
```

For fixed $`q,n`$ there are $`\lesssim M`$ pairs. Indeed

```math
\sum_{m\asymp_*M} (m,q)
  \le \sum_{d\mid q}d\,\#\{m\asymp_*M:d\mid m\}
  \lesssim M
```

by the polynomial divisor bound. The integer $`n`$ has $`\lesssim1+Q U/Y`$ choices per $`q`$. Consequently

```math
M^2\lesssim M\,\#\mathcal D+M K/Y.
```

The last term is negligible since $`K/Y=M^2/N`$ and $`M/N`$ saves a fixed power. Thus $`\#\mathcal D\gtrsim M`$ and $`QU\lesssim h M`$. In fact $`\gtrsim M`$ different $`q`$ must occur at this bin. We now have $`QU/Y\lesssim M/N`$, so $`n`$ is unique at each $`q`$.

The integer vectors $`(q,n)`$ lie on one line through zero. Indeed they lie in the symmetric region

```math
|q|\le2Q,\qquad |q s-n|\lesssim Q U/Y
```

of area $`\lesssim Q^2 U/Y\lesssim h M^2/N`$. If they spanned the plane the convex hull of the vectors, their negatives and zero could be triangulated with all these points as vertices. Each nondegenerate triangle has area at least $`1/2`$, contradicting (1) and the lower bound on the count.

Write $`n/q=b/e`$ reduced. All the $`\gtrsim M`$ denominators used at the bin are multiples of $`e`$, so $`e\lesssim Q/M`$. Also $`|s-b/e|\lesssim U/Y`$ by (3), which covers the entire bin with suitable slack. Each $`q\in\mathcal D`$ has only subpower many divisors, so the number of different $`e`$ is $`\lesssim\#\mathcal D/M`$. This gives the stated cost since $`K=h M^2`$.

## 2. Large Fourier values

For a measurable set $`S`$ of angles define the continuous assignment ratio

```math
\mathcal A(S;X,K)
  =\sup_{\mathcal F}
  \frac{X|S\cap\mathcal C(\mathcal F)|}{K+\sum_{(q,U)\in\mathcal F} qU},
```

where $`\mathcal F`$ ranges over finite collections with positive integer $`q`$ and real $`U\ge1`$. The set $`\mathcal C(\mathcal F)`$ is the union over $`\mathcal F`$ of arcs of radius $`U/X`$ about all fractions of denominator $`q`$ on the circle. We allow unreduced fractions.

Take $`V\subseteq[1,Y]`$ with at most $`N`$ integer labels and put

```math
F(s)=\frac1N\sum_{v\in V}c_v e^{2\pi i v s},
  \qquad |c_v|\lesssim1.
```

Fix $`\kappa>0`$ and assume

```math
\text{no translated arithmetic progression of length at most }
N^{1+\kappa}\text{ contains }N^{1-\kappa}\text{ labels}. \tag{4}
```

**Theorem 2.** Under (1) and (4), for some fixed $`\xi_0,d>0`$ depending only on $`\epsilon,\kappa`$, we have

```math
\mathcal A\left(\left\{t:\ \exists\, |m|\asymp_*M,\
  |F(mt)|\ge N^{-\xi_0}\right\};X,K\right)
  \lesssim N^{-d}. \tag{5}
```

Here $`m`$ ranges over integers in any common subpower enlargement of the indicated scale. One may use a subpower number of sums, taking the union of their events, provided all bounds are uniform.

**Proof.** Otherwise choose $`\xi_0,d\downarrow0`$ and successively large instances with all subpower losses still subpower, on which this ratio is $`\gtrsim1`$. Denote the event by $`S`$. Orthogonality gives $`\int |F|^2\lesssim1/N`$, so $`|S|\lesssim M/N=K/X`$. Hence a family witnessing the large ratio has $`\sum qU\lesssim K`$ and covers a subset of $`S`$ of measure $`\gtrsim K/X`$. By dyadic selection take $`q\asymp Q`$ and one radius $`U/X`$, rounded up by at most a factor two, preserving these comparisons.

Take all bins of width comparable to $`1/Y`$ containing some $`s`$ with $`|F(s)|\ge N^{-\xi_0}`$. There are $`\lesssim h`$ such bins since $`|F'|\lesssim Y`$, so each gives a subinterval of length $`\gtrsim1/Y`$ on which $`|F|\gtrsim1`$, and $`\int|F|^2\lesssim1/N`$. Lemma 1 covers $`\gtrsim h`$ of these bins with a family at denominator cost $`\sum e U\lesssim h`$. Thus we have $`\gtrsim 1/N`$ measure of large Fourier values in the resulting arcs.

This contradicts the first case of [Joint Large Values Assignments §2](../joint-large-values/assignments.md#2-assignments). We detail the argument to include complex weights. Assign each of the covered bins to one denominator and discard denominators to which too few bins were assigned. We may keep $`\gtrsim h`$ bins using only denominators $`e`$ with $`\gtrsim e U`$ bins each, by the cost bound. For each such $`e`$ we have

```math
\sum_{a\bmod e}\int_{|u|\lesssim U}
|F(a/e+u/Y)|^2\,du\gtrsim e U.
```

As in [the grid estimate there](../joint-large-values/assignments.md#1-a-large-fraction-of-a-grid), take a nonnegative smooth majorant at scale $`\asymp_* U`$, expand the square and sum over $`a`$. Fourier decay and the coefficient bound give $`\gtrsim N^2`$ ordered pairs of labels with

```math
e\mid v-w,\qquad |v-w|\lesssim Y/U.
```

The diagonal costs at most $`N`$ pairs. Each nonzero difference has subpower many divisors, so only subpower many $`e`$ remain. A fixed $`e`$ covers at most $`\lesssim eU`$ bins. Thus one of the remaining $`e`$ has $`eU\gtrsim h`$. For this $`e`$, fix a participating label $`w`$ with $`\gtrsim N`$ partners. These partners lie on a translated progression of step $`e`$ and length $`\lesssim 1+Y/(eU)\lesssim N`$, contrary to (4). This proves (5).

## 3. Application and checks

[Removing individual large values](deletion.md) gives a power saving at bounded levels on the smooth multiplier sum with the same rational center subtraction as in Wiener Cubics, without an energy assumption. The argument uses [sampling a measurable set](sampling.md), which leaves the assignment condition intact even when the removal rule is discontinuous.

With Python 3.10 or later and assertions enabled, run

~~~sh
python3 -IB check.py
~~~

The [checks](check.py) exercise 30,020 inverse branches, 6,678 nonempty lattice regions, 1,120 denominator families and 98,900 sampling comparisons. They also test 2,730 binomial tail bounds.

The results give no unconditional power saving after restoring all the large values. The general single-grid assertion and the Lonely Runner conjecture remain open.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
