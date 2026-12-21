# Allowing exceptional seven-element fibers

**AI-assisted supplement for independent review, 17 December 2026.** This uses the notation and finite calculations of the [two-point fiber theorem](README.md) and its [extension to repeated factors](repeated.md). The assumptions on the fibers and on the number of forbidden triples can both be relaxed for asymptotic stability.

## 1. Statement and notation

Let $`n=7h\to\infty`$. Each prime divisor must be either seven or at least thirteen. Use $`q,\ell,d`$ of the [two-point theorem](README.md#1-results), with $`d=\infty`$ and $`1/d=0`$ if no prime divisor is two modulo three. Write $`G=\mathbf Z/n`$ and let $`J`$ be its order-seven subgroup. A deficient fiber is a coset of $`J`$ with fewer than two points of $`A`$.

**Theorem.** Suppose $`A=-A\subseteq G`$ satisfies

```math
\begin{gathered}
|A|\ge\frac n3(1+1/d)-o(n),\qquad
\#\{t+J:|A\cap(t+J)|<2\}=o(h),\\
\#\{(a,b):a,b,a+b\in A,\ \gcd(a,b,n)=1\}=o(n^2).
\end{gathered}
```

Then there exist characters $`\theta:G\to\mathbf R/\mathbf Z`$ of orders $`m`$ with $`7\nmid n/m`$ and

```math
|A\triangle\theta^{-1}((1/3,2/3))|=o(n).
```

If $`d\to\infty`$ then $`m\to\infty`$. If $`d`$ is bounded then $`m=d`$ eventually. In either case $`|A|=n(1+1/d)/3+o(n)`$.

Two [consequences](#12-consequences) are the sharp bound with an absolute positive proportion of deficient fibers allowed and a necessary condition on any counterexample to the proposed normal covering formula.

We can assume exact coprime-sum-freeness throughout by [uniform removal](../coprime-finite-primes/primitive-removal.md). Take the common retained part of the three sets, intersect with its negative and still call it $`A`$. Deleting $`o(n)`$ points preserves both remaining hypotheses since $`n=7h`$. It suffices to prove the approximation for this smaller set.

Use the vocabulary of the two-point proof. References to displays there have prefix T, and those in the repeated-factor proof have prefix R. The two cases have different row indices.

* If $`7\nmid h`$, use $`H=\mathbf Z/h`$, identify $`G=\mathbf Z/7\times H`$ and set $`B_t=\{j:(j,t)\in A\}`$. The permitted output set for two rows $`U,W`$ is $`F(U,W)`$ of the two-point proof, allowing $`0+0+0`$.
* If $`7\mid h`$, use $`H=G`$, fix a generator $`z`$ of $`J`$, and set $`B_t=\{j:t+jz\in A\}`$. We have $`B_{t+z}=B_t-1`$. For this case only take $`F(U,W)=(\mathbf Z/7)\setminus(U+W)`$.

All densities and averages on finite groups use uniform probability. In both cases $`B_{-t}=-B_t`$, and $`\mathbb E|B_t|\ge7/3-o(1)`$.

Choose $`P\to\infty`$ sufficiently slowly that $`P\le h`$ and the proportion of deficient fibers is at most $`1/P`$. All primes dividing $`|H|`$ other than seven are at least thirteen. Call primes dividing $`|H|`$ through $`P`$ **tested**. Write $`V`$ for the units at the tested primes, meaning all $`v\in H`$ divisible by none of them. Call a pair in $`H`$ primitive on the tests if no tested prime divides both entries.

A **small** error is $`O(P^{-c})`$ for some fixed $`c>0`$, which may decrease from line to line. A **negligible** error is $`o((\log P)^{-C})`$ for every fixed $`C>0`$. A set is **plentiful** if its density is $`\gg(\log P)^{-C}`$ for some fixed $`C`$. Small errors are negligible. Both kinds of errors survive taking fixed positive powers, or multiplying by a fixed power of $`\log P`$. For example, if a relation on pairs fails with small probability, then outside a small set of first coordinates it fails with small conditional probability, by Markov's inequality. The same applies to negligible probabilities, taking the square root of the original error for both bounds.

Avoiding up to twelve arbitrary residues at each tested prime other than seven, and prescribing any one residue at seven if tested, leaves a plentiful set in $`H`$. Indeed the Chinese remainder theorem gives density at least

```math
\frac17\prod_{13\le p\le P,\ p\ \mathrm{prime}}(1-12/p)\gg(\log P)^{-12}
```

by Mertens' theorem. Thus conditioning a uniform choice to satisfy any such restrictions, even depending on earlier choices, increases the density of the joint law relative to independent uniform variables by at most a fixed power of $`\log P`$ per step.

For all but a small set of pairs $`x,t`$ primitive on the tests,

```math
B_{x+t}\subseteq F(B_x,B_t),\qquad
B_{x-t}\subseteq F(B_x,-B_t),\qquad
|B_{x+t}|,|B_{x-t}|\ge2. \tag{1}
```

Indeed pairs spoiled by a larger prime have density at most $`\sum_{p>P}p^{-2}=O(1/P)`$, and every genuine violation for a pair primitive at all primes would give a forbidden triple. The bound for deficient rows applies at both output indices. In particular the two rows in (1) are compatible.

## 2. A sumset estimate

In this section assume $`7\nmid h`$. We justify use of T(1) with an $`o(1)`$ error. If $`S,T,R\subseteq H`$ have densities $`s,t,r`$ with $`s,t,1-r\ge1/13`$, and all but $`o(h^2)`$ pairs $`x\in S,y\in T`$ satisfying $`\gcd(x,y,h)=1`$ have $`x+y\in R`$, then

```math
r\ge s+t-2/13-o(1). \tag{2}
```

Apply [uniform removal](../coprime-finite-primes/primitive-removal.md) to $`S,T,H\setminus R`$ and enlarge $`R`$ by the points removed from the third set. The resulting sets obey the hypothesis of the [rank argument for T(1)](README.md#2-finding-a-three-point-progression) for exact inclusion. The three $`L_{13}`$ values sum to at most one, irrespective of which branch of that function is used after the deletions. Return to the original measures by continuity. Now the upper branch gives (2).

## 3. Finding a progression

Let $`T=\{t:|B_t|\ge3\}`$. The density of rows of size at least five is small. Indeed a random independent $`v\in V`$ can be used in (1) with a small error, and their rows have at least two entries outside a small error. No row of size five is compatible with such a row by the finite shape check of the two-point proof, also valid with a stricter output rule. Thus $`\mu T\ge1/6-o(1)`$.

We will use a short random progression of length $`r_0`$. Choose $`t`$ uniformly in $`H`$ and $`v`$ independently uniformly in $`V`$. Among

```math
t,\ t+v,\ \ldots,\ t+(r_0-1)v,\qquad r_0=7\text{ if }7\mid h,\quad r_0=13\text{ otherwise},
```

each pair is primitive on the tests.

Each pair of distinct positions is obtained by an invertible linear substitution on the variables $`t,v`$ before restricting $`v`$. Thus with only small probability of error, (1) holds simultaneously for each of these pairs.

When $`7\mid h`$ the expected number of positions in $`T`$ is at least $`7/6-o(1)`$. With probability bounded away from zero at least two occur and (1) holds. Just as in the [repeated-factor proof](repeated.md), both corresponding rows are three-term progressions of size three with the same step, and at least one position is nonzero modulo seven. Each individual position is uniform. Thus a positive proportion of rows, bounded below independently of $`n`$, are three-term progressions at positions nonzero modulo seven.

Now take $`7\nmid h`$. We claim that a positive proportion of rows contain three-term progressions with nonzero midpoint. Suppose otherwise, passing to a subsequence where their density tends to zero. Use $`G_t,\rho_t`$ of the two-point proof with all primes dividing $`h`$. Use the four estimates T(2), which include all primes from thirteen on. Discard the $`o(1)`$ exceptional proportion of positions at which the conditional error of (1) is not small.

Here are the details of the contradiction, with densities allowing $`o(1)`$ errors. A remaining row of size four can meet $`T`$ in $`G_t`$ with only $`o(1)`$ mass by compatibility. Since $`\mu T\ge1/6-o(1)`$, it follows that $`\rho_t\le0.9`$. This bounds the proportion of size-four rows by $`0.047+o(1)`$, giving $`\mu T>0.28`$. Repeating with $`\rho_t\le0.72`$ gives

```math
\mathbb E(|B_t|-3)_+\le10^{-5}+o(1),\qquad\mu T>0.33297. \tag{3}
```

This estimate is independent of the assumption made for contradiction, since it uses only the size incompatibilities. Now discard the $`o(1)`$ proportion of positions having the progression in question.

Choose an undiscarded $`t\in T`$ with $`\rho_t>0.9`$. A mass greater than $`0.23`$ of other undiscarded $`T`$ rows is compatible with $`B_t`$. Hence after one dilation all these rows and $`B_t`$ belong to the family

```math
P_0=\{0,1,6\},\qquad N=\{0,2,3\},\qquad -N
```

by the shape check. Every other undiscarded $`T`$ row outside that family is incompatible with this entire mass, so has $`\rho\le0.77`$. Write $`p`$ for the density of $`P_0`$ rows, $`w`$ for that of $`N,-N`$ rows combined. Then $`p+w>0.33295`$. In the random progression of length thirteen at most one $`N,-N`$ row can occur when (1) holds throughout, by incompatibility. Therefore $`w\le1/13+o(1)`$ and $`p>0.256`$.

With $`d_0`$ the density of $`\{3,4\}`$ rows and $`a`$ that of rows contained in $`P_0`$, the two sum inclusions of the two-point proof hold with small errors by (1). Apply (2) twice to obtain

```math
d_0\ge2p-2/13-o(1),\qquad a\ge p+d_0-2/13-o(1).
```

The complement lower bounds hold by disjointness, using $`p`$ and then $`d_0`$. Thus $`1+o(1)\ge5p-6/13`$, so $`p\le19/65+o(1)`$ and $`w>0.04`$. Set $`b=0.1`$ if $`w>0.047`$, and otherwise take $`b=0.11`$, in which case $`p>0.285`$. By symmetry and T(2) choose an undiscarded position of type $`N`$ with $`\rho>1-b`$. The strict moment estimates have fixed margins. Translation of the $`P_0`$ positions by this index gives mass at least $`p-b-o(1)`$ of type $`\{0,5\}`$, by (1), and reflection gives as much of type $`\{0,2\}`$. This contradicts

```math
1\ge\mu T+d_0+2(p-b)-o(1)>0.33297+4p-2/13-2b-o(1)>1.
```

In either case we now have a marker $`Y\subseteq B_y`$, meaning a progression in T(4) after dilation when $`7\nmid h`$, or three consecutive entries after choosing the generator when $`7\mid h`$, the latter with $`7\nmid y`$. By the positive proportion we can choose $`y`$ so that (1) with the first argument $`y`$ fails for just a small proportion of second arguments primitive with it on the tests. Here and below statements about errors under a condition bound the density of failures satisfying that condition in the whole ambient product.

## 4. The defect on triangles

Choose pairs $`C_v\subseteq B_v`$ for $`v\in V`$, requiring $`C_{-v}=-C_v`$ and in the repeated case $`C_{v+z}=C_v-1`$. This is possible on rows of size at least two as in the two exact proofs. On deficient rows choose arbitrary pairs respecting the same symmetries. For large indices $`V`$ excludes zero if there is a tested prime. If there are none, remove the vertex increment zero from $`V`$ for the remainder of the proof. This loses at most $`1/h\le1/P`$ in any individual nonconstant unit condition used below, and the plentiful-set bounds remain valid. Throughout use the defect

```math
D(X,U,W)=\operatorname{pr}(c(X)+c(U)-c(W))
```

and centers of the two-point proof.

In the case $`7\nmid h`$, write $`S_x`$ for positions $`t`$ with $`t,t+x\in V`$ and both $`x,t+y`$ and $`x,t-y`$ primitive on the tests. Except for a small set of $`(x,t)`$, for every pair $`X\subseteq B_x`$ and $`t\in S_x`$, the transition $`C_t\to C_{t+x}`$ is allowed in the sense of the two-point proof, and the two assigned pairs belong to $`\mathcal W`$. Indeed the argument after T(5) requires (1) at $`x,t`$ and $`x,t\pm y`$, and at the marker with second arguments among $`t,t+x,t\pm y,t+x\pm y`$. The first three pairs are invertible substitutions of $`x,t`$ and the arguments paired with the marker are each uniform before restrictions. All required indices paired with $`y`$ are primitive with it on the tests.

For $`v,w,v+w\in V`$ all three cyclic transitions with pairs $`C_v,C_w,C_{-v-w}`$ therefore hold off a small set of $`(v,w)`$, again by invertible substitutions. These three pairs form a filled triple by the test `unit_triples`. The bounds T(6) hold even before we know these pairs belong to $`\mathcal U`$. To check this, let the three hulls have widths $`d_1,d_2,d_3\ge1`$ and put $`d=d_1+d_2+d_3`$. If their sum avoids zero, the sum interval is contained, after lifting, in $`[1,6]`$. The defect has magnitude at most $`(5-d)/2\le1`$. Otherwise zero is attained only as $`0+0+0`$. All three intervals then have zero as an endpoint and extend in the same direction, since opposite nonzero neighbors would give another zero sum. Thus $`d\le6`$ and the defect has magnitude $`(7-d)/2\le2`$ with sign determined by the direction of any one of the hulls. So the width for a fixed pair is at most three.

For $`7\mid h`$, use $`S_x`$ with $`t,t+x\in V`$ and $`x,t+y`$ primitive on the tests. The proof of R(2) gives, except for a small set of $`(x,t)`$ with $`t\in S_x`$ and simultaneously for all $`X\subseteq B_x`$ of size two,

```math
|D(X,C_t,C_{t+x})|\le\frac{5-d(X)-d(C_t)-d(C_{t+x})}2. \tag{4}
```

The same bound holds outside small errors with arbitrary pairs in the two end rows whenever

```math
(x,t),\quad(x,t+y),\quad(y,t),\quad(y,t+x)
```

are primitive on the tests. In fact (1) at these four arguments is all the distance argument uses. The first two pairs have invertible substitutions and the last two use the choice of $`y`$.

In both cases consider the graph on $`H`$ in which the increments in $`V`$ give the edges. On each oriented triangle set

```math
\Delta(a,b,c)=D(C_{b-a},C_{c-b},C_{c-a}),
```

except that we put zero if the triple is not filled in the first case or the symmetric distance bound (4) fails in the repeated case. These exceptions have small density. The function is alternating, translation invariant and bounded in magnitude by $`K_0=2`$ in the first case or $`K_0=1`$ in the repeated case. On all but a small set of ordered four-cliques it satisfies

```math
\Delta(a,b,c)-\Delta(a,b,d)+\Delta(a,c,d)-\Delta(b,c,d)=0. \tag{5}
```

Indeed outside exceptions on the four triangles this holds modulo seven. The paired differences have magnitude at most three by the width bound using the two common edges, or at most two in the repeated case.

## 5. An approximate real lift

We construct an odd real function $`b`$ on $`V`$, bounded in magnitude by $`5K_0`$, with

```math
b(v)+b(w)-b(v+w)=D(C_v,C_w,C_{v+w})+\text{small error}
  \qquad(v,w,v+w\in V) \tag{6}
```

outside a small set of $`(v,w)`$. All errors in a pointwise assertion such as (6) are uniform outside the stated exceptional sets.

Choose an origin $`r`$ uniformly in $`H`$. For each vertex $`u`$, choose a walk $`P_u=(r,p_u,u)`$ with $`p_u`$ uniform on the common neighbors of $`r,u`$, requiring additionally $`p_u\equiv r+1`$ or $`r+2\bmod7`$ if seven is tested. Each choice is from a plentiful set. Make these choices independently given $`r`$. For each unoriented edge $`uv`$ independently choose a uniform common neighbor $`z_{uv}`$ of all vertices in the closed walk $`P_u+[uv]-P_v`$, where a minus sign reverses a path. There are at most five such vertices. Define $`F_0(u,v)`$ to be the sum of $`\Delta(z_{uv},i,j)`$ over oriented edges $`ij`$ of that walk. This is antisymmetric and bounded by $`5K_0`$.

Take independent uniform $`a,b',c`$ and consider the event that they form a triangle. Choose a uniform common neighbor $`q`$ of all vertices on their three paths. These use at most seven vertices and, if seven is tested, at most six residues modulo seven. For each edge of the triangle connect its original neighbor $`z_{uv}`$ to $`q`$ by a path of length two or three consisting of common neighbors of the closed walk for that edge. If seven is tested and the endpoints differ modulo seven, alternate those two residues in three steps. If they agree, take two steps through a different available residue. Without the test use two steps. At every other tested prime one can avoid the residues of the walk, both endpoints and any previous intermediate vertex. Thus the intermediate vertices can again be sampled uniformly from plentiful sets.

If (5) holds on the tetrahedra consisting of successive neighbors on each connecting path and each edge of the corresponding walk, the sum over that walk does not change when replacing $`z_{uv}`$ by $`q`$. This follows by telescoping (5). Adding the three sums now cancels the paths, so using (5) on $`q,a,b',c`$ gives

```math
F_0(a,b')+F_0(b',c)+F_0(c,a)=\Delta(a,b',c).
```

The joint density of the finitely many vertices sampled in this calculation, relative to independent uniform vertices, is bounded by a fixed power of $`\log P`$ on each choice of path lengths. Indeed only the three paths and three edges for the triangle need to be sampled from the random tables. Their endpoints are distinct as required by the triangle condition. Each tested tetrahedron uses four separate sampled variables. Hence the probability of a triangle on which this identity fails is small, by (5) and a union bound.

Fix a realization of the tables with small failure probability. Average over simultaneous translations of a triangle. The left side becomes the sum of the corresponding values of

```math
b(v)=\mathbb E_u F_0(u,u+v).
```

The right side is invariant. By boundedness, the mean absolute error over triangles, weighted by their ambient probability, is small. Markov's inequality and the estimate for the exceptional triangles prove (6), and antisymmetry gives oddness.

## 6. Recovering a character

On $`V`$ write $`L(v)=\exp(2\pi i(c(C_v)-b(v))/7)`$. We have $`L(-v)=\overline{L(v)}`$, and

```math
L(v)L(w)=L(v+w)+\text{small error}
```

on unit triangles except for a small set, by (6).

For each $`x\in H`$ choose $`v`$ uniformly among those with $`v,x-v\in V`$. The product $`L(v)L(x-v)`$ is approximately independent of the choice, in the following sense. For independent choices $`v,w`$ given uniform $`x`$, choose also $`q`$ with $`q,x-q,v-q,w-q\in V`$. All these choices are from plentiful sets. Outside small errors the product equals $`L(q)L(x-q)`$ to small error by the two triangles

```math
(v-q,q,v),\qquad(v-q,x-v,x-q),
```

where each triple lists two inputs and their sum. Each input pair is uniform before restrictions. The same holds for $`w`$. Thus, choosing one unit complex number $`f(x)`$ from the products for each $`x`$ to minimize mean distance to the others, we have

```math
f(x)=L(v)L(x-v)+\text{small error}
```

off a small set of $`(x,v)`$ with $`v,x-v\in V`$. This follows by averaging the pairwise distances and applying Markov's inequality. The original triangle rule gives $`f(x)=L(x)`$ to small error except on a small subset of $`V`$.

For independent uniform $`x,y`$ choose $`q`$ with $`q,x-q,y+q\in V`$. Use the decompositions

```math
x=q+(x-q),\quad y=(-q)+(y+q),\quad x+y=(x-q)+(y+q).
```

Each pair of summands is uniform before restrictions. We get $`f(x)f(y)=f(x+y)`$ up to small error except on a small set of pairs. Consequently

```math
\operatorname{Re}\sum_\gamma|\widehat f(\gamma)|^2\widehat f(\gamma)
  =\operatorname{Re}\mathbb E_{x,y}f(x)f(y)\overline{f(x+y)}
  =1-\text{small error}.
```

By Parseval some character has mean squared distance from $`f`$ small. Writing it as $`\exp(2\pi i\chi/7)`$, we have a homomorphism $`\chi:H\to\mathbf R/7\mathbf Z`$ with

```math
\chi(v)=c(C_v)-b(v)+\text{small error}\pmod 7
  \qquad(v\in V) \tag{7}
```

outside a small set.

When $`7\nmid h`$, set $`\theta(j,t)=(j-\chi(t))/7\bmod1`$. Its order $`m=7r`$ has $`r\mid h`$. When $`7\mid h`$, put $`\theta(t)=-\chi(t)/7\bmod1`$. We claim $`\chi(z)=-1\bmod7`$ in this case. Indeed, subtract (6) at $`v,w`$ and $`v+z,w`$. The defects agree exactly by covariance of the pairs. Thus $`a(v)=b(v+z)-b(v)`$ has $`a(v)=a(u)`$ to small error for all but a small set of pairs $`v,u\in V`$ with $`u-v\in V`$. Comparing through a common neighbor in $`V`$, sampled from a plentiful set, gives the same for almost all pairs in $`V^2`$ with small errors. Hence $`a(v)`$ is close to a constant except on a small set. Its mean over $`V`$ is zero, since translation by $`z`$ preserves $`V`$, so the constant is small. Subtracting (7) at $`v+z`$ and $`v`$ shows $`\chi(z)=-1`$ to small error. As $`7z=0`$, this is exact for large indices. Thus $`\theta(z)=1/7`$.

In both cases the restriction of $`\theta`$ to $`J`$ is injective, so $`7\nmid n/m`$. This gives the claimed order condition.

## 7. Passing from random inputs to multiples

We cannot insert $`w=v`$ in an identity obtained only for most pairs. Here we use the quantitative count in [Filmus, Hatami, Hosseini and Kelman, §3.3, equations (38)–(39)](https://arxiv.org/pdf/2311.12248#page=32). For a fixed integer $`i\ge1`$ with $`i(i+1)`$ coprime to $`|H|`$, a set $`E\subseteq H`$ of density $`\delta>0`$ satisfies

```math
\Pr_{e,f}\left[e,f,\frac{e+if}{i+1}\in E\right]
\ \ge\ \exp\!\big(-O_i(\log^{16}(2/\delta))\big). \tag{8}
```

Indeed use the three binary forms

```math
i(i+1)(x-y),\qquad (i+1)(y-z'),\qquad i(x-z').
```

Their coefficients are invertible. The first two are independently uniform and the third is determined by the displayed equation. In particular the law is invariant under translating all three values together. The cited equations give three variable sets of densities at least the stated exponential bound on whose product all three forms lie in a common translate of $`E`$ with probability at least $`\delta^3/2`$. Multiplying by the three densities and absorbing constants proves (8). Degenerate instances are allowed.

For $`7\nmid h`$ consider all $`1\le i\le11`$, and for $`7\mid h`$ only $`i=1`$. Then for all $`v\in V`$ except a negligible set, each triple with inputs $`v,iv`$ and output $`(i+1)v`$ obeys

```math
b(v)+b(iv)-b((i+1)v)
  =D(C_v,C_{iv},C_{(i+1)v})+o(1). \tag{9}
```

Moreover in the first case the cyclic transitions from §4 hold on these triples, and in the second the bound (4) holds.

To prove this, fix $`i`$ and call a vertex exceptional if the indicated pair conditions fail or the absolute error in (9) exceeds $`5/\log P`$. Color exceptional vertices by the three assigned pairs and by the intervals of length $`1/\log P`$ containing the three real values of $`b`$, using a fixed partition. There are $`O((\log P)^3)`$ colors. Take one color class $`E`$. Whenever $`e,f,g\in E`$ satisfy $`e+if=(i+1)g`$, the unit triple with inputs $`e,if`$ and output $`(i+1)g`$ fails one of the conditions used in §4 or violates (6) by more than $`1/\log P`$. For the cyclic transitions, the predicates depend on the three pairs alone. These failures have small density for independent inputs, and $`f\mapsto if`$ is bijective. By (8), $`E`$ has negligible density, since at density at least any fixed inverse power of $`\log P`$ the right side of (8) is $`P^{-o(1)}`$. Summing over colors and the bounded number of $`i`$ proves the assertion.

The estimates from now on outside negligible sets have uniform errors tending to zero, which need no longer be small. Since doubling preserves uniform measure on $`V`$, (9) for $`i=1`$ gives

```math
|b(v)|\le K_0+o(1)
```

off a negligible set. Indeed iterate along the first $`\lfloor\log\log P\rfloor`$ doublings, using the initial bound $`5K_0`$ and the geometric weights $`2^{-j}`$. When $`7\nmid h`$, the cyclic tests at $`i=1`$ also give $`C_v\in\mathcal U`$ by `unit_triples`. Summing (9) through $`i=k`$ gives T(10) with $`o(1)`$ error. The four finite passes of `unit_bounds` now yield T(11) with $`o(1)`$ errors, for all but a negligible set of $`v\in V`$. At each pass pull back the preceding exceptional sets by the bijections $`v\mapsto iv`$ for $`1\le i\le12`$. Finite maxima, sums and minima preserve uniform $`o(1)`$ errors.

## 8. Positions for a repeated factor

Suppose $`7\mid h`$. We prove that, outside a negligible set of $`x`$, every occupied entry in the row has

```math
\|\theta(x+jz)\|\ge1/4. \tag{10}
```

Fix a pair $`X\subseteq B_x`$, put $`d=d(X)`$, $`L_d=(3-d)/2`$, and let $`b_X`$ be the principal representative of $`c(X)-\chi(x)`$. For $`t\in S_x`$ the congruence obtained from (7) gives

```math
b_X=D(X,C_t,C_{t+x})-b(t)+b(t+x)+o(1). \tag{11}
```

Indeed (4) bounds the magnitude of the defect by $`L_d`$, and both other terms are at most $`1+o(1)`$ in magnitude by §7. The right side lies strictly inside the principal interval. These facts hold for all $`X`$ except for a negligible set of $`(x,t)`$. We may thus assume that for each retained $`x`$ the exceptions in $`t`$ are negligible. Include in the exceptions failures of the extended form of (4) outside $`S_x`$, of the two-row size condition and of the estimates at each unit endpoint.

Choose five consecutive steps of increment $`x`$ with all six vertices in $`V`$ and the starts in $`S_x`$. At tested primes not dividing $`x`$ avoid $`0,-x,\ldots,-5x`$ for the first vertex, and at tested primes dividing $`x`$ avoid $`0,-y`$. The choices are plentiful, so by excluding a negligible set we can use (11) at all five steps. This gives

```math
|b_X|\le L_d+2/5+o(1).
```

Now take twelve vertices $`t_i=t+ix`$, $`0\le i\le11`$. At tested primes other than seven not dividing $`x`$ require all twelve to be nonzero. At tested primes dividing $`x`$ avoid $`0,-y`$ as before. If seven does not divide $`x`$, take $`t\equiv x\bmod7`$. Again there are plentiful choices, and we impose all the available estimates on the eleven steps.

All the vertices lie in $`V`$ except possibly $`t_6`$. If it is outside $`V`$, use an arbitrary pair there. Every vertex is primitive with $`y`$ on the tests since $`7\nmid y`$, so all eleven steps satisfy (4) with their chosen pairs. Write $`D_i`$ for their defects. On steps between units use (11). For the potentially exceptional steps let

```math
W=2b_X+b(t_5)-b(t_7).
```

Then $`W=D_5+D_6+o(1)\pmod7`$ by (7), since the intermediate center cancels. Also

```math
|W|+|D_5+D_6|\le4L_d+2.8+o(1)<7
```

with a fixed margin, so this is real equality up to $`o(1)`$. Summing over the eleven steps gives $`|b_X|\le L_d+2/11+o(1)`$, whence

```math
7\|\theta(x+jz)\|\ge7/2-d/2-L_d-2/11-o(1)>7/4
  \qquad(j\in X).
```

This proves (10), since deficient rows are negligible.

## 9. Positions for a single factor

Suppose $`7\nmid h`$. We prove T(9) up to uniform $`o(1)`$ errors outside a negligible set of $`x`$. For each $`X\subseteq B_x`$ of size two use the function

```math
F_X(t)=D(X,C_t,C_{t+x})-b(t)+b(t+x)
  \qquad(t\in S_x).
```

Outside a negligible set of $`(x,t,u)`$ with $`t,u\in S_x`$ and $`u-t\in V`$ we have

```math
F_X(t)=F_X(u)+o(1)
```

for every such $`X`$. Indeed the two transitions at $`t,u`$ are allowed, and the two unit triangles with inputs $`u-t,t`$ and $`u-t,t+x`$ are filled and satisfy (6). The unit pairs all belong to $`\mathcal U`$. These assertions follow from §§4–7 since the indicated pairs of arguments are uniform before restrictions. The exact commutation identity from `transitions` and substitution from (6) give the claim.

To compare arbitrary $`t,u\in S_x`$, sample a common neighbor in $`S_x`$. This excludes at most five residues at any tested prime, and at most a bounded number of individual positions in the case of no tests. By the plentiful-set bound the same conclusion holds with no condition on $`u-t`$ outside negligible exceptions. Moreover $`F_X(t)=c(X)-\chi(x)+o(1)\bmod7`$ by (7).

Thus for each $`x`$ outside a negligible set and every such $`X`$ we can choose a real representative $`b_X`$ of $`c(X)-\chi(x)`$ with

```math
F_X(t)=b_X+o(1)\qquad(t\in S_x)
```

except for a negligible set of $`t`$. Indeed $`S_x`$ itself is plentiful. Choose one reference $`u\in S_x`$ good for the congruence and the comparison with all but a negligible set of $`t`$, and round its value to the stated coset. By the symmetry of the pairs and the absence of ties in `transitions` choose opposite representatives for $`(-x,-X)`$. We can exclude $`x=0`$, of negligible density. Include in the exceptional set of $`t`$ the failures of T(11), of (7), of the transition test and of membership in $`\mathcal U`$ at unit endpoints, which is possible by Markov's inequality.

Set $`R=r(X,j)+b_X`$ for $`j\in X`$ as in T(13). There are plentiful choices of a path of eleven steps in $`S_x`$ as in that calculation, and thus we can use every available estimate simultaneously. The recurrence and the interval restrictions T(13)–(14) hold up to $`o(1)`$ errors. We obtain

```math
R\ge7a_j-o(1),
```

except possibly for $`X=\{0,3\},j=0`$ with $`|R|\le0.112+o(1)`$. These conclusions follow from the finite tests `lower_bound` and `special` by taking limits. Indeed all the real parameters are bounded by the estimates above and there are finitely many possible paths, so on a subsequence with a fixed positive violation one could pass to an exact violating path.

In the possible exception there is also a plentiful set of choices of a middle vertex $`v`$ with $`v-x,v\in S_x`$ and $`\|\theta(0,v)\|\le1/5`$. As in the two-point proof, impose the at most three exclusions per tested prime. If $`\chi`$ is nontrivial vary one prime-power component $`p^a`$ of its image, after fixing the others. Of the $`p^a`$ grid values the fraction still available is at least

```math
\frac{\lfloor2p^a/5\rfloor-3p^{a-1}}{p^a}\ge 2/5-4/13>0.
```

This estimate applies also for an untested prime of the image. If $`\chi`$ is trivial no further restriction is needed. We can therefore use the length-two test of `special` on a path for which all estimates hold. In the limit that test requires $`C_v=\{0,1\}`$ or $`\{0,6\}`$, whereas (7) and T(11) give $`\|\theta(0,v)\|>1/5`$ by a fixed margin in both cases. This excludes the exception.

Applying the lower bound also to the negative pair, we obtain

```math
a_j-o(1)\le\theta(j,x)\le1-a_{-j}+o(1)
  \qquad(j\in B_x) \tag{12}
```

outside a negligible set of $`x`$, using representatives in $`[0,1)`$.

## 10. The middle half

Call a point $`a\in G`$ good if $`\prod_{p\mid\gcd(a,n)}(1-1/p)\ge0.7`$. We claim that all but $`o(n)`$ good points of $`A`$ satisfy

```math
\|\theta(a)\|\ge1/4. \tag{13}
```

In the repeated case this was proved in §8. In the single-factor case (12) suffices whenever $`j\ne0`$. Discard the exceptional rows of (12) and their negatives.

Suppose a retained good $`a=(0,x)\in A`$ violates (13). After negation if necessary write $`\theta(0,x)=s/k`$ in lowest terms, with

```math
a_0-o(1)\le s/k<1/4,\qquad k\mid r,\qquad k\ge13.
```

Here $`r`$ is the order of $`\chi`$. As in [§5 of the two-point proof](README.md#5-good-points-lie-in-the-middle-half), $`\rho_x\ge49/60`$. Consider the orbits of translation by $`x`$ on $`H`$. On orbits in $`G_x`$, at each $`j\ne0`$ the occupied positions form an independent set under this translation by exact avoidance. Indeed each adjacent occupied pair gives a forbidden triple with first input $`a`$. The position range for entry $`j`$ is that of T(9) enlarged by $`o(1)`$ at each end, by (12).

Thus the orbit bound $`C(k,s,d)`$ of that section applies with the intervals for $`L_j`$ so enlarged. In detail, the inequalities $`L_j\le k-s`$ and $`L_j\le3s`$ for $`j\ne0`$ remain valid by the strict numerical margins, using

```math
L_j\le k(1-a_j-a_{-j}+o(1))+1,\quad k\ge13.
```

If $`k\to\infty`$ the same convex bound gives $`C(k,s,d)<2.183`$ uniformly, since the term $`7/k`$ vanishes. If $`k`$ stays bounded, pass to fixed $`k,s`$. Then all prime factors of $`k`$ are at least thirteen, and $`s/k\ge a_0`$. The finite bounds on $`C`$ apply, including the possible exceptions at $`(13,3),(31,7)`$. Indeed for a convergent sequence of offsets every grid point counted infinitely often lies in the corresponding closed interval at the limit, on passing to a subsequence. This gives the uniform upper bound by compactness. At either exceptional pair use this bound only if $`r=k`$, when all offsets are zero. For bounded $`k\ge500`$ the convex bound already suffices.

With the uniform bound $`2.183`$, equation (3) gives

```math
\mathbb E|B_t|\le(49/60)2.183+(11/60)3+10^{-5}+o(1)<7/3-o(1)
```

with a fixed gap. For either exceptional pair with $`r/k>1`$, we have $`r/k\ge13`$, and the lower bounds on the enlarged $`C`$ and $`L_j`$ remain valid by monotonicity. Thus $`C`$ is linear in the counts, and its average over all orbits is bounded using the full grid of order $`r`$ as in the two-point proof. With $`m_0=2,65/31`$ respectively, we get

```math
\mathbb E|B_t|\le436/125+7/(13k)-6s/k+(11/60)(3-m_0)+10^{-5}+o(1).
```

This is again strictly below $`7/3`$. All numerical margins are checked by `orbit_counts`. This proves (13).

## 11. From the middle half to the middle third

Delete the $`o(n)`$ exceptional points of (13) and their negatives. Use the [local proof](../coprime-middle/local.md) with the quotient $`\theta`$ of order $`m=3k+\epsilon`$, $`\epsilon\in\{1,2\}`$, and this reduced set. In this section we use the notation of that proof and prefix its formulas by L. Write $`D,L`$ for total vacancy inside and total mass outside the middle third, in units of a full quotient fiber. We have

```math
\Delta=L-D\ge 1-2\epsilon/3 + m/(3d)-o(m).
```

If $`\epsilon=2`$ then $`m`$ has a prime divisor two modulo three as well as the full factor $`q`$, so $`m\ge d`$ and $`\Delta\ge-o(m)`$. For $`\epsilon=1`$ we have $`\Delta\ge1/3-o(m)`$.

The good lifts in the local proof are exactly those of good points here. By L(4) and the moment bound in its §4 the mass at positive distances in bad lifts is at most $`D/40`$. Let $`M`$ be the largest positive distance of an occupied good lift, zero if none exists. By (13), when positive it satisfies

```math
(M+\epsilon/3)/m\le1/12,\qquad
4M\le k-\epsilon-1,
```

since $`k-\epsilon`$ is odd. This supplies L(7).

Suppose first $`m\to\infty`$. Then

```math
D\le L+o(m)\le2(M+1)+D/40+o(m).
```

If $`M>0`$, take the inequality just before L(9), dropping nonnegative extra terms, to get

```math
0.7(3M+\epsilon)\le2(M+1)+D/40-\Delta.
```

Hence $`2.1M\le80(M+1)/39+o(m)`$, so $`M=o(m)`$. These bounds then give $`D+L=o(m)`$, also immediate at $`M=0`$.

If $`m`$ stays bounded, pass to fixed $`m`$. At $`M>0`$, L(9) holds up to $`o(1)`$, since the lower bound on $`\Delta`$ differs from L(1) by at most that much in the adverse direction. Each of the numerical exclusions after L(9) has a fixed margin for fixed $`M`$ using the stated threshold values. Thus $`M=0`$. If neither endpoint is occupied, $`L\le D/40`$ suffices. Otherwise maximize $`\eta`$ at the endpoints. As in §3 there, $`D\le(80/39)H(\eta)+o(1)`$.

* For $`\epsilon=1`$, we have $`\Delta\le\min(2H(\eta),2H(\eta)/39+2(1-\eta))+o(1)`$. The bounds L(5) in the three ranges cut at $`0.845,0.90`$ give a fixed gap below $`1/3`$, a contradiction.
* For $`\epsilon=2`$, (2) of the local proof gives $`D\ge\eta`$. For $`\eta\le0.7`$ use $`H(\eta)\le0.4\eta`$, giving $`D=o(1)`$ and then $`L\le 2H(\eta)+D/40=o(1)`$. For $`\eta>0.7`$, §3 of that proof gives $`\Delta\le2/39+2-3\cdot0.7+o(1)<0`$ with a fixed gap, again impossible.

Thus every bounded subsequence has $`\epsilon=2`$ and $`D+L=o(1)`$, implying $`m=d`$ eventually on it. The result on arbitrary sequences follows by the subsequence criterion, multiplying by the quotient fiber size and restoring all discarded points. If $`d`$ stays bounded, a growing $`m`$ would give density $`1/3+o(1)`$, impossible.

## 12. Consequences

**Exact bound allowing deficient fibers.** There is an absolute $`c>0`$ such that the [two-point theorem](README.md#1-results) retains its sharp bound and equality descriptions if up to $`ch`$ fibers are deficient. We make no such assertion about its explicit stability constant.

If not, let the permitted fraction tend to zero along failures. Then $`n\to\infty`$ by the theorem without deficient fibers. The examples remain available, so we may assume the proposed bound is reached or exceeded. The stability result gives a quotient of order $`m`$ with $`7\nmid n/m`$ and $`o(n)`$ vacancies. Use this quotient on the **original** sets. For $`d=\infty`$ the [local theorem](../coprime-middle/local.md) gives the bound and the equality list, since $`n/m=7`$ is excluded. For finite $`d`$, the argument of [Section 6](README.md#a-finite-comparison-prime) applies. The small vacancy hypothesis of the local argument now gives its position bound L(7) directly. Its use of the size assumption requires only $`\Delta\ge1/3`$ if $`m`$ is one modulo three and $`\Delta\ge0`$ otherwise, which follow from the proposed bound as in that section. This again excludes a failure.

**Normal coverings.** There is also an absolute $`c'>0`$ such that in any sufficiently large degree $`n=7h`$ prime to six, any minimum cover contradicting the [proposed alternating-group formula](../seven-degrees/#1-results) must have more than $`c'h`$ deficient fibers in the omitted subset sizes after enlargement to maximal subgroups.

Indeed such a minimum cover gives a symmetric set $`X`$ with $`o(n^2)`$ primitive triples and density at least $`(1+1/\ell)/3-o(1)`$ by the [cover reduction](../coprime-eleven/alternating.md#2-from-a-cover-to-a-sparse-set), with $`1/\ell=0`$ if the prime is absent. Suppose the deficient fraction tends to zero. If $`\ell`$ is fixed at five or eleven, the results for [five](../coprime-six/#7-the-exact-covering-number) or [eleven](../coprime-eleven/alternating.md#1-results) already exclude the cover. For all other fixed $`\ell`$ the theorem applies and gives density $`(1+1/d)/3+o(1)`$, which is impossible since $`d\ge7\ell`$. Finally if $`\ell\to\infty`$ or the prime is absent, our theorem gives approximation by a middle third of growing order, contrary to [the local covering result](../seven-degrees/#1-results). Passing to subsequences exhausts the possibilities.

Neither constant in this section is effective. Sets with a positive fraction of deficient fibers beyond these bounds are an unresolved case.

OpenAI Codex and collaborating AI agents developed these arguments under human direction. The [repository license](../../../LICENSE) covers the code and excludes the written mathematics.
