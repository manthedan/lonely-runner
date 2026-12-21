# Recovering a slope on nested sets of rows

[Main results and proof index](README.md)

The [derivative determinant](second.md) gives a bounded list of polynomial equations covering a set of columns. Each equation can omit one or more row positions. The omitted positions can vary across the list. The next determinant can use just the positions still present, so one can recover the same unknown slope at all stages.

We prove Theorem 1 of [the main results](README.md), improving the [weighted height bound](../height-cap/README.md) to

```math
\beta'=\frac{8+\sigma_6+\sigma_7}{5}
  =\frac{48969588}{17784445}
  =2.753506673950\ldots,
  \qquad
\sigma_6=\frac{374}{127},\quad
\sigma_7=\frac{79054}{28007},\quad
\sigma_8=\frac{9362}{3421}.
```

This uses the derivative determinant for $`k=6,7,8`$.

## 1. Parameters

Use [the weighted proof, Section 1](../height-cap/main.md#1-reduction-to-a-large-family), replacing the cutoff by $`\beta'`$. We use that proof in the range $`\mu>11/4`$, where its bounds apply. We have $`\sigma_8<11/4<\beta'<\sigma_7<\sigma_6<3`$. Consider a large family of limiting height exponent $`\mu>\beta'`$ or $`\mu=\beta'`$ with coefficient exponent $`\alpha<1`$. For clarity, the reduction works with ordered triples having a single chosen relation $`ax+by+cz=0`$. Put

```math
G=\gcd(x,y,z),\quad X=x/G,\quad Y=y/G,\quad Z=z/G,\qquad
A=a,\quad B=b,\quad C=-c,\qquad AX+BY=CZ.
```

Use the prime labels $`p_b,p_c`$ of the coefficients and the subpower gcd conditions in that reduction. We may permute the roles once so that the cofactor exponent $`\gamma_c`$ is smallest. A common scaling of weights gives $`0\le g=g(x,G,y,z)\le1`$, with

```math
\sum g\ge N^{2+\alpha-o(1)},\qquad
\sum_y g\le N^{\alpha+o(1)},\qquad
\sum_{z:\ p_b=q,\ p_c=p} g\le N^{o(1)}
```

for fixed remaining arguments and fixed primes $`p,q`$, by (2) of the linked proof. The slope at an occupied position is $`R=B/C`$. Write

```math
d=3-\mu,\qquad t=1-\alpha,\qquad L=d-2t,\qquad 0\le 2t\le d<1/4.
```

For a small constant $`\zeta>0`$ define

```math
u_1=(\sigma_7\alpha-\mu)_++\zeta,\qquad
u_2=(\sigma_6\alpha-\mu)_++2\zeta,\qquad
U=L+3\zeta.
```

We have $`0<u_1<u_2<U`$ since $`\mu+L=1+2\alpha>\sigma_6\alpha`$. We can ensure

```math
U<1/4,\qquad
8t+S<1,\qquad
S=5u_1+4(u_2-u_1)+3(U-u_2)=3U+u_1+u_2.\tag{1}
```

Indeed at $`\zeta=0`$ the expression $`8t+S`$ is convex in $`t`$ on $`[0,d/2]`$, being

```math
3d+2t+(\sigma_7(1-t)-\mu)_++(\sigma_6(1-t)-\mu)_+.
```

At $`t=0`$ it is strictly decreasing in $`\mu`$ and equals one at $`\mu=\beta'`$. At $`t=d/2`$ the positive parts vanish by $`\sigma_6<3`$ and $`3(\mu-1)/2\le\mu`$, so it is $`4d<1`$. This proves (1), including the specified equality case.

We choose three distinct primes $`\ell_1,\ell_2,\ell_3`$ successively with exponents $`u_1,u_2-u_1,U-u_2`$ as in [the choice of exponents](../height-cap/classes.md#1-choice-of-exponents). Put $`P_0=1`$, $`P_a=\prod_{b\le a}\ell_b`$ and $`Q=P_3`$.

## 2. Preparing a list of equations

Fix $`x,G`$ and an ordered set of $`k`$ row positions with labels $`y_i`$, allowing repeated labels. Consider all their common columns $`z`$ with the slopes $`R_i=B_i/C_i`$ in one specified projective class modulo $`P`$, with $`X,B_i,C_i`$ all units there. For $`P=1`$ there is no restriction. When $`\mu+[P]>\sigma_k\alpha`$, the derivative determinant covers these columns by a bounded list of nonzero homogeneous equations. Each equation involves at most $`k-1`$ of the $`k`$ positions. For a piece with two relatively prime equations in the determinant conclusion, take one of the projected equations supplied there. The degrees are bounded and the integer coefficients are $`N^{O(1)}`$. All bounds are uniform once the margins are fixed. The extra gcd assumptions in that determinant follow from the initial reduction.

We may ensure that each column satisfies one of the listed equations $`F`$ with

```math
\partial_i F\ne0\quad\text{at this column for every position }i
\text{ occurring in }F.\tag{2}
```

To see this, first take irreducible factors over $`\mathbb Q`$. For each factor $`F`$ and each position $`i`$ on which it depends, consider the points with $`F=\partial_iF=0`$. They satisfy a nonzero equation on a proper subset of the positions of $`F`$, by eliminating $`i`$ between $`F`$ and $`\partial_iF`$. In characteristic zero these polynomials are relatively prime in the variable $`i`$ over the field of rational functions in the other variables. Thus the resultant is nonzero, is homogeneous by homogeneity of the inputs and vanishes at every projected point. If $`\partial_iF`$ is independent of $`i`$, use it directly. Repeat on these smaller equations. The size of the list stays bounded because the number of positions decreases and each operation on equations of bounded degree produces only boundedly many equations of bounded degree. At each recursion choose the base of the univariate substitution larger than the current maximal individual degree. The factor and resultant bounds from [Section 5 of the derivative proof](second.md#5-passing-to-the-cover) preserve the polynomial bound on coefficients. Discard equations with no retained points. Since all slopes are nonzero, every remaining equation involves at least two positions.

Choose such a list once for each choice of $`x,G`$, the row labels with their positions, the modulus and the projective class on those positions. It covers **all** common columns under these conditions. In particular the choice needs no knowledge of other row positions or how the column was chosen.

## 3. Three successive covers

Use ordered incidences of eight rows and a common column, with weight

```math
\prod_{j=1}^8 g(x,G,y_j,z).
```

By the power mean over at most $`N^{2+o(1)}`$ settings $`x,G,z`$ their total weight is at least $`N^{2+8\alpha-o(1)}`$, using (2) of the weighted proof. Write $`I_0=\{1,\ldots,8\}`$.

At stage $`a=1,2,3`$ set $`k=9-a`$. At the start of that stage each surviving incidence has $`|I_{a-1}|\le k`$.

* If $`|I_{a-1}|=k`$, apply Section 2 to these $`k`$ rows in their projective class modulo $`P_{a-1}`$. The required inequalities are $`\mu>\sigma_8\alpha`$, $`\mu+u_1>\sigma_7\alpha`$, $`\mu+u_2>\sigma_6\alpha`$, respectively. Assign one of the listed equations $`F_a`$ satisfying (2) at the column. Let $`I_a`$ be its set of positions.
* If $`|I_{a-1}|<k`$, keep the previous equation and set $`I_a=I_{a-1}`$.

Thus $`I_a\subseteq I_{a-1}`$ and $`2\le |I_a|\le k-1`$. After assigning the equations choose $`\ell_a`$ so that a constant fraction of the remaining incidence weight has $`X`$ and all sixteen original entries $`B_j,C_j`$ units modulo $`\ell_a`$, together with all the nonzero partial derivative values in (2) for $`F_a`$. Keep these incidences. This is possible by averaging since each incidence excludes boundedly many primes in the given range. Its derivative values are nonzero rationals of polynomial height, the exponents of the primes are fixed positive constants and the range contains a growing number of primes. Excluding previously chosen primes costs negligibly. This order of choice allows each new equation to depend on earlier primes and residues.

Keep a single pattern $`I_1,I_2,I_3`$ of sets of positions, at a cost of a constant factor. Choose two distinct positions $`i,r\in I_3`$ and call $`i`$ the missing row and $`r`$ the reference. For each stage $`a`$ record only

```math
(R_j/R_r\bmod\ell_a)_{j\in I_a\setminus\{i,r\}}.\tag{3}
```

For fixed $`x,G`$ and the seven row labels other than $`y_i`$, there are at most

```math
\ell_1^5\ell_2^4\ell_3^3=N^{S+o(1)}
```

records. Neither the reference nor any recorded position uses the missing row.

**Recovery.** Given the same data and also $`y_i`$, there are boundedly many possibilities for $`R_i/R_r\bmod Q`$ among the retained incidences. At the first stage the list of candidate equations is fixed by the row labels. Restrict to equations with support exactly $`I_1`$. Normalize by $`R_r`$, which preserves the equality and the unit derivative in position $`i`$ modulo $`\ell_1`$ by homogeneity. All the arguments other than the missing one are now specified by (3) and $`R_r/R_r=1`$. Discard identically zero specializations to a polynomial in the missing argument. The one actually used has nonzero derivative there. Each remaining polynomial has boundedly many roots and the list is bounded.

Inductively, at stage $`a`$ there are boundedly many possibilities for the earlier projective class on $`I_{a-1}`$ modulo $`P_{a-1}`$. Indeed for every $`b<a`$ the recorded positions at $`b`$ include $`I_{a-1}\setminus\{i,r\}`$ by nesting, and the residue in position $`i`$ has boundedly many possibilities. Thus the new equation belongs to a bounded list, including when an earlier equation is retained. Again use only equations with support $`I_a`$, normalize by the reference and use (3) at the new prime. This proves the assertion by the Chinese remainder theorem.

## 4. Comparing rows and columns

Group by $`x,G`$, the seven row labels other than $`y_i`$ and the record (3). There are at most $`N^{8+S+o(1)}`$ groups in all. In one group write

```math
a_z=\prod_{j\ne i}g(x,G,y_j,z),\qquad A_0=\sum_z a_z,
```

setting $`a_z=0`$ unless the seven entries are positive, their $`B,C`$ and $`X`$ are units modulo $`Q`$ and (3) holds. These conditions involve no missing row. For each $`y=y_i`$ choose one possible residue of $`R_i/R_r\bmod Q`$ maximizing surviving weight on the retained incidences of this group with this label. This loses only a constant factor by recovery. Put $`b_{yz}=g(x,G,y,z)`$ on the surviving incidences and zero elsewhere, and write

```math
D_y=\sum_z a_z b_{yz},\qquad D_0=\sum_yD_y.
```

Then

```math
\sum D_0\ge N^{2+8\alpha-o(1)},\qquad
\sum A_0\le N^{2+7\alpha+o(1)}.
```

The second bound follows since a base column with its seven rows contributes to only one record for this fixed pattern, and the sum over possible row labels at fixed $`x,G,z`$ is at most $`N^{\alpha+o(1)}`$. Some group therefore has both

```math
D_0\ge N^{2-8t-S-o(1)},\qquad D_0\ge A_0N^{\alpha-o(1)}.
```

For instance the groups with $`D_0`$ less than a quarter of its mean and those with $`D_0/A_0`$ less than a quarter of the global ratio together account for at most half of the weight. By (1), $`D_0`$ exceeds $`N`$ by a fixed power.

The [ratio estimate and final comparison](../height-cap/main.md#3-looking-from-the-columns) apply without change. Explicitly, $`\sum_yD_y^2\ge D_0^2/N`$. Pairs of columns where both primes $`p_b,p_c`$ repeat in row $`y`$ cost at most $`D_0 N^{o(1)}`$ by the last estimate of (2) of the weighted proof. For every other pair $`z,z'`$ all contributing rows have the same ratio residue

```math
\frac{R(y,z)}{R(y,z')}\equiv
  \frac{R(y_r,z)}{R(y_r,z')}\pmod Q.
```

This follows from the choice of one normalized residue at each $`y`$. Since $`\mu>11/4`$ and $`U<1/4`$, the ratio estimate gives

```math
\frac{D_0^2}{2N}\le A_0^2N^{2\alpha-1+L-U+o(1)}.
```

This forces $`U\le L`$, contrary to its choice. The weighted bound and equality assertion follow.

## 5. The coefficient exponent just below the endpoint

The same proof rules out large families whenever $`\mu>11/4`$ and the cost at $`\zeta=0`$ is strictly below one. Thus if $`\beta'-2^{-13}\le\mu\le\beta'`$ on a large family,

```math
\boxed{\displaystyle
  1-\alpha\le\frac{5(\beta'-\mu)}{\sigma_6+\sigma_7-2}
  \le1.328(\beta'-\mu).} \tag{4}
```

Indeed put $`t_0=5(\beta'-\mu)/(\sigma_6+\sigma_7-2)`$. Throughout this range $`t_0\le1.328\cdot2^{-13}<d/2`$, and $`\sigma_7(1-t_0)>\beta'\ge\mu`$. Thus both positive parts in §1 are active at $`t_0`$ and the cost there equals

```math
9+\sigma_6+\sigma_7-5\mu-(\sigma_6+\sigma_7-2)t_0=1.
```

At $`d/2`$ it is strictly smaller than one. Convexity gives strict inequality between these two values of $`t`$. Hence $`t\le t_0`$.

The assertions about large families give fixed power savings in the weighted setting. For example, if no such saving held above $`N^{\beta'+\xi}`$ for some fixed $`\xi>0`$, a subsequence and simultaneous dyadic bands would give a large family with $`\mu\ge\beta'+\xi`$. The same reasoning applies to a fixed positive violation of (4) in the indicated height range. The [application to almost covers](endpoint.md) uses (4) to localize the possible displacements.
