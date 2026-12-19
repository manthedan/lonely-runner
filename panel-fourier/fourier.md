# Sampling additive triples in a finite field

Use the primes $`\mathcal P`$ and absolute constant $`\epsilon`$ from [the index obstruction](primes.md). Put

```math
H(Y)=\sum_{p\in\mathcal P,\ p\le Y}1/p,\qquad
[b_p]_Y=H(Y)^{-1}\sum_{p\in\mathcal P,\ p\le Y} b_p/p.
```

For a finite set $`D`$ in a vector space write $`T(D)`$ for the number of ordered solutions of $`x+y=z`$ with all three entries in $`D`$. With three sets as arguments, take one entry from each in order.

## 1. A sampling theorem

Let $`L\to\infty`$ and take finite sets $`D`$, in arbitrary finite vector spaces over $`\mathbb F_\ell`$ for the fixed prime $`\ell`$. Suppose that on $`D`$ we are given subsets $`Z_p`$ for $`p\in\mathcal P`$ such that, in each case at fixed primes,

```math
\frac{|D|}{L}\to d<\infty,\qquad
  \frac{|Z_p|}{L}\to d/p,\qquad
  \frac{|Z_p\cap Z_r|}{L}\to d/(pr)\quad(p\ne r).
\tag{2}
```

Suppose the following limits exist, passing to a subsequence if necessary.

```math
b=\lim T(D)/L^2,\qquad b_p=\lim p^2 T(Z_p)/L^2.
```

Then

```math
\limsup_{Y\to\infty}[b_p]_Y\le(1-\epsilon)b.
\tag{3}
```

In brackets throughout (3), the input is the prime-indexed sequence $`(b_p)`$. In particular the normalized triangle densities cannot all be asymptotic to $`b`$ unless $`b=0`$.

No randomness or algebraic structure of the subsets $`Z_p`$ is assumed. A basic consequence of (2) is that for any subsets $`E\subseteq D`$ with limits $`e=\lim |E|/L`$ and $`e_p=\lim |E\cap Z_p|/L`$,

```math
\sum_{p\in\mathcal P}\frac{(p e_p-e)^2}{p}
  \le d e. \tag{4}
```

Indeed the vectors $`1_{Z_p}-1_D/p`$ are asymptotically orthogonal in counting measure divided by $`L`$, with limiting squared norms at most $`d/p`$. Use Bessel on any finite collection and then exhaust the primes. The case $`d=0`$ is immediate. In particular $`[|p e_p-e|]_Y\to0`$. The same conclusion holds for bounded tests with converging averages, replacing $`e`$ on the right of (4) by their limiting squared norm. We will also use (4) in probability spaces where the orthogonality is exact.

## 2. Reduction to one ambient space of size comparable to $`L`$

Use [the countable decomposition](subspaces.md#2-a-countable-decomposition) on a further subsequence. Any further limits below can be taken on additional subsequences since $`b,b_p`$ are already fixed. All contributions with an entry in $`D_*`$ tend to zero after normalization, both for $`D`$ and for each fixed $`p`$. For the union $`E`$ of pieces beyond the first $`J`$ excluding $`D_*`$, its contribution to $`b_p`$ is at most $`3d p e_p`$, by specifying one entry there and any second entry. Here we take the limits in (4) for each $`J`$. Thus after prime averaging its upper limit is at most $`3de`$, which tends to zero with $`J`$.

We need only prove (3) for each product $`A\times B\times C`$ of three fixed pieces. On the left intersect all three with $`Z_p`$ and on the right use $`T(A,B,C)`$. Take subsequences for the limits of the three pair intersection sizes of their containing subspaces, in units of $`L`$. If any one is zero, the triple counts are $`o(L^2)`$ because fixing the opposite entry allows at most that intersection size choices for the pair. Otherwise the three subspaces lie in a common subspace $`G`$ of size $`O(L)`$. Indeed the sum of the first two has size $`O(L)`$ by the product formula for subspace sizes, and meets the third in size $`\gg L`$ as well. Take a further limit of $`|G|/L`$, positive and finite.

Work with normalized counting on $`G`$, writing $`A_p=A\cap Z_p`$ and similarly for the other sets. We write $`t`$ for the normalized triple average of [the index obstruction](primes.md#2-a-strict-form-of-the-elementary-convolution-estimate), also on compact products of finite fields with their Haar probability. Since $`T(A,B,C)=|G|^2t(1_A,1_B,1_C)`$, it remains to prove

```math
\limsup_{Y\to\infty}
  \left[\lim p^2 t(1_{A_p},1_{B_p},1_{C_p})\right]_Y
  \le (1-\epsilon)\lim t(1_A,1_B,1_C). \tag{5}
```

Although $`G`$ need not contain all of $`D`$, the vectors $`1_{Z_p}-1_D/p`$ are still asymptotically orthogonal on the **whole** list with measure divided by $`|G|`$. We use them only against tests supported on $`A,B,C`$.

## 3. A common Fourier limit

There is a compact group $`K`$, a finite or countable product of copies of $`\mathbb F_\ell`$, and functions on $`K`$

```math
0\le a_p\le a\le1,\quad 0\le b_p'\le b'\le1,\quad
0\le c_p\le c\le1
```

representing the three pairs of indicators $`(1_{A_p},1_A)`$, $`(1_{B_p},1_B)`$, $`(1_{C_p},1_C)`$. In particular along a subsequence

```math
\lim t(1_A,1_B,1_C)=t(a,b',c),\qquad
  \lim t(1_{A_p},1_{B_p},1_{C_p})=t(a_p,b_p',c_p). \tag{6}
```

For every bounded measurable $`h`$ on $`K`$,

```math
\left[\left|\int h(p a_p-a)\right|\right]_Y\to0, \tag{7}
```

and similarly for the other two pairs.

Here is a construction. Order the characters of each finite space $`G`$ by the magnitude of the Fourier coefficient of $`1_C`$, breaking ties arbitrarily. Make the analogous lists for $`1_{C_p}`$ for each fixed $`p`$. Use an enumeration of all positions in all these lists. A character is identified with its linear form into $`\mathbb F_\ell`$ via $`u\mapsto\exp(2\pi i u/\ell)`$. Pass to a diagonal subsequence on which all finite linear relations in the enumeration stabilize, and all conditional means of all our indicators on cells given by finitely many such forms converge. This is possible by finiteness for each relation and compactness for the means. Use as a basis the successive new linearly independent forms in the limiting relations. On any fixed initial segment of this basis the finite maps are eventually surjective.

Use one coordinate of $`K`$ for each basis form. On the first $`j`$ coordinates take the limiting conditional means. These are consistent orthogonal projections under coordinate restriction. They converge in $`L^2`$ as $`j`$ increases, since squared norms are increasing and bounded, and the squared norm of a successive difference of nested projections is the difference of squared norms. The limit functions have the asserted bounds. For the triple averages on any fixed initial segment, projecting all three functions to the finite quotient keeps exactly the character terms in that quotient in the Fourier formula for $`t`$. The absolute error is at most the largest omitted Fourier coefficient of the third indicator by Cauchy–Schwarz and Parseval on the first two. For each particular third indicator, after including its first $`k`$ positions this error is at most $`1/\sqrt k`$ by Parseval. Taking limits gives (6), since $`t`$ is continuous under $`L^1`$ changes of bounded functions. Finally (7) for every finite-coordinate test is (4) in the normalization just explained, applied to $`h1_A`$. The right side of the Bessel inequality is bounded by a fixed multiple of $`\|h\|_2^2`$. Hence the inequality extends to all $`h\in L^2(K)`$ by approximation, first for any finite set of primes. This proves (7).

## 4. Cutting back to one finite quotient

Let $`a^0,b^0,c^0`$ denote the projections of $`a,b',c`$ on the first $`j`$ coordinates. Trim the sampled functions at these values, for instance $`\widetilde a_p=\min(a_p,a^0)`$. Since $`0\le a_p\le a`$,

```math
0\le a_p-\widetilde a_p\le a_p h,\qquad
h=(a-a^0)_+/a
```

with the quotient zero where $`a=0`$. Thus by (7)

```math
\limsup_{Y\to\infty}\left[p\|a_p-\widetilde a_p\|_1\right]_Y
  \le \|a-a^0\|_1.
```

This justifies trimming despite the small mass of $`Z_p`$. In the prime average of $`p^2 t`$ the combined cost of all three changes is bounded in upper limit by a fixed constant times the sum of the three $`L^1`$ errors of the projections. Indeed the mean of every sampled function is $`O(1/p)`$ by (2), and any pair of positions in the triple average has joint product Haar law.

For fixed $`j`$ and all primes except a set of vanishing relative weight in $`[\cdot]_Y`$, the mean of $`a_p`$ in each cell $`i`$ of the quotient is at most $`(1+\epsilon)a^0(i)/p`$, by (7) on the finitely many cells. Cells of zero mean require no exception. Use the analogous bounds on the other two functions. On three cells $`i,k,i+k`$ divide the trimmed functions by the corresponding three projected values, omitting terms with any zero value. We now have functions with values in $`[0,1]`$ and means at most $`(1+\epsilon)/p`$. Apply (1) on the remaining coordinate group. This is valid even for an infinite product, by projecting to finitely many coordinates and passing to the limit in $`L^1`$. Summing over $`i,k`$ gives

```math
p^2 t(\widetilde a_p,\widetilde b_p',\widetilde c_p)
  \le (1-\epsilon)t(a^0,b^0,c^0).
```

The omitted primes cost $`o(1)`$ in the average since $`p^2 t`$ is uniformly bounded by two of the sampled means times $`p^2`$. Average first at fixed $`j`$ and then let $`j`$ tend to infinity. The trimming cost tends to zero, proving (5) and the sampling theorem.
