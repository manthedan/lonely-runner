# The upper bound for weighted triples

[Main results and proof index](README.md)

We prove that for every fixed $`\epsilon>0`$ the weight of the triples with $`\mu>\beta_*+\epsilon`$ is at most $`N^{2-\eta}`$ for some $`\eta>0`$ along any sequence satisfying [the stated hypotheses](README.md). Here

```math
\beta_*=\frac{11366405}{4097082}=2.7742683695\ldots.
```

## 1. Reduction to a large family

Use the [one-prime theorem](../high-primes/main.md) and the [coefficient estimates](../prime-cells/README.md). Suppose the bound fails. Since the divisor estimate with divisor one bounds total weight by $`N^{2+o(1)}`$, we can pass to a subsequence with weight $`N^{2-o(1)}`$ above this cutoff. Call such weight large. Use $`[u]`$ for a limiting exponent $`\lim\log_N|u|`$ on a further subsequence and large restriction. For finitely many polynomially bounded nonzero integer parameters this is achieved by choosing joint dyadic bands first. All exponent estimates within the bands are uniform.

We use fixed-margin forms of the earlier proofs. A violation by a fixed exponent margin on a large family is excluded by [the one-prime proof through Section 8](../high-primes/main.md) and by the [coefficient proof, especially Section 1](../prime-cells/cells.md). Thus for each fixed margin, even on a subsequence the weight of violations cannot be large. Equivalently it is below $`N^2`$ by a fixed power for sufficiently large $`N`$. Taking the margin to zero sufficiently slowly retains a large family. This distinction matters because a deletion of $`o(N^2)`$ weight on its own could lose the entire family.

For the relation $`ax+by+cz=0`$ put

```math
G=(x,y,z),\quad X=x/G,\quad Y=y/G,\quad Z=z/G,\quad
A=a,\quad B=b,\quad C=-c,\qquad AX+BY=CZ.
```

Parentheses in a gcd context denote greatest common divisors. Retain the [initial gcd deletions](../high-primes/main.md#2-restrictions-and-two-counting-rules). Thus $`(a,yz),(b,xz),(c,xy),(a,b),(a,c),(b,c)`$ are each $`N^{o(1)}`$. The normalized speeds have pairwise gcds $`N^{o(1)}`$ by hypothesis. Use uniform bands for all three speeds, the gcd, the coefficients and the factors below. At the limit we have

```math
\mu=[\max(X,Y,Z)]>\beta_*,\qquad \alpha=[A]=[B]=[C]\le1.
```

At least two of $`X,Y,Z`$ have exponent $`\mu`$. The one-prime theorem gives $`|i|=p_i s_i`$, $`i=a,b,c`$, with distinct primes $`p_i`$ of exponents $`\pi_i>1/2`$. Their cofactor exponents $`\gamma_i=[s_i]`$ satisfy

```math
0\le\gamma_i\le L=2\alpha+1-\mu,\qquad
t=1-\alpha,\qquad 0\le2t\le3-\mu<1/4. \tag{1}
```

Permute the roles once so $`\gamma_c`$ is smallest. Multiply every weight by a common $`N^{\alpha-o(1)}`$ factor chosen so that $`g(x,G,y,z)`$, the scaled weight, is at most one. Extend $`g`$ by zero off the family. There is just one relation and one weight on each triple.

On a further large family the following estimates hold, with $`R_c\ge\mu-2`$.

```math
\begin{aligned}
  \sum g &\ge N^{2+\alpha-o(1)},\\
  \sum_{y:\ n\mid B}g(x,G,y,z)&\le N^{\alpha+o(1)}/n
  &&(x,G,z,n\text{ fixed}),\\
  \sum_{y:\ p_c=p}g(x,G,y,z)&\le N^{\alpha-R_c+\gamma_c+o(1)}
  &&(x,G,z,p\text{ fixed}),\\
  \sum_{z:\ p_b=q,\ p_c=p}g(x,G,y,z)&\le N^{o(1)}
  &&(x,G,y,p,q\text{ fixed}).
\end{aligned}\tag{2}
```

The second is the opposite divisor bound and the third is [the load estimate](../prime-cells/cells.md). For the last, if $`\gamma_c=0`$ use the opposite bound at $`x,y`$ with divisor $`p`$ of exponent $`\alpha`$. If $`\gamma_c>0`$, [cofactor prediction](../prime-cells/iteration.md) gives a further large family with only $`N^{o(1)}`$ choices of $`s_a,s_b`$ at $`x,y,p`$. Given $`q`$ this leaves subpower many choices for $`B`$. Now $`p\nmid X s_a`$, by the gcd bounds and $`\gamma_a<1/2`$. Thus $`A/s_a`$ belongs to one residue class modulo $`p`$ for each choice of $`B,s_a`$. Its magnitude exponent is $`\alpha-\gamma_a\le\alpha-\gamma_c=[p]`$, leaving only $`N^{o(1)}`$ choices for $`A`$. Each nonzero $`AX+BY`$ has just $`N^{o(1)}`$ positive divisors for $`Z`$, proving (2).

## 2. Rectangles of triples

For each $`x,G`$ make a matrix indexed by rows $`y`$ and columns $`z`$ with entries $`g(x,G,y,z)`$. At a positive entry record also the slope $`R=B/C`$ of that triple. For a choice of $`k`$ rows, repetition allowed, a **common column** has all $`k`$ entries positive. Its projective class modulo $`Q`$, when $`B,C`$ are units at all these entries, is

```math
(R_2/R_1,\ldots,R_k/R_1)\pmod Q.
```

Here $`R_i`$ is the slope on row $`i`$ of the chosen tuple.

Put $`k=8`$. Our [choice of three exponents](classes.md) gives a modulus $`Q`$ formed from distinct primes $`\ell_1,\ell_2,\ell_3`$, with

```math
U=[Q],\qquad L<U<1/4.
```

The exponents are fixed first, and we choose the primes themselves below. Whenever $`(X,Q)=1`$, the number of projective classes modulo $`Q`$ on **any seven fixed rows** among their common columns with unit entries $`B,C`$ is at most $`N^{S+o(1)}`$, where $`8t+S<1`$. We will show that at a substantial fraction of the incidences of eight rows and a common column, seven such rows determine the last normalized residue up to a bounded number of choices, given all eight row labels.

### Recovering the eighth slope

For each $`x,G`$ and ordered eight rows choose once and for all a nonzero integer homogeneous equation $`F`$ on all common columns from the [determinant lemma](determinant.md) with $`k=8`$ and $`P=1`$, since $`\mu>\beta_*>\rho_8\alpha`$. Its degree is bounded and its coefficients are polynomially bounded in $`N`$, by the maximal-minor estimate. At every actual column with all eight edges present, choose over the rationals a partial derivative of $`F`$ of minimal order with nonzero value there. Undo its last differentiation, say in position $`i`$. Then $`J`$, the resulting derivative, satisfies $`J=0`$ and $`\partial_i J\ne0`$ at the column. The latter value is a nonzero rational of polynomial height, since there are a bounded number of slopes of polynomial height.

The incidence weights $`\prod_{i=1}^8 g(x,G,y_i,z)`$ sum to at least $`N^{2+8\alpha-o(1)}`$ by the power mean over the at most $`N^{2+o(1)}`$ settings $`x,G,z`$ in (2), since $`G\mid x`$ has subpower many choices given $`x`$. Choose the primes so that a constant fraction of this weight survives with $`X`$, all coefficients $`B,C`$ and the chosen nonzero derivative values units at the three primes. This is possible by averaging, since each incidence excludes only boundedly many primes in each prime range. Requiring the primes to differ also costs negligibly. Keep a common position $`i`$ on at least an eighth of the remaining weight, moving it to the last row $`y`$ with one fixed permutation of the row slots.

At fixed $`x,G`$ and eight rows there are only boundedly many choices of $`J`$, since the degree is bounded. Divide the slopes by the first one. Both the vanishing of $`J`$ and the nonvanishing of its last partial derivative persist by homogeneity, over the rationals and at each chosen prime. Once the first seven normalized slopes are fixed modulo $`Q`$, $`J`$ at each prime becomes a nonzero polynomial in the last normalized slope because it has nonzero derivative at the value used. To form a list independently of the column, run over the bounded set of possible derivatives, omitting identically zero specializations at each prime. This gives boundedly many roots. The Chinese remainder theorem therefore leaves a bounded list of possible values of $`R(y,z)/R(y_1,z)`$ modulo $`Q`$.

### A group with many columns and rows

Group incidences by $`x,G,y_1,\ldots,y_7`$ and the projective class of the first seven slopes modulo $`Q`$. There are at most $`N^{8+S+o(1)}`$ groups by [the class bound](classes.md). Within one group put

```math
a_z=\prod_{i=1}^7g(x,G,y_i,z),\qquad A_0=\sum_z a_z,
```

with $`a_z=0`$ outside its specified unit class. In particular $`a_z\le1`$. For each $`y`$ retain one value of $`R(y,z)/R(y_1,z)\bmod Q`$ from the bounded list, maximizing surviving incidence weight for this $`y`$ in the group. Write $`b_{yz}=g(x,G,y,z)`$ at the surviving incidences and zero otherwise, and put

```math
D_y=\sum_z a_z b_{yz},\qquad D_0=\sum_y D_y.
```

The choice costs only a constant factor. Over all groups we have

```math
\sum D_0\ge N^{2+8\alpha-o(1)},\qquad
\sum A_0\le N^{2+7\alpha+o(1)}.
```

For the latter, every admissible base column occurs in just one class for its seven rows, so the sum is at most $`\sum_{x,G,z}(\sum_y g(x,G,y,z))^7`$, and (2) with $`n=1`$ applies.

Thus some group satisfies **both**

```math
D_0\ge N^{2-8t-S-o(1)},\qquad D_0\ge A_0 N^{\alpha-o(1)}. \tag{3}
```

Indeed summing the first threshold over the number of groups and the second over their $`A_0`$ gives negligible total compared with $`\sum D_0`$ if the exponent losses tend to zero sufficiently slowly. The first bound exceeds $`N`$ by a fixed power.

## 3. Looking from the columns

Fix $`x,G,z,z'`$ with $`(X,Q)=1`$ and keep the eligible rows $`y`$ where both entries are positive with $`B,C`$ units modulo $`Q`$ and the two prime labels do not both repeat. Assign to each such row

```math
h_y=g(x,G,y,z)g(x,G,y,z'),\qquad
\sigma_y=\frac{R(y,z)}{R(y,z')}=\frac{BC'}{CB'}.
```

We claim that for every residue $`c_0`$,

```math
m_{c_0}=\sum_{y:\ \sigma_y\equiv c_0\bmod Q} h_y
  \le N^{2\alpha-1+L-U+o(1)}. \tag{4}
```

First, in any one residue class, reduced fractions for $`\sigma_y`$ of height at most $`N^{v+o(1)}`$ can take at most

```math
N^{o(1)}(1+N^{2v-\mu-U}) \tag{5}
```

distinct values. In fact $`BC'Z'-CB'Z`$ is divisible by $`X`$ using the two equations. Reducing the ratio loses at most subpower factors of the modulus by the gcd bounds with $`X`$. Thus the cross determinant of any two candidate fractions is divisible by $`X`$ up to subpowers, since $`(Z',X)=N^{o(1)}`$. It is also divisible by $`Q`$, which is coprime to $`X`$. Distinct ratios therefore have spacing at least $`X N^{U-2v-o(1)}`$.
The range has length at most $`N^{o(1)}X/N^\mu`$. This follows by size alone if $`[X]=\mu`$. Otherwise $`Y,Z,Z'`$ have exponent $`\mu`$, so $`R(y,z)`$ equals $`Z/Y`$ with relative error at most $`N^{o(1)}X/N^\mu`$, and likewise at $`z'`$. This proves (5). In particular, if $`2v<\mu`$, even without the residue constraint there is only one possible ratio by the same spacing argument.

Suppose first $`p_b\ne p_b'`$. Split into dyadic bands with $`e=(B,B')=N^{E+o(1)}`$. Then $`E\le\gamma_b`$ since neither large prime divides a cofactor. The ratio has height at most $`N^{2\alpha-E+o(1)}`$ by canceling $`e`$. For each fixed reduced ratio, $`|B|/e`$ divides the numerator up to a subpower factor. Indeed it is coprime to $`B'/e`$ and has subpower gcd with $`C`$. Thus $`|B|/e`$ has only $`N^{o(1)}`$ possible values by the divisor bound. Using each such value as $`n`$ in (2) and $`h_y\le g(x,G,y,z)`$, we obtain weight at most $`N^{E+o(1)}`$ per ratio. By (5) each residue in this band has weight at most

```math
N^{o(1)}\big(N^E+N^{4\alpha-\mu-U-E}\big).
```

If $`p_b=p_b'`$ then $`p_c\ne p_c'`$. Canceling $`p_b`$ gives height exponent at most $`\alpha+\gamma_b`$, with $`2\alpha+2\gamma_b<\mu`$ by (1). There is therefore only one ratio. Its reduced denominator is divisible by $`p_c`$ because that prime divides $`C`$ and divides neither $`B`$ nor $`C'`$. Thus $`p_c`$ belongs to a bounded list, and the third bound in (2) gives total weight at most $`N^{\alpha-R_c+\gamma_c+o(1)}`$.

Both cases prove (4). Indeed $`4\alpha-\mu-U=2\alpha-1+L-U`$. This is greater than $`2\alpha-1-1/4>1/2`$ by (1), whereas $`\gamma_b`$ and $`\alpha-R_c+\gamma_c`$ are at most $`2(3-\mu)<1/2`$.

## 4. Two columns with the last row in common

In the group from (3), Cauchy gives

```math
\sum_y D_y^2
  =\sum_{y,z,z'}a_z a_{z'} b_{yz} b_{yz'}
  \ge D_0^2/N.
```

Delete the simultaneous repeats $`p_b=p_b'`$, $`p_c=p_c'`$ in the last row. For each fixed $`y,z`$ the sum of $`a_{z'}b_{yz'}`$ deleted is at most $`N^{o(1)}`$ by (2). The loss is thus at most $`D_0 N^{o(1)}`$, negligible by (3). This also deletes $`z=z'`$.

For any surviving pair of columns, every common last row obeys

```math
\frac{R(y,z)}{R(y,z')}
\equiv \frac{R(y_1,z)}{R(y_1,z')}\pmod Q
```

by the choice of one residue for that row in the group. Thus (4) bounds the contribution of the last rows. Summing with the factors $`a_z a_{z'}`$ gives

```math
\frac{D_0^2}{2N}\le A_0^2 N^{2\alpha-1+L-U+o(1)}.
```

The second bound of (3) forces $`U\le L`$, a contradiction. Hence $`\mu\le\beta_*`$ in every large family.

## 5. Equality requires full coefficient exponent

If $`\mu=\beta_*`$ on a large family with $`\alpha<1`$, the same proof still works. Indeed $`\beta_*>\rho_8\alpha`$ and in [the choice of exponents](classes.md#1-choice-of-exponents) the zero-margin cost is

```math
4(3-\beta_*)+(\rho_6\alpha-\beta_*)_++(\rho_7\alpha-\beta_*)_+<1.
```

Both positive-part terms are strictly smaller than at $`\alpha=1`$ since $`\beta_*<\rho_7<\rho_6`$. All other numerical inequalities used above are strict at $`\mu=\beta_*`$. Thus $`\alpha=1`$ is necessary for equality. This is a statement about limiting exponents and gives no examples at equality.
