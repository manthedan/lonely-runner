# Lifting a dense graph of modular ratios

[Main results and proof index](README.md)

Work with an arbitrary integer $`M\ge2`$. A rational unit at $`M`$ means a nonzero rational whose reduced numerator and denominator are prime to $`M`$. A relation modulo $`M`$ among such numbers uses the unit group. All sets of labels below have polynomial size in $`N`$. We use subsequences and limiting exponents $`[t]=\lim\log_N |t|`$, allowing $`[M]=+\infty`$.

## 1. Statement and strategy

Suppose $`Y,Z`$ are sets of distinct units modulo $`M`$ of sizes $`N^{u+o(1)},N^{v+o(1)}`$ respectively. At $`N^{u+v-o(1)}`$ pairs $`(y,z)`$ prescribe rational units

```math
R(y,z)=a/b\equiv z/y\pmod M,\qquad
b>0,\quad (a,b)=1,\qquad
|a|\le N^{p_0+o(1)},\quad b\le N^{q_0+o(1)}.
```

Call these pairs edges and write

```math
B=p_0+q_0,\qquad r=\tfrac12\min(B,u+v),\qquad
\mu=[M],\qquad \beta=2.7139795787\ldots
```

with $`\beta`$ as in [the determinant chapter](determinant.md#1-setting-and-local-conclusion).

**Lifting theorem.** If

```math
\mu>2B-(4-\beta)r,\tag{1}
```

there are a unit $`h`$ modulo $`M`$ and rational units $`Y_y,Z_z`$ of polynomial height on subsets of the two lists such that

```math
Y_y\equiv y/h,\qquad Z_z\equiv z/h\pmod M,\qquad
R(y,z)=Z_z/Y_y
```

on $`N^{u+v-o(1)}`$ edges. The last equality is over the rationals.

Interchange the roles and invert slopes if needed to start with $`u\ge v`$. Retain a dense set of edges in common dyadic bands with limiting exponents $`[a]=p,[b]=q`$, so that $`E=p+q\le B`$. Here and below dense means of size at least the product of the two side sizes times $`N^{-o(1)}`$. Passing to subsequences for limits and keeping a dense band suffices. Otherwise work on a subsequence with a fixed loss in the asserted conclusion. The polynomial height bound will use only $`B`$ and the strict margin in (1).

Keep $`Y,u,B,r,\mu`$ fixed. We will replace the columns $`Z`$ by a new set of columns with new exponent $`v'`$ and the fractions by fractions of smaller total exponent $`E'`$, retaining a dense graph from which the preceding one can be lifted. We always use $`v,p,q,E`$ for the **current** exponents. At each step put

```math
L=2E-u-\mu.
```

When $`L<0`$, rational lifts will follow from a direct comparison. If $`r=0`$ or $`\mu=+\infty`$ we already have $`L<0`$. Otherwise put

```math
e_0=B-2r,\qquad \nu=\mu-2e_0>\beta r,\qquad
S_0(t)=3t+\min(t,(c_8r-\nu)_+)+\min(t,(c_7r-\nu)_+)\quad(t\ge0),
```

with $`c_8,c_7`$ as in the determinant chapter. For $`L\ge0`$ we will maintain

```math
v-S_0(L)\ge\eta\tag{2}
```

for a fixed $`\eta>0`$.

Indeed initially $`u\ge r`$ and $`u+v\ge2r`$, while

```math
L\le3r-\nu-(u-r).
```

If $`L\ge0`$, then

```math
S_0(L)\le S_0(3r-\nu)-3(u-r),\qquad S_0(3r-\nu)<r.
```

For the strict inequality put $`\nu=\beta r`$ to get equality by $`5\beta=8+c_7+c_8`$, then increase $`\nu`$. Thus (2) holds with a margin depending only on the gap in (1). Sections 2 and 3 apply only to the case $`L\ge0`$.

## 2. Projective records

We first show that there exist a product $`Q`$ of distinct primes coprime to $`M`$, an exponent $`S`$, and a collection of subsets $`A_g\subseteq Z`$ with selected edges between $`Y`$ and $`A_g`$. For a fixed positive integer $`m_*`$ we have

```math
\begin{gathered}
U=[Q]>L,\qquad S\le S_0(L)+\eta/2,\qquad
\#\{g\}\le N^{(m_*-1)u+S+o(1)},\\
\#\{g:z\in A_g\}\le N^{(m_*-1)u+o(1)}\quad\text{for each }z,\\
\sum_g D_g\ge N^{m_*u+v-o(1)}
\end{gathered}\tag{3}
```

where $`D_g`$ is the number of selected edges of $`g`$. For each fixed $`g,z,z'`$ and any row $`y`$ on which both edges are selected, their entries are units at $`Q`$ and

```math
R(y,z)/R(y,z')\pmod Q\quad\text{is independent of }y.\tag{4}
```

For this use the following stages in order, omitting a stage when its displayed condition fails. Each employs one new prime. The nominal cumulative exponent at stage $`j`$ is increased by $`j\zeta`$ for a sufficiently small fixed $`\zeta>0`$. Thus even a zero nominal increment becomes positive.

| Condition | Residues | Nominal cumulative exponent |
|---|---:|---|
| $`\nu\le c_8r`$ | 5 | $`\min(L,c_8r-\nu)`$ |
| $`\nu\le c_7r`$ | 4 | $`\min(L,c_7r-\nu)`$ |
| Always | 3 | $`L`$ |

Stop after the first stage that reaches nominal exponent $`L`$. For the initial stage when $`L=0`$ take the first applicable row. Write $`P`$ for the product of the primes before a stage. At that stage $`x=\mu+[P]`$ gives $`x-2e_0`$ above the lower endpoint required by [the local conclusion](determinant.md#1-setting-and-local-conclusion) with $`d`$ equal to the indicated residue count plus two. If an upper endpoint is passed, use the stronger row of that conclusion. Take $`S`$ to be the sum of the residue counts times the respective adjusted increments. Before adding margins this sum is $`S_0(L)`$, proving the required bound for small enough $`\zeta`$. The product of all stages has exponent $`U>L`$.

Let $`a_j`$ be the length required by that local conclusion at stage $`j`$, and put $`m_*=\sum_j a_j`$. Start with a sufficiently large fixed number $`K`$ of ordered row positions and a common column, allowing repeated rows. There are at least $`N^{Ku+v-o(1)}`$ such incidences by the power mean on column degrees. Impose all the packing exclusions on each specified subset of the required size for each stage. The local exceptional estimates, with the other row positions counted trivially, show that the lower bound persists.

At each stage use the lists on every ordered-by-position $`a_j`$-subset with its current projective class modulo the earlier product $`P`$. Select a vanishing active equation and color each such subset by the pattern of its support. Select the new prime at the indicated adjusted increment so that a constant fraction of the surviving incidences have all $`a,b`$ and all the nonzero participating partial derivative values of the selected equations units at this prime. Require the prime also to avoid $`M`$ and all preceding primes. This follows by averaging over primes at the prescribed size since all tested nonzero rationals have polynomial height, the modulus is polynomially bounded and only a bounded number of tests occur per incidence. Retain these incidences before moving to the next stage.

By finite Ramsey take a block of $`m_*`$ positions homogeneous for all these colorings at each surviving incidence. The lengths and colors were bounded independently of $`K`$, so $`K`$ can be fixed in advance. Fix the selected positions and common patterns at constant cost. Forget the other $`K-m_*`$ row labels, leaving at least $`N^{m_*u+v-o(1)}`$ incidences with the retained positions.

Use [sliding supports](../tangent-rank/sliding.md#4-recording-and-recovering-residues) as follows. For stage $`j`$ use a block of size $`n_j=\sum_{l\ge j}a_l`$, starting with the retained positions. Take all its $`a_j`$-subsets with the common support pattern of size $`s\le d`$. Here $`s\ge2`$ since a nonzero homogeneous equation in just one nonzero argument cannot vanish. The supports are connected under changes of a single position and have union of size at least $`s+n_j-a_j`$. Indeed their positions are the common support indices plus weakly increasing offsets between zero and $`n_j-a_j`$. Use a block of $`n_{j+1}`$ positions in this union at the next stage. Choose distinct missing and reference positions $`i,i_0`$ in the last union. All position choices depend only on the fixed patterns.

At each prime record the projective residues on a support containing $`i`$, normalized by another position of this support and omitting $`i`$. This takes $`s-2`$ residues, all calculated without using the missing edge. With all labels and the record, a bounded list of projective classes on this support is recoverable. In fact the active equation specialized to the missing coordinate after normalization has a unit derivative, hence is nonzero, with boundedly many roots. Try all list members, ignoring identically zero specializations. Traverse the connected supports to recover the entire union by successively recovering at most one coordinate at a time. At the next prime the preceding classes needed for the new lists are among the bounded possibilities already recovered, by nesting. Thus $`R(y_i,z)/R(y_{i_0},z)\bmod Q`$ has boundedly many possibilities given the labels and the record.

Group by the $`m_*-1`$ labels other than the missing one and the record. Let $`A_g`$ consist of columns appearing in that group. For each $`g`$ and each missing row label $`y`$ retain a single value of $`R(y,z)/R(y_{i_0},z)\bmod Q`$ maximizing the number of surviving incidences. This costs at most a constant factor. Select the corresponding edges $`(y,z)`$. The record has at most $`N^{S+o(1)}`$ values and is uniquely specified by the base labels and $`z`$. These facts give (3), and the fixed normalized residue gives (4) by taking the quotient at $`z,z'`$.

## 3. Rich groups

It follows from (3) that we can keep groups with

```math
|A_g|\ge N^{v-S-o(1)},\qquad D_g\ge |A_g|N^{u-o(1)},\qquad
\sum_g |A_g|\ge N^{(m_*-1)u+v-o(1)}.\tag{5}
```

Indeed the number of groups and the bound $`\sum_g |A_g|\le N^{(m_*-1)u+v+o(1)}`$ show that groups failing either individual bound have negligible total $`D_g`$ for losses tending to zero sufficiently slowly. Use $`D_g\le |A_g|N^{u+o(1)}`$ on the remaining groups. In particular $`v-S\ge\eta/2`$.

For each of these groups, Cauchy on the row degrees gives at least

```math
|A_g|^2 N^{u-o(1)}\tag{6}
```

triples $`(y,z,z')`$ with both edges selected. We compare these two edges in the next section. When $`L<0`$ the same estimate holds directly on the original current graph, using one group with $`A_g=Z`$, $`Q=1`$ and $`U=S=0`$.

## 4. Comparing two columns

Write the edge values as $`a/b,a'/b'`$ and put

```math
g_1=\gcd(a,a'),\qquad g_2=\gcd(b,b'),\qquad
a=g_1 a_0,\quad a'=g_1 a_0',\quad b=g_2 b_0,\quad b'=g_2 b_0'.
```

Use dyadic bands with $`g_1g_2=N^{w+o(1)}`$, and set $`\tau=E-w`$. For the estimates before passing to limits take $`w`$ to be the logarithm to base $`N`$ of the band endpoint. As in [the elementary two-anchor calculation](../modular-boxes/lifts.md#2-two-anchors), the quotient

```math
\sigma=\frac{a_0 b_0'}{a_0' b_0}
```

is reduced up to sign, with height at most $`N^{\tau+o(1)}`$. For each fixed $`z,z'`$ it has a prescribed residue modulo $`MQ`$, by $`z/z'`$ modulo $`M`$ and (4). Thus [determinant spacing](../modular-boxes/lifts.md#1-counting-lifts) gives at most

```math
N^{o(1)}(1+N^{2\tau-\mu-U})
```

possibilities, counting the second term as zero at infinite $`\mu`$. Each fixes $`a_0,a_0',b_0,b_0'`$ up to $`N^{o(1)}`$ choices by divisibility. After specifying $`g_1,g_2`$ the row $`y`$ is determined. Hence for $`z,z'`$ the number of rows in the band is at most

```math
N^{o(1)}(N^w+N^{2E-\mu-U-w}).
```

Since $`U>L`$, the second term saves a fixed power over $`N^u`$ in every band. Thus we may retain (6) with

```math
w\ge u-o(1).
```

Here and below discard bands violating the indicated bounds with sufficiently slowly vanishing losses. Across **all** retained bands $`\sigma`$ is unique for any given $`z,z'`$ even modulo $`M`$ alone. In fact $`2(E-u)<\mu`$ when $`L<0`$, and otherwise $`u\ge r>0`$ and

```math
2(E-u)\le 2r+2e_0<\mu.
```

In either case the determinant of two lifts with that height bound is less than $`M`$ in absolute value.

For $`L<0`$, fix a column $`z_*`$ as the second column in at least $`N^{u+v-o(1)}`$ of the surviving triples. Take $`h=z_*`$, $`Y_y=1/R(y,z_*)`$ and $`Z_z`$ equal to the common quotient $`\sigma`$ for $`z,z_*`$. This gives the lifting theorem directly on these edges.

For $`L\ge0`$ we also retain (6) with

```math
\tau\ge v-S-o(1).\tag{7}
```

Indeed for fixed $`y,z`$ the two gcds have subpower many choices by divisibility. The bounds on $`a',b'`$ leave at most $`N^{\tau+o(1)}`$ choices of $`a_0',b_0'`$, each determining $`z'`$. Use $`|A_g|\ge N^{v-S-o(1)}`$ in (6). All the estimates in a group are uniform by (5).

## 5. Factoring out part of each column

For each retained group, at least $`|A_g|N^{-o(1)}`$ choices of $`z`$ occur in $`N^{u-o(1)}`$ retained triples with a **single** partner $`z'`$ depending on $`z`$. This follows from (6) by averaging first in $`z`$ and then $`z'`$. By (3) and (5), across all groups there are at least $`N^{v-o(1)}`$ distinct such $`z`$. Choose one group and partner per $`z`$. The unique quotient $`\sigma`$ fixes the four residual factors up to subpower many choices. Keep a single choice and common dyadic bands of $`g_1,g_2`$ on $`N^{u-o(1)}`$ rows for each $`z`$. Then keep common bands across $`N^{v-o(1)}`$ of these columns. Write $`p'=[g_1]`$, $`q'=[g_2]`$ along a subsequence, so $`p'+q'=w`$.

Set

```math
\lambda_z=a_0/b_0,\qquad t_z=z/\lambda_z\pmod M.
```

Each retained $`z`$ has $`N^{u-o(1)}`$ rows with

```math
R(y,z)=\lambda_z\, g_1/g_2,\qquad
g_1/g_2\equiv t_z/y\pmod M.\tag{8}
```

The numerator and denominator exponents of $`\lambda_z`$ are $`p-p'`$ and $`q-q'`$. For a given $`t=t_z`$ there are at most $`N^{\tau+o(1)}`$ such columns, since $`\lambda_z`$ determines $`z`$. Pigeonhole the preimage sizes in a common dyadic band retaining $`N^{v-o(1)}`$ columns. If there are $`N^{v'+o(1)}`$ distinct $`t`$ in this band, then

```math
v'\ge v-\tau,\qquad \#\{z:t_z=t\}=N^{v-v'+o(1)}
```

there.

Make a new graph on $`Y`$ and these $`t`$. Keep an edge $`(y,t)`$ when (8) holds among the chosen rows for at least $`N^{v-v'-o(1)}`$ preimages. There are $`N^{u+v'-o(1)}`$ such edges by summation, taking a sufficiently slowly vanishing loss. The reduced value $`R'(y,t)=g_1/g_2`$ is independent of the preimage by the determinant bound $`p'+q'\le B<\mu`$. On returning from any rational lift of a dense subset of the new graph, keep its row lifts and common scale and set $`Z_z=\lambda_z Z'_{t_z}`$ for the relevant columns. By (8) and the edge threshold this gives the required rational lift on $`N^{u+v-o(1)}`$ preceding edges.

The new total exponent is $`E'=E-\tau`$, with $`\tau\ge\eta/2`$ by (7), and $`L'=L-2\tau`$. If $`L'\ge0`$ then

```math
S_0(L')\le S_0(L)-6\tau,\qquad
v'-S_0(L')\ge v-S_0(L)+5\tau\ge\eta.
```

Thus (2) persists. Since $`E`$ starts at most $`B`$ and remains nonnegative, a bounded number of steps reaches $`L<0`$. All final heights are polynomial since each step multiplies the column lifts by fractions of polynomial height, with the number of steps bounded in terms of $`B`$ and the original gap. This proves the lifting theorem.
