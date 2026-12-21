# Sliding the supports across a short block of rows

[Main results and proof index](README.md)

We prove Theorem 1. Each equation in a [local list](local.md) is allowed to depend on labels outside its support. We keep a bounded number of these extra labels and arrange that the successive equations can all recover the same missing slope.

## 1. Weighted reduction

Call a family large if its weight is at least $`N^{2-o(1)}`$. We use simultaneous dyadic bands for the polynomially bounded nonzero parameters and pass to subsequences as needed. Write $`[v]`$ for the limiting value of $`\log_N|v|`$ in such bands. Assume there is a large family with

```math
\mu=[D]\ge\beta-2^{-13},\qquad \alpha=[h],\qquad
\beta=\frac{8+\rho_6+\rho_7}{5}=\frac{9317864}{3414235}.
```

Use the [weighted reduction](../height-frontier/frontier.md#1-varying-the-number-of-rows) for $`\mu>5/2`$. Write

```math
G=\gcd(x,y,z),\qquad X=x/G,\quad Y=y/G,\quad Z=z/G,\qquad
(A,B,C)=(a,b,-c),\quad AX+BY=CZ.
```

For each $`x,G`$ use the matrix with rows $`y`$, columns $`z`$ and entries given by the scaled weights $`g(x,G,y,z)`$ below, zero off the family. Record the slope $`R=B/C`$ at each occupied entry.

We recall the required estimates. Put

```math
t=1-\alpha,\qquad L=2\alpha+1-\mu,\qquad
0\le2t\le3-\mu<1/2.
```

The three absolute coefficients have exponent $`\alpha`$. For $`i=a,b,c`$ they factor as $`|i|=p_i s_i`$ with distinct primes of exponents above $`1/2`$. The cofactor exponents $`\gamma_i=[s_i]`$ are all at most $`L/2`$ if they are positive, and at most $`t`$ if some vanish. The normalized speeds have subpower pairwise gcds. We retain [the small gcd conditions](../height-cap/main.md#1-reduction-to-a-large-family), in particular on $`(B,C)`$ and $`(X,C)`$. These reductions use fixed-margin exclusions on large families, so apply also to families whose weight divided by $`N^2`$ tends to zero.

Relabel once so $`\gamma_c`$ is smallest. Multiply all weights by a common factor $`N^{\alpha-o(1)}`$ to give entries $`0\le g\le1`$ of total at least $`N^{2+\alpha-o(1)}`$. As in the linked weighted reduction, for some $`R_c\ge\mu-2`$ we have

```math
\begin{aligned}
  \sum_{y:\ n\mid B}g&\le N^{\alpha+o(1)}/n,\\
  \sum_{y:\ p_c=p}g&\le N^{\alpha-R_c+\gamma_c+o(1)},\\
  \sum_{z:\ p_b=q,\ p_c=p}g&\le N^{o(1)}.
\end{aligned}\tag{1}
```

All arguments other than the summation variable are fixed. Only $`N^{2+o(1)}`$ choices of $`x,G,z`$ occur, since $`G\mid x`$.

## 2. Choice of stages

Let

```math
A_*=\rho_6=\frac{66}{23},\qquad
B_*=\rho_7=\frac{82418}{29689},\qquad
\rho_8=\frac{2416}{893}.
```

Choose stages by the table, with $`\zeta>0`$ sufficiently small. Entries in the third column are the cumulative limiting exponents of the successive products of distinct primes.

| Condition | Successive $`k`$ | Cumulative exponents | Final number $`m`$ of rows |
|---|---|---|---|
| $`\mu\le B_*\alpha`$ | $`8,7,6`$ | $`u_1=B_*\alpha-\mu+\zeta`$, $`u_2=A_*\alpha-\mu+2\zeta`$, $`U=L+3\zeta`$ | $`11`$ |
| $`B_*\alpha<\mu\le A_*\alpha`$ | $`7,6`$ | $`u=A_*\alpha-\mu+\zeta`$, $`U=L+2\zeta`$ | $`9`$ |
| $`A_*\alpha<\mu`$ | $`6`$ | $`U=L+\zeta`$ | $`7`$ |

All increments are positive since $`\mu+L=1+2\alpha>A_*\alpha`$. At each stage let $`P`$ be the product of the earlier primes, initially one. Then $`\mu+[P]>\rho_k\alpha`$, since also $`\beta-2^{-13}>\rho_8`$. Let $`S`$ be the sum of $`k-3`$ times the corresponding increment over all stages. We show in the following sections that

```math
mt+S<1\tag{2}
```

would be impossible. We evaluate the costs at the end.

## 3. Preparing the incidences and local lists

Start with a sufficiently large fixed $`M`$. Use ordered incidences with $`M`$ rows, allowing repetitions, and one common column $`z`$, with weight $`\prod_{j=1}^{M}g(x,G,y_j,z)`$. Their total weight is at least $`N^{2+M\alpha-o(1)}`$ by the power mean over at most $`N^{2+o(1)}`$ settings $`x,G,z`$ and Section 1. For each stage remove incidences exceptional on any $`K_0`$ positions as in [the local assertion](local.md). This costs a power saving by the last estimate there and the extension weight bound $`N^{(M-K_0)\alpha+o(1)}`$ at each fixed $`x,G,z`$. No auxiliary primes enter these exclusions.

At each stage with parameter $`k`$ and earlier product $`P`$, use the local lists on every ordered-by-position $`a=k+1`$ positions, with their actual projective class modulo $`P`$. Color the subset by failure if no listed equation works. Otherwise assign one that works, coloring by its support pattern among the $`a`$ slots. Choose the new prime $`\ell`$ at the required exponent so that on at least a constant fraction of the remaining incidence weight it avoids the earlier primes, the anchor $`X`$, all entries $`B_j,C_j`$ and all nonzero active derivative values in the assigned equations of this and every earlier stage. Retain these incidences. This follows by averaging over the primes of the given size. Every incidence excludes boundedly many primes, since the entries and derivative values are nonzero rationals of polynomial height and $`M`$ is fixed. This order allows each list to depend on earlier primes.

After all stages use finite Ramsey successively for their finite colorings to obtain, for each incidence, a block of positions of size at least $`m`$ and at least every $`K_0`$, homogeneous in each coloring. Choose $`M`$ in advance to suffice for this. No homogeneous color is failure by the exclusions. Retain $`m`$ positions in the block. By pigeonholing fix the retained positions and their common support patterns at a constant cost. Forget the other $`M-m`$ positions, counting each projected incidence once with just its $`m`$ factors of $`g`$. The projected total is at least $`N^{2+m\alpha-o(1)}`$ by the extension weight bound as above. We need only the existence of the assigned equations and unit conditions on the retained positions. Each local list depends just on its indicated labels, anchor data and earlier class.

For completeness, finite Ramsey for a coloring of $`q`$-subsets follows by induction on $`q`$ starting with the pigeonhole principle. From a sufficiently long ordered list choose one position at a time, thinning the unused tail so that for each $`(q-1)`$-subset already chosen the color upon adjoining any tail position is constant. A fixed number of these steps and thinnings is possible since the palette is finite. On the resulting long list use the induction hypothesis for the colors on $`(q-1)`$-subsets supplied by the tail. Every $`q`$-subset of the extracted block has the color of its first $`q-1`$ positions.

## 4. Recording and recovering residues

Suppose a stage uses all $`a`$-subsets of an ordered block $`J`$ of $`n\ge a`$ positions, with common support pattern $`p_1<\dots<p_s`$ among the $`a`$ slots. Here $`2\le s\le k-1`$. Relative to $`J`$ the possible supports are precisely

```math
(p_i+d_i)_{i=1}^s,\qquad 0\le d_1\le\cdots\le d_s\le n-a.
```

Indeed the increments in $`d_i`$ count skipped positions in the gaps and all such gaps can be filled. These supports form a connected graph under changing one $`d_i`$ by one, since we can reduce the first positive entry repeatedly. Their union $`W`$ has size at least $`s+n-a`$, by varying just the last entry from zero to $`n-a`$.

Use the following nested choices, all fixed by the common patterns.

* At the first stage take all subsets of the specified size in the full block of $`m`$ positions.
* When moving from $`k=8`$ to $`7`$, if $`s=7`$ the union has size at least $`7+11-9=9`$. Use a block of nine positions inside that union with all its eight-element subsets at the next stage. If $`s\le6`$ reuse the same family of subsets and assigned equations.
* When moving from $`k=7`$ to $`6`$, if $`s=6`$ the union has size at least $`6+9-8=7`$, or at least $`6+11-9=8`$ for a reused family. Use seven positions inside that union and their seven-position list. If $`s\le5`$ reuse the same family and equations.

In each case a reused family still has $`s\le k-1`$ for the new $`k`$, the derivatives are units at the new prime and the successive unions are nested. Choose distinct positions $`i,r`$ in the final union as missing and reference rows.

At each prime $`\ell`$ choose a support containing $`i`$ and a pivot $`j\ne i`$ in it. Record the $`s-2`$ residues $`R_l/R_j\bmod\ell`$ on the support excluding $`i,j`$. These choices are fixed by positions only and the total number of records is at most $`N^{S+o(1)}`$.

Given all $`m`$ row labels, anchor data and the record, we recover a bounded list of possibilities for the projective class on each successive union at its prime. The earlier classes needed for any fresh list belong to bounded lists by nesting. For a reused family one needs only the classes from before it was first used. Thus all equations used at this stage come from bounded lists. Normalize by $`R_j`$, which preserves the homogeneous equations and the unit derivative in the missing variable. After inserting the recorded residues, the actual equation specializes to a nonzero polynomial in that variable, because its derivative is nonzero. List its boundedly many roots over all possibilities, ignoring zero polynomials. This gives the normalized class on the chosen support. Traverse the connected graph of supports, in each move recovering at most one new coordinate by the same argument, retaining the original normalization. This gives the assertion since only boundedly many supports are used. In particular the ratio $`R_i/R_r`$ has boundedly many possibilities modulo the final product $`Q`$.

## 5. Comparing rows and columns

Group by $`x,G`$, the $`m-1`$ labels other than $`y_i`$ and the record. There are at most $`N^{m+S+o(1)}`$ groups. In one group put $`a_z`$ equal to the product of the $`m-1`$ base entries at column $`z`$ whenever $`X`$ and their coefficients $`B,C`$ are units at $`Q`$ and their slopes give the specified record. Set $`a_z=0`$ otherwise. For each possible missing label $`y_i=y`$ retain a single residue for $`R_i/R_r\bmod Q`$ maximizing surviving incidence weight, at constant cost by recovery. Set $`b_{yz}=g(x,G,y,z)`$ at these retained incidences and zero elsewhere. Write

```math
A_0=\sum_z a_z,\qquad D_y=\sum_z a_z b_{yz},\qquad D_0=\sum_y D_y.
```

Summing over groups gives

```math
\sum D_0\ge N^{2+m\alpha-o(1)},\qquad
\sum A_0\le N^{2+(m-1)\alpha+o(1)}.
```

The second inequality holds since each base incidence determines just one record independently of the missing label. Apply (1) with $`n=1`$ to every base position. Consequently some group satisfies both

```math
D_0\ge N^{2-mt-S-o(1)},\qquad D_0\ge A_0 N^{\alpha-o(1)}.
```

Indeed the total weight failing either bound is negligible for sufficiently slowly vanishing losses in those bounds.

Assume (2). Then $`D_0`$ exceeds $`N`$ by a fixed power. By Cauchy

```math
\sum_{y,z,z'}a_z a_{z'} b_{yz} b_{yz'}=\sum_y D_y^2\ge D_0^2/N.
```

Delete pairs of entries on the last row where both $`p_b,p_c`$ repeat across $`z,z'`$. For fixed $`y,z`$ the sum of $`a_{z'} b_{yz'}`$ deleted is at most $`N^{o(1)}`$ by (1). This costs $`D_0 N^{o(1)}`$, negligible in the preceding sum. Each remaining ratio $`R(y,z)/R(y,z')`$ has the prescribed residue of $`R(y_r,z)/R(y_r,z')`$ modulo $`Q`$.

For each $`z,z'`$ the [column comparison](../height-frontier/frontier.md#2-proof-of-1) for $`\mu>5/2`$ now bounds the sum of $`b_{yz}b_{yz'}`$ over these rows by $`N^{v+o(1)}`$, where

```math
v=\max(2\alpha-1+L-U,\ \gamma_b,\ \alpha-R_c+\gamma_c)<2\alpha-1.
```

Indeed $`\gamma_b,\gamma_c<1/4`$, so $`2\alpha+2\gamma_b<5/2<\mu`$ as required for uniqueness in the repeated numerator prime case. The strict inequality follows from $`U>L`$, $`2\alpha-1>1/2`$ and $`t+\gamma_c<1/2<R_c`$. Thus

```math
D_0^2/(2N)\le A_0^2 N^{v+o(1)},
```

contradicting the second lower bound for $`D_0`$. This proves the impossibility of (2).

## 6. The endpoint and the coefficient bound

Let $`\zeta`$ decrease to zero in each necessary inequality $`mt+S\ge1`$. In the second and third cases of the table the respective limiting costs are

```math
\begin{aligned}
  9t+3L+A_*\alpha-\mu
  &=9+A_*-4\mu+(3-A_*)t\\
  &\le3(3-\mu)+3(1-\mu/A_*)<0.96,\\
  7t+3L&=3(3-\mu)+t\le7(3-\mu)/2<0.95.
\end{aligned}
```

The second case uses $`t\le1-\mu/A_*`$. Both upper bounds hold already at $`\mu=\beta-2^{-13}`$ and decrease with $`\mu`$.

Thus only the first case is possible, and

```math
\begin{aligned}
  1&\le11t+3L+(A_*+B_*)\alpha-2\mu\\
  &=1+5(\beta-\mu)-(A_*+B_*-5)t.
\end{aligned}
```

The coefficient $`A_*+B_*-5`$ is positive. This gives $`\mu\le\beta`$ and

```math
\boxed{\displaystyle 1-\alpha\le
  \frac{5(\beta-\mu)}{A_*+B_*-5}
  =\frac{3414235}{440853}(\beta-\mu).}
```

The power saving in Theorem 1 follows by contradiction. If no fixed power saving held above $`\beta+\xi`$ for some fixed $`\xi>0`$, a subsequence would have weight at least $`N^{2-o(1)}`$ there. Taking joint dyadic bands gives a large family with limiting exponents and $`\mu\ge\beta+\xi`$, which has just been excluded.
