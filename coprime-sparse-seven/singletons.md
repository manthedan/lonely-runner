# A character from singleton labels

This builds on [the frequency dichotomy](spectrum.md) and [the cycle analysis](cycles.md). See [single.py](single.py) for the integer checks.

## 1. Result

As in those notes let $`n=7h`$, $`7\nmid h`$, all prime divisors one modulo three, $`h\ge7500`$, $`H=\mathbf Z/h`$. Assume $`A=-A\subseteq\mathbf Z/7\times H`$ has density at least $`1/3`$ and no primitive triples. Write $`B_t`$ for its rows, $`d_j=\Pr(|B_t|\ge j)`$, $`C=\Pr(0\in B_t)`$. Assume the low branch $`d_6<1/13`$. Use the common dilation from the cycle analysis, so almost every three-point row is consecutive.

For $`x\in H`$ put

```math
r(x)=\sum_{p\mid(x,h)}1/p,\qquad
r_*(x)=\sum_{\substack{p\mid(x,h)\\p\ge31}}1/p.
```

Here and below $`p`$ runs through primes. Define $`S`$ to consist of all nonzero $`x\in H`$ with $`B_x\setminus\{0\}\ne\varnothing`$, such that thirteen and nineteen do not both divide $`(x,h)`$, and

```math
r_*(x)\le
\begin{cases}
  .010&13\mid(x,h),\\
  .009&19\mid(x,h),\\
  .041&\text{otherwise}.
\end{cases}
```

We prove $`\mu(H\setminus S)<.170`$ and construct a character $`\chi:H\to\mathbf R/7\mathbf Z`$ with the following property. There are real lifts

```math
s_j(x)\equiv j-\chi(x)\pmod7,\qquad
s_{-j}(-x)=7-s_j(x)
```

for every $`x\in S,\ j\in B_x\setminus\{0\}`$. On every **regular triangle**, meaning a triple $`x+y+z=0`$ of elements of $`S`$ with $`\gcd(x,y,h)=1`$, these lifts satisfy

```math
8\le s_i(x)+s_j(y)+s_k(z)\le13 \tag{1}
```

for independently chosen nonzero labels in the respective rows. In particular there is no carry ambiguity in these inequalities. No lower bound on the number of entries in any given row is needed. The argument also works in the [sequential setting](spectrum.md#6-the-sequential-version), for all sufficiently large indices in the low branch, after removal of the exceptional triples. In that application all statements are for the resulting symmetric sets.

This note supplies the character and the real inequalities. The remaining question is to use the lift to bound the locations of the points.

## 2. Numerical tails and allowed shapes

Here are details of the elementary probability computations in `probabilities`. For $`k=1,3`$ let $`F_k(s)`$ bound the probability that a random sum of reciprocals of primes one modulo three from thirty-one upwards is at least $`s`$, each reciprocal included independently with probability $`k/p`$. Denote by $`F_1^+(s)`$ the corresponding bound starting at thirteen. Thus

```math
F_1^+(.070)<.09,\qquad F_1^+(.145)<.001.
```

The checker sums over the first thirteen primes starting at thirty-one, rounding each reciprocal up to the next multiple of $`10^{-5}`$. For the remainder $`R`$ it takes the least of one and several bounds $`\mathbb E e^{L R} e^{-L t}`$ for $`\Pr(R\ge t)`$. Here $`0<L\le1600`$. It multiplies the factors $`1+k(e^{L/p}-1)/p`$ to $`10^4`$. The log of the remaining product is at most $`kL/(10^4-L)`$ by $`e^u\le1/(1-u)`$ and summing over all integers. For exponentials of positive arguments use $`e^u\le(1-u/2^{16})^{-2^{16}}`$, rounding up at each squaring. For $`e^{-L t}`$ use $`(1+L/10^5)^{-\lfloor10^5 t\rfloor}`$, using exponent zero for negative $`t`$ and rounding up after each factor. Thresholds above one may be replaced by one.

All cycle estimates below apply to the rows $`U_t=B_t`$ when they have at most two entries or are consecutive triples. Set $`U_t=\varnothing`$ otherwise. By the [cycle analysis](cycles.md) the mean row size after this change is at least $`7/3-.0001`$. Denote this number by $`M`$. The change commutes with negation.

Here is the rule for applying the integer potentials in `support`. For any marker $`Y\subseteq B_x`$, the rows $`U_t`$ with $`\gcd(t,x,h)=1`$ lie on closed walks in the graph with transitions

```math
U\longrightarrow V\quad\text{when}\quad
V\cap\{i+j:i\in U,\ j\in Y,\ (i,j)\ne(0,0)\}=\varnothing.
```

Indeed translation by $`x`$ permutes those positions. For score $`w(U)`$, the checker proves a cycle bound $`L`$ by constructing a potential $`P`$ with $`P(V)-P(U)\ge w(U)-L`$ on every allowed transition, and checking every edge by integers. In particular

```math
\mathbb E_t w(U_t)\le L+r(x)(\max w-L). \tag{2}
```

At every marker consisting of two entries at distance three, the score $`3|U|-1_{\{0\in U\}}`$ has cycle bound six. Since $`C\le22/39`$, this forces $`r(x)>.145`$. Thus the positions with such a marker have density less than $`.001`$. Keep at most one entry of each distance-three pair in the trimmed rows. For the translation tests below we now have rows $`V_t\subseteq B_t`$ of mean size greater than $`7/3-.0011`$, belonging to a list of 29 possibilities. These are all the translates modulo seven of

```math
\varnothing,\quad\{0\},\quad\{0,1\},\quad\{0,2\},\quad\{0,1,2\}.
```

## 3. A bound on missing labels

Write $`l=\Pr(B_t\subseteq\{0\})`$, $`X_i=\Pr(i\in B_t)`$. We show

```math
l<.134. \tag{3}
```

Suppose to the contrary that $`l\ge.134`$. Let $`u`$ be the density of rows $`\{0,a,2a\}`$, $`a\ne0`$, and put $`b=1-d_1,\ \delta=1-d_2`$. The sign deletion in the proof of [the dichotomy](spectrum.md#3-restrictions-on-the-rows) gives

```math
2d_3-u\le2/3,\qquad
u\ge2(b+\delta-4d_4),\qquad
C\ge u+l-b\ge3l-8d_4>.40.
```

The middle inequality follows from the first and total mass.

### A rank refinement

We claim

```math
C+2X_i\le 21/19 \qquad(i\ne0). \tag{4}
```

Compare two copies of column $`i`$ by their difference into column zero. Apply [rank averaging](../coprime-thirds/rank.md) and its [untested version](rank.md#1-stronger-rank-averaging-without-exceptions) with $`Q=19`$ at all steps except the first digit at thirteen. This is allowed on later digits at thirteen since $`19\le2\cdot13`$. If thirteen is absent, the result follows at once, assuming $`X_i>1/19`$ as we may in seeking a contradiction.

At the last averaging step there are two identical rows of densities for column $`i`$ and one for column zero. Write $`z=L_{19}(x)=\min(19x-1,(19x-1)/18)`$ for each entry and sort each row nonincreasingly, using the same tie order in the two identical rows. At any triple of indices starting at zero, the sum of the three $`z`$ values is at most one if the index sum is at least thirteen. It is also at most one for index sum twelve if both indices in the identical rows are at least one. Indeed by Cauchy–Davenport the three initial segments admit a difference equation. If the only solution found is the exceptional zero triple, each of the first two segments contains a common nonzero label by nestedness. Its difference with itself works.

Let $`a,a,c`$ be the counts of strictly positive $`z`$ in these three rows, $`d=2a+c-13`$. In a violation of (4) we have $`X_i>(21/19-22/39)/2`$, hence $`a\ge3`$. Also $`c\ge5`$ since $`C>.40`$. If $`a=3,c\ge9`$, the sorted triple of indices $`(2,2,8)`$ forces the $`z`$ at index two in each identical row below $`1/2`$. This gives $`X_i\le(2+10/19+10/19)/13`$, a contradiction. Thus either $`a\ge4`$ or $`d\le1`$.

We spell out the needed packing. Each positive entry has capacity one and each other entry $`1/18`$. To prove (4) it suffices to save $`d`$ units, a triple of three positive entries saving two per unit of weight, one of two positives saving one. This is the [rank packing criterion](../coprime-thirds/rank.md#2-reformulation-as-a-packing). If $`d\le0`$ nothing is needed.

* At $`d=1`$ take total weight one from nonpositive entries, each paired with the last positive entry of each other row. All index sums are at least twelve, with positive indices in the two identical rows. There are 25 nonpositive entries.
* At $`2\le d\le5`$ take the [untested packing](rank.md#1-stronger-rank-averaging-without-exceptions) on positive depths. These are counted backwards from zero at the last positive, and never exceed two. Thus again the identical rows have positive indices. Concretely use depths $`(0,0,0)`$ at two, half of each permutation of $`(1,0,0)`$ at three, depths $`(0,1,0),(1,0,1)`$ at four, and the three cyclic permutations of $`(0,1,2)`$ at five.
* For $`d\ge6`$ with each count at least $`d/2`$, use the all-positive packing from [the rank proof, Section 3](../coprime-thirds/rank.md#3-packing-when-all-rows-have-long-positive-parts), which uses only index sums at least thirteen. If the smallest count is shorter, it is at least three, so the corresponding case of [Section 4](../coprime-thirds/rank.md#4-packing-when-the-third-positive-part-is-short) uses only positives with the permitted third-row weight. These packings are unchanged at the indicated capacities because they never use nonpositive entries.

This proves (4), and summing over the six nonzero columns gives $`C\le28/57`$.

### Cycles from a noncorner marker

The density of three-point consecutive rows other than $`012`$ and $`056`$, writing rows by their labels, is at least

```math
1/3+\delta+l-C-.0001>.09,
```

using $`d_3\ge 1/3+b+\delta-4d_4`$ and $`u\le C-l+b`$. Hence we can choose such a row with $`r(x)\le.070`$. Reflecting gives one of the three markers in the following table.

For the following cycle tests return to the rows $`U_t`$ of Section 2, with distance-three pairs still allowed. Thus their mean size is at least $`7/3-.0001`$. For such a row $`U`$ put $`K_j(U)=|U\cap\{0,j,-j\}|`$ and $`R(U)=2\cdot1_{\{|U|=3\}}-1_{\{U=012\text{ or }056\}}`$. We have $`\mathbb E R(U)\le2/3`$ by sign deletion and $`\mathbb E K_j(U)\le21/19`$ by (4). The score is

```math
w(U)=a1_{\{U\subseteq\{0\}\}}+b'|U|-d'R(U)-eK_2(U)-fK_3(U).
```

The table lists the coefficients, the cycle bound and the excess of the maximum over the bound.

| Marker | $`a`$ | $`b'`$ | $`d'`$ | $`e`$ | $`f`$ | $`L`$ | Excess |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 123 | 13 | 13 | 5 | 3 | 1 | 24 | 3 |
| 234 | 8 | 7 | 3 | 1 | 0 | 14 | 2 |
| 016 | 11 | 9 | 3 | 2 | 1 | 17 | 2 |

Here $`\Pr(U_t\subseteq\{0\})\ge l`$. Substitution in (2) gives $`l<.134`$ in all cases. Thus (3) follows.

The other exclusions from $`S`$, apart from zero itself, have total density at most

```math
pq+p(1-q)F_1(a)+(1-p)qF_1(b)+(1-p)(1-q)F_1(c)<.035,\tag{5}
```

where from now on

```math
p=1/13,\quad q=1/19,\quad (a,b,c)=(.010,.009,.041).
```

This uses independence of divisibility at distinct primes and stochastic domination if either is absent. In particular the complement of $`S`$ has density less than $`.170`$ even if a bounded number, up to six, of additional positions are removed.


## 4. Winding of a tetrahedron

Choose a nonzero label $`j(x)\in B_x`$ at each $`x\in S`$, with $`j(-x)=-j(x)`$. This is possible since $`h`$ is odd. For a regular triangle define

```math
D(x,y,z)=\langle j(x)+j(y)+j(z)\rangle-7/2,
```

where the brackets give the representative from one to six. The sum is nonzero since $`A`$ has no primitive triples. This function is symmetric in its arguments and odd under simultaneous negation. In vertex notation use

```math
D[u,v,w]=D(v-u,w-v,u-w).
```

A tetrahedron with vertices $`a_0,\ldots,a_3`$ has regular faces if all four triangles of differences are regular. It *winds* when

```math
D[a_0,a_1,a_2]+D[a_0,a_2,a_3]-D[a_0,a_1,a_3]-D[a_1,a_2,a_3]\ne0.
```

The four bracketed residues in these orientations have sum a multiple of seven. Thus winding means they sum to seven or twenty-one. Write $`e_{ij}=j(a_j-a_i)`$. Replacing $`e_{ij}`$ by $`e_{ij}+g_i-g_j`$ preserves the face residues. Taking $`g_0=0,\ g_i=e_{0i}`$ gives zero on the first three edges in order

```math
01,\ 02,\ 03,\ 12,\ 13,\ 23.
```

The remaining three labels are determined by the face residues. After vertex permutation and simultaneous negation, there are only three winding templates, as checked in `templates_cover`. They correspond to partitions of seven into four positive parts.

### An octahedron of translates

At the six positions $`v+a_i+a_j`$ take rows $`V_{v+a_i+a_j}`$ from Section 2, with $`v`$ uniform on $`H`$. There are twelve comparisons of two rows at positions sharing an index. For $`i\ne j`$ and $`k`$ a third index,

```math
(V_{v+a_i+a_k}+e_{ij})\cap V_{v+a_j+a_k}=\varnothing
  \quad\text{if}\quad \gcd(v+a_i+a_k,a_j-a_i,h)=1. \tag{6}
```

The labels used before normalization are nonzero, so this is also true if both translated rows contain zero. Rotate the six rows by $`-g_i-g_j`$ at vertex $`ij`$ to preserve (6) with the normalized labels. The list of allowed shapes is invariant under rotation. Simultaneous negation is harmless too.

For each comparison failing disjointness count a cost determined by its direction $`ij`$. Here are upper bounds verified in `octahedron` for *all* assignments of six allowed rows. Denote the sum of the six sizes by $`W`$.

| Last three labels | Costs in the six directions | Inequality |
| --- | --- | --- |
| 131 | 2, 3, 2, 3, 2, 3 | $`2W\le26+\text{cost}`$ |
| 141 | 3, 5, 3, 3, 2, 3 | $`2W\le26+\text{cost}`$ |
| 152 | 6, 6, 4, 6, 4, 4 | $`2W\le24+\text{cost}`$ |

For clarity, the finite check groups the six rows into three pairs indexed by opposite edges. Each pair state has $`29^2`$ possibilities, with the first row of the first pair normalized by a common rotation. For two states $`X,Y`$ let $`P_{12}(X,Y)`$ be the sum of their four sizes minus the costs on the four comparisons linking them. The analogous tables for the other two pairs give

```math
2W-\text{cost}=P_{12}(X,Y)+P_{13}(X,Z)+P_{23}(Y,Z).
```

At fixed $`X,Y`$ group the states $`Z`$ by $`P_{13}(X,Z)`$. Check that no group meets the states where $`P_{23}(Y,Z)`$ exceeds the remaining allowance. The checker uses sets of bits for this last step.

### The cost of failures of primitivity

Use $`W-13`$ as the quantity to be bounded for the first two templates and $`W/2-6`$ for the third. Its expectation is strictly greater than $`.99`$ by Section 2. Each quantity is at most five and is bounded by the sum of the normalized costs of failed comparisons. There are two comparisons of a given direction. For any prime dividing the edge difference in that direction, each comparison fails its gcd condition with probability the reciprocal of that prime.

A prime can divide at most two edge differences, and then these edges are opposite. This follows from regularity of the faces. If the prime divides two differences, say $`01,23`$, then all four comparisons involving those two directions fail the test at this prime on the same single residue of $`v`$. Indeed the four relevant sums $`a_i+a_j`$ with one index from each pair agree modulo the prime. Charge just five times the reciprocal for this prime, by the pointwise cap on the quantity. We do this at thirteen and nineteen when they occur twice.

For all other tests the sum of the two normalized costs in one direction is at most three, except at one direction in the second template where it is five. Write $`u,v'`$ for the number of edges divisible by thirteen and nineteen respectively, counting a prime only when it divides $`h`$. Put

```math
L(u,v')=p\,f(u)+q\,f(v')
  +2\max(c,(a+p)1_{\{u=1\}},(b+q)1_{\{v'=1\}}),
  \qquad(f(0),f(1),f(2))=(0,3,5).
```

The maximum controls the total reciprocals in any one direction after the doubled small-prime charges. Consequently a necessary condition for winding is

```math
.99<L(u,v')+3\sum_{i<j}r_*(a_i-a_j). \tag{7}
```

### A conditional estimate

Fix an arbitrary regular face, say $`a_0,a_1,a_2`$. Let $`i,j`$ indicate whether one of its three edges is divisible by thirteen and nineteen respectively, again counting only primes dividing $`h`$. Its three tail sums total at most

```math
t=ia+jb+(3-i-j)c.
```

Choose the fourth vertex uniformly. If $`i=0`$, at most three residues cause a new collision at thirteen. If $`i=1`$, hitting the repeated residue violates regularity and only one residue can give a second collision in a regular tetrahedron. Thus for estimating (7) on regular tetrahedra we may use the random variable $`U=i+1`$ with probability $`(3-2i)p`$, $`U=i`$ otherwise. Use $`V=j+1`$ with probability $`(3-2j)q`$, $`V=j`$ otherwise. These variables are independent. The function $`L`$ is nondecreasing in each count, so the same upper estimate holds if one of these primes is absent.

For each larger prime a regular extension may meet at most one of the three old vertices modulo the prime. This gives an inclusion with probability at most three times its reciprocal. One may set the inclusion indicator to zero when a repeated residue is hit, since that extension is then discarded. The remaining choices are independent across primes and independent of the two small-prime choices. Hence the conditional probability $`P`$ of a regular winding extension satisfies

```math
P\le\mathbb E_{U,V} F_3\left(\frac{.99-L(U,V)}3-t\right).
```

The four rational checks in `probabilities` give the estimate

```math
ip+jq+t+4P<.23. \tag{8}
```

## 5. The harmonic argument

We want an odd real function $`b`$ on $`S`$ satisfying

```math
D(x,y,z)=b(x)+b(y)+b(z) \tag{9}
```

on regular triangles. Choose an odd function minimizing the sum of squared errors in (9). This finite least-squares problem has a minimizer. Let $`F(x,y,z)`$ equal the error on a regular triangle and zero on every other triple with $`x+y+z=0`$. It is symmetric and odd. The normal equations give

```math
\sum_{y\in H}F(x,y,-x-y)=0 \qquad(x\in H),
```

by varying the opposite values at $`x,-x`$ and using symmetry. This also holds off $`S`$. Write $`F[u,v,w]`$ as in Section 4. It is alternating. Let $`N=\mathbb E F[a,b',c]^2`$ over independent uniform vertices, and put

```math
T=F[a,b',c]-F[a,b',d]+F[a,c,d]-F[b',c,d].
```

The normal equations make every pair of distinct faces orthogonal after conditioning on their shared edge. Thus $`\mathbb E T^2=4N`$. On regular nonwinding tetrahedra $`T=0`$, since the terms involving the function $`b`$ telescope. Cover the remaining tetrahedra by the following events, allowing multiple counting throughout.

### A missing edge

Fix an edge, say $`cd`$, and a displacement $`m=d-c\notin S`$. Only the two faces $`[a,b',c]`$ and $`[a,b',d]`$ can survive. Their difference has the distribution of

```math
F(x,y+m,z)-F(x,y,z+m)
```

for uniform $`x+y+z=-m`$. By symmetry the conditional second moment equals the average for the three pairwise differences of the three values obtained by adding $`m`$ to one coordinate. For three real numbers the sum of squared differences is at most three times the sum of their squares. Each of our three values has second moment $`N`$. Thus this event has conditional cost at most $`3N`$.

Summing over all six edges costs at most $`18\mu(H\setminus S)N`$.

### A nonprimitive face

For a fixed prime divisor of $`h`$ and a fixed face, consider the event that the three vertices of the face have the same residue modulo the prime. That face vanishes. The remaining faces in cyclic orientation have nonpositive cross terms in conditional expectation. Indeed condition on the fourth vertex $`d`$ and the shared residue. The three vertices $`a,b',c`$ are independent uniform on that residue, and

```math
\mathbb E\big(F[a,b',d] F[b',c,d]\mid b',d,\text{residue}\big)
  =-\mathbb E\big(F[a,b',d]\mid b',d,\text{residue}\big)^2.
```

Thus the cost of the event is bounded by the sum of the face squares on that event. Collecting charges at each surviving regular face gives at most the sum of $`r`$ over its three edges times its square. Indeed for each edge the fourth vertex must match its two endpoints at the prime in question. This multiplier is bounded by $`ip+jq+t`$ in (8).

### A regular winding tetrahedron

Here $`T^2`$ is at most four times the sum of the face squares. Conditional on each face, the charge is thus at most $`4P`$ times its square. Combining with the preceding charges and (8),

```math
4N\le18\mu(H\setminus S)N+4\cdot.23N<4N
```

if $`N>0`$. This proves (9).


## 6. Extending the character

We use an elementary observation for $`S'`$ obtained by deleting at most six more positions from $`S`$, symmetrically. If a function $`f:S'\to K`$ into an abelian group is odd and additive on regular triangles in $`S'`$, it extends uniquely to a homomorphism $`H\to K`$.

For each $`x\in H`$ the value $`f(u)+f(x-u)`$ is independent of the choice of $`u,x-u\in S'`$. To compare two choices $`u,v`$, take $`w`$ with

```math
w,\ x-w,\ w-u,\ w-v\in S',
```

requiring in addition $`\gcd(w,u,h)=\gcd(x-w,x-u,h)=1`$ and the analogous two conditions for $`v`$. The membership conditions exclude less than $`4\cdot.170`$. For the gcd conditions involving $`u,x-u`$ exclude, at each prime dividing either one together with $`h`$, just one residue of $`w`$. Indeed if it divides both, the two residues zero and $`x`$ coincide. The sum of these reciprocals is at most

```math
(p+a)+(q+b)<.149.
```

This follows directly from the three categories defining $`S`$. In particular when both entries have the same small prime, count that reciprocal only once. Counting $`v`$ as well leaves positive measure. The triangles through $`w`$ now prove the comparison.

Denote this common value by $`\chi(x)`$. For $`x\in S'`$ we may choose the decomposition with $`\gcd(u,x,h)=1`$ by excluding at most $`2\cdot.170+r(x)<1`$, so $`\chi(x)=f(x)`$. For any $`x,y`$ choose $`u,u+x,u+x+y\in S'`$ and use the three difference representations to prove additivity on all of $`H`$. The decomposition formula also proves uniqueness.

Apply this to $`f(x)=j(x)-7/2-b(x)\bmod 7`$ with $`K=\mathbf R/7\mathbf Z`$. Equation (9) makes the function additive on regular triangles. The real function solving (9) is unique as well, since the difference of two solutions would extend to an additive map from a finite group to the reals.

Change the odd choice of nonzero labels at a single opposite pair $`x,-x`$. The difference of the two solutions is additive on all remaining regular triangles, so zero there by the same extension observation. Thus the character is unchanged and the value of $`b(x)`$ depends only on the chosen label at $`x`$. Write that value as $`b_j(x)`$.

For a regular triangle of distinct increments the desired relation (1) now follows by taking $`s_j(x)=7/2+b_j(x)`$. For a repeated increment, first take the same label at both occurrences and apply (9). For two different labels at the repeated increment, the resulting sum of real lifts is just the mean of the two repeated-choice sums. It is therefore again in $`[8,13]`$. No triangle has all three increments equal, since $`3\nmid h`$.

## 7. Sequential interpretation

Apply the removal step in [the dichotomy](spectrum.md#6-the-sequential-version) first. All rank applications in Section 3 remain valid since eventually all other primes are at least nineteen apart from seven and thirteen. The sign-deletion estimate and all the row estimates used above hold with errors tending to zero, and every strict numerical inequality has slack. For the probability calculations an extra prime two modulo three contributes expected reciprocal at most three times its reciprocal square, for either of the random experiments. Their total tends to zero.

In applying (8) uniformly to a fixed face, any large prime already appearing in an edge is counted in its tail bound. For the fresh fourth vertex, the expected contribution from new coincidences at primes two modulo three is still at most three times the tail sum of reciprocal squares. The event probabilities therefore have the stated upper bounds up to a vanishing amount. More explicitly, apply Markov's inequality at a threshold tending to zero slower than this tail sum. In the checker each reciprocal and each Chernoff factor is rounded upwards, and one may take the bounds with one additional $`10^{-5}`$ step of slack. The strict numerical claims still hold with that change. Thus the construction works at all sufficiently large indices.
