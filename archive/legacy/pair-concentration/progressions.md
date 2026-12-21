# Matching progressions across one range of ratios

[Main results and proof index](README.md)

Write $`\mathcal E=\{(x,y)\in W^2:x>y\}`$ and $`d_e=x-y`$ for $`e=(x,y)\in\mathcal E`$. A mark at $`e`$ is a residue $`n\bmod d_e`$, giving the center $`n/d_e`$ modulo one. Give sets of marks the measure

```math
\nu(B)=\frac1{N^2}\sum_{e\in\mathcal E}\frac1{d_e}
\#\{n\bmod d_e:(e,n)\in B\}.
```

**Lemma 2.** Let $`T\ge1`$, $`L\ge C_0 T^2`$ for a sufficiently large absolute constant $`C_0`$, and $`G=e^L`$. There is a set of edges $`\mathcal R\subseteq\mathcal E`$ with multiplicity function $`f(d)=\#\{e\in\mathcal R:d_e=d\}`$ satisfying

```math
\rho(f)\le 2\eta,\qquad \eta=\exp(-100T)L^{-100}. \tag{3}
```

There is a set $`B`$ of marks with $`\nu(B)\le\eta`$ such that whenever $`e,e'\in\mathcal E\setminus\mathcal R`$ satisfy

```math
d_e\ge d_{e'},\qquad \sqrt G<H(d_e,d_{e'})\le G, \tag{4}
```

every mark at $`e`$ sharing a center with a mark at $`e'`$ belongs to $`B`$.

The edges in $`\mathcal R`$ will still be counted. Their interactions are controlled by [Lemma 1](local.md).

## 1. Cover the frequent differences

First put in $`\mathcal R`$ the edges with $`r(d_e)<\eta N`$. Their total squared multiplicity is at most $`\eta N^3`$. The other edges have at most $`N/\eta`$ distinct differences. We group all but at most $`\eta N^2`$ of these edges into $`\eta^{-O(1)}`$ pieces.
Each piece will have both endpoints in a set $`U\subseteq W`$ of size $`\gg \eta^{O(1)}N`$ with $`|U-U|\ll\eta^{-O(1)}N`$. Adding the ungrouped edges to $`\mathcal R`$ then gives (3) since $`r(d)\le N`$.

Here are details of the graph argument. Regard the remaining edges as bipartite on two copies of $`W`$. While there are at least $`\eta N^2`$ edges, temporarily remove left vertices of degree below $`\eta N/2`$. At least $`\eta N^2/2`$ edges remain. Call a pair of left vertices bad if it has fewer than $`\delta N`$ common neighbors, where $`\delta=10^{-9}\eta^6`$. Summing over right vertices the number of ordered bad pairs inside their neighborhoods gives at most $`\delta N^3`$. There are at least $`\eta N/4`$ right vertices of degree at least $`\eta N/4`$. Choose such a neighborhood $`X`$ with at most $`4\delta N^2/\eta`$ bad pairs.

Delete from $`X`$ any vertex with more than $`\eta^2N/128`$ bad partners in $`X`$. This leaves $`A`$ of size at least $`\eta N/8`$. There are at least $`\eta^2 N^2/16`$ edges from $`A`$. Let $`D`$ consist of right vertices with at least $`\eta^2 N/32`$ neighbors there. At least $`\eta^2 N^2/32`$ edges run between $`A`$ and $`D`$. For any $`x\in A,y\in D`$, at least $`\eta^2N/64`$ neighbors $`x'\in A`$ of $`y`$ form a good pair with $`x`$. For each such $`x'`$ use a common neighbor $`y'`$ to write

```math
x-y=(x-y')-(x'-y')+(x'-y).
```

These give at least $`\delta\eta^2N^2/64`$ distinct ordered triples of differences for fixed $`x,y`$. Each triple specifies its resulting difference.
Consequently $`|A-D|\ll\eta^{-O(1)} N`$. Apply the triangle inequality

```math
|Y-Z||X|\le |Y-X||X-Z| \tag{5}
```

to $`A-A`$ using $`D`$, and to $`D-D`$ using $`A`$. This inequality follows by fixing one representation of each $`y-z`$ and varying $`x\in X`$ in $`(y-x,x-z)`$. Thus $`U=A\cup D`$ works. Take the edges between $`A,D`$ as one piece, delete just those edges from the original current graph and repeat. There are at most $`32/\eta^2`$ pieces.

If $`K=|U-U|/|U|`$, then $`|U+U|\le K^2|U|`$. Indeed choose nonempty $`X\subseteq-U`$ minimizing $`\lambda=|X+U|/|X|\le K`$. For any finite list of translates of $`X`$, the size of their union after adding $`U`$ is at most $`\lambda`$ times its original size. When $`X+t`$ is appended and $`X'+t`$ was already covered, with $`X'\subseteq X`$ maximal, the increase after addition is at most $`|X+U|-|X'+U|\le\lambda(|X|-|X'|)`$. Taking translates indexed by $`U`$ proves the stated bound.

By [Green and Ruzsa, Theorem 1.1](https://arxiv.org/pdf/math/0505198#page=2), $`U`$ is contained in a proper generalized arithmetic progression of rank $`\eta^{-O(1)}`$ and size at most $`N\exp(\eta^{-O(1)})`$. The finite subgroup in that result is trivial in $`\mathbb Z`$. Subtracting the progression from itself, we get a symmetric progression $`P`$ containing every difference in this piece, with the same bounds up to changes in the absolute exponents. Here a symmetric progression is the image of an integer box $`\prod_i[-M_i,M_i]`$ under an integer linear form. The new box has at most $`2^{\mathrm{rank}}`$ times the original volume in lattice points.

## 2. Align two pieces

Fix any ordered pair of pieces, allowing equal pieces. Let $`P,P'`$ be their progressions. A comparison in (4) uses a reduced ratio

```math
d_e/d_{e'}=a/b,\qquad 1\le b\le a\le G.
```

If every such ratio occurs for fewer than $`N/G^4`$ distinct $`d_e`$, put into $`B`$ all marks at all first edges in those comparisons. At most $`G^2`$ ratios are relevant and each $`d_e`$ has at most $`N`$ edges. This costs at most $`G^{-2}`$ in measure.

Otherwise fix one such ratio $`a_0/b_0`$ occurring for at least $`N/G^4`$ distinct first differences. Put $`Y=b_0\cdot P`$ and $`Z=a_0\cdot P'`$ where the dot means scalar multiplication of every element. Then

```math
|Y\cap Z|\ge N/G^4.
```

The sum $`Y+Z`$ is a symmetric progression of rank $`\eta^{-O(1)}`$ and satisfies

```math
|Y+Z|\le\frac{|Y-Y|\,|Z+Z|}{|Y\cap Z|}
  \le N\exp(\eta^{-O(1)}). \tag{6}
```

This follows from (5) and the doubled boxes, since $`L\le\eta^{-1}`$.

Use [Tao and Vu, Corollary 1.11](https://arxiv.org/pdf/math/0701005#page=5) with $`t=G^2`$ to contain $`Y+Z`$ in a $`t`$-proper symmetric progression $`Q`$ of rank at most the preceding rank $`h`$. Thus the coordinate map is injective even on the box dilated by $`t`$. Its original box has at most $`t^h O(h)^{O(h^2)}|Y+Z|`$ lattice points. In particular the input to this size bound is the cardinality in (6). This also follows from the containment in a dilation given in the same corollary by covering the dilated box by translates of the original box.
Put $`U_0=T+\log L`$. For some absolute $`C_1`$ we have

```math
\operatorname{rank} Q\le \exp(C_1 U_0),\qquad
|Q|\le N\exp(\exp(C_1 U_0)).
```

Now consider *any* comparison in (4) for this pair of pieces. Denote by $`\mathbf u,\mathbf v`$ the coordinates in $`Q`$ of $`b_0d_e`$ and $`a_0d_{e'}`$ respectively. The numerical equation

```math
(a_0 b)(b_0d_e)=(b_0 a)(a_0d_{e'})
```

has both multipliers at most $`G^2`$. By properness it holds coordinatewise. Since $`\gcd(a,b)=1`$, we have

```math
a\mid a_0 u_i\quad\text{for every }i. \tag{7}
```

Also $`a\mid d_e`$. A mark $`n\bmod d_e`$ can share its center with the second edge only if $`a\mid n`$, by reducing $`n d_{e'}/d_e`$.

## 3. Exceptional numerators

For this pair of pieces put into $`B`$ all first-edge marks involved in a common center as above. Fix a first difference $`d=d_e`$ and use any nonzero coordinate $`u_i`$ of $`b_0 d`$. At least one exists. By (7) the proportion of its numerators included this way is at most

```math
\sum_{\substack{a\mid a_0 |u_i|\\a>\sqrt G}}\frac1a
  \le e^{-\alpha L/2}\sigma(a_0)\sigma(|u_i|),
  \qquad \sigma(j)=\sum_{a\mid j}a^{-1+\alpha}, \tag{8}
```

where $`0<\alpha\le1/8`$. This uses a union bound over $`a`$ dividing $`d`$, followed by an enlargement of the resulting reciprocal sum. The inequality $`\sigma(ij)\le\sigma(i)\sigma(j)`$ follows prime by prime.

Choose

```math
k=\lceil e^{(C_1+1)U_0}\rceil,\qquad
\alpha=\frac1{8(C_1+2)U_0}.
```

We have $`\log\sigma(a_0)\ll U_0`$. Indeed $`\log\sigma(a_0)\ll\sum_{p\mid a_0}p^{-1+\alpha}`$. The primes up to $`L`$ cost $`O(L^\alpha/\alpha)`$ by summing over all integers. There are at most $`L/\log 2`$ further primes, costing $`O(L^\alpha)`$.

Uniformly for $`M\ge1`$,

```math
\left(\frac1M\sum_{j\le M}\sigma(j)^k\right)^{1/k}
  \le e^{O(U_0)}. \tag{9}
```

Bound $`\sigma(j)^k`$ by $`\prod_{p\mid j}(1-p^{-1+\alpha})^{-k}`$. Expanding against divisibility indicators bounds the mean by

```math
\prod_p\left(1+\frac{(1-p^{-1+\alpha})^{-k}-1}{p}\right).
```

For $`p\le k^2`$ the sum of the logarithms is at most $`O(k\sum_{n\le k^2} n^{-1+\alpha})=O(k^{1+2\alpha}/\alpha)`$. Above $`k^2`$, $`kp^{-1+\alpha}\le1`$ and the total is $`O(k\sum_{n>k^2}n^{-2+\alpha})=O(k)`$. Since $`k^{2\alpha}=O(1)`$ this proves (9).

The first edges in the piece have total mass at most one after normalization by $`N^2`$. The mass at each coordinate vector $`\mathbf u`$ is at most $`1/N`$, because it specifies $`d`$. For each $`i`$, put $`\sigma(0)=0`$ when summing over the box. Its normalized $`k`$-th moment on first edges is at most $`|Q|e^{O(kU_0)}/N`$ by (9).
Hence the first moment is at most $`e^{O(U_0)}`$ by Hölder and the choice of $`k`$. In (8) one may therefore sum over all nonzero coordinates, giving a total cost for these marks of at most

```math
\exp(-\alpha L/2+O(U_0)).
```

There are at most $`e^{O(U_0)}`$ ordered pairs of pieces, including those with cost $`G^{-2}`$. For $`L\ge C_0 T^2`$ the ratio $`L/(T+\log L)^2`$ can be made uniformly as large as needed by increasing $`C_0`$. Thus the total cost is at most $`\exp(-100 U_0)=\eta`$. This proves Lemma 2.
