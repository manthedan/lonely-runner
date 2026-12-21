# Recovering the same missing slope at successive primes

[Main results and proof index](README.md)

We prove [Theorem 1](README.md#1-a-bound-for-weighted-triples). A relation among slopes may require other labels in addition to the positions appearing in that relation. The proof below accounts for every label used to form a local list.

## 1. Weighted reduction

Call a family large if its weight is at least $`N^{2-o(1)}`$. Use joint dyadic bands and subsequences to take limits $`[v]=\lim\log_N|v|`$ for polynomially bounded nonzero parameters. Suppose there is a large family with

```math
\mu=[D]\ge\beta-2^{-13},\qquad \alpha=[h],\qquad
\beta=\frac{8+c_7+c_8}{5},
```

where

```math
c_7=\frac{8528094367435635}{3010511040874706},\qquad
c_8=\frac{1019577625654783815}{372499488388604182}.
```

Apply [the general weighted reduction](../height-frontier/frontier.md#1-varying-the-number-of-rows), recalled in [the preceding proof](../tangent-rank/sliding.md#1-weighted-reduction). It requires only $`\mu>5/2`$. At a triple in the remaining family use

```math
G=\gcd(x,y,z),\qquad X=x/G,\quad Y=y/G,\quad Z=z/G,\qquad
(A,B,C)=(a,b,-c),\quad AX+BY=CZ.
```

For each $`x,G`$ the matrix with rows $`y`$ and columns $`z`$ has scaled weights $`g(x,G,y,z)`$ and rational slopes $`R=B/C`$ at its positive entries. Elsewhere put $`g=0`$. A common column has positive entries at all the row positions in question. The row labels can repeat. For a product $`P`$ of distinct auxiliary primes, $`X`$ and the coefficients $`B,C`$ used at a common column are required to be units there. Its projective class modulo $`P`$ means the slopes up to a common unit scalar, with no restriction if $`P=1`$.

The three coefficients have exponent $`\alpha`$. Put

```math
t=1-\alpha,\qquad L=2\alpha+1-\mu,\qquad 0\le2t\le3-\mu.
```

We have discarded the fixed-margin exceptions from the linked reduction. In particular the normalized speeds have pairwise gcds $`N^{o(1)}`$, the [small gcd bounds](../height-cap/main.md#1-reduction-to-a-large-family) hold and we have distinct large prime factors $`p_b,p_c`$ of $`B,C`$ with the cofactor of $`C`$ of minimal exponent. A common scaling by $`N^{\alpha-o(1)}`$ gives $`0\le g\le1`$ with total mass at least $`N^{2+\alpha-o(1)}`$. For fixed $`x,G,z`$,

```math
\sum_{y:\ n\mid B} g(x,G,y,z)\le N^{\alpha+o(1)}/n.
```

The other two prime load estimates of [that reduction](../tangent-rank/sliding.md#1-weighted-reduction) will be used in the comparison.

At a common column the signed product labels

```math
h_i=B_iC_i/\gcd(B_i,C_i)
```

are distinct in meaning from the relation height $`h`$. Their values have total weight at most $`N^{\alpha+o(1)}`$ for each $`x,G,z`$. Each atom has weight at most $`N^{o(1)}`$, since $`|B_i|`$ divides $`|h_i|`$ and has exponent $`\alpha`$. Indeed there are subpower many divisors and the preceding bound applies to each. These are the weights for the [packing lemma](packing.md).

## 2. Parameters

Use the following table, with $`\rho_6=66/23`$, $`\sigma_6=374/127`$ and $`\rho_8=2416/893`$. Thus

```math
\rho_8<\beta-2^{-13}<\beta<c_8<c_7<\rho_6<\sigma_6<3.
```

One prime is chosen per stage. Give the $`j`$th cumulative modulus exponent in the third column the additional margin $`j\zeta`$ for a sufficiently small fixed $`\zeta>0`$. The exponent of each new prime is the increment in these adjusted values, starting at zero. The second column gives the scheduled number of stored residues at those primes. The last column gives the total number of row labels retained for grouping.

| Condition | Residues | Cumulative exponents before margins | $`m`$ |
|---|---|---|---:|
| $`\mu\le c_8\alpha`$ | $`5,4,3`$ | $`c_8\alpha-\mu,\ c_7\alpha-\mu,\ L`$ | 9 |
| $`c_8\alpha<\mu\le c_7\alpha`$ | $`4,3`$ | $`c_7\alpha-\mu,\ L`$ | 9 |
| $`c_7\alpha<\mu\le\rho_6\alpha`$ | $`3`$ | $`L`$ | 8 |
| $`\rho_6\alpha<\mu\le\sigma_6\alpha`$ | $`3`$ | $`L`$ | 7 |
| $`\sigma_6\alpha<\mu`$ | $`3`$ | $`L`$ | 6 |

All increments are positive since $`\mu+L=1+2\alpha>c_7\alpha`$. The final product $`Q`$ has exponent $`U>L`$ arbitrarily close to $`L`$. Let $`S`$ be the sum, over stages, of the number of residues times the corresponding increment. In the first two cases the final prime increment exceeds the preceding one. Indeed before adding margins these increments are $`1-(c_7-2)\alpha\ge3-c_7>0.167`$ and at most $`c_7-\beta+2^{-13}<0.119`$, respectively. This permits the extra residue at a preceding prime in [one recovery case](extra.md#5-recovering-the-same-missing-row).

We will show that

```math
mt+S<1\tag{1}
```

is impossible. We evaluate the costs in the final section.

## 3. Incidences and lists

Start with a sufficiently large fixed number $`M`$ of ordered row positions and one common column, giving each incidence weight

```math
\prod_{j=1}^M g(x,G,y_j,z).
```

Their total is at least $`N^{2+M\alpha-o(1)}`$ by the power mean over at most $`N^{2+o(1)}`$ settings $`x,G,z`$, since $`G\mid x`$. Make the following exclusions before choosing any primes.

* Impose the [short-relation restriction](../nine-rows/tangent.md#1-a-restriction-on-the-row-labels) on each subtuple needed by the [preliminary determinant](prior.md). This restriction costs negligible weight by the indicated argument.
* Remove any incidence whose product labels on a specified number of positions are exceptional in any applicable use of [packing](packing.md). The cases are the [first prime](initial.md#2-three-independent-vectors-on-consecutive-slots), the [preliminary determinant](prior.md#2-an-incidence-with-removed-columns-throughout), the [extra recovery](extra.md#4-the-consecutive-short-support) and the [earlier six-row determinant](../tangent-rank/local.md#5-from-local-dependencies-to-a-common-matrix). Choose the required subtuple sizes in advance. Each applicable test is made on every subtuple of its given size. By Section 1 the cost for a subtuple of size $`K`$ at fixed $`x,G,z`$ is at most $`N^{K\alpha-\eta}`$ for some fixed $`\eta>0`$. Its extensions cost at most $`N^{(M-K)\alpha+o(1)}`$. Thus the total weight lower bound persists.

At each stage form all indicated local lists for each subset of the ordered positions, using the actual projective class on that subset modulo the earlier product $`P`$. A list depends only on the labels of its subset, the anchor data and the earlier modulus and class on the subset. It uses all permitted columns in that class as specified in each local argument.

Assign the available equations and color by the finite patterns specified in those arguments, including success or failure, support patterns and any needed nonzero gradient or minor positions. Prepare all bounded choices of normalized equations from [the recovery lemma](extra.md#1-recovering-by-a-gradient). Choose the new prime, distinct from the earlier ones, by averaging so that a constant proportion of the incidence weight has $`X`$ and all entries $`B,C`$ units there. At the same time require units for all nonzero partial derivative values used in the recovery at this and earlier stages, including normalized equations. Each incidence excludes only boundedly many primes of the prescribed positive exponent since the rational values have polynomial height. Retain these incidences before proceeding.

Use [finite Ramsey](../tangent-rank/sliding.md#3-preparing-the-incidences-and-local-lists) successively to take a sufficiently long homogeneous block for all these finite colorings. The palette bounds and required block lengths can be fixed independently of $`M`$, so choose $`M`$ in advance to suffice. This is done separately at each surviving incidence. The exclusions ensure all required local conclusions on such blocks. Keep $`m`$ positions in the block. Fix their indices and all the patterns at a constant cost by pigeonholing. Forget the other $`M-m`$ labels, counting each projected incidence only once with its $`m`$ factors of $`g`$. This loses at most a factor $`N^{(M-m)\alpha+o(1)}`$ by the extension weight bound. Thus the projected total is at least $`N^{2+m\alpha-o(1)}`$. All subsequent lists are local to these $`m`$ positions.

## 4. Recovering one missing position

The aim is to choose distinct positions $`i,r`$ and give a record with at most $`N^{S+o(1)}`$ values, made without using position $`i`$. Given all $`m`$ row labels, $`x,G`$ and the record, the normalized slope $`R_i/R_r\bmod Q`$ must have boundedly many possible values. All slot choices, including a normalizing pivot for each prime, are made from the fixed patterns.

An active equation means a vanishing homogeneous equation whose partial derivative in each participating position is nonzero at the incidence. With such an equation on $`s`$ positions, any one slope there can be recovered up to a bounded list after normalization by any other one, using $`s-2`$ recorded ratios. Indeed specialization to the unknown argument gives a nonzero polynomial because the derivative is a unit, and the normalized equality persists by homogeneity. List the roots over all possible equations, ignoring identically zero specializations. The same recovery applies to the [normalized equations](extra.md#1-recovering-by-a-gradient) obtained from gradient combinations. When passing through a family of supports connected by single-slot replacements, one can recover the whole union by [sliding](../tangent-rank/sliding.md#4-recording-and-recovering-residues). Each move introduces at most one new argument.

Use the stages in Section 2 as follows.

1. The stage with five residues, when present, uses [the initial argument on nine positions](initial.md). It gives all nine positions for the following stage, or passes eight directly to the last stage by repeating its original rule at the next prime, or repeats that rule for the rest of the construction. In every case any position in the recovered set can be the missing one.
2. For the stage with four residues when used on nine positions, the previous exponent gives $`\mu+[P]>c_8\alpha`$. Use [the nine-position recovery](extra.md). It gives eight positions for the last stage, or an active support of size at most five whose equation can be reused for the last prime.
3. For the final stage on eight positions, $`\mu+[P]>c_7\alpha`$. Thus [the two-omission conclusion](branches.md#4-the-bound-on-orders) supplies an active equation on at most five positions, using a success on seven or eight labels. Its active support has at least two positions, as a nonzero homogeneous equation in one coordinate cannot vanish at a nonzero slope.
4. In the two one-prime cases on seven and six positions, respectively, use the [earlier first-omission argument](../tangent-rank/local.md) for $`k=6`$ above $`\rho_6\alpha`$ and the [ordinary derivative argument](../jet-height/second.md#1-the-statement) for $`k=6`$ above $`\sigma_6\alpha`$, with [active reduction](../jet-height/nested.md#2-preparing-a-list-of-equations). Either way the resulting active support has size at most five.

Choose the missing and reference positions in the last support, or as specified by the initial rule if it is used at every prime. At the four-residue stage choose the missing position in its six-slot support union whenever possible, as in [the final choice](extra.md#5-recovering-the-same-missing-row). If a small last support is disjoint from that union, use a fifth residue at this preceding prime, saving at least one at the last prime. The increment inequality in Section 2 ensures the total record bound still holds.

At each prime all normalized residues recorded use only labels other than the missing one. Each fresh list is applied only to positions whose previous projective classes are recoverable up to bounded choices. For a repeated list we need just the classes from before its first use. Thus each step has boundedly many possibilities given the previous recoveries, all labels and the record. After each step one can change normalization to the chosen final reference since that position is also recovered. The Chinese remainder theorem now gives the required bounded list modulo $`Q`$.

## 5. Comparison

Group by $`x,G`$, the $`m-1`$ labels other than $`y_i`$ and the record. There are at most $`N^{m+S+o(1)}`$ groups. For one group let $`a_z`$ be the product of the $`m-1`$ base entries at column $`z`$, setting it to zero unless those entries are positive, their $`B,C`$ and the anchor $`X`$ are units modulo $`Q`$ and the prescribed record holds. These tests use no missing label.

For each possible missing label $`y_i=y`$ retain one residue of $`R_i/R_r\bmod Q`$ maximizing surviving weight for that label, at constant cost by recovery. Put $`b_{yz}=g(x,G,y,z)`$ on retained incidences and zero elsewhere, and write

```math
A_0=\sum_z a_z,\qquad D_0=\sum_{y,z}a_z b_{yz}.
```

Then

```math
\sum D_0\ge N^{2+m\alpha-o(1)},\qquad
\sum A_0\le N^{2+(m-1)\alpha+o(1)}.
```

The second bound uses the fact that each base incidence gives just one record and the row-weight bound of Section 1. Some group therefore satisfies

```math
D_0\ge N^{2-mt-S-o(1)},\qquad D_0\ge A_0N^{\alpha-o(1)}.
```

Indeed groups violating either threshold have negligible total weight if the losses in the two bounds tend to zero sufficiently slowly.

Under (1), $`D_0`$ exceeds $`N`$ by a fixed power. The [comparison of columns](../tangent-rank/sliding.md#5-comparing-rows-and-columns) now applies. In brief, Cauchy gives $`\sum_y(\sum_z a_z b_{yz})^2\ge D_0^2/N`$. Pairs repeating both large prime labels on the missing row cost at most $`D_0N^{o(1)}`$. For the remaining column pairs $`z,z'`$ the chosen normalized residue of the missing row forces

```math
\frac{R(y,z)}{R(y,z')}\equiv\frac{R(y_r,z)}{R(y_r,z')}\pmod Q.
```

Thus the same ratio estimate, valid for $`\mu>5/2`$ and $`U>L`$, gives $`D_0^2/(2N)\le A_0^2 N^{v+o(1)}`$ for some $`v<2\alpha-1`$. This contradicts the second lower bound on $`D_0`$. Hence (1) is impossible.

## 6. The coefficient exponent

Taking $`\zeta`$ down to zero, the resulting limiting value of $`mt+S`$ must be at least one. In the last four rows of the table its values satisfy, respectively,

```math
\begin{aligned}
  9t+3L+c_7\alpha-\mu
  &=9+c_7-4\mu+(3-c_7)t\\
  &\le3(3-\mu)+3(1-\mu/c_7)<0.985,\\
  8t+3L&\le3(3-\mu)+2(1-\mu/\rho_6)<0.967,\\
  7t+3L&\le3(3-\mu)+(1-\mu/\sigma_6)<0.937,\\
  6t+3L&=3(3-\mu)<0.859.
\end{aligned}
```

The upper bounds hold at $`\mu=\beta-2^{-13}`$ and decrease with $`\mu`$. Thus only the first row is possible. It gives

```math
\begin{aligned}
  1&\le9t+3L+(c_7+c_8)\alpha-2\mu\\
  &=1+5(\beta-\mu)-(c_7+c_8-3)t.
\end{aligned}
```

Consequently $`\mu\le\beta`$ and

```math
\boxed{\displaystyle
  1-\alpha\le\frac{5(\beta-\mu)}{c_7+c_8-3}\le1.946(\beta-\mu).}
```

Finally if there were no power saving above $`\beta+\xi`$ for some fixed $`\xi>0`$, a subsequence would have weight at least $`N^{2-o(1)}`$ there. Taking joint dyadic bands would give a large family with $`\mu\ge\beta+\xi`$, which has just been excluded. This proves Theorem 1.
