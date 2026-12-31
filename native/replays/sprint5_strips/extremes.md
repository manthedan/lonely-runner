# Sharp extremes for sparse changes to a grid

Use the notation and bounds (1)–(4) of [the strip calculation](blueprint.md). This supplement combines the independent Astra arithmetic and geometric reviews, the original argument, and a characterization of the maximizing sets. The native sources are THM_QUADRATIC_ISOLATION and §§6–7 of native/formalizations/replacement-rigidity/README.md. The latter bounds the sublinear deletion maximum between $`(2\log2-o(1))r/n`$ and $`2r/n`$ and proves the exact limit for one deletion.

## 1. A lower bound even for one unpaired hole

Suppose $`r=o(n)`$ and $`u\ge1`$ counts **all** unpaired holes. Allow arbitrary height and dilation. If $`s\le r+K u`$ with fixed $`K\ge0`$, then uniformly

```math
n^2p\gg_K r^2+u^2T,\qquad T=\frac{\log(en/u)}{(\log(e+\log n))^{1/u}}.
```

In particular this applies for $`|V|\le n`$. There is no subtraction of $`\log^* n`$ even if $`u=1`$.

A pairing consumes a distinct outsider divisible by $`g`$ since $`(k-1/2)n<kq<kn`$ determines $`k`$ and then $`q`$. Thus $`s_f\le(K+1)u`$. By the strip calculation $`T\to\infty`$. If $`r\le u\sqrt T`$ the loss $`12us=O_K(u^2\sqrt T)`$ in (2) is absorbed. Otherwise $`u=o(r)`$ and $`r^2>u^2 T\ge\log(en)/L`$ by monotonicity of $`u^2\log(en/u)`$. Hence $`\log^* n=o(r)`$ and $`|V|\le n+o(r)`$. Native THM_QUADRATIC_ISOLATION gives $`n^2p\gg(r-\log^*n)^2\gg r^2`$. The fully paired case is genuinely different. THM_GRID_EDGE supplies zero examples.

## 2. Sharpness in the mixed range

Take $`g=1`$, delete $`q=n-d`$ for $`1\le d\le r`$, insert $`2q`$ for $`u<d\le r`$ and insert $`n,\ldots,n+u-1`$. When $`4r<n`$, the size is $`n-1`$, height below $`2n`$, and precisely the first $`u`$ holes are unpaired. For a paired index $`Z_q\ge1/2`$, so only $`F<2d`$ contributes and $`E_q\le4d/3`$. The other $`u`$ prices together are $`O(u^2 T)`$ along the balanced CRT construction of the strip calculation with $`u`$ groups and $`X\ge r`$ as large as desired, by its harmonic estimate. The same holds at all sufficiently large $`n`$ if $`u\ge\log L`$ by the elementary upper harmonic sum, since $`L^{1/u}\le e`$. Equation (1) costs $`O(r^2)`$ more. This matches the order for every mix along sequences. No matching claim for every fixed $`n`$ with small $`u`$ is intended.

## 3. The exact correction for pure deletions

For $`W=\varnothing`$,

```math
n^2p=\sum_{q\in D}E_q+
  \sum_{\substack{q,F\in D,\ (q,F)=1\\q+F>n}}\frac{n(q+F-n)}{qF}, \tag{6}
```

where the last sum is ordered. The same expression computed with the actual $`E_q`$ is an upper bound with outsiders. Its correction is at most $`r(r-1)`$ since $`(n-q)(n-F)>0`$.

Work in phase $`gt\bmod1`$. Apart from endpoints a grid hit at $`j`$ has $`|jgt-a|<1/n`$. Reduce $`(j,a)`$ to a primitive pair by dividing by its gcd. Two different primitive pairs with errors of one sign are impossible since the absolute determinant is strictly below 1. A unique primitive hit contributes exactly the disjoint part of (1) for pure deletions. With outsiders it can contribute only on that same part after the zero cut. Indeed a nonzero residue hit from any grid index would give a second primitive pair.

For two primitive hits of opposite signs at $`q,F`$ write the errors $`x/n,-y/n`$ with $`0<x,y<1`$. Then $`Fx+qy=n`$ by determinant one, so $`q+F>n`$ and $`(q,F)=1`$. Conversely for such an ordered pair the two integers in the approximations exist uniquely up to integral translation since $`qc-Fb=1`$. The allowed interval $`(n-q)/F<x<1`$ has time length $`(q+F-n)/(nqF)`$ in phase $`gt`$. Multiples cannot interfere. For instance $`2q<n`$ implies $`x>1/2`$, and an additional nonprimitive hit reducing to $`q`$ would need $`mx<1`$ for an integer $`m\ge2`$. The other sign is symmetric. This proves (6), including the sufficiency in the absence of outsiders.

## 4. The maximum and all near maximizers

For $`1\le r=o(n)`$ the maximum over $`r`$ deletions is

```math
\max p=(2\log2+o(1))\,r/n.
```

The supremum when exactly $`r`$ insertions are required has the same leading term. For $`s=O(r)`$ a sequence attains this asymptotic **if and only if** for all but $`o(r)`$ of its omitted labels, uniformly,

```math
q\ge n/2,\quad q/n=1/2+o(1),\qquad \ell(q)=1-o(1),\qquad
\mathbb E \min(1,Z_q)=o(1).
```

For pure deletions the last requirement is automatic on $`q\ge n/2`$. Uniformity here means that exceptions may be discarded along the sequence, equivalently convergence in proportion for each fixed tolerance.

Put $`c_q=E_q/n`$. Always $`c_q\le2\ell(q)\le2`$, so even labels cost at most 1. If $`2q<n`$ is retained in the template, meaning $`2gq\in V`$, then $`c_q\le1`$ by the zero cut. If $`q\ge n/2`$, dropping the cuts and the coprimality condition gives

```math
c_q\le 2(d/q)\log(n/d)+2/q\le 2\log2+4/n.
```

Indeed $`z\log(1+1/z)`$ increases strictly on $`z>0`$ by integration or differentiation, and $`z=d/q\le1`$.

Group each remaining odd $`q<n/2`$ with its deleted double, adding its quadruple if $`4q<n`$ and deleted. These groups are disjoint by unique odd part. A triple costs at most $`2+1+1`$. If $`4q<n`$ is retained, the two cost at most $`3/2+1`$ by the zero cut at $`1/4`$. Otherwise $`q\ge n/4`$, so $`d/q\le3`$ and the two cost at most $`6\log(4/3)+8/n+1`$. In each case the average is bounded strictly below $`2\log2`$ for large $`n`$. This proves the upper bound by (1) and forces only $`o(r)`$ lower-half labels in a near maximizer. It also forces $`q/n\to1/2`$ in proportion among the remaining labels by strict monotonicity.

There $`d/F\ge1/3`$ eventually. The full harmonic sum normalized by $`2/q`$ tends to $`2\log2`$ by integral comparison. Omitting nonunits subtracts between $`(2/3)(1-\ell(q))`$ and $`2(1-\ell(q))`$. On units the cuts subtract between $`(2/3)\ell(q)\mathbb E\min(1,Z_q)`$ and $`2\ell(q)\mathbb E\min(1,Z_q)`$. Thus the other requirements are necessary and sufficient by (1), since $`rs+r^2=o(rn)`$.

Finally, for fixed large $`B`$, integers $`q\equiv1\bmod B!`$ in $`(n/2,n/2+n/(2B))`$ have mean $`1-\ell(q)\le1/B+o(1)`$. Each prime $`p>B`$ divides at most a $`1/p`$ fraction plus one label, so sum the reciprocal bounds. At least half this progression has $`1-\ell(q)\le 3/B`$ for large $`n`$. Choose $`B`$ tending to infinity slowly enough to supply $`r`$ labels. For optional insertions take $`g`$ times $`\lceil17n/16\rceil,\ldots,\lceil17n/16\rceil+r-1`$. These are not multiples of any chosen $`gq`$ for large $`n`$, and $`Z_q=0`$ on every lift. This proves asymptotic attainability in both forms. When $`g=2`$ these insertions also fit below $`9n/4`$ for all sufficiently large $`n`$.

## 5. Calculation with large dilations

The command-line program measure.py accepts n and the omitted indices, followed optionally by --dilation g and --insert with the added speeds. It returns an exact rational for pure deletion and an enclosure otherwise. For instance deleting indices 5, 6 and 7 at n=8 gives 1/3.

For speed $`v`$, a zero hit requires $`q\mid v`$. Given this, set $`m=g/\gcd(g,v/q)`$. The hit occurs at the center exactly when $`m\mid U`$, impossible when $`\gcd(m,q)>1`$. Otherwise the fraction of lifts is $`1/m`$. Process speeds in increasing order so the first hit has the largest cut. For retained multiples of $`gq`$ the first alone suffices. Represent the indicator of no earlier hits as a signed sum of indicators $`[a\mid U]`$. Including the next divisibility multiplies each such term by $`[m\mid U]`$, replacing $`a`$ by $`\operatorname{lcm}(a,m)`$. Subtract these contributions and record their expectation as the probability of this first hit. The complexity can depend on the number of divisors generated, but it requires no loop through all $`g`$ lifts. For a lower bound keep only positive values of $`E_q-12s`$ by (1). For the upper bound use Step 3.
