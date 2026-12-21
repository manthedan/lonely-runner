# Two points in each seven-element fiber

**AI-assisted preprint for independent review, 17 December 2026.** [Exact checker](verify.py)

This note treats a class of cyclic orders in the question of [Eberhard and Mellon, Remark 5.5](https://arxiv.org/pdf/2410.06999#page=13). There is no bound here on the number of distinct prime divisors. We assume symmetry and a minimum of two points in each coset of the subgroup of order seven.

## 1. Results

Let $`G=\mathbf Z/n`$, where $`n=7h`$ and each prime divisor of $`n`$ is either seven or at least thirteen. Write $`q`$ for the exact power of seven dividing $`n`$. If a prime factor two modulo three exists, let $`\ell`$ be the least and set $`d=q\ell`$. Otherwise set $`d=\infty`$, with $`1/d=0`$.

A subset $`A`$ is **coprime-sum-free** if there are no $`a,b,a+b\in A`$ with $`\gcd(a,b,n)=1`$. Equal summands are allowed.

**Theorem.** Suppose $`A=-A\subseteq G`$ is coprime-sum-free and every residue class modulo $`h`$ contains at least two elements of $`A`$.

Then the sharp bound is

```math
|A|\le \left\lfloor\frac n3\left(1+\frac1d\right)\right\rfloor.
```

If $`d`$ is finite, the maximizers are precisely the inverse images of the open middle third of $`\mathbf Z/d`$ under surjective homomorphisms. Such a set is ordinary sum-free and has the indicated size. On each coset of order seven its labels are equally spaced around the circle, since the quotient kernel has order prime to seven. Thus every coset contributes at least two points.

If $`d=\infty`$, the bound is $`(n-1)/3`$. For $`h\ge1000`$ the maximum is attained precisely by the following sets, up to multiplication by a unit. Write $`n=3k+1`$, $`I=[k+1,2k]`$, $`P_i=\{k+1+i,2k-i\}`$, $`Q_b=\{k-b,2k+1+b\}`$. The list is

```math
\begin{gathered}
I,\qquad (I\setminus P_0)\cup Q_0,\qquad
(I\setminus P_0)\cup Q_2,\qquad
(I\setminus P_1)\cup Q_2,\\
(I\setminus(P_0\cup P_2))\cup Q_0\cup Q_2.
\end{gathered}
```

For $`d=\infty`$ there is also a quantitative stability statement. If $`\zeta=1/3-|A|/n\le1/20000`$, there is a surjective character $`\theta:G\to\frac1m\mathbf Z/\mathbf Z`$ of order $`m`$ divisible by seven with

```math
|A\mathbin{\triangle}\theta^{-1}((1/3,2/3))|\le1900\zeta n,
  \qquad m>1/(39\zeta).
```

The [stability supplement](robust.md) allows a vanishing proportion of deficient fibers and a vanishing density of forbidden triples. One consequence is that the same sharp bound and equality lists hold with an absolute positive fraction of deficient fibers allowed. The fraction is ineffective.

For $`d=\infty`$, the interval $`I`$ has at least two points in every fiber since $`k=2h+(h-1)/3`$. The listed sets are coprime-sum-free by the [verification of the examples](../coprime-middle/#2-the-examples). For $`h\ge1000`$, each of the six positions in $`P_0,P_1,P_2`$ is in a different fiber of size three in $`I`$. Thus the listed deletions preserve the required minimum.

We use the [rank averaging lemma](../coprime-thirds/rank.md) and the [local argument at the middle third](../coprime-middle/local.md), with its associated numerical estimates. The new part constructs the character from arbitrary pairs in the rows at units and bounds the position of each occupied point. Run `python3 -IB verify.py` for the finite checks described below. They use only integers, rational arithmetic and finite sets. There is no proof-assistant verification.

The case $`7\mid h`$ has a [separate proof](repeated.md) and [shorter finite check](distances.py). In this case the character order $`m`$ contains the entire power of seven dividing $`n`$. For the checks use Python 3.10 or later with assertions enabled.

In the rest of this file assume $`7\nmid h`$. Identify

```math
G=\mathbf Z/7\times H,\qquad H=\mathbf Z/h,\qquad
B_t=\{j\in\mathbf Z/7:(j,t)\in A\}.
```

Thus $`|B_t|\ge2`$ for every $`t\in H`$. Except in the statement and Section 6, symbols such as $`d,q`$ have local meanings. Throughout the argument we assume $`\zeta=1/3-|A|/n\le1/20000`$. This suffices for the sharp bound and also for equality when $`h\ge1000`$. At $`h=1`$, any row containing zero and another element violates coprime-sum-freeness. With zero absent the usual sum-free bound in $`\mathbf Z/7`$ gives size at most two by Cauchy–Davenport. Thus we may take $`h>1`$. All its prime divisors are at least thirteen.

## 2. Finding a three-point progression

Call three rows **admissible** when the only possible way to sum to zero using one entry from each is $`0+0+0`$. For

```math
x+t+u=0,\qquad \gcd(x,t,h)=1,
```

the rows $`B_x,B_t,B_u`$ are admissible by symmetry and the hypothesis. This applies also to repeated indices and to arbitrary subsets of the rows. Put

```math
F(U,V)=\mathbf Z/7\setminus\{a+b:a\in U,\ b\in V,\ (a,b)\ne(0,0)\}.
```

For a pair $`x,t`$ with $`\gcd(x,t,h)=1`$, we have $`B_{x+t}\subseteq F(B_x,B_t)`$. In particular $`B_x,B_t`$ are **compatible**, meaning that $`F(B_x,B_t)`$ and $`F(B_x,-B_t)`$ both have size at least two.

We need a row containing a three-term progression with nonzero midpoint. We first recall a sumset estimate. Use normalized counting measure $`\mu`$ on $`H`$. If every sum of elements from sets $`S,T`$ with gcd one together with $`h`$ belongs to $`R`$, and $`\mu S,\mu T,1-\mu R\ge1/13`$, then

```math
\mu R\ge\mu S+\mu T-2/13. \tag{1}
```

Indeed take the indicator rows of $`S,T,H\setminus R`$. At every allowed pair the three values of $`L_{13}(u)=\min(13u-1,(13u-1)/12)`$ sum to at most one. The [rank lemma](../coprime-thirds/rank.md#1-the-rank-lemma) gives the same for the averages. To apply it, use coordinates recording the residues at each prime divisor of $`h`$, then refine by the remaining prime-power digits. Average one digit at a time in reverse order, holding the earlier digits fixed. The output digit may be translated by a carry. There is at most one exceptional pair, namely both zero when averaging a tested prime. Each use of the lemma has prime at least thirteen. On the specified range of the averages this gives (1).

For $`t\in H`$, let

```math
G_t=\{v:\gcd(v,t,h)=1\},\qquad
\rho_t=\mu G_t=\prod_{q\mid\gcd(t,h)}(1-1/q)
```

with the product over primes. The estimates used below are

```math
\begin{array}{c|rrrr}
  c&0.90&0.89&0.77&0.72\\\hline
  \Pr(\rho_t\le c)\text{ is less than}&0.047&0.032&2\cdot10^{-5}&10^{-5}
\end{array} \tag{2}
```

Here and below decimals denote exact rationals. For completeness the procedure `moments` verifies these inequalities. Dominate $`1/\rho_t`$ by the independent product of $`p/(p-1)`$ with probability $`1/p`$ and one otherwise for each prime $`p\ge13`$. Enumerate the factors from thirteen through forty-seven, writing $`z`$ for their product. Conditional on them the probability of $`\rho_t\le c`$ is bounded by $`\min(1,M(cz)^{100})`$ where $`M`$ is an upper bound for the hundredth moment of the remaining product. Multiply the factors

```math
1+\frac{(p/(p-1))^{100}-1}{p}
```

up to $`R=10000`$, rounding upwards to multiples of $`10^{-12}`$ after each step. The remaining log is at most $`100/(R-100)`$ by summing $`100/(j(j-1)(1-100/R))`$ over all integers $`j>R`$. This uses $`\exp(s)\le1/(1-s)`$ for $`s\in[0,1)`$. The same inequality gives an upper factor $`\frac{R-100}{R-200}`$ for the tail.

The procedure `shape_check` verifies the following seven-point observations by enumerating subsets.

* No compatible pair has sizes five and two, or four and three.
* Among three-point sets containing no progression with nonzero midpoint, the only compatible pairs are, up to order and simultaneous dilation, $`P,P`$ and $`P,N`$, where

```math
P=\{0,1,6\},\qquad N=\{0,2,3\}.
```

Every row has size at most four by pairing with a unit. Let $`T=\{t:|B_t|\ge3\}`$ and $`Q=\{t:|B_t|=4\}`$. Since $`\mu T+\mu Q\ge1/3-7/20000`$, we have $`\mu T>0.16`$. Each $`x\in Q`$ has $`T\cap G_x=\varnothing`$, so (2) gives $`\mu Q<0.047`$, then $`\mu T>0.28`$. Applying (2) again gives

```math
\mu Q<10^{-5},\qquad\mu T>0.33297. \tag{3}
```

Suppose no row contains the required progression. By (2) choose $`t\in T`$ with $`\rho_t>0.9`$. Its row has size three, and the positions in $`T\cap G_t`$ have mass greater than $`0.23`$ and rows compatible with this row. By the classification, after a common dilation all these rows and $`B_t`$ belong to $`\{P,N,-N\}`$. Every row in $`T`$ outside these three types is incompatible with all the rows at those positions. Indeed the other dilates of this family are disjoint from it, and size four is excluded by compatibility. Such indices therefore have $`\rho_x<0.77`$. Write $`p`$ for the mass of rows $`P`$, $`w`$ for that of $`N,-N`$ together. Thus

```math
p+w>0.33295.
```

Any two positions counted by $`w`$ share a prime divisor of $`h`$. In thirteen consecutive positions at most one can occur, so $`w\le1/13`$ and $`p>0.256`$.

Put $`D=\{3,4\}`$ and let $`d_0`$ be the mass of rows equal to $`D`$, $`a`$ that of rows contained in $`P`$. Since $`F(P,P)=D`$, (1) gives $`d_0\ge2p-2/13`$. Since $`F(P,D)=P`$, the same argument gives $`a\ge p+d_0-2/13`$. The complement conditions of (1) hold by disjointness of the types. Thus $`1\ge a+d_0\ge5p-6/13`$, so $`p\le19/65`$. We conclude $`w>0.04`$.

If $`w>0.047`$, put $`b=0.1`$. Otherwise $`p>0.285`$ and we put $`b=0.11`$. In either case by (2) and symmetry choose $`y`$ with $`B_y=N`$ and $`\rho_y>1-b`$. Each position $`t`$ of type $`P`$ in $`G_y`$ has $`B_{t+y}=F(P,N)=\{0,5\}`$. This gives mass at least $`p-b`$ of this type, and by reflection as much of type $`\{0,2\}`$. The disjoint types now give

```math
1\ge \mu T+d_0+2(p-b)>0.33297+4p-2/13-2b>1,
```

a contradiction. Hence there are $`y\in H`$ and $`Y\subseteq B_y`$ with, after a dilation in the first coordinate,

```math
Y\in\{\{0,1,2\},\{1,2,3\},\{2,3,4\}\}. \tag{4}
```

We do not require $`y`$ to be a unit.

## 3. The real defect on unit triangles

Fix $`Y,y`$ as above. For each unit $`v\in H`$ choose an arbitrary two-element subset $`C_v\subseteq B_v`$, requiring $`C_{-v}=-C_v`$. For any pair $`U\subseteq\mathbf Z/7`$, its hull $`U^*`$ is the shorter interval between its points, including both. Let $`c(U)`$ be the midpoint of that interval minus $`7/2`$, modulo seven. It satisfies $`c(-U)=-c(U)`$. Define

```math
D(X,A,B)=\operatorname{pr}\big(c(X)+c(A)-c(B)\big)
```

where $`\operatorname{pr}`$ takes the representative in $`[-7/2,7/2)`$. Call a triple of pairs **filled** when the three hulls are admissible.

Here are the finite tests used to detect filled triples. Define $`\mathcal W`$ to consist of all pairs compatible with $`Y`$. At any $`t\in G_y`$, every two-point subset of $`B_t`$ belongs to $`\mathcal W`$. Write $`\mathcal U`$ for the fourteen pairs whose hull has size at most three. For pairs $`X,A,B`$ say that $`A\to B`$ is allowed for $`X`$ when

* $`B\subseteq F(X,A)`$, and
* for each $`Z=Y,-Y`$ there exist pairs $`A',B'\in\mathcal W`$ such that

```math
A'\subseteq F(Z,A),\qquad B'\subseteq F(Z,B),\qquad
B'\subseteq F(X,A').
```

Indeed if $`X\subseteq B_x`$ and $`t,t+x`$ are units, the transition $`C_t\to C_{t+x}`$ is allowed whenever

```math
\gcd(x,t+y,h)=\gcd(x,t-y,h)=1. \tag{5}
```

For the additional tests take arbitrary pairs at $`t\pm y,t+x\pm y`$. Each of these indices is in $`G_y`$ since $`t,t+x`$ are units.

For units $`v,w,v+w`$ the triple $`A=C_v,B=C_w,C=C_{-v-w}`$ therefore consists of members of $`\mathcal W`$, and the three transitions $`B\to -C`$ for $`A`$, $`C\to-A`$ for $`B`$, and $`A\to-B`$ for $`C`$ are allowed. By direct enumeration they imply the triple is filled. Taking $`w=v`$ also gives $`C_v\in\mathcal U`$. These are the tests in `unit_triples`, with `regular` implementing the allowed-transition predicate. The checker verifies for filled triples $`X,A,-B`$ of members of $`\mathcal U`$ that

```math
|D(X,A,B)|\le2,\qquad
\text{for fixed }X\text{ the values span width at most three}. \tag{6}
```

Consider the graph with vertex set $`H`$, adjacent when the difference is a unit. For an oriented triangle define

```math
\Delta(a,b,c)=D(C_{b-a},C_{c-b},C_{c-a}).
```

This is alternating by the center symmetry, the symmetric sum of the three centers modulo seven and (6). On a clique of four vertices,

```math
\Delta(a,b,c)-\Delta(a,b,d)
  +\Delta(a,c,d)-\Delta(b,c,d)=0. \tag{7}
```

The identity holds modulo seven by construction. The first difference and the second each have absolute value at most three by (6), using edges $`ab`$ and $`cd`$ respectively.

Any set of at most twelve vertices has a common neighbor, by choosing a residue outside the specified ones at every prime. Use this to prove there is an odd real function $`b`$ on the units such that

```math
\Delta(a,b',c)=b(b'-a)+b(c-b')+b(a-c). \tag{8}
```

Choose paths $`P_u`$ of length at most two from zero to each vertex $`u`$, taking the empty path at zero. For an oriented edge $`uv`$ form the closed walk $`P_u+[uv]-P_v`$, where the minus sign reverses the path. Choose a common neighbor $`z`$ of its vertices and sum $`\Delta(z,i,j)`$ over its oriented edges $`ij`$. The result $`F_0(u,v)`$ is independent of $`z`$. Indeed when two candidate neighbors are adjacent this follows by (7) and telescoping. Otherwise use a third adjacent to both and all vertices of the walk, at most seven prescribed vertices.

For a triangle choose a single $`z`$ adjacent to the vertices of all three paths, again at most seven prescribed vertices. On adding the three edge values the paths cancel, so (7) gives

```math
F_0(a,b')+F_0(b',c)+F_0(c,a)=\Delta(a,b',c).
```

Average this identity over all simultaneous translations. The right side is invariant, and the left side gives (8) with $`b(v)=\mathbb E_u F_0(u,u+v)`$. Antisymmetry gives oddness.

Now $`c(C_v)-b(v)`$ on the units, reduced modulo seven, extends to a homomorphism $`\chi:H\to\mathbf R/7\mathbf Z`$. Indeed these values on edge increments sum to zero on every triangle by (8). Define $`\chi(u)`$ by summing along $`P_u`$. On the closed walk for any edge $`uv`$, the sum is zero by joining its vertices to a common neighbor and adding the triangle identities. Hence $`\chi(v)-\chi(u)`$ is the prescribed value at $`v-u`$ for every edge. In particular the increment by one is constant, and $`\chi(0)=0`$. Use the character

```math
\theta(j,x)=\frac{j-\chi(x)}7\bmod 1.
```

Its order is $`m=7r`$ where $`r\mid h`$ is the order of $`\chi`$.

## 4. Eleven successive translations

We will prove that every $`j\in B_x`$ satisfies, in the representative interval $`[0,1)`$,

```math
a_j\le\theta(j,x)\le1-a_{-j},\qquad
(a_0,\ldots,a_6)=\frac1{7000}(1545,1795,1795,1795,1772,1795,1795).
\tag{9}
```

### Bounds on the unit function

For a unit $`v`$ all $`iv`$ with $`1\le i\le12`$ are units, so (8) gives

```math
(k+1)b(v)=\sum_{i=1}^k D(C_v,C_{iv},C_{(i+1)v})+b((k+1)v)
  \qquad(1\le k\le11). \tag{10}
```

Taking the maximum of $`|b|`$ and using (6) gives $`|b|\le2`$. The procedure `unit_bounds` improves this estimate by four passes of (10). Given upper bounds $`B(X)`$ for $`b(v)`$ when $`C_v=X`$, for each $`k`$ maximize

```math
\frac{\sum_{i=1}^k D(X,U_i,U_{i+1})+B(U_{k+1})}{k+1}
```

over $`U_1=X`$, all $`U_i\in\mathcal U`$, with $`X,U_i,-U_{i+1}`$ filled. Keep the minimum over $`k`$ and the old bound. The maximum is computed by retaining the best partial sum for each last pair. This yields

```math
-B(-C_v)\le b(v)\le B(C_v),\qquad \max B<1.251. \tag{11}
```

### Extending the defect beyond the units

Fix any pair $`X\subseteq B_x`$. Let $`S_x`$ consist of the indices $`t`$ with $`t,t+x`$ units satisfying (5). Thus at each prime dividing $`h`$, membership in $`S_x`$ excludes at most two residues if the prime does not divide $`x`$, and at most three otherwise. For all $`t\in S_x`$ the expression

```math
D(X,C_t,C_{t+x})-b(t)+b(t+x) \tag{12}
```

is constant. For the proof first compare $`t,u\in S_x`$ with $`u-t`$ a unit. Put

```math
A=C_t,\quad B=C_{t+x},\quad C=C_u,\quad E=C_{u+x},\quad V=C_{u-t}.
```

Both $`A\to B`$ and $`C\to E`$ are allowed for $`X`$, and $`V,A,-C`$ and $`V,B,-E`$ are filled unit triples. We have

```math
D(X,A,B)+D(V,B,E)=D(X,C,E)+D(V,A,C).
```

The congruence modulo seven holds by construction. If the two defects with first argument $`X`$ differ by at most three, (6) gives the real identity. For a larger difference it holds by the direct check in `transitions`. Substituting (8) proves (12) agrees at $`t,u`$. Any two members of $`S_x`$ have a common neighbor in $`S_x`$ by avoiding at most five residues per prime. This proves constancy.

Write $`b_X(x)`$ for the value of (12). Modulo seven it is $`c(X)-\chi(x)`$. There are no ties at $`\pm7/2`$ in the relevant defects, as checked by `transitions`, so $`b_{-X}(-x)=-b_X(x)`$ by negation. For $`j\in X`$ put

```math
r(X,j)=(j-c(X))\bmod7\ \in(0,7),\qquad R=r(X,j)+b_X(x).
```

This is a real representative of $`7\theta(j,x)`$, and the representative for $`(-j,-x)`$ using $`-X`$ equals $`7-R`$.

### The path calculation

Choose $`t`$ so that $`t+i x`$ is a unit for $`0\le i\le11`$ and $`t`$ satisfies (5). This is possible by avoiding twelve residues at any prime not dividing $`x`$, and at most three at each remaining prime. Consequently $`t+i x\in S_x`$ for $`0\le i\le10`$. Set

```math
U_i=C_{t+i x},\quad b_i=b(t+i x),\quad
w_i=r(X,j)+D(X,U_i,U_{i+1}).
```

Each $`U_i\to U_{i+1}`$ is allowed for $`X`$, and (12) gives

```math
b_{i+1}=b_i+R-w_i,\qquad 11R=\sum_{i=0}^{10}w_i-b_0+b_{11}. \tag{13}
```

Except at $`X=\{0,3\},j=0`$, the finite check gives

```math
\sum_{i=0}^{10}w_i-B(U_0)-B(-U_{11})\ge 11\cdot7a_j.
```

Thus $`R\ge7a_j`$ by (11). This is checked in `lower_bound` by minimizing the left side over allowed paths of length eleven in $`\mathcal U`$, keeping the minimum for each last pair. The checker uses each of the three possible markers $`Y`$ in (4) and all 21 possibilities for $`X`$. Across the 21 choices the transition counts are respectively 667, 659 and 661.

At the exception, (13) gives either $`R\ge7a_0`$ or $`|R|\le0.112`$. To check this, the procedure `special` enumerates paths keeping an interval for $`R`$, initially $`[-20,20]`$ which suffices by (11)–(12). For each segment from $`i`$ to $`k`$ with cost sum $`W`$ the recurrence imposes

```math
\frac{W-B(U_i)-B(-U_k)}{k-i}\le R\le
  \frac{W+B(-U_i)+B(U_k)}{k-i}. \tag{14}
```

Discard a path if the interval becomes empty. At length eleven each surviving interval lies in one of the two stated ranges. The same check at length two, starting with $`[-0.112,0.112]`$, shows that in the second case the middle pair of every such path must be $`\{0,1\}`$ or $`\{0,6\}`$. At a unit $`v`$ with either of these pairs, (11) gives $`\|\theta(0,v)\|>1/5`$, using $`\|\cdot\|`$ for distance to the nearest integer.

In fact we can choose the middle unit $`v`$ with $`\|\theta(0,v)\|\le1/5`$. To make $`v-x,v,v+x`$ units with both transitions satisfying (5), exclude $`0,\pm x`$ at each prime not dividing $`x`$ and $`0,\pm y`$ at each prime dividing $`x`$. If $`\chi`$ is trivial this suffices. Otherwise take a prime $`p\mid r`$. Hold all other prime-power coordinates fixed and vary the coordinate at $`p`$. The values $`\theta(0,v)`$ range over a translated grid of order $`p^a`$, where $`p^a`$ is the exact power in $`r`$. At most $`3p^{a-1}`$ grid points are excluded. The interval of distance at most $`1/5`$ from zero contains at least $`\lfloor 2p^a/5\rfloor>3p^{a-1}`$ grid points. Hence the choice is possible, excluding the second case.

We have proved $`R\ge7a_j`$ in all cases. Applying it to the negated pair gives $`7-R\ge7a_{-j}`$. Every occupied entry belongs to some pair in its row, proving (9).

## 5. Good points lie in the middle half

Call a point good if the product of $`1-1/q`$ over primes dividing both the point and $`n`$ is at least $`7/10`$. We claim that every good point of $`A`$ satisfies

```math
\|\theta(j,t)\|\ge1/4. \tag{15}
```

By (9) this holds for every occupied point with $`j\ne0`$. Suppose it fails for a good point $`(0,x)\in A`$. Negate if necessary and write

```math
\theta(0,x)=s/k,\qquad \gcd(s,k)=1,\quad a_0\le s/k<1/4.
```

Then $`k\mid r`$, $`k\ge13`$, and $`\rho_x\ge49/60`$ since the factor at seven is $`6/7`$.

Consider the orbits on $`H`$ of translation by $`x`$. Each orbit lies wholly in $`G_x`$ or wholly outside. The values of $`\theta(0,t)`$ on it are uniform on a grid of spacing $`1/k`$, with some offset $`d/k`$, $`0\le d<1`$. For row entry $`j`$, the allowable labels by (9) form an interval of

```math
L_j=\left\lfloor k(1-a_{-j}-j/7)-d\right\rfloor
  -\left\lceil k(a_j-j/7)-d\right\rceil+1
```

consecutive positions modulo $`k`$. Translation by $`x`$ adds $`s`$ to these labels.

On an orbit in $`G_x`$, at any fixed $`j\ne0`$, no two successive positions can both contain $`j`$, by translation with the occupied point $`(0,x)`$. For $`j\ne0`$ we have $`L_j\le k-s`$ and $`L_j\le3s`$ by the numerical ranges above. Inside this interval the step-$`s`$ edges form paths with at most three vertices each, separated by residue modulo $`s`$ after lifting the interval to the integers. An independent set in the interval has at most $`\max(s,L_j-s)`$ positions. Indeed if $`L_j\le2s`$ use one per path, and otherwise each of the $`s`$ paths loses at least one position. On the orbit itself each such path has equally many disjoint copies, as the translation is bijective on successive labels. Thus the mean row size on the orbit is at most

```math
C(k,s,d)=\frac{L_0+\sum_{j=1}^6\max(s,L_j-s)}k.
```

The following elementary bounds are checked by `orbit_counts`.

* $`C(k,s,d)<2.183`$ except possibly at $`(k,s)=(13,3),(31,7)`$ with $`d\ne0`$.
* At these two exceptional pairs, $`L_j\ge2s`$ for $`j\ne0`$. The lower bounds for $`C`$ valid at all offsets are respectively $`2`$ and $`65/31`$.

For $`13\le k<500`$ enumerate odd $`k`$ prime to three, five, seven and eleven, using the breakpoints of the floors and ceilings in $`d`$ and one midpoint between each two consecutive breakpoints. In $`s`$ the function is convex, so for the upper bound it suffices to use the first and last allowed integers. At $`k=13,31`$ there is just one allowed integer. For $`k\ge500`$ use

```math
C(k,s,d)\le 1-2a_0+\sum_{j=1}^6
\max(s/k,1-a_j-a_{-j}-s/k)+7/k
```

and convexity between $`a_0`$ and $`1/4`$.

Outside $`G_x`$ the total mass of excess over three entries per row is at most $`10^{-5}`$ by (3). If the first bound on $`C`$ applies to all orbits, then

```math
\mathbb E |B_t|\le(49/60)2.183+(11/60)3+10^{-5}
  <7/3-7/20000,
```

a contradiction.

For an exceptional pair we therefore have $`g=r/k>1`$, hence $`g\ge13`$. Averaging $`C`$ over all the orbits gives an upper bound

```math
\bar C\le \sum_{j=0}^6(1-2a_j)+7/(13k)-6s/k
  =436/125+7/(13k)-6s/k.
```

Indeed the grid on all of $`H`$ has order $`r=gk`$, and the second finite bound makes the expression for $`C`$ linear in the counts. If $`m_0`$ is the stated lower bound for $`C`$ at the given pair, the mean row size is thus at most

```math
436/125+7/(13k)-6s/k+(11/60)(3-m_0)+10^{-5}
  <7/3-7/20000.
```

This excludes both exceptions and proves (15).

## 6. Applying the local argument

We explain how [the local proof](../coprime-middle/local.md) applies with this character. Its quotient order $`m`$ contains the full factor $`q`$. Write $`m=3k+\epsilon`$, $`\epsilon=1,2`$. Denote by $`D`$ and $`L`$ the total vacancy in the open middle third and the mass outside, respectively, in units of one quotient fiber. Put $`\Delta=L-D`$.

### A finite comparison prime

Suppose $`d<\infty`$ and $`|A|\ge n(1+1/d)/3`$. Then

```math
\Delta\ge 1-2\epsilon/3+m/(3d).
```

For $`\epsilon=1`$ this gives $`\Delta\ge1/3`$. For $`\epsilon=2`$ it gives $`\Delta\ge0`$, since $`m`$ must have a prime divisor two modulo three as well as $`q`$, so $`m\ge d`$. These are exactly the lower bounds in (1) of the local proof, even though our target can be smaller than the ordinary sum-free maximum.

If an occupied good lift is at positive distance, take the largest such distance $`M`$. By (15) we have $`(M+\epsilon/3)/m\le1/12`$, hence $`4M\le k-\epsilon`$. As $`m`$ is odd, $`k-\epsilon`$ is odd, so $`4M\le k-\epsilon-1`$. This supplies (7) of the local proof. That is the only use there of a bound on the initial vacancy. All the estimates in its §§1–4 now apply, using its full list of possible primes and the cutoff $`0.7`$. They exclude $`L>0`$. Hence $`\Delta=D=L=0`$, forcing $`\epsilon=2`$ and $`m=d`$. This proves the first bound and classification.

### All primes one modulo three

Now take $`d=\infty`$. Use the notation $`m=3k+1`$, $`D`$ the sum of vacancies on the middle third and $`L`$ the sum of masses outside it, in units of one fiber of the quotient modulo $`m`$. Thus

```math
\Delta=L-D=1/3-m\zeta.
```

The goodness product in §5 is exactly the reciprocal of $`Z`$ in that proof. It is constant on each lift there.

First suppose $`3|A|>n`$. In [§2 of the local proof](../coprime-middle/local.md#2-the-furthest-occupied-lift-with-moderate-z), the hypothesis of few vacancies serves only to ensure (7) there, namely $`4M\le k-2`$ at the largest positive distance $`M`$ of an occupied good lift. Here (15) gives

```math
(M+1/3)/m\le1/12,\qquad 4M\le k-1.
```

As $`k`$ is even, $`4M\le k-2`$. If there is no such lift the condition is unnecessary. All the other estimates of §§1–4 there apply directly and give the same contradiction. Thus $`|A|\le(n-1)/3`$.

At equality and $`h\ge1000`$ our density assumption holds. The [equality proof in §5 there](../coprime-middle/local.md#5-classification-when-every-prime-is-one-modulo-three) uses the stricter goodness cutoff $`0.74`$, so again has the required position bound. That proof gives either $`m=n`$ or $`n/m=7`$. The latter is impossible since $`7\mid m`$ and $`7\nmid h`$. At $`m=n`$ the result there gives the stated list, since symmetry requires both ordinary endpoint exchanges or neither.

For stability, write $`u=m\zeta`$. We first note

```math
\Delta<4/13,\qquad u>1/39. \tag{16}
```

Indeed, suppose $`\Delta\ge4/13`$. Use the same cutoff $`0.74`$, the corresponding bound $`D/100`$ on the mass at positive distances in bad lifts, and the estimates (12) of that equality proof. With an occupied good lift at positive distance, the proof of (13) there uses only $`\Delta\ge0`$ and the position bound. Its numerical exclusions apply unchanged, including the last case forcing $`\Delta<2/7`$. With no such lift and no occupied endpoint we have $`L\le D/100`$, impossible. With an occupied endpoint, the bounds of §5.2 there give $`\Delta<4/13`$. This proves (16).

Put $`M=0`$ if no good lift is occupied at positive distance using this stricter cutoff. In all cases

```math
D\le L+u\le2(M+1)+D/100+u.
```

For $`M>0`$, the paired vacancy inequality immediately before (9) of the local proof, with $`D/100`$ in place of $`D/40`$, gives

```math
0.74(3M+1)\le2(M+1)+D/100-\Delta.
```

This uses the same disjoint positions as before and drops the nonnegative extra terms. Substitution gives $`M\le10+6u`$, also true at zero, and then $`D\le23+14u`$. By (16),

```math
D+L\le47+28u<1900u.
```

Multiplying by the fiber size proves the quantitative statement.

OpenAI Codex and collaborating AI agents developed the proof and checks under human direction. The [repository license](../../../LICENSE) covers the code and excludes the written mathematics.
