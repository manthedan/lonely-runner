# Reduced pairs at the linear and near-linear scales

[Main results and proof index](README.md)

## 1. A linear-scale observation

Write $`H(v,w)=\max(v,w)/\gcd(v,w)`$. We use lists of $`O(N)`$ distinct positive integer labels. Suppose one list $`A`$ satisfies at least one of the following conditions.

* It has polynomial height and every grid $`g[1,N^{1+o(1)}]`$ contains $`o(N)`$ labels.
* It obeys [the denominator hypotheses (1)](README.md#1-the-law) at a polynomially bounded $`G`$.

Then for any other list $`B`$ of $`O(N)`$ distinct labels, even without a height assumption,

```math
\#\{(v,w)\in A\times B:H(v,w)\le JN\}=o_J(N^2) \tag{1}
```

for every fixed $`J`$.

Otherwise [the dyadic argument and dense case (4)](../scale-mass/README.md#1-a-weighted-gcd-graph-estimate-with-structure) give $`\gg N`$ labels on the $`A`$ side of the form

```math
v=Zr/s,\qquad s\mid Z,\qquad (r,s)=1,\qquad
s\asymp D,\quad r\ll N/D.
```

Here $`Z`$ is an integer and $`1\ll D\ll N`$. The dyadic estimate there applies on the two separate lists, with the two normalized populations in its Cauchy–Schwarz step. In either case we will use the following fact for a polynomially bounded positive integer $`P`$. There is a common $`L=N^{o(1)}`$ with

```math
(s,P)\mid L\qquad\text{for all but }o(D)
\text{ positive integers }s\ll D. \tag{2}
```

Indeed use $`T=\log N`$ and $`z=T^{1-1/\sqrt{\log T}}`$, and take $`L`$ the product of $`p^{\lceil 2\log T/\log p\rceil}`$ over $`p\le z`$. Count exceptional multiples directly, getting $`O(D)(z/T^2+\sum_{p\mid P,p> z}1/p)=o(D)`$ as in [the choice of divisor](README.md#2-choosing-the-divisor).

Under the first condition $`Z`$ is polynomial since $`Z\le vs`$. By (2) with $`P=Z`$, all but $`o(N)`$ of the displayed labels lie on the grid of step $`Z/(Z,L)`$ and length $`O(NL)`$, a contradiction.

Under the second condition write $`G/Z=a/b`$ in lowest terms. We have

```math
d_v=\frac a{(a,r)}\frac s{(s,b)}.
```

Indeed $`G/v=as/(br)`$ and $`(a,b)=(s,r)=1`$. Writing $`D_0=\max d_v`$, the possible $`r`$ are multiples of $`a/e`$ for some $`e\mid a`$, $`e\le D_0`$. Their number is $`O((N/D)D_0^2/a)`$, so $`a\ll D_0^2=N^{o(1)}`$. Moreover $`s/(s,b)`$ divides $`d_v`$ and hence $`(s,G)`$. By (2) with $`P=G`$ we now have $`d_v\mid a L`$ on $`\gg N`$ labels. This contradicts (1) of the conditional law and proves (1) here.

## 2. A pair estimate with fixed residues

In the [marked pair formula](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers) it suffices to assume (1) on the pairs in the formula. Fix $`M\ge1`$. Besides the gcd marks one may use arbitrary conditions on each numerator modulo $`M`$ at labels divisible by $`M`$. The main term still uses independent marks with their single-label distributions. In particular all the product mean assertions of [the residue lemma §1](../pair-sparse/residues.md#1-pair-means) hold under (1). This assertion concerns the unconditioned pair means.

Here are details of the change. Use $`v=ga,w=gb`$ with $`(a,b)=1`$, $`R=H(v,w)/N`$ and $`D=an-bm`$ as in the marked pair proof. For $`2^j\le R<2^{j+1}`$ and $`y=j^2`$ take $`j`$ large enough to include the primes of $`M`$ among $`p\le y`$. The exceptional pairs with bounded $`j`$ cost $`o(1)`$ by (1), and the large-prime argument is unchanged. In the small-prime prefix estimate retain also the residue class modulo $`M`$ of

```math
D/d,\qquad d=\prod_{p\le y}p^{\nu_p(D)}.
```

It is uniform on the unit classes independently of the valuations in the comparison law. Indeed, in the Bonferroni count for $`d\le R^{1/4}`$ impose one unit class on the cofactor and omit the primes of $`M`$ from the sieve. Each remaining squarefree divisibility test has main term divided by $`M`$ and the same $`O(1)`$ counting error by CRT. The resulting sieve density is $`\prod_{p\le y}(1-1/p)/\varphi(M)`$ per class. The discarded range and summed errors are unchanged up to fixed factors.

For integers $`u,z`$ satisfying $`az-bu=1`$ the numerators have the form

```math
m=uD+ak,\qquad n=zD+bk,\quad k\bmod g.
```

At $`p\mid M`$ the local unit part of $`D`$ modulo $`p^{\nu_p(M)}`$ is now supplied by the cofactor and the other small primes in $`d`$. Multiplication by a unit congruent to one modulo this power preserves all observed marks. Thus the comparison law at this prime is exactly that obtained from Haar $`D,k`$ in $`\mathbb Z_p`$. For fixed $`D`$, sampling $`k`$ modulo $`p^{\nu_p(g)}`$ suffices since the increments of $`m,n`$ under changing the lift are divisible by the respective local powers in $`v,w`$. Unimodularity gives the two independent Haar outputs, proving the assertion by the same partial summation.

## 3. Extracting the parts with short relations

Take $`U`$ of polynomial height with $`O(N)`$ labels. A part at $`G`$ will mean a subset of $`U`$ such that, uniformly,

```math
G/(G,v)\le N^{o(1)},\qquad v/G\le N^{1+o(1)}. \tag{3}
```

Here $`G`$ is a positive integer, necessarily polynomial on any nonempty part since $`G\le vN^{o(1)}`$. We use subsequences throughout. Extract a part $`A_1`$ of maximum limiting size relative to $`N`$, then repeat in the remainder, taking a part $`A_j`$ at $`G_j`$ and writing $`R_j=U\setminus\bigcup_{i\le j}A_i`$. Begin with $`R_0=U`$. At each step take the supremum over all further subsequences and all (3). Diagonal selection attains the supremum. Stop if it is zero, otherwise diagonalize again over all fixed steps in an infinite construction. Write $`\beta_j`$ for the maximal limiting size available in $`R_j`$. Thus $`\beta_j\to0`$ or the last $`\beta_j`$ is zero. We have the following properties.

* Within one fixed part all pair heights are at most $`N^{1+o(1)}`$ by writing $`v=G n/d`$ with $`n\le N^{1+o(1)}`$ and $`d\le N^{o(1)}`$. Between different fixed steps $`G_i,G_j`$ the height is at least $`N^\epsilon`$ for some $`\epsilon>0`$ depending on the pair. Otherwise on a subsequence (3) holds at the earlier step for both parts, contradicting maximality.
* For each fixed $`i`$, any subset of $`R_i`$ satisfying (3) at $`G_i`$ has size $`o(N)`$, including along subsequences. In particular

```math
\lim_{\eta\downarrow0}\limsup_N
N^{-1}\#\{w\in R_i:G_i/(G_i,w)\le N^\eta,\ w/G_i\le N^{1+\eta}\}=0. \tag{4}
```

This is again maximality, by taking $`\eta`$ to zero slowly.
* For every choice $`J_N=N^{1+o(1)}`$ there are $`o(N^2)`$ pairs in $`A_i\times R_i`$ with $`H(v,w)\le J_N`$. Indeed for fixed $`w`$ put $`a/b=G_i/w`$ in lowest terms. Then $`(an,bd)\le d(n,b)`$ for $`v=G_i n/d`$. If $`a>N^\eta`$, the height bound implies $`n/(n,b)\le N^{1-\eta+o(1)}`$. If $`b/a>N^{1+\eta}`$, it implies $`(n,b)\ge N^{\eta-o(1)}`$. In either case sum over the divisors of the polynomially bounded $`b`$ and the subpower choices of $`d`$, giving at most $`N^{1-\eta+o(1)}`$ choices of $`v`$. Use (4) on the remaining $`w`$.
* In $`R_j^2`$ the upper limiting number of pairs of height $`\le J_N`$, divided by $`N^2`$, is $`O(\beta_j)`$. Indeed a positive proportion forces a proportional fraction in one box by [the inverse theorem at exponent one](../ratio-boxes/README.md#1-an-inverse-theorem), using $`\Lambda(\delta)\ge\delta`$ and rescaling $`N`$ by a fixed constant if necessary. Its integer scale and the [polynomial denominator bound](../ratio-boxes/distances.md#4-boxes-in-an-almost-cover) make it a part as in (3). The latter bound only uses polynomial height once the list is given.

In particular, writing $`s_i=\lim|A_i|/N`$, the largest upper limiting proportion of pairs with height at most $`N^{1+o(1)}`$, after extraction, is $`\sum_i s_i^2`$. One single sequence $`J_N`$ suffices for equality by including all pairs inside each of the first $`k`$ parts with $`k`$ increasing sufficiently slowly.

## 4. Removing triples with two roles in a common part

Take $`U=V\cup P`$ with the hypotheses of §3 and suppose

```math
|V\cap g[1,N^{1+o(1)}]|=o(N)\quad
\text{for every sequence of steps }g. \tag{5}
```

No such condition is imposed on $`P`$. Use two roles taken from $`V`$, each with at most one permitted label per rational center, and a third from $`P`$ with even raw hits allowed. Retain the [interval, mask and score conventions](mixed.md#1-a-product-estimate). In particular all three centers must be distinct. Split each role by $`A_1,\ldots,A_k,R_k`$ with $`k`$ fixed. Keep the masks from the original lists, allowing further arbitrary sublist restrictions.

**Proposition.** On any Cartesian product of these pieces in which two of the three positions belong to the same $`A_i`$, the expected sum of scores is at most the product of the three means on the respective pieces, plus $`o(1)`$.

If the first two positions are in $`A_i`$, apply [the mixed theorem](mixed.md#1-a-product-estimate), since (3) and (5) imply both denominator hypotheses. Otherwise let $`A`$ be the role from $`V`$ in $`A_i`$ and $`B`$ the other role from $`V`$. Write $`C`$ for the third role in $`A_i`$ and use $`G=G_i`$. We can suppose $`C`$ has unit multiplicity at every center. Indeed truncate to the first $`L_0`$ ranks as in [the rank argument](mixed.md#4-completing-the-reduction). This costs arbitrarily little because $`X_A^2`$ is uniformly integrable and $`\mathbb E X_B^2=O(1)`$, so $`X_A X_B`$ is uniformly integrable by Cauchy–Schwarz. Use a separate estimate for each rank.

Split $`C`$ as in [the common-divisor reduction](mixed.md#4-completing-the-reduction). On the part satisfying the denominator hypotheses the mixed theorem applies with $`A,C`$ and third role $`B`$. The other part has all labels divisible by $`J=G/(G,L)`$ for some $`L=N^{o(1)}`$. By [the common-divisor argument](mixed.md#3-independent-observations-of-the-first-two-roles) we can decrease $`J`$ by a further subpower factor so $`X_C`$ is within $`o(1)`$ in $`L^1`$ of its projection onto $`Jt`$. Hence

```math
\mathbb E X_A X_C=m_A m_C+o(1). \tag{6}
```

Indeed first truncate $`X_A`$, using uniform integrability of its square and bounded second moment of $`X_C`$. The conditional Poisson law with starting modulus $`J`$ applies to $`A`$ and proves (6) by taking the truncation to infinity.

We may restrict to $`X_A,X_C\le K`$ at a cost tending to zero as $`K\to\infty`$ by the pair cap with $`X_AX_B`$, uniform integrability and the first moment bound. It suffices to factor the first moment of $`B`$ against

```math
F=(X_A\wedge K)(X_C\wedge K),
```

since $`0\le\mathbb E F\le m_A m_C+o(1)`$ by (6). In $`B`$ first take any portion satisfying (3) at $`G`$ with subpower losses. On this portion one can instead use the original mixed theorem on $`A,B`$ and third role $`C`$, by (5). After subsequences, as in [the near list extraction](mixed.md#4-completing-the-reduction), it remains to treat

```math
G/(G,w)\ge N^\eta\quad\text{or}\quad
w/G\ge N^{1+\eta},\qquad w\in B, \tag{7}
```

for fixed $`\eta>0`$. Indeed use the maximum of the two quantities $`G/(G,w)`$ and $`w/(GN)`$ for that extraction. The number of intermediate labels divided by $`N`$ can be made arbitrarily small by decreasing $`\eta`$. Their cost tends to zero by the pair cap with a role from $`A`$ and the distinct-center estimate.

## 5. An outside first moment

We give the fact used in the last step more generally. Take any fixed number of counts on lists obeying (3) at $`G`$, even raw, with arbitrary prescribed additive time shifts which can depend on $`N`$. Use the masks and fixed bounds on number of interval pieces and errors as above. Let $`F`$ be any uniformly bounded function of these counts. For a count $`X_B`$ with unit cap at centers and labels satisfying (7),

```math
\mathbb E F X_B=m_B\mathbb E F+o(1). \tag{8}
```

Split at the first alternative in (7). The [sampling lemma](shifts.md#3-a-sampling-lemma) supplies $`Q\mid G`$ for which all but $`o(N)`$ of the observed labels are multiples of $`Q`$, with (6) of that lemma, and the outside list satisfies (2) of that chapter up to $`o(N)`$ discarded rows. The approximation of $`F`$ in $`L^2`$ by its projection onto $`Qt`$ follows as there by changing one primary component at a time. The same union bound applies to raw counts and arbitrary fixed translates. The projected outside count converges to its mean in $`L^2`$ by [the projection theorem](../projection-cuts/README.md#1-the-projection-theorem) and the deleted rows are harmless as in [the large-denominator proof](mixed.md#3-independent-observations-of-the-first-two-roles).

In the second alternative, $`F`$ has at most $`GN^{2+o(1)}`$ boundary points as a step function. Average $`X_B`$ over translations of size at most $`h=1/(GN^{2+\eta/2})`$. This changes the pairing by $`o(1)`$ by Cauchy–Schwarz, since the full $`h`$-neighborhood of the boundaries has measure $`o(1)`$ and $`\|X_B\|_2=O(1)`$. The averaged count tends to its mean in $`L^2`$. To see this, replace the interval at each permitted center by its length times the uniform density on the centered interval of radius $`h`$. Each interval lies within $`O_R(h N^{-\eta/2})`$ of its center, so the replacements bound the average from both sides using radii $`h(1\pm O_R(N^{-\eta/2}))`$ and the original normalizing factor $`1/(2h)`$. In each bound the weight per center is $`O_R(N^{-\eta/2})`$ and the sum of weights times scale is bounded. The [variance bound for reduced centers](../projection-cuts/scales.md) applies since equal reduced denominators give the same weights. Both bounding means differ from $`m_B`$ by $`o(1)`$. This proves (8) and finishes §4.
