# A ternary cyclotomic descent for the profile 01223

**AI-assisted computational preprint for independent review, 16 December 2026.** The exact checks of [polynomial coefficients](coefficients.cpp) and [nested residue grids](grids.cpp) use only C++17. Both are replayed at the end.

**Theorem.** Let $`E`$ be a subset of a cyclic group of order a power of five, meeting every class modulo five, and write $`x`$ for its density. If $`x>16/25`$, the [finite test](../../README.md#a-finite-question) accepts the law giving mass $`4/15`$ to multiples of five, distributed uniformly there and uniformly on the units.

By the [preceding reductions](../residual-01331.md) it remains to treat the following case. Write the group order as $`5n`$, and $`f_i`$ for the fraction of first class $`i`$ omitted from $`E`$. After multiplying the labels by a unit,

```math
5 f_i=t_i+\phi_i,\qquad
t=(0,1,2,2,3),\qquad \phi_i\ge0,\qquad
\delta=\sum_i\phi_i=17-25x<1.
```

Here $`n`$ is a positive power of five. We prove that either all eight progressions from the [history theorem](../history.md) occur or there are $`z`$ divisible by five and $`h`$ a unit with

```math
z+\{-1,1,2,3,4\}h\subseteq E.
```

In the latter case the [unit theorem](../unit-history.md) gives the stronger mass $`3/11`$, which suffices by interpolation with the uniform law.

## 1. The auxiliary grid

Fix $`u=1,2,3,4`$ and $`e=1,2`$. Write $`c_i`$ for the unique element of $`\{e-2,\ldots,e+2\}`$ with $`u c_i\equiv i\pmod 5`$. In particular $`c_0=0`$. The progression with step $`u`$ and center $`e u`$ modulo five requires five values $`5X+c_i(u+5Y)`$ in $`E`$. Thus it is enough to study five forbidden sets $`H_i\subseteq\mathbb Z/n`$ and the possible covering

```math
\text{for all } X,Y\in\mathbb Z/n
\text{ some } X+c_iY\in H_i. \tag{1}
```

Initially $`H_i`$ consists of the high digits of the omissions in class $`i`$, shifted by $`-\lfloor c_i u/5\rfloor`$. More generally we permit arbitrary forbidden sets with

```math
5|H_i|/n=t_i+\phi_i,\qquad \phi_i\ge0.
```

Put $`\delta=\sum_i\phi_i`$.

Call a residue $`s\bmod5`$ of row $`i`$ **full** if all elements of that residue belong to $`H_i`$. We will need a dichotomy under either of the following assumptions.

* $`\delta<1`$.
* $`\delta<5/4`$ and at least one row contains a full residue.

If (1) holds, exactly one of these conclusions follows.

* **F.** For every $`i`$ the set $`B_i`$ of full residues of row $`i`$ has size at least $`t_i`$, and the $`B_i`$ themselves cover the grid. That is, for all $`x,y\in\mathbb F_5`$, some $`x+i y\in B_i`$.
* **U.** Within every residue of each row $`i`$, the fraction forbidden is at least $`t_i/5`$.

Since $`u c_i\equiv i`$, the covering by $`B_i`$ with slopes $`i`$ is equivalent to the same covering with slopes $`c_i`$. In F, $`\sum|B_i|\le 8+\delta`$. Thus the first assumption allows only sizes $`t_i`$, and the second permits one additional full residue overall.

We prove the dichotomy in Sections 2–3. The rest of the proof rules out U for $`\delta<1`$ by examining how the two alternatives can repeat on the next grid.

## 2. Retaining the first cyclotomic parameter

Put $`n=5M`$. For now suppose $`M\ge5`$. Let $`h_{is}`$ count the elements of $`H_i`$ with residue $`s`$. We claim that over $`\mathbb F_5`$

```math
P=\prod_{i,s=0}^4 (X+iY+sT)^{h_{is}}
\in (X^{5M},Y^{5M},T^{4M}). \tag{2}
```

Let $`\zeta`$ be a primitive $`n`$th root of unity. By (1),

```math
\prod_i\prod_{a\in H_i}(UV^{c_i'}-\zeta^a)
```

vanishes on the grid of all pairs of $`n`$th roots, where $`c_i'`$ is a nonnegative representative modulo $`n`$. Its remainder by monic reduction modulo $`U^n-1,V^n-1`$ vanishes by interpolation, with all coefficients still in $`\mathbb Z[\zeta]`$. Send $`\zeta`$ to $`1-T`$ in $`\mathbb F_5[T]/(T^{4M})`$. This is legitimate since $`\Phi_n(Z)=(Z-1)^{4M}`$ in characteristic five. Substitute $`U=1+X`$, $`V=1+uY`$. The two monic divisors become $`X^{5M},u^{5M}Y^{5M}`$. Taking the component of degree $`\sum|H_i|`$ gives (2).

### The descent step

Suppose $`M\ge25`$. We prove a more general step in which the last exponent of the ideal in (2) is $`K\ge4M-5`$ and we assume $`S=\deg P<9M`$, or $`S<37M/4`$ and some $`h_{is}=M`$. Put $`L_{is}=X+iY+sT`$, $`r_{is}=h_{is}\bmod5`$ in $`\{0,1,2,3,4\}`$, and

```math
R=\prod L_{is}^{r_{is}},\qquad
Q=\prod L_{is}^{\lfloor h_{is}/5\rfloor},\qquad P=R Q^5.
```

We will show

```math
Q\in(X^M,Y^M,T^{\lceil(K-24)/5\rceil}). \tag{3}
```

Write $`P\equiv X^{5M}A+Y^{5M}B\pmod{T^K}`$ with $`A,B`$ homogeneous. Choose $`a\in\mathbb F_5`$ so that if some $`h_{is}=M`$ then $`a\ne s`$ for one such pair. Define

```math
Z=\prod_{s\ne a,\ r_{is}\ne0} L_{is}.
```

This product has degree at most 20, and at most 19 if some $`h_{is}=M`$, since $`5\mid M`$. Use three derivations

```math
D_d=X^d\partial_X+Y^d\partial_Y+T^d\partial_T\quad(d=1,5),
  \qquad D_*=Z(\partial_T-a\partial_X).
```

Each kills $`X^{5M},Y^{5M}`$, takes a multiple of $`T^K`$ to a multiple of $`T^{K-1}`$, and sends every factor appearing in $`R`$ to a multiple of itself. Indeed $`D_d L=L^d`$ for these linear forms, while $`D_* L_{is}=(s-a)Z`$. For any one of these derivations $`D`$, write $`DR=W R`$. Since $`P=RQ^5`$, also $`DP=WP`$. The degree of these operations increases by at most 19, or at most 18 in the case with a full residue. Both $`9M+19`$ and $`37M/4+18`$ are below $`10M`$ for $`M\ge25`$. Thus the contributions divisible by $`X^{5M}`$ and by $`Y^{5M}`$ have disjoint monomial supports, giving

```math
DA\equiv W A\pmod{T^{K-1}},
```

and similarly for $`B`$.

It follows that $`(RA_X-AR_X,RA_Y-AR_Y,RA_T-AR_T)`$ is killed modulo $`T^{K-1}`$ by the matrix of coefficients of the three derivations. Its determinant reduces modulo $`T`$ to

```math
Z(X,Y,0)(XY^5-X^5Y)\ne0.
```

The determinant is therefore cancellable modulo $`T^{K-1}`$. In particular $`RA_X-AR_X\equiv0\pmod{T^{K-1}}`$.

We detail the loss in passing from this differential identity to divisibility. Fix a row $`i`$, put $`Y=1`$ and $`w=X+i`$, and work near $`w=T=0`$ in the formal power series ring. Write

```math
R_i=\prod_s(w+sT)^{r_{is}},\qquad
V=\prod_{s:r_{is}>0}(w+sT),\qquad
W=\sum_{s:r_{is}>0}r_{is}V/(w+sT).
```

Set $`r=\deg R_i\le20`$ and $`d=\deg V\le5`$, skipping a row with $`r=0`$. All other rows are units in the local ring. Put $`C=A/(R/R_i)`$ in that ring. Then

```math
V\partial_w C-W C\equiv0\pmod{T^{K-1}},
```

by canceling the factor $`R_i/V`$, which is nonzero modulo $`T`$. For every homogeneous component $`C_k`$ with $`k<K-d`$, the identity $`V\partial_w C_k=W C_k`$ holds exactly since the degree is less than $`K-1`$. For $`C_k\ne0`$, comparing the lowest powers of $`w+sT`$ on the two sides gives the multiplicity of that factor in $`C_k`$ congruent to $`r_{is}`$ modulo five whenever $`r_{is}>0`$. Indeed, writing $`C_k=(w+sT)^a F`$ with $`F`$ coprime to $`w+sT`$, the coefficient after removing the power $`a`$ from the difference of the sides and reducing modulo $`w+sT`$ is $`(a-r_{is})F V/(w+sT)`$. Hence $`R_i\mid C_k`$.

Multiplying back by the other rows shows that all components of $`A`$ below degree $`K-d`$ in $`w,T`$ are divisible by $`R_i`$. Division by $`R_i`$ as a monic polynomial in $`w`$ respects these degrees. Every term of its remainder has $`w`$-degree at most $`r-1`$, hence $`T`$-degree at least

```math
K-d-r+1\ge K-24.
```

After $`Y=1`$ the five row factors are pairwise comaximal modulo $`T^{K-24}`$, since they are so modulo $`T`$ and the image of $`(T)`$ is nilpotent in the quotient. Thus $`R`$ divides $`A`$ there. This divisibility holds before setting $`Y=1`$ as well, since the remainder by the homogeneous monic polynomial $`R`$ in $`X`$ is homogeneous, and each coefficient at a fixed pair of exponents of $`X,T`$ has at most one power of $`Y`$. The same holds for $`B`$.

Now cancel $`R`$ in $`R Q^5\equiv X^{5M}A+Y^{5M}B\pmod{T^{K-24}}`$ after taking out the common factor on the right. This is permitted since $`R`$ is nonzero modulo $`T`$. Frobenius gives (3). The new last exponent is at least $`4(M/5)-5`$, since $`\lceil(4M-29)/5\rceil=4(M/5)-5`$. Also $`\deg Q\le S/5`$, and any exponent equal to $`M`$ becomes $`M/5`$. Thus we may repeat the step under either of the assumptions.

## 3. The small polynomial test

Initially $`S=M(8+\delta)`$ satisfies the required bound in each case. Iterating to $`M=5`$ and weakening the last exponent to 15 gives, in terms of the original $`M`$,

```math
\prod_{i,s}(X+iY+sT)^{b_{is}}\in(X^{25},Y^{25},T^{15}),
  \qquad b_{is}=\lfloor 5h_{is}/M\rfloor\in\{0,\ldots,5\}. \tag{4}
```

If the original $`M=1`$, pull back the forbidden sets by reduction from $`\mathbb Z/25`$ to $`\mathbb Z/5`$. This preserves (1), gives (4) with the same $`b_{is}`$, and leaves all within-cell fractions unchanged.

Write $`a_i=\sum_s b_{is}`$. The unrounded row sum is $`5(t_i+\phi_i)`$, and the loss from rounding the five entries down is less than five. Thus

```math
a_i\ge5t_i-4,\qquad
\sum_i\max(a_i-5t_i,0)\le6,
```

since $`\sum_i5\phi_i<25/4`$. At $`T=0`$ the checker tests every such nonnegative $`a`$ with some $`a_i<5t_i`$. In all 20,384 cases the binary product has a nonzero coefficient with both exponents below 25. Therefore $`a_i=5t_i+v_i`$ with $`v_i\ge0`$ and $`\sum v_i\le6`$.

For each of these 462 choices, the checker tests all arrays in (4) by the following enumeration.

1. Take each row from the five-tuples of integers in $`[0,5]`$ of the required sum. For rows 1 and 2 restrict to lexicographically least cyclic rotations. The substitution $`X\mapsto X+\alpha T`$, $`Y\mapsto Y+\beta T`$ shifts the residues in row $`i`$ by $`\alpha+i\beta`$. It realizes arbitrary rotations of these two rows, preserves the ideal by Frobenius, and preserves both F and U.
2. For each possible row record the coefficients $`p_{ij}`$ through degree five of $`\prod_s(1+sZ)^{b_{is}}`$. Group the row choices by these coefficients, one degree at a time. At step $`d=1,\ldots,5`$ discard exactly those prefixes giving a nonzero coefficient of $`T^d`$ modulo $`(X^{25},Y^{25})`$. That coefficient is

```math
\sum_{\sum d_i=d}\prod_i p_{i,d_i}(X+iY)^{a_i-d_i},
```

where terms with any $`d_i>a_i`$ are omitted. Terms with all $`d_i<d`$ are fixed by the previous prefix. The others are linear in the newly chosen entries.
3. For the remaining 1,564,606 concrete arrays multiply out (4) in full. The surviving 202,064 arrays of type F and 130,634 of type U exhaust the possibilities. A cell is full exactly when $`b_{is}=5`$, and its forbidden fraction is at least $`t_i/5`$ exactly when $`b_{is}\ge t_i`$. Thus this verifies the dichotomy.

## 4. Two points on each horizontal line

Suppose U is possible under the first assumption, $`\delta<1`$. Choose an example with $`n`$ minimal, allowing all forbidden sets and all eight orientations. In this minimization the conditions on the forbidden sets are just (1), the row size conditions and U with $`\delta<1`$.
For each row define the nonnegative numbers

```math
r_i(s)=5h_{is}/M-t_i.
```

Take a grid point $`x,y\in\{0,1,2,3,4\}`$, put $`s_i=(x+c_i y)\bmod 5`$ and $`k_i=\lfloor(x+c_i y)/5\rfloor`$, and write

```math
R(x,y)=\sum_i r_i(s_i).
```

Restrict (1) to $`X=x+5X'`$, $`Y=y+5Y'`$. This gives the same covering for $`X',Y'`$ modulo $`M`$ with row sets

```math
H'_i=\{v\in\mathbb Z/M:s_i+5(v+k_i)\in H_i\}.
```

The new parameters are $`5|H'_i|/M=t_i+r_i(s_i)`$. For every fixed $`y`$,

```math
\sum_x R(x,y)=5\delta<5.
```

Each horizontal line therefore has a **primary point** $`(f(y),y)`$ with $`R<1`$, and a distinct **secondary point** with $`R<5/4`$. This follows since otherwise the other four points would already contribute at least five. We have $`M\ge5`$, as for $`M=1`$ all residues in every positive row of U would be full, violating the size bounds.

By minimality, every primary point gives a child of type F. The five sets of its full residues have sizes exactly $`t_i`$, and cover the child grid modulo five. All cells of the original rows can be indexed by pairs $`(i,s)`$, where a point selects the cell $`(i,s_i)`$ in each row. Write

```math
C_{i,s}=\{z\bmod5:\text{all elements of row }i
\text{ congruent to }s+5z\pmod{25}\text{ belong to }H_i\}.
```

At a point of type F, the five sets $`B_i`$ of the child are exactly $`C_{i,s_i}-k_i`$ by the definition of $`H'_i`$. In particular, different points selecting the same cell must agree on its entire set $`C_{i,s_i}`$ after adding back their respective carries.

Call $`i=2,3,4`$ the heavy indices, since $`t_i`$ is two or three. Whenever a point with $`R<5/4`$ shares a heavy cell with a primary point it too has type F. Indeed the selected cell already has $`t_i`$ full subcells, by the primary cover. Hence the second assumption of the dichotomy applies. If the new child had type U, every other subcell would be forbidden to fraction at least $`t_i/5`$. This gives

```math
r_i(s_i)\ge (5-t_i)t_i/5=6/5,
```

which is impossible since the primary point using the same cell has $`R<1`$. Thus in this situation the secondary sets form a cover with sizes $`t_i`$ and at most one extra element overall. The same reasoning applies at any point sharing a heavy cell with a primary, regardless of the line on which it lies.

## 5. The simultaneous grid check

Here is the finite verification that the preceding conditions on primary and secondary points are impossible. The [grid checker](grids.cpp) uses five-bit masks for subsets of $`\mathbb F_5`$, with $`-1`$ denoting an unknown set. It first lists the 50 **ordinary covers** of the grid with slopes $`i`$ and row sizes $`t_i`$, and the 1,200 **extended covers** allowing at most one extra element. The latter list includes the ordinary covers. It then tries all eight orientations, adding the appropriate carries to each cover to read it as sets $`C_{i,s_i}`$ at the selected point.

### Normalizations

Translation of $`X,Y`$ and multiplication of both by the same unit act on the covering problem, since each projected coordinate is translated and dilated accordingly. These operations give the following reductions.

1. Translate to have $`f(0)=0`$, and take the least function among

```math
g(a(y-b))=a(f(y)-f(b))
```

for $`a\in\mathbb F_5^*`$ and $`b\in\mathbb F_5`$. There are 41 functions left per orientation.
2. At the first primary point $`(0,0)`$ make the averages of $`C_{1,0}`$ and $`C_{2,0}`$ zero in $`\mathbb F_5`$. Indeed translation by $`5A,5B`$ shifts these sets by $`A+c_1 B,A+c_2 B`$, which can be chosen independently.
3. At the second primary point considered by the checker, choose the first unit row with $`s_i\ne0`$. Such a row exists since $`y\ne0`$ there and the slopes are distinct. Multiplication of $`X,Y`$ by $`1+5d`$ shifts each $`C_{i,s}`$ by $`ds`$. Thus we can set the average of this chosen set to zero, preserving the first two normalizations.

### The branches

Assign an ordinary cover at every primary point. Keep the assigned sets for each cell and reject conflicting assignments. First try the packing bound below. If it fails, look for secondary points. We may skip any horizontal line on which some nonprimary point shares no heavy cell with the primaries, since the secondary point might be there. On every remaining line, at least one nonprimary point must admit an extended cover. Branch over all such points and covers consistent with the sets assigned so far. If a line already has a consistent extended cover with all its cells assigned, it imposes no further constraint. A line with no consistent choice rules out the branch.

### Packing bound

Suppose the partial assignment specifies $`m`$ full subcells in total, each a residue of a row modulo 25. Measure forbidden mass in units of $`n/25`$. Its total is

```math
5(8+\delta)<45.
```

For a point $`(a,b)\in(\mathbb Z/25)^2`$, consider the five projected slots $`(i,a+c_i b\bmod25)`$. The sum of the forbidden fractions of these slots is at least one. Indeed uniform lifts of $`a,b`$ to $`X,Y`$ modulo $`n`$ make each projected coordinate uniform in its own slot, and the union in (1) covers every lift.

Thus $`45-m`$ points whose slots avoid the specified full subcells and are disjoint between points suffice for a contradiction. The checker scans the 625 points in a fixed order and takes a point whenever possible. At terminal branches it also tries reordered scans. Each success is a direct packing witness. No conclusion is drawn from a failed scan.

### A final counting bound

Four terminal branches remain. In each the checker finds a cell $`(i,s)`$ with $`|C_{i,s}|>t_i`$, so $`r_i(s)\ge1`$. It also finds ten points of the grid modulo five, allowing repetition, with the following properties.

* Their projections avoid this cell and visit each other cell at most three times.
* Each point shares a heavy cell with a primary point and has no consistent extended cover.

By Section 4 each such point has $`R\ge5/4`$. Since $`\sum_{i,s}r_i(s)=5\delta`$, counting the ten points with multiplicity gives

```math
10\cdot\frac54\le3(5\delta-1)<12,
```

a contradiction. This exhausts the branches. Consequently U cannot occur for $`\delta<1`$.

## 6. Returning to the five-term configuration

A missing progression implies (1), hence F. Undoing the initial shifts in the rows, at least $`t_i`$ whole residue classes modulo 25 in each unit row are missing from $`E`$. The [coefficient checker](coefficients.cpp) takes all $`5\cdot10\cdot10\cdot10=5{,}000`$ choices of those classes. In every case it finds $`z\equiv0\pmod5`$ and a unit $`h`$ modulo 25 for which the five terms $`z+\{-1,1,2,3,4\}h`$ avoid the chosen classes. The five positions are distinct modulo 25, including the two that differ by $`5h`$. Lift $`z,h`$ uniformly and independently to the original group. Every position is uniform in its own class, and all omissions beyond the chosen classes have total size $`\delta M<M`$. A union bound gives the required configuration in $`E`$. This proves the theorem.

## Replay

Run both checks from this directory.

```sh
c++ -O3 -std=c++17 coefficients.cpp -o ./check-coefficients
./check-coefficients
c++ -O3 -std=c++17 grids.cpp -o ./check-grids
./check-grids
```

The expected output is

```text
20384 binary reductions
5000 omitted-cell patterns
462 degree profiles, prefix counts 94526 1063066 1484377 1232025 860623
1564606 row arrays, F 202064, U 130634
PASS
50 ordinary covers, 1200 extended
328 normalized transversals, 20043968 primary assignments
495735 terminal branches, 330796 inconsistent branches
20505533 direct packings, 1365 reordered packings, 4 congestion tests
PASS
```

OpenAI Codex and collaborating AI agents developed this argument and the exact checks under human direction. The [repository license](../../../../../LICENSE) covers the code and excludes the written mathematics.
