# How many replacement decisions can interact?

Sprint 5, written against commit fd415a45. The motivating example is Sprint 4's exact cubic for doubling. Its inverse formula for degree three is independent of the argument here.

## 1. The degree theorem

Fix $`n\ge3`$ and switches at any subset $`Q`$ of the integer indices $`n/2<j<n`$. Start with $`[1,n-1]`$. The switch $`X_j=1`$ replaces $`j`$ by $`k_j j`$ for a prescribed integer $`k_j\ge2`$. A repeated speed imposes the same constraint twice. Write $`P(X)`$ for the measure of $`t\bmod1`$ with $`\|vt\|>1/n`$ for every resulting speed. Use the unique multilinear polynomial on the Boolean cube (uniqueness follows by inclusion-exclusion on subsets).

* For one common multiplier $`k`$ the degree is at most

```math
2+\begin{cases}2&k=3,\\ \lfloor k/2\rfloor&\text{otherwise}.\end{cases}
```

For each $`k`$ equality holds with all switches available and every sufficiently large $`n`$.
* For arbitrary choices with all $`k_j j\le\lfloor9n/4\rfloor`$ the degree is at most **five**. Equality holds even with distinct new speeds for every sufficiently large $`n`$. At $`n=40`$ the five switches $`(23,2),(29,2),(25,3),(27,3),(26,2)`$ have joint coefficient $`-1/3375`$.

## 2. Pointwise clauses

Ignore the finitely many boundary times. Write $`A`$ for the original indices $`j`$ with $`\|jt\|<1/n`$ and $`B`$ for the switches whose new speed has distance $`<1/n`$. If $`A\not\subset Q`$ or $`A\cap B\ne\varnothing`$, the integrand is identically zero. Otherwise it is

```math
\prod_{j\in A}X_j\prod_{j\in B}(1-X_j).
```

Call the latter times admissible. By the least gap among $`0,t,\ldots,(n-1)t`$, $`A`$ is nonempty. Two distinct original hits with errors of the same sign force their difference to hit below $`n/2`$, impossible. Thus $`|A|\le2`$. The sign at the maximal possible degree $`2+\max|B|`$, when attained with two original hits, is always $`(-1)^{\max|B|}`$. No cancellation of such coefficients is possible.

## 3. A common multiplier

Suppose $`|B|\ge3`$. The vectors $`(j,b_j)`$ with $`j\in B`$ and $`|jkt-b_j|<1/n`$ are collinear. Indeed two errors of the same sign have determinant of absolute value $`<1`$ by writing it as a difference of two terms of that sign in magnitude below 1. Two such vectors are distinct positive multiples of a common primitive vector $`(D,b)`$. An independent third vector would have absolute determinant at least two with the larger multiple, whereas every pair has absolute determinant below two.

Write $`j=mD`$. For $`kD<n`$, the original speed $`kD`$ hits and has to be switched. If any $`m\ge k`$, its replacement also hits since $`|k^2Dt-kb|<k/(mn)\le1/n`$. Thus $`kD<n`$ allows only $`k/2<m<k`$. If $`kD\ge n`$, we have $`a<m<2a`$ with $`a=n/(2D)\le k/2`$. Either interval contains at most $`\lfloor k/2\rfloor`$ integers. For the second, if $`a\le\lfloor k/2\rfloor`$ use its length, otherwise use the two endpoints and $`2a\le k`$.

This handles all sizes for $`k\ge3`$. For $`k=2`$, every $`j\in B`$ has $`jt`$ within $`1/(2n)`$ of a half-integer (an integer would make $`j\in A`$). Two would force a low difference. The same observation holds among the double replacements in a mixed system.

## 4. Sharpness for one multiplier

For fixed $`k\ne3`$, take a multiple $`T`$ of $`k`$ with $`n+6\le T\le n+k+5`$. For large $`n`$ choose $`q<r`$, $`q+r=T`$, $`(q,T)=1`$ with $`q`$ within 2 of $`T/2`$. Use $`(T-1)/2`$ if $`T`$ is odd, $`T/2-1`$ if $`4\mid T`$ and $`T/2-2`$ otherwise. Both indices belong to $`(n/2,n)`$. Choose $`t=b/T`$ with $`bq\equiv1\bmod T`$. Then $`A=\{q,r\}`$, their replacements clear, and precisely the positive multiples of $`T/k`$ in $`(n/2,n)`$ form $`B`$. Indeed $`k\mid T`$ leaves no other residues within $`T/n<2`$ of zero. For large $`n`$ these indices have multipliers $`m=\lceil k/2\rceil,\ldots,k-1`$ on $`T/k`$.

For $`k=3`$, choose $`q`$ from $`n-5,n-4`$ prime to 3 and put $`r=q+3`$, $`T=q+r`$. Again $`A=\{q,r\}`$ at the same inverse time and their replacements clear. Now $`q+1,q+2\in B`$ since their triples are $`2q+r,q+2r`$. All these witnesses persist on an open interval. Step 2 proves the claimed degree.

## 5. The mixed height bound

Only $`k=2,3,4`$ arise. Partition $`B`$ into $`B_k`$ by multiplier. The arguments in Step 3 for 2 and for collinearity still work, but a hit at $`kD`$ could now have a different multiplier. Instead observe that $`jt`$ for $`j\in B_k`$ is within $`1/(kn)`$ of $`a/k`$ for some $`a\in\{1,\ldots,k-1\}`$. The same center cannot be used twice, even across multipliers, by the low difference test. For $`k=4`$ the two centers $`1/4,3/4`$ cannot both occur since twice the index difference is $`\le n/8`$ and hits. Thus $`|B_2|+|B_4|\le2`$, and $`|B_3|\le2`$.

Suppose $`y<z`$ are both in $`B_3`$. One phase is near $`1/3`$, the other near $`2/3`$. Hence $`q=2y-z`$ and $`r=2z-y`$ hit, by the triangle inequality on their errors. Both are positive and below $`n`$ since $`n/2<y<z\le3n/4`$. Thus $`A=\{q,r\}`$. By reflection use $`qt=b+x/n,\ rt=c-w/n`$ with $`0<x,w<1`$. The positive integer $`qc-rb=(rx+qw)/n`$ is below two, so it is one. In particular $`x+w>1`$. We have $`|2x-w|,|x-2w|<1`$ from the hits at $`3y,3z`$ (for two triples we have $`n\ge5`$ so the displayed errors give the nearest integer). Consequently $`x,w>1/3`$.

Consider any hit $`v=k_jj`$ with $`j\in B_2\cup B_4`$. Write the speed and its nearest integer as the integral combination of $`(q,b),(r,c)`$ with coefficients $`a,d`$ using determinant one. Then $`|ax-dw|<1`$. Opposite nonzero signs are impossible, so $`a,d\ge0`$, $`a+d\le4`$ by height. With one zero, the other is at most two by $`x,w>1/3`$. The only speeds above $`n`$ left on these axes are $`2q,2r`$, impossible since their halves are in $`A`$ and their quarters are too small.

The case $`3q+r\le9n/4`$ implies $`r<3n/4`$ and $`3q+2r<3n`$, hence $`x>(n-q)/r>2/3`$ and $`3x-w>1`$. The symmetric case is identical. This leaves

```math
q+r,\quad 2(q+r),\quad 2q+r,\quad q+2r.
```

If $`q,r`$ are odd, only the first two are even and they both require the same switch $`(q+r)/2`$ since $`n<q+r<2n`$. Otherwise one is even, so $`q+r`$ is odd and $`2(q+r)`$ is neither eligible for doubling nor divisible by four. Only one of the last two is even, and a speed cannot be both an eligible double and an eligible quadruple since their height intervals are disjoint. Thus $`|B|\le3`$ always.

## 6. Sharpness and evaluation

Choose an odd integer $`q`$ prime to 3 in $`(.56n,.64n)`$ and take $`r=q+6`$. For large $`n`$, $`q,r`$ are coprime, $`q+6<.75n`$. Use triples at $`q+2,q+4`$ and doubles at $`q,q+3,r`$. The time in Step 4 with $`T=q+r`$ again has $`A=\{q,r\}`$ and the other three switches in $`B`$ because their images are $`2q+r,q+2r,T`$. All comparisons are strict and the five inserted speeds are distinct. For $`n=40`$ use $`q=23`$. Step 2 proves sharpness.

The calculator law.py partitions the unit interval at $`(nb\pm1)/(nv)`$ for each original or inserted speed, grouping simultaneous endpoints. It sums the exact lengths with common $`(A,B)`$ and uses the product in Step 2. Thus degree bounds use all times and do not rely on sampling. The number of events is twice the sum of the speeds, giving $`O(n^2)`$ events at bounded height. Each coefficient can be read off by subset inclusion without expanding the polynomial.
