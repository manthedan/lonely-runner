# Fourier sums conditioned on a peak of one list

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

A large individual Fourier value on one list permits control of smooth multiplier sums on other lists with no hypotheses on their structure. Their physical speed scales may be different. We first remove the lower bound on arc widths from the continuous rational assignment estimate.

## 1. Assignments of arbitrary widths

Write $`\lesssim`$ and $`\asymp_*`$ for comparisons allowing factors $`N^{o(1)}`$ as $`N\to\infty`$. Suppose

```math
1\le h,M,\quad h M\le N^{1-\epsilon},\quad
Y=Nh,\quad X=YM,\quad K=h M^2
```

for fixed $`\epsilon>0`$. Let $`V\subset[1,Y]`$ contain at most $`N`$ positive integers, and put

```math
F(t)=\frac1N\sum_{v\in V} c_v e(vt),
  \qquad |c_v|\lesssim1,\qquad e(t)=\exp(2\pi i t).
```

For some fixed $`\kappa>0`$ suppose that no translated arithmetic progression of length at most $`N^{1+\kappa}`$ contains $`N^{1-\kappa}`$ labels in $`V`$. Define

```math
E_\delta=\{t\bmod1:\exists\, |m|\asymp_*M,\
|F(mt)|\ge N^{-\delta}\}.
```

Here $`m`$ runs over nonzero integers with a common subpower allowance in the scale comparison.

For a finite family $`\mathcal F`$ of pairs $`(q,w)`$ with $`q`$ a positive integer and $`w>0`$ arbitrary, write $`\mathcal C(\mathcal F)`$ for the union of arcs of radius $`w`$ about all fractions of denominator $`q`$ on the circle, over all $`(q,w)`$ in the family. No coprimality is required.

**Theorem 1.** There exist fixed $`\delta,c>0`$ depending only on $`\epsilon,\kappa`$ such that

```math
|E_\delta\cap\mathcal C(\mathcal F)|
  \lesssim N^{-c}\left(\frac MN+
  \sum_{(q,w)\in\mathcal F} q w\right) \tag{1}
```

uniformly in $`\mathcal F`$. The conclusion survives a union over subpower many such events with uniform data.

**Proof.** Suppose otherwise. Let $`\delta,c`$ decrease to zero and take successively large instances with all subpower losses still subpower where the ratio of the left side to the parenthesis is $`\gtrsim1`$. Parseval gives $`|E_\delta|\lesssim M/N`$. Hence the family has

```math
\sum q w\lesssim M/N,\qquad
|E_\delta\cap\mathcal C(\mathcal F)|\gtrsim M/N.
```

Merge equal denominators, keeping the largest width.

Only $`\lesssim h`$ bins of an equal partition of width comparable to $`1/Y`$ contain some $`s`$ with $`|F(s)|\ge N^{-\delta}`$. Indeed each supplies $`\gtrsim1/Y`$ measure on which $`|F|\gtrsim1`$, by $`|F'|\lesssim Y`$, and $`\int |F|^2\lesssim1/N`$. Thus $`E_\delta`$ lies in $`\lesssim K`$ intervals of length $`\lesssim1/X`$ by taking all inverse branches of the multipliers.

For $`q\ge X`$, necessarily $`w\le1/X`$ eventually. A single inverse interval meets $`\lesssim q/X`$ arcs of denominator $`q`$. These denominators therefore cover measure

```math
\lesssim (K/X)\sum q w\lesssim (M/N)^2
```

of $`E_\delta`$, negligible. Among $`q<X`$ also discard widths below $`N^{-10}`$, of total arc length $`O(X^2 N^{-10})`$ since denominators were merged.

Select dyadic bands $`q\in\mathcal D\subset[Q,2Q]`$, $`w\asymp u/X`$, still covering $`\gtrsim M/N`$ measure in the event. Thus

```math
\#\mathcal D\lesssim K/(Q u). \tag{2}
```

If $`u\gtrsim1`$, enlarge each width to at least $`1/X`$ at subpower cost. Then [Assigned Peaks Theorem 2](../assigned-peaks/README.md#2-large-fourier-values) gives a contradiction. We may assume $`0<u\le1`$ and prove $`u\gtrsim1`$.

Keep one sign of $`m`$, reflecting the assignments if needed. For a bin of the preceding partition with center $`s`$ and an assigned point in a corresponding inverse branch, we have

```math
m t=s+j+O(1/Y),\qquad t=a/q+O(u/X)
```

for integers $`m>0,j,a`$, using compatible real lifts. Thus some integer $`n=m a-q j`$ satisfies

```math
|q s-n|\lesssim Q/Y,\qquad q j\equiv-n\bmod m. \tag{3}
```

The data $`(m,j\bmod m,q,n)`$ determine $`a\bmod q`$, so cover measure $`O(u/X)`$ per tuple at this bin. For fixed $`q,n`$ only $`\lesssim M`$ pairs $`(m,j\bmod m)`$ occur, since

```math
\sum_{m\asymp_*M}(m,q)
  \le \sum_{d\mid q} d\#\{m\asymp_*M:d\mid m\}
  \lesssim M
```

by the divisor bound.

Each bin contributes $`\lesssim M^2/X`$ measure from all inverse branches, independently of the assignments. Consequently $`\gtrsim h`$ bins each contribute $`\gtrsim M^2/X`$ measure, hence $`\gtrsim M^2/u`$ tuples per such bin. The width in (3) gives $`\lesssim 1+Q/Y`$ choices of $`n`$ per $`q`$. Therefore at a contributing bin,

```math
M^2/u\lesssim M\,\#\mathcal D+ M K/(u Y).
```

The last term is negligible since $`K/Y=M^2/N`$. There must be $`\gtrsim M/u`$ distinct contributing $`q`$, and $`Q\lesssim h M`$ by (2).

As in [Assigned Peaks Lemma 1](../assigned-peaks/README.md#1-pullback-of-a-family-of-arcs), all vectors $`(q,n)`$ used at the bin lie on a single line through zero. In fact the symmetric region given by $`|q|\le2Q`$ and (3) has area $`\lesssim Q^2/Y\lesssim h M^2/N`$, smaller than $`M`$ by a fixed power. If these vectors spanned the plane, triangulation with the vectors, their negatives and the origin as vertices would give area $`\gtrsim M/u`$ since each nondegenerate triangle has area at least $`1/2`$.

Hence $`n/q=b/e`$ for a single reduced fraction per bin, with $`\gtrsim M/u`$ of the $`q`$ divisible by $`e`$. It follows that $`e\lesssim Q u/M`$. Since any $`q`$ has subpower many divisors, the number of resulting $`e`$ over all contributing bins is $`\lesssim (\#\mathcal D)u/M`$. By (3) these bins lie within distance $`\lesssim1/Y`$ of fractions of the resulting denominators. Each $`e`$ accounts for $`\lesssim e`$ bins. Thus

```math
h\lesssim\sum_e e
  \lesssim\frac{Q u}{M}\,\frac{(\#\mathcal D)u}{M}
  \lesssim h u.
```

This proves $`u\gtrsim1`$, finishing the proof.

## 2. Conditional estimates

[Low individual values and rational subtraction](deletion.md) proves the following application at the exponents of Active Lifts. On a set where the residual for one list with the stated exclusion of progressions is large, the low individual terms and the rational subtraction on each other list are small separately, apart from an exceptional set saving a fixed power. The other lists can be arbitrary within their speed bands.

[Application to joint energy](joint.md) shows that the characterization of simultaneous bounded levels in Peak Energy needs the exclusion of translated progressions in just **one** role.

## 3. Checks

With Python 3.10 or later and assertions enabled, run

~~~sh
python3 -IB check.py
~~~

The [finite checks](check.py) cover 6,049 inverse branch intersections, 12,820 fine denominator counts, 2,430 divisor bounds, 5,016 scale comparisons and 54,872 signed height inequalities.

These results do not settle the general single-grid question or the Lonely Runner conjecture.

OpenAI Codex and collaborating AI agents developed these proofs and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
