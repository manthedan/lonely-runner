# A weighted matrix obstruction for short rational paths

[Main results and proof index](README.md)

This extends the determinant step of [the cubic comparison](strict.md). It is the main input to [the sharper cutoff](shorter.md). Here the fraction of occupied entries may decrease like a negative power of $`N`$. The main point is to handle two entries in one row that share large factors, by first controlling the distribution of their denominators and then comparing through a reference column.

## 1. Statement

Write $`[z]=\log_N|z|`$ and read exponents with uniform $`o(1)`$ errors unless specified. Suppose $`Z=N^{o(1)}\to\infty`$, with $`\log N`$ and the divisor counts of integers of every fixed polynomial size bounded by $`Z^{o(1)}`$. Throughout this proof the exponents $`r,s,p,q,t,m`$ are fixed limiting values. Let $`r,s>0`$, $`p,q,t\ge0`$ and $`m>0`$.

Suppose a nonnegative matrix has at most $`N Z^{1+o(1)}/J_1`$ rows and $`N Z^{1+o(1)}/J_2`$ columns, $`[J_1]=1-r`$, $`[J_2]=1-s`$. Write $`w_{ij}`$ for an entry. Assume

* total mass at least $`N Z^{-5}`$, row sums at most $`2J_1`$, column sums at most $`2J_2`$ and $`[w_{ij}]\le 1-r-s+t+o(1)`$ on positive entries,
* on each positive entry a reduced rational $`a_{ij}/b_{ij}`$, with $`[a_{ij}]=p+o(1)`$, $`[b_{ij}]=q+o(1)`$, $`b_{ij}>0`$,
* for each column $`j`$ and any positive integer $`d`$, the sum over entries with $`d\mid a_{ij}`$ is at most $`J_2 N^{o(1)}/d`$,
* for every fixed $`\epsilon>0`$, at each row or column and every nonzero integer $`D`$ of fixed polynomial size, the mass with $`(D,a_{ij}b_{ij})\ge N^\epsilon`$ is at most $`J_v Z^{-90}`$, $`v=1`$ for rows and $`v=2`$ for columns.

The matrix is a disjoint union of blocks on disjoint sets of rows and columns. On each block give a positive integer modulus $`M`$ of polynomial size, a real $`L\ge 1`$ of polynomial size and a positive integer $`T_v`$ at each row and column, a unit modulo $`M`$. We require $`ML\ge N^{m-o(1)}`$. In each block either $`L=1`$ or $`L`$ tends uniformly to infinity. On each positive entry require

```math
a_{ij} T_i\equiv b_{ij} T_j\bmod M,\qquad
(a_{ij}/b_{ij})T_i/T_j=1+O(1/L)\quad(L>1). \tag{1}
```

Thus all $`a_{ij},b_{ij}`$ are units modulo $`M`$. A prescribed value of

```math
(T_v\bmod M,\ \lfloor L\log T_v\rfloor)
```

in a block permits at most $`N^{o(1)}`$ row or column choices, omitting the real coordinate if $`L=1`$.

**Obstruction.** Such matrices cannot exist if, for some integer $`K\ge3`$ and number $`u>0`$,

```math
\begin{aligned}
  m&>\rho_K(p+q)/2,\\
  u&>2(p+q)-m-r+2t,\\
  s&>(K+1)t+(K-2)u,\\
  r&>2t,\qquad q-r+4t+(2p+q-m)_+<m/3.
\end{aligned} \tag{2}
```

Here $`\rho_K`$ is the [central monomial threshold](../height-cap/determinant.md#3-the-exponents-for-six-seven-and-eight-rows).

## 2. Controlling denominator loads

Put

```math
l=r-2t-(2p+q-m)_+.
```

For any fixed $`\epsilon>0`$ we may delete at most $`N Z^{-6}`$ mass to ensure at every column $`j`$ and each positive integer $`b`$,

```math
\sum_{i:b_{ij}=b} w_{ij}\le J_2 N^{-l+\epsilon}. \tag{3}
```

Suppose the entries violating this bound by their original loads carry more mass. Their column and denominator pairs then have at most $`N^{s+l-\epsilon+o(1)}`$ possibilities, since total mass is at most $`N^{1+o(1)}`$.

On those entries form loads for each row and numerator pair and bin them dyadically. Discard loads below $`J_1 N^{-2-s-p}`$ at negligible cost by the number of labels and numerators. Keep all entries of one band of loads $`J_1 N^{-\lambda+o(1)}`$ with total mass at least $`N Z^{-6-o(1)}`$, passing to a subsequence. Each participating row and numerator pair thus has at least $`N^{s-t-\lambda-o(1)}`$ incident columns by the entry bound.

For an entry write its product data as

```math
\left(\text{block},\ a_{ij}T_i\bmod M,\
  \left\lfloor L\log |a_{ij}T_i|\right\rfloor\right)
```

with the same convention for $`L=1`$. The column and denominator pair determines these data up to bounded ambiguity by (1). Because each product datum achieved has the preceding lower bound on incident columns, the number of product data is at most

```math
N^{t+\lambda+l-\epsilon+o(1)}. \tag{4}
```

Take two entries of the band in the same row, writing $`a_1/b_1,a_2/b_2`$ for their slopes and $`j_1,j_2`$ for their columns. Their total weight, using products, is at least $`N J_1 Z^{-13-o(1)}`$ by Cauchy. We can require $`(a_1,a_2)\le N^{o(1)}`$ at negligible relative cost by the last local condition in §1 and a slow diagonal. Fix the first product data and $`j_2`$. Then

```math
\frac{a_1 b_2}{a_2}
```

has prescribed unit residue modulo $`M`$, and lies in an interval of length $`N^{q+o(1)}/L`$ by (1) and the first real datum, or by size when $`L=1`$. Two distinct such fractions differ by at least $`M N^{-2p-o(1)}`$, so there are at most $`N^{(2p+q-m)_++o(1)}`$ possibilities. Each specifies $`a_1,b_2,a_2`$ up to $`N^{o(1)}`$ choices, since the canceled gcd is at most $`(a_1,a_2)`$ and the remaining numerator can be factored in only subpower many ways. The first datum now gives the row up to $`N^{o(1)}`$ choices. Indeed $`a_1`$ is a unit modulo $`M`$ and subtracting $`L\log|a_1|`$ from the real datum leaves at most two possible integer parts when the real coordinate is in use.

The first entry with this numerator costs at most $`J_1 N^{-\lambda+o(1)}`$ in total and the second at most $`N^{1-r-s+t+o(1)}`$. Multiplying by (4), the $`N^{s+o(1)}`$ choices for $`j_2`$ and the fraction count gives at most $`N J_1 N^{-\epsilon+o(1)}`$, a contradiction. This proves (3).

## 3. A family of columns with one extra residue

Multiply the retained weights by $`C=N^{-1+r+s-t+o(1)}`$, chosen so that every resulting weight $`f_{ij}`$ is at most one. Drop columns of original remaining mass below $`J_2 Z^{-7}`$, losing at most $`N Z^{-6+o(1)}`$. By dyadic selection retain columns of common degree between $`D_0`$ and $`2D_0`$ in $`f`$, with

```math
D_0\ge CJ_2 Z^{-8},\quad D_0=N^{r-t+o(1)},\qquad
\#\{\text{columns}\}=N^{s+o(1)}. \tag{5}
```

Here $`D_0`$ denotes the bottom of the chosen band. In particular, at every such column and every fixed polynomial bound on $`D`$, excluding any gcd $`\ge N^\epsilon`$ as in §1 costs at most $`D_0 Z^{-82}`$.

For any $`K`$ distinct rows with a common column, the rational slope vectors $`(a_{ij}/b_{ij})_i`$ on their common positive columns lie on a nonzero homogeneous form of bounded degree and polynomial height. Here are details of the mixed determinant. Use the monomials of the [rectangle lemma](../height-cap/determinant.md#1-setup) on $`K`$ variables and box degree $`d`$ even, central total $`Kd/2`$, with $`n`$ monomials and minimum order sum $`w`$ as there. Take $`d`$ large but fixed so that

```math
mw>Kdn(p+q)/2.
```

For each choice of $`n`$ common columns the determinant after clearing by $`\prod_i b_{ij}^d`$ in each column is integral. Remove also the projective factors $`(a_{1j}/b_{1j})^{Kd/2}`$ (numbering these rows from one). The resulting evaluations in the $`K-1`$ projective coordinates have common residues modulo $`M`$ across all columns by (1), and the removed factors are units there. Expanding by the binomial theorem at any integral representatives of those residues, a term of degree $`h`$ contributes a factor $`M^h`$. The coefficient vector is the vector of binomial products of [the order bound](../height-cap/determinant.md#2-orders-in-an-integer-determinant), with the first binomial index zero, after common row scaling by units and scaling of the individual summands. For modulus one take all the integral representatives equal to one. Thus nonzero multilinear terms need order sum at least $`w`$. This proves divisibility by $`M^w`$. For $`L>1`$ all projective coordinates have sizes $`N^{o(1)}`$ and lie within $`N^{o(1)}/L`$ of a common point by (1). Expanding around the coordinates of one column gives the same lower bound on order sum. Restoring the removed factors gives absolute value at most $`N^{Kdn(p+q)/2+o(1)}/L^w`$, valid also for $`L=1`$. Hence the determinant vanishes. As usual take maximal minors for a homogeneous relation, also when there are fewer than $`n`$ columns.

Use incidences of ordered $`K`$-tuples of distinct rows and one common column, weighted by the product of the $`K`$ entries $`f_{ij}`$. Their total weight is at least $`c N_{\mathrm{col}}D_0^K`$ for an absolute constant $`c>0`$ and current column count $`N_{\mathrm{col}}`$, since $`D_0\to\infty`$ and entries are bounded by one. As in [the mixed determinant proof](strict.md#4-one-auxiliary-prime-via-a-mixed-determinant), choose on each incidence a derivative of its form vanishing there and a pivot row at which the next partial is nonzero. Take a least-order derivative nonzero there and lower its order by one in any coordinate used by that derivative. This includes the form itself as a possible vanishing derivative. Take one prime $`P\asymp N^u`$ such that on at least half the weight all slopes and that nonzero partial are units modulo $`P`$, and $`P\nmid M`$ on the corresponding blocks. Such a prime exists by averaging since the rational heights and moduli are polynomial and the number of primes in this range tends to infinity. Keep one pivot position with a fixed positive share.

Group the surviving incidences by the other $`K-1`$ row labels and their $`K-2`$ projective slope residues modulo $`P`$, normalized by the first of these rows. At each group and pivot row label the normalized pivot residue can take only boundedly many values. Indeed all $`K`$ labels are now fixed, so try all derivatives of the fixed form and use the nonzero partial modulo $`P`$ to exclude an identically zero specialization. Retain one such residue with greatest weight for each group and pivot label.

For each such group define $`c_j`$ as the product of its $`K-1`$ reference weights in column $`j`$ if it contributes, and zero otherwise. Put $`F_{ij}=f_{ij}`$ for retained pivot incidences and zero elsewhere. Each group has total weight $`\sum_{ij} c_j F_{ij}`$. The sum of $`\sum_j c_j`$ across groups is at most $`N_{\mathrm{col}}(2D_0)^{K-1}`$ because the reference labels and column determine the group. Discarding groups where the weighted average pivot degree is below a sufficiently small fixed multiple of $`D_0`$ thus loses at most half the weight. There are at most $`N^{(K-1)r+(K-2)u+o(1)}`$ groups, so in a remaining group, after dropping columns of pivot degree below a still smaller fixed multiple of $`D_0`$, we have

```math
A=\sum_j c_j\ge N^{s-(K-1)t-(K-2)u-o(1)},\qquad
\sum_i F_{ij}\gg D_0\quad(c_j>0). \tag{6}
```

All its columns are in one block. For each pair of them, over all common retained pivot rows the quotient of their two slopes has a prescribed residue modulo $`P`$, the ratio of the slopes in the first reference row.

## 4. Short quotients

Choose $`\theta`$ strictly between $`\max(0,q-l+2t)`$ and $`m/3`$, then $`\epsilon`$ sufficiently small for (3). Call a quotient short if its absolute reduced numerator and denominator are at most $`N^\theta`$. For each pair of columns in (6), the sum of $`F_{ij} F_{ij'}`$ over common rows with quotient **not** short is at most

```math
N^{r-2t-\omega} \tag{7}
```

for some fixed $`\omega>0`$.

To prove this, write $`a/b,a'/b'`$ for the two slopes at such a row and decompose as in [the cubic comparison](strict.md#5-the-contradiction),

```math
g_1=(a,a'),\quad g_2=(b,b'),\qquad
a=g_1 a_0,\quad a'=g_1 a'_0,\quad b=g_2 b_0,\quad b'=g_2 b'_0.
```

Use dyadic bands with exponents $`w_1,w_2`$ for the two gcds, and put $`w=w_1+w_2`$. The reduced quotient $`a_0 b'_0/(a'_0 b_0)`$ has numerator and denominator exponents $`p+q-w+o(1)`$. It has prescribed residue modulo $`MP`$ by (1) and §3 and lies in an interval of length $`N^{o(1)}/L`$ by (1) or size. Spacing gives at most

```math
N^{o(1)}(1+N^{2(p+q-w)-m-u})
```

possibilities. Each quotient gives subpower choices for the four subscripted integers. The choices for $`g_1,g_2`$ and then the row by (1) cost at most $`N^{w+o(1)}`$. Since weights are at most one, the contribution using the second term of the spacing bound is below $`N^{r-2t}`$ by a fixed power by (2).

For the first term use a sharper estimate for the weight at a fixed quotient. The first numerator is divisible by $`|a_0|`$, and the first denominator has at most $`N^{w_2+o(1)}`$ possibilities. The column divisor bound and (3) give the two upper bounds

```math
N^{r-t-(p-w_1)+o(1)},\qquad
N^{r-t-l+\epsilon+w_2+o(1)}
```

respectively for the sum of products, using $`F_{ij'}\le1`$. If neither saves a fixed power against $`N^{r-2t}`$ then $`p-w_1\le t+o(1)`$ and $`w_2\ge l-t-\epsilon-o(1)`$, hence

```math
p+q-w\le q-l+2t+\epsilon+o(1)<\theta.
```

Equivalently the strict slack in this last inequality gives a uniform power saving for every nonshort band. This proves (7).

## 5. Comparing through one column

For any subfamily of the columns of (6), with total reference weight $`B>0`$, Cauchy on the rows gives

```math
\sum_i\left(\sum_j c_j F_{ij}\right)^2
  \ge B^2 N^{r-2t-o(1)}. \tag{8}
```

This still holds after dropping $`o(D_0)`$ pivot weight from each column. By (7) we may count only short quotients in the expansion at constant-factor cost.

Apply this first to the full family. Any pair of columns has common weight at most $`2D_0`$. Thus some reference column $`j_0`$ admits a family of partners of total reference weight

```math
B\ge A N^{-t-o(1)}
```

each with at least one short quotient relative to $`j_0`$. For each such $`j`$ fix one witness

```math
R_j=P_j/Q_j,\qquad
H(R_j)=\max(|P_j|,Q_j)\le N^\theta
```

in lowest terms, using the slope in column $`j`$ divided by that in $`j_0`$. Its residue modulo $`M`$ is $`T_j/T_{j_0}`$, and for $`L>1`$ its real value is $`(T_j/T_{j_0})(1+O(1/L))`$. Therefore a specified $`R_j`$ permits $`N^{o(1)}`$ choices of $`j`$ by the key condition in §1.

For each partner drop pivot entries with $`(P_j Q_j,a_{ij}b_{ij})\ge N^\gamma`$, where $`\gamma>0`$ is fixed and sufficiently small. This costs $`o(D_0)`$ in each column by (5). Apply (8) to these partners. Any short quotient now counted at $`(i,j,j')`$ equals $`R_j/R_{j'}`$ exactly. Indeed both expressions agree modulo $`M`$ and, when $`L>1`$, up to relative error $`O(1/L)`$ over the reals. The integer cross difference is thus divisible by $`M`$ and at most $`O(N^{3\theta}/L)`$, including the case $`L=1`$. It must vanish by $`3\theta<m`$.

For fixed $`i,j`$ we know the rational

```math
V=\frac{a_{ij}/b_{ij}}{R_j}
  =\frac{a_{ij'}/b_{ij'}}{R_{j'}}.
```

When the right side is reduced, at most $`N^\gamma`$ of $`|P_{j'}|`$ is canceled and at most $`N^\gamma`$ of $`Q_{j'}`$ is canceled. The remaining parts divide the denominator and numerator of $`V`$ respectively. Ordinary divisor bounds give at most $`N^{2\gamma+o(1)}`$ choices for $`R_{j'}`$ and hence as many for $`j'`$. Since all individual weights are at most one, the restricted sum in (8) is at most

```math
2D_0 B N^{2\gamma+o(1)}.
```

This contradicts (8) by (5), (6) and $`s>(K+1)t+(K-2)u`$, on taking $`2\gamma`$ smaller than this last slack. The obstruction follows.

## 6. Saving one residue at a second prime

For $`K=7`$ the obstruction also holds if we replace the third inequality of (2) by

```math
s>8t+4u+\big(\rho_6(p+q)/2-m\big)_+. \tag{9}
```

Indeed if $`u\le(\rho_6(p+q)/2-m)_+`$ this follows from (2). Otherwise choose $`u_1\in(0,u)`$ strictly above $`(\rho_6(p+q)/2-m)_+`$ so close to it that $`s>8t+4u+u_1`$. Write $`u_2=u-u_1`$.

Repeat §3 through the choice of the pivot position, taking $`P=P_1\asymp N^{u_1}`$. For six reference rows and prescribed projective slope residues on them modulo $`P_1`$, the six slope coordinates on these columns already satisfy a homogeneous form of bounded degree and polynomial height. Indeed the determinant proof in §3 now has $`K=6`$ and $`m+u_1>\rho_6(p+q)/2`$, since the common projective residues give divisibility also by $`P_1^w`$. Use columns with all these slopes units modulo $`P_1`$ and $`P_1\nmid M`$. The six-row form is independent of the pivot label.

On each retained incidence choose a vanishing derivative of this new form with a nonzero partial in one of these six positions, the secondary pivot. Keep one secondary pivot position with a positive fraction of the weight. Average again to take a prime $`P_2\asymp N^{u_2}`$ different from $`P_1`$, prime to $`M`$ and such that all slopes and **both** nonzero partials are units modulo $`P_2`$ on a positive fraction of this weight.

Group by the six reference labels and the following residues, normalized at a fixed one of the five reference positions other than the secondary pivot.

* Modulo $`P_1`$ record the five other reference residues.
* Modulo $`P_2`$ record the four other reference residues outside the secondary pivot.

At a group, the missing secondary pivot residue modulo $`P_2`$ has boundedly many choices by the six-row form, trying all derivatives with the requisite nonzero partial. Thus for each original pivot label both of its normalized residues have boundedly many joint choices by the seven-row form and the two unit partial tests. Retain a most massive pair of residues per group and pivot label. This gives exactly the grouping conclusion of §3 with $`P_1P_2`$ replacing $`P`$. There are at most $`N^{6r+5u_1+4u_2+o(1)}`$ groups and the sum of reference weights is bounded as before since a column with its six reference labels determines the recorded residues. Therefore (6) holds with $`(K-2)u`$ replaced by $`4u+u_1`$. The rest of the proof uses only the modulus size and the inequality $`s>8t+4u+u_1`$, proving (9).
