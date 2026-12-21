# The asymptotic Davenport constant at cofactor two

[Main results and proof index](README.md)

**Theorem.** Along odd primes $`p`$,

```math
D(\mathbb F_p^3\oplus C_2)=(4+o(1))p.
```

Write a term as $`(x,c)`$ with projection $`x`$ and mark $`c`$. All subsets are of indexed positions. The cyclic decomposition $`C_p\oplus C_p\oplus C_{2p}`$ gives $`D\ge4p-2`$ by taking one fewer copy of each basis vector than its order.

For the upper bound we use [the supported selection theorem](selection.md). We adapt the exchange and normalization methods of Gao, Geroldinger, Wang and Zeng, [v5, Lemmas 4.8–4.9](https://arxiv.org/pdf/2611.24775v5#page=12), giving details for the marked groups here. A full-rank projection allows rounding on the selected support. In lower rank the unused field coordinates generally require a selection with interior coefficients. We treat separately the case of two projected coordinates with a cone containing a line.

## 1. Elementary bounds and rounding

If the upper bound fails, truncate counterexamples to obtain zero-sum-free lists of lengths $`N_p`$ along a sequence of primes tending to infinity, with

```math
N_p\le 6p,\qquad N_p/p\longrightarrow L>4.
```

In $`\mathbb F_p^d`$, more than $`d(p-1)`$ terms force a nonempty zero sum. On the Boolean cube of subsets the vanishing indicator $`\prod_{j=1}^d(1-u_j^{p-1})`$, for coordinate sums $`u_j`$, has degree at most $`d(p-1)`$. Its alternating sum is zero since each monomial misses a variable. This rules out support only at the empty subset.

In the marked list every nonempty projected zero has odd mark. Throughout we count only nonempty projected zeros. No two are disjoint, so each is minimal and its complement has at most $`3(p-1)`$ terms. In particular every projected zero has length at least $`p+1`$ for large $`p`$. It follows that

* a line through zero contains at most $`p-1`$ projections,
* a plane through zero contains at most $`3p-3`$ projections,
* in such a plane at most $`2p-2`$ positions are even.

Indeed a projected zero in a plane has length at most $`2p-1`$ by minimality. More than $`3p-3`$ positions there would give a projected zero of length divisible by $`p`$, by adjoining the constant coordinate one. The other two bounds follow from the indicator directly. See also [the elementary reductions at cofactor two](../parity-planes/tools.md).

For a fixed integral matrix $`B`$ and $`s\in\mathbb R^m,n\in\mathbb Z^m`$ with $`Bs=Bn`$, there is an integral vector

```math
u\in p n+2\ker_{\mathbb Z}B,\qquad \|u-p s\|_\infty=O_B(1).
\tag{1}
```

Clear denominators in a rational basis of $`\ker_{\mathbb R}B`$, then round the coefficients of $`p(s-n)`$ in twice this basis. Thus $`Bu=pBn`$, and if $`n`$ has even mark then so does $`u`$.

## 2. Finite projections and contracted lattice tests

Fix $`0<\delta<\min((L-4)/4,1/8)`$. The following assertion holds for all sufficiently large primes in the sequence. Retain all but at most $`\delta p`$ positions, partitioned into classes $`i=1,\ldots,m`$ of sizes $`N_i\ge\tau p`$, with a surjective linear map

```math
F:\mathbb F_p^3\longrightarrow\mathbb F_p^k
```

and columns $`a_i\in\mathbb Z^k`$ generating $`\mathbb Z^k`$. Each class has a constant mark $`c_i`$ and $`F x=a_i\pmod p`$ throughout it. At fixed $`\delta`$ the marked column lists come from a finite collection and $`\tau>0`$ is uniform. Either $`k=3`$, or $`1\le k\le2`$ and

```math
Z_\delta=\sum_i[\delta N_i/p,(1-\delta)N_i/p]a_i
  \quad\text{misses}\quad
\Lambda=\Big\{\sum_i n_i a_i:\ n_i\in\mathbb Z,\ \sum_i n_i c_i=0\Big\}.
\tag{2}
```

Sums of intervals times vectors denote Minkowski sums. Either $`\Lambda=\mathbb Z^k`$, or the marks come from a nonzero character $`\chi:\mathbb Z^k\to C_2`$ with $`\chi(a_i)=c_i`$, and $`\Lambda=\ker\chi`$. Indeed an integral relation of odd mark allows both parities in every representation class. In its absence the mark factors through the columns.

**Construction.** Start at $`k=0`$ with classes by mark. At a hit we augment $`k`$ by one. At each stage the finite collection of possible lists already bounds the number of classes. Discard classes of size below $`\tau p`$, choosing $`\tau`$ small enough to lose at most $`\delta p/12`$ at that stage. We allow two other losses of at most $`\delta p/12`$ each at a hit. There are at most four pruning stages and three augmentations, so the total loss stays below $`\delta p`$. All working lists have more than $`3p`$ positions.

The remaining columns span $`\mathbb Q^k`$. Otherwise a nonzero integral normal from a finite collection would give, for sufficiently large $`p`$, a nonzero field row killing more than $`3p`$ positions, impossible by the plane bound. Express the columns in a fixed basis of their generated integer lattice for each list and transform $`F`$ by the same change. The basis matrix has nonzero determinant from a finite collection and is invertible modulo all sufficiently large $`p`$. We now have columns generating $`\mathbb Z^k`$. Stop if $`k=3`$. Otherwise test (2). If there is no hit, stop. For $`k=0`$ the test necessarily finds a hit.

Write $`B=(a_i)`$ and fix, for each possible column list, an integral right inverse $`U`$ of $`B`$. In what follows all constants at this stage can depend on the finite marked column list and $`\delta`$. Given a hit, write it as $`Bs=Bn`$ with $`n`$ integral of even mark and $`s_i\in[\delta N_i/p,(1-\delta)N_i/p]`$. Rounding by (1) gives integral counts $`u_i`$ of even total mark with $`Bu=0\pmod p`$ and both $`u_i,N_i-u_i\ge\delta\tau p/2`$.

An exchange replaces a selected arm by a disjoint alternative arm. Its difference is the latter projected sum minus the former. Use these types of exchanges on distinct positions.

* Swap two positions of one class, with one ordered swap type per class.
* For each nonzero $`w_i=e_i-Ua_i`$, use signed class counts $`2w_i`$ for the difference, placing positive and negative parts in opposite arms.

Empty arms are allowed. At $`k=0`$ the second type uses pairs of identical mark. The differences lie in $`H=\ker F`$ and preserve the mark. Let $`R`$ bound the number of endpoints in any exchange. Reserve at most $`b p`$ endpoints in total, with $`0<b\le\min(\delta/12,\delta\tau/8)`$. All classes retain linear size. If the subset sums of differences from disjoint exchanges covered $`H`$, start with all first arms, fill up to the counts $`u_i`$ outside the reserved positions, then switch to cancel the initial sum in $`H`$. At least one filler remains, giving a forbidden nonempty zero sum.

At every stage of this reservation, the currently available differences span $`H`$ over $`\mathbb F_p`$. Otherwise some row $`\ell`$ nonzero on $`H`$ annihilates them all. The swaps make $`\ell x`$ constant, say $`b_i'`$, in each remaining class. The doubled relations then give $`2(b_i'-b'Ua_i)=0`$, automatic when $`w_i=0`$. Thus $`\ell-b'UF`$ is a nonzero row killing all unused positions. The plane bound rules this out.

**Growing the subset sums.** Put $`d=3-k\ge1`$. We show that after using at most $`b p`$ endpoints there is a nonempty $`Y\subset H`$ of density at most $`1/2`$ such that for every still available difference $`w`$,

```math
|(Y+w)\setminus Y|<M|Y|/p, \tag{3}
```

where $`M`$ is a fixed constant. Try to construct two disjoint pools each with subset sums of size more than $`|H|/2`$. Their sum would cover $`H`$, so one construction must stop.

For each pool start with $`Y=\{0\}`$ and on using $`w`$ replace $`Y`$ by $`Y\cup(Y+w)`$. While $`z=|Y|<\rho p^d`$, take a basis of available differences and its digit box with each digit in $`0,\ldots,h-1`$, where $`h=\lceil(2z)^{1/d}\rceil\le p`$ for sufficiently small fixed $`\rho`$. There are at least $`2z`$ distinct translations in the box. Since $`\sum_{v\in H}|Y\cap(Y+v)|=z^2`$, some box translation has gain at least $`z/2`$. Gain is subadditive under addition of translations, by the triangle inequality for symmetric differences. One basis difference therefore gains at least $`z/(2d(h-1))\gg_d z^{1-1/d}`$. Use just that exchange. Since the size at most doubles, its $`d`$-th root increases by a positive constant depending only on $`d`$. Thus $`O_d(\rho^{1/d}p+1)`$ exchanges reach the required density. Choose $`\rho`$ small enough that this costs at most $`bp/4`$ endpoints per pool.

Thereafter insist on gain at least $`M z/p`$ while the density is at most $`1/2`$. If always possible, the density grows by a factor at least $`1+M/p`$ per step. After fixing $`\rho`$, choose $`M`$ large enough to exceed density $`1/2`$ within another $`bp/4`$ endpoints per pool for large $`p`$. This proves (3).

**Turning slow growth into an additional coordinate.** Give $`H`$ uniform probability and use normalized Fourier coefficients of $`1_Y`$ on $`H`$. For $`\theta=|Y|/|H|`$, weight the nontrivial characters by their squared coefficients divided by $`\theta(1-\theta)`$. This is a probability distribution by Parseval. From (3) and the triangle inequality,

```math
|Y\mathbin\triangle(Y+jw)|\le 2jM|Y|/p.
```

Applying Parseval to the difference of the indicators gives

```math
\mathbb E_\xi(1-\operatorname{Re}\xi(jw))\le 2jM/p.
```

Write $`\xi(w)=\exp(2\pi i t/p)`$ with $`|t|\le p/2`$. For fixed large $`T`$, put $`J=\lfloor p/T\rfloor`$. If $`|t|>4T`$, the absolute mean of $`\xi(jw)`$ for $`1\le j\le J`$ is bounded by $`p/(2J|t|)\le1/4`$ for large $`p`$, by the geometric sum. Thus

```math
\Pr_\xi(|t|>4T)\le 4M(J+1)/(3p).
```

Average also over the exchange types with equal probability and over uniform choices of distinct available positions within the prescribed classes of each type. Taking $`T`$ sufficiently large, some nontrivial character has exceptional probability at most $`\eta`$ in each type, where $`\eta>0`$ can be fixed arbitrarily small before choosing $`T`$.

Extend the corresponding field row from $`H`$ to $`\ell`$ on $`\mathbb F_p^3`$. By averaging a swap over its first endpoint in each class, there is a center $`b_i'\in\mathbb F_p`$ with $`|\ell x-b_i'|_p\le4T`$ except on at most fraction $`\eta`$ of that unused class. Here $`|\cdot|_p`$ is the absolute signed representative. For each $`2w_i`$ exchange all its individual bounds and its difference bound hold simultaneously on some choice, by the union bound if $`(R+1)\eta<1`$. Consequently

```math
|2b'w_i|_p\le 4T(1+R)
```

also when $`w_i=0`$. Discard all reserved endpoints and all positions outside the individual bounds. The latter loss is at most $`\delta p/12`$ by choosing $`6\eta\le\delta/12`$. The field row

```math
f=2\ell-2(b'U)F
```

has signed representatives bounded by $`4T(3+R)`$ on what remains and is independent of $`F`$ since $`f|_H=2\ell|_H\ne0`$. Refine classes by these bounded integers and adjoin $`f`$ to $`F`$. At $`k=0`$ the products through the zero-dimensional space are zero. This gives only finitely many new column lists at each stage. The induction and the assertion follow.

## 3. Reducing to a bounded planar model

At fixed $`\delta`$, the alternative $`k=3`$ cannot occur infinitely often. Otherwise pass to a fixed marked column list and limits $`N_i/p\to\lambda_i>0`$, of total at least $`L-\delta>4`$. A zero column would have a class of linear size projecting to zero in the original list, impossible since two copies of one mark there sum to zero. Apply [the supported selection theorem](selection.md) to obtain $`0\le s_i<\lambda_i`$, some positive, and an integral $`n`$ supported where $`s_i>0`$ with $`Bn=Bs`$ and even mark. Round by (1) on just this support. For large $`p`$ the counts fit, give a nonempty subset and annihilate the mark and $`F`$ sum. Invertibility of $`F`$ finishes this case.

We now let $`\delta\to0`$ along a subsequence with $`p\to\infty`$, always taking $`p`$ sufficiently large for Section 2 and the preceding exclusion. Write $`g=(L-4)/2`$. The retained mass $`\sum_i N_i/p`$ exceeds $`4+g`$ eventually. When $`k=1`$, the zero column has mass at most three by the plane bound, or at most two if $`\Lambda=2\mathbb Z`$ since then all its marks are even. Hence the interval $`Z_\delta`$ has length at least $`(1-2\delta)(1+g)`$, or $`(1-2\delta)(2+g)`$ respectively. This contradicts (2).

It remains to treat $`k=2`$. On every real line through zero the mass is at most three, and at most two if all marks there vanish. Indeed the reductions modulo $`p`$ of all integer columns on the line are collinear, so their preimage is contained in a plane. The zero column has mass at most one, by the line bound.

**A uniform bound after changing lattice basis.** Write $`Z=Z_0`$ and let $`h`$ be its center. Take two vectors in $`Z-h`$ maximizing absolute determinant and let $`T`$ be the linear map sending them to the standard basis. By convexity, central symmetry and Cramer's rule,

```math
\{x:\|x\|_2\le1/\sqrt2\}\ \subseteq T(Z-h)\ \subseteq [-1,1]^2.
```

Choose $`\sigma>0`$ small enough that $`(1-2\sigma)(m+g)>m`$ for $`m=1,2`$. Take $`\delta<\sigma/2`$. We claim every nonzero vector of $`\Gamma=T\mathbb Z^2`$ has length at least $`\sigma/2`$.

Otherwise let $`u`$ be a shortest vector, primitive in $`\Gamma`$, and let $`\phi:\Gamma\to\mathbb Z`$ be surjective with kernel $`\mathbb Zu`$, extended linearly to the plane. Write $`\phi(T\Lambda)=m\mathbb Z`$, where $`m=1`$ or $`2`$ since $`2\mathbb Z^2\subseteq\Lambda`$. If $`m=2`$ then $`T\Lambda=\phi^{-1}(2\mathbb Z)`$ in $`\Gamma`$ by index, so all columns along $`u`$ have mark zero. Thus the mass off the line is greater than $`m+g`$ in both cases. The interval $`\phi(T Z_\sigma)`$ has length greater than $`m`$, since off-line integral evaluations have magnitude at least one. Pick $`y\in T Z_\sigma`$ with $`\phi(y)\in m\mathbb Z`$. A lift in $`T\Lambda`$ at this level can be adjusted by multiples of $`2u`$ to within $`\|u\|_2`$ of $`y`$. But every point of $`T Z_\sigma`$ has margin at least $`2(\sigma-\delta)/\sqrt2`$ inside $`T Z_\delta`$, by the displayed ball inclusion and concentric scaling. This violates (2).

Complete a shortest vector $`u`$ of $`\Gamma`$ to a lattice basis $`u,v`$, reducing $`v`$ along $`u`$ so its component in that direction has length at most $`\|u\|_2/2`$. Since $`\|v\|_2\ge\|u\|_2`$, the sine of the angle is at least $`\sqrt3/2`$. The map from these Euclidean coordinates to lattice coordinates has operator norm $`O(1/\sigma)`$. Composing it with $`T`$ is a unimodular change in the original integer coordinates, which we also apply to $`F`$ and $`\Lambda`$. In the resulting coordinates the sum of the two widths of $`Z`$ is bounded, that is,

```math
\sum_i (N_i/p)\|a_i\|_1=O(1/\sigma). \tag{4}
```

**Passing to finitely many occupied types.** Pass to a subsequence on which $`\Lambda`$ is constant, possible since $`2\mathbb Z^2\subseteq\Lambda`$. Merge classes with equal $`(a_i,c_i)`$, which preserves their combined interval in (2). Diagonalize the masses $`N_i/p`$ for every fixed type in $`\mathbb Z^2\times C_2`$, taking missing masses to be zero. The limiting masses sum to $`L`$, since (4) bounds the mass beyond radius $`R`$ by $`O(1/(\sigma R))`$. Retain a finite set of positive limiting masses $`\lambda_i`$ of total above four. All the line and zero-column bounds pass to these types.

By the plane bound the chosen columns span the plane. Their open sum

```math
\sum_i(0,\lambda_i)a_i
```

misses $`\Lambda`$. Indeed, given an open representation, assign the other types in each finite-prime list their lower endpoints $`\delta N_i/p`$. Their total contribution is $`O(\delta/\sigma)`$ by (4). Cancel this change by adjusting two independent retained counts, by $`o(1)`$. On all retained types the strictly interior coefficients fit the contracted intervals for large $`p`$, contradicting (2).

If $`\Lambda=\mathbb Z^2`$, the open sum must meet it by [Gao, Geroldinger, Wang and Zeng, v5, Lemma 4.3](https://arxiv.org/pdf/2611.24775v5#page=8). We use the strict covering criterion from that lemma. When the capacity off each proper linear subspace exceeds its codimension, the open sum of integral columns hits every translate of the lattice. Here the mass off every line exceeds one and that off zero exceeds three. We can therefore assume $`\Lambda=\ker\chi`$ for a fixed nonzero character, with $`c_i=\chi(a_i)`$ for every retained type.

## 4. Interior hits and the cone

Let $`K\le1`$ be the total capacity of the zero column. Omit it from the planar geometry. The remaining columns have total above three. A rational line through zero has a primitive step $`e`$ in $`\mathbb Z^2`$, determined up to sign. Call its reach the sum of $`\lambda_i|m_i|`$ over $`a_i=m_i e`$ on that line. Put $`s=1`$ if $`\chi(e)=0`$ and $`s=2`$ otherwise.

The reach is at most $`s`$. Indeed, in the primitive integral quotient by the line the off-line columns have open range of length exceeding one. If $`\chi(e)=0`$ this length even exceeds two, since the mass on the line including zero is at most two. Thus we can choose interior off-line counts at an integral level, requiring an even level when $`\chi(e)=0`$. At that level the lattice points of $`\Lambda`$ are spaced by $`s`$ primitive steps along the line. If the reach were larger, the open interval from the line columns would complete the hit. This contradicts Section 3.

For the cone $`C`$ generated by the nonzero columns, any point of

```math
\sum_i[0,\lambda_i)a_i
```

interior to $`C`$ has a representation with every count interior. Subtract a small positive multiple of the sum of all columns while staying in $`C`$, then represent the remainder in the cone. This gives a representation with all counts positive. Mix it in a small proportion with the original upper-slack representation.

If $`C`$ is the whole plane, this applies to zero. If $`C`$ is pointed, the [supported selection theorem](selection.md) in rank two applied in the lattice generated by these columns gives a site in $`\Lambda`$ with a nonempty half-open representation. It cannot be zero. On a boundary ray every representation would use only that ray, and a nonzero even lattice point would require at least $`s`$ primitive steps, impossible by the reach bound and upper slack. Thus it too would give an interior hit.

The remaining cone is a closed half-plane. Use unimodular coordinates $`(x,y)`$ in which its boundary is $`y=0`$ and the other columns have $`y>0`$. Both signs occur on the boundary. Write the boundary columns as $`(a_i,0)`$ for $`i\in I_+`$ and $`(-b_j,0)`$ for $`j\in I_-`$, with $`a_i,b_j`$ positive integers. Write

```math
U=\sum_{i\in I_+}\lambda_i a_i,\qquad
V=\sum_{j\in I_-}\lambda_j b_j,\qquad D=\max(U,V).
```

Let $`A_+,A_-`$ be the unweighted sums of capacities on these two sides, meaning $`\sum_{i\in I_+}\lambda_i`$ and $`\sum_{j\in I_-}\lambda_j`$. Write $`B`$ for the mass with $`y>0`$. Thus

```math
K+A_++A_-+B>4. \tag{5}
```

**Each of $`U,V`$ is at most one.** For an even horizontal primitive step this follows from the reach bound. Otherwise suppose, reversing $`x`$ if needed, that $`U>1`$.

First every line other than the horizontal has nonzero-column mass at most one. If a line carried more, its columns all point to $`y>0`$ and yield one primitive step there with upper slack, by proportional scaling. Adding zero or one positive horizontal step puts it in $`\Lambda`$, since the horizontal step is odd. This has $`y>0`$ and gives the forbidden interior hit.

Now replace the horizontal columns by $`(1,0),(-1,0)`$ of capacities $`U-1,V`$. The modified total is

```math
B+U-1+V\ge B+A_++A_--1>2.
```

The mass off the horizontal line is $`B>1`$. Off any other line it is greater than one by the preceding paragraph. The strict covering criterion gives an ordinary integral point with interior counts. Add zero or one positive horizontal step to correct its parity. The horizontal counts then lie in $`(0,U)`$ and $`(0,V)`$ and can be distributed proportionally among the original columns of each sign. This is a forbidden open hit, proving $`D\le1`$.

**Bounding the off-line mass.** We claim

```math
B+D\le3. \tag{6}
```

Keep the off-line columns and a single horizontal primitive step of the sign attaining $`D`$, with capacity $`D`$ and mark given by $`\chi`$. These columns span and form a pointed cone. If their total exceeded three, the rank-two [supported selection theorem](selection.md) in their generated lattice would give a nonempty half-open hit in $`\Lambda`$. It must have $`y>0`$, since the horizontal capacity is at most one. Realize its horizontal contribution by proportional scaling on the chosen side in the original sum. As it is interior to the original cone, we again have a forbidden open hit.

## 5. Disjoint packets on the boundary

It remains to use the actual indexed positions in the lists at the primes of Section 3. From (5) and (6),

```math
K+A_++A_--D>1.
```

Since $`A_+,A_-\le D`$ and $`D>0`$,

```math
K+\frac{A_+A_-}{D}\ge K+A_++A_--D>1. \tag{7}
```

Choose slightly smaller positive capacities $`\mu_i<\lambda_i`$ on the boundary and at zero so that (7) still holds on its left with the reduced masses, keeping $`D`$ fixed. At large $`p`$ there are at least $`p\mu_i`$ positions of every such type.

Use $`\lfloor p\mu_i\rfloor`$ singletons of each zero type. For every pair $`i\in I_+,j\in I_-`$ form

```math
\left\lfloor \frac{p\mu_i\mu_j}{D}\right\rfloor
```

packets each containing $`b_j`$ positions of type $`i`$ and $`a_i`$ of type $`j`$. They can all be disjoint. Indeed the total demand for type $`i`$ is at most

```math
\frac{p\mu_i}{D}\sum_{j\in I_-}\mu_j b_j\le p\mu_i V/D\le p\mu_i,
```

and the other sign uses the bound with $`U`$. Every packet has exact integer column sum zero and hence even mark. The original projection sums therefore lie in $`\ker F`$, a one-dimensional field space.

By (7) there are more than $`p`$ packets for large $`p`$, since only finitely many floors are taken. A nonempty subcollection sums to zero in $`\ker F`$ by the indicator bound. Its union contradicts zero-sum-freeness. This completes the upper bound. $`\square`$
