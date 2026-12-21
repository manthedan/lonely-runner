# Five directions above density 78/125

**AI-assisted computational preprint for independent review, 16 December 2026.**

**Theorem.** Let $`G`$ be cyclic of order a positive power of five. Suppose $`E\subseteq G`$ meets every class modulo five and has density greater than $`78/125`$. The [finite test](../../README.md#a-finite-question) accepts the law assigning mass $`4/15`$ to the multiples of five, uniformly there and uniformly on the units.

We use [eight progressions](../history.md), [paired four-point configurations](../pair-history.md), [a five-point configuration among the units](../unit-history.md), and [concentration of the omissions](../six/README.md). The new part is a rigidity statement for a covering by five linear projections.

## 1. The covering problem

The eight-progression result settles $`G`$ of order five. Otherwise put $`|G|=5n=25M`$. If all eight progressions occur, the same result proves the theorem. A missing progression gives a covering as in [§1 of the ternary descent](../descent/README.md)

```math
\forall X,Y\in\mathbb Z/n,\qquad X+c_i Y\in H_i\quad
\text{for some }i\in\{0,1,2,3,4\}.
```

The integer slopes $`c_i`$ are five consecutive integers in an order with $`c_i`$ affine in $`i`$ modulo five and all residues distinct. The row $`H_i`$ is the set of omissions from first class $`i`$ after removing its low digit and translating. Below we allow any such slopes and any $`H_i`$ with $`|H_i|<n`$.

Put

```math
d_i=|H_i|/M,\qquad p_i=\lfloor d_i\rfloor,\qquad W=\sum_i d_i.
```

The density hypothesis gives $`W<9.4`$. A cell $`(i,s)`$ denotes one residue $`s`$ modulo five in row $`i`$. It has $`h_{is}`$ elements of $`H_i`$, and is full when $`h_{is}=M`$.

A **minimum profile** is an affine permutation of $`01223`$ or $`01331`$, with strings standing for vectors of integers indexed from zero. If $`p`$ dominates a minimum profile coordinatewise, fix one such baseline $`t`$. Otherwise §3 will give $`\sum p_i=9`$ and we take $`t=p`$. In the latter case we exclude the affine orbit of $`11124`$.

To see why that orbit needs no further treatment, suppose first $`p_0\ge2`$. Then the four unit omissions total less than $`(9.4-2)/5<3/2`$ in units of one first class, so the unit configuration applies. Otherwise $`p_0=1`$ and $`p_i=4`$ for some unit class. The three remaining unit omissions total less than $`(9.4-1-4)/5<1`$, giving the paired configuration. Here and below a feasible mass $`3/11`$ implies $`4/15`$ by interpolation with the uniform law.

For the other profiles we will prove that the numbers of full cells dominate $`t`$ and those full cells cover the grid modulo five. Thus there are either eight full cells with at most three per row, or nine with at most four per row. Undoing the translations leaves fewer than $`1.4M`$ or $`0.4M`$ other omissions, respectively. The concentration result gives the theorem in both cases.

## 2. A sharper polynomial descent

We need a bound also for certain child coverings. In addition to $`W<9.4`$, allow

```math
W<9.36+k/25,\qquad k\in\{2,3,4\},
```

when at least $`k`$ full cells are specified. In either case we claim

```math
\prod_{i,s}(X+iY+sT)^{b_{is}}\in(X^{25},Y^{25},T^{15}),
  \qquad b_{is}=\lfloor5h_{is}/M\rfloor, \tag{1}
```

over $`\mathbb F_5`$.

We use [§§2–3 of the ternary descent](../descent/README.md), replacing the degree separation argument as follows. The affine change from $`c_i`$ to $`i`$ modulo five is absorbed by an invertible linear substitution in $`X,Y`$. At a descent step $`M\ge25`$, $`L_{is}=X+iY+sT`$, $`P=\prod L_{is}^{h_{is}}`$, $`S=\deg P`$, and

```math
P\equiv X^{5M}A+Y^{5M}B\pmod{T^K},
  \qquad K\ge4M-5.
```

The exponents here denote the current values, so $`S<9.4M`$ or $`S<(9.36+k/25)M`$. The specified full exponents, if used, remain full after each division by five. In the unconditional case put $`k=0`$ for the following derivation.

Choose $`a\in\mathbb F_5`$ outside the at most $`k`$ second indices of the specified full cells. Take

```math
Z=\prod_{\substack{s\ne a\\(i,s)\ \text{not specified}}}L_{is},
  \qquad D_*=Z(\partial_T-a\partial_X).
```

Now $`\deg Z=20-k`$. All factors with exponent nonzero modulo five are tangent to $`D_*`$, since $`5\mid M`$ and each specified exponent is $`M`$. Use also $`D_j=X^j\partial_X+Y^j\partial_Y+T^j\partial_T`$ for $`j=1,5`$. For each such derivation write $`DP=W_D P`$. As in the earlier argument

```math
X^{5M}(DA-W_D A)+Y^{5M}(DB-W_D B)\equiv0\pmod{T^{K-1}}.
```

We need each parenthesis to vanish modulo $`T^{K-1}`$. Disjoint degrees suffice for $`D_1,D_5`$, since $`S+4<10M`$, and for $`D_*`$ if $`M\ge125`$ since $`S+19<10M`$.

At $`M=25`$ use the stronger local argument below. Modulo $`T^{K-1}`$ the first parenthesis is divisible by $`Y^{125}`$, and the second by $`X^{125}`$. Thus for $`D=D_*`$ we have

```math
D_* A-W_{D_*} A\equiv Y^{125}J\pmod{T^{K-1}},
  \qquad \deg J=S+19-k-250,
```

with $`J`$ homogeneous and negative degree meaning zero. Put $`Y=1`$ and take an index $`i`$ in which no full exponent was specified. There is one since $`k\le4`$. At $`(X,T)=(-i,0)`$, $`Z`$ vanishes to order at least four and

```math
W_{D_*}=\sum_{L_{js}\mid Z}h_{js}(s-a)Z/L_{js}
```

to order at least three. Thus $`J(X,1,T)`$ has order at least three there. Terms divisible by $`T^{K-1}`$ do not affect these orders since $`K-1\ge94`$. In the conditional case $`S<234+k`$ gives $`\deg J\le2`$, so $`J=0`$.

In the unconditional case the only remaining possibility is $`S=234`$, $`\deg J=3`$. Since five does not divide $`S`$, some row total $`\sum_s h_{is}`$ is nonzero modulo five. At $`(-i,1,0)`$ the derivation $`D_5`$ acts on $`A`$ as multiplication by its degree $`S-125`$, by Euler's identity. At the same point $`W_{D_5}=\sum_{j,s}h_{js}L_{js}^4`$ has value $`S-\sum_s h_{is}`$. The already proved $`D_5`$ relation forces $`A`$ to vanish at this point. Consequently $`J(X,1,T)`$ has order at least four, again impossible unless $`J=0`$.

Once the first parenthesis vanishes, the joint identity forces the second to vanish too, since $`Y^{125}`$ is cancellable modulo $`T^{K-1}`$. This avoids any division at $`X=0`$. The determinant and local multiplicity steps of the earlier descent are unchanged, with $`Z(X,Y,0)(XY^5-X^5Y)\ne0`$ as before. Their parameter loss of at most 24 gives (1). For $`M=1`$ one pulls back the cover from order five to order 25.

## 3. Two possibilities at small weight

Under $`W<9.4`$, outside the excluded orbit, exactly one of the following holds.

* **F.** The full cell counts dominate $`t`$ and the full cells cover the grid modulo five.
* **U.** Every cell in row $`i`$ has forbidden fraction at least $`t_i/5`$.

The same conclusion holds under the conditional bound from §2 when $`p`$ dominates the prescribed minimum profile $`t`$, or when $`p=t`$ is affinely equivalent to $`11232`$ or $`12222`$.

Write $`a_i=\sum_s b_{is}`$ and $`q_i=\lfloor a_i/5\rfloor`$. Then $`a_i<25`$, $`a_i\le5d_i`$, and $`p\ge q`$. In the unconditional case $`\sum a_i\le46`$. At $`T=0`$ the [coefficient checker](coefficients.cpp) tests all 2,020,160 degree vectors obeying these bounds with $`a_i\ge0`$. The binary vanishing in (1) implies that $`q`$ is a minimum profile or has sum nine. This proves the assertion on the choice of baseline in §1, as $`\sum p_i\le9`$.

In both cases $`\sum a_i\le47`$. For a minimum baseline $`t`$, $`\sum_i(a_i-5t_i)_+\le7`$, since $`5(W-8)<7.6`$. In the binary test through total degree 46, this inequality and vanishing force $`q\ge t`$. At degree 47 the same follows immediately by summing. For a baseline of weight nine we have $`q=p=t`$ through degree 46, since no minimum profile lies below $`t`$. At degree 47, $`\sum_i(a_i-5t_i)_+\le2`$ gives $`q\ge t`$ and again equality.

It remains to test $`a_i=5t_i+v_i`$ with $`v_i\ge0`$ through the stated degree limits. Besides the two minimum profiles the remaining affine representatives are

```math
\begin{array}{rrrrrr}
  00144&00234&00243&00324&00333&00414\\
  01134&01143&01242&01422&11232&12222.
\end{array}
```

The checker generates this list. For each degree vector it uses least cyclic rotations of two rows, the prefix test through degree five in $`T`$, then full multiplication in (1), as in the earlier descent. Affine changes of row indices preserve the ideal by Frobenius.

Put $`B_i=\{s:b_{is}=5\}`$ and $`m_i=\min_s b_{is}`$. Four exceptional arrays at total degree 47 have weight-nine baseline and fewer than two full cells, outside the conditional hypothesis at this degree. After those are excluded, exactly one of the vectors $`(|B_i|)_i`$ and $`(m_i)_i`$ has sum nine or is a minimum profile, and that vector dominates $`t`$. Eight full cells are checked to cover the grid modulo five. For nine full cells, 1,836 arrays fail the same grid test. They cannot describe a covering since the remaining forbidden sets have total size below $`M`$ and uniform lifts of an uncovered point give a contradiction. This proves the dichotomy. It also gives a useful lower bound. Any such five-direction cover with no whole row needs total relative row size at least $`8/5`$, since a smaller total would have $`W<8`$.

## 4. The nested grids

Assume U holds and choose a counterexample to the asserted full-cell conclusion of §1 with $`n`$ least for these slopes and baseline $`t`$. In the weight-eight case we include all profiles $`p\ge t`$ throughout. We have $`M\ge5`$, since $`M=1`$ would make every positive row entirely full under U. Write $`w=\sum t_i`$, either eight or nine. Set

```math
r_i(s)=5h_{is}/M-t_i\ge0,\qquad
\sum_{i,s} r_i(s)=5(W-w)<47-5w.
```

For a low point $`(x,y)`$ modulo five let $`s_i=(x+c_i y)\bmod5`$ and $`k_i=\lfloor(x+c_i y)/5\rfloor`$ using representatives from zero to four. Put $`R(x,y)=\sum_i r_i(s_i)`$. Taking $`X=x+5X'`$, $`Y=y+5Y'`$ gives a child covering of order $`M`$ with $`d'_i=t_i+r_i(s_i)`$ and $`W'=w+R`$. Define the mask

```math
C_{i,s}=\{z\bmod5:\text{every element congruent to }s+5z
\pmod{25}\text{ belongs to }H_i\}.
```

The full cells of the child are $`C_{i,s_i}-k_i`$. If $`R<9.4-w`$, all child rows have $`d'_i<5`$ and the child still uses the same baseline. By minimality its full cells must cover the child grid with counts dominating $`t`$.

A **slot** is one residue modulo 25 within a row. Its weight is the fraction of that slot belonging to $`H_i`$. The total over all slots is $`5W<47`$. A point modulo 25 projects to one slot in each row. These weights sum to at least one by uniform lifting. We use two further facts.

* **Deletion.** If any one projected slot is nonfull, the other four weights alone sum to at least one. Fix a value of that projection outside its forbidden set and vary $`Y`$ uniformly in its residue modulo 25. The other projections are uniform in their own slots, since the slopes differ by units.
* **Uncovered points.** If every projected slot is nonfull, their weights sum to at least $`8/5`$. The further lifts give a covering of order $`n/25`$ with no whole row, so the bound from §3 applies. If $`n=25`$ an uncovered point would itself violate the covering.

### Demands on the 25 low cells

For a cell $`j=(i,s)`$ define

```math
e_j=(|C_{i,s}|-t_i)_+,\qquad
L=\{(i,s): |C_{i,s}|<t_i\},\qquad
z_j=25(r_i(s)-e_j)\ge0.
```

Call cells in $`L`$ deficient and $`e_j`$ the excess. With $`b=\sum_j e_j`$ the residual budget is

```math
\sum_j z_j < B=25(47-5w-b).
```

Outside $`L`$ the total weight of nonfull slots in cell $`j`$ equals $`z_j/25`$.

For a low point $`q=(x,y)`$ let $`P_q`$ be its five selected cells and write

```math
a=|P_q\cap L|,\quad h=\sum_{j\in P_q} e_j,\qquad
Z(q)=\sum_{j\in P_q} z_j=25(R(q)-h).
```

A **gap** at a low point means its full subcells do not cover the child grid. We will use the following demands.

1. If $`a>0`$ then $`R\ge9.4-w`$ by minimality, so $`Z(q)\ge25(9.4-w-h)`$.
2. Suppose $`a=1`$ and $`h=0`$, or $`a=1`$, $`h=1`$ and $`w=8`$. The child full cells cannot cover. Their total is at most eight, and equality could give a covering only at a minimum profile. This would be a minimum profile strictly below the weight-nine baseline, or a move of one entry between distinct rows of the weight-eight baseline. The latter never yields another minimum profile, as checked directly. At a point missed by the full subcells, delete the projection in the deficient cell $`j`$. This gives

```math
\sum_{i\in P_q\setminus\{j\}}z_i\ge25.
```

3. At a gap with $`a=0`$ the two slot bounds imply $`Z(q)\ge40`$ and $`\sum_{i\in P_q\setminus\{j\}}z_i\ge25`$ for every $`j\in P_q`$.

The [low-grid checker](low.hpp) first uses two quick counts. Let $`D_q`$ be a lower bound on $`Z(q)`$ from the applicable demands, including 25 in step 2. On each horizontal line the $`D_q`$ sum to less than $`B`$. Also consider the five points selecting cell $`j`$. At points where step 2 deletes $`j`$, use that demand instead of $`D_q`$. These demands sum to less than $`B`$ since all cells outside $`j`$ are disjoint between the five points. Add the positive $`D_q`$ demands for the remaining points. If $`m`$ of them were added and the combined right side is $`A\ge B`$, we must have $`m\ge2`$ and

```math
z_j>(A-B)/(m-1).
```

The resulting lower bounds on all $`z_j`$ must sum to less than $`B`$. Multiplication by 12 clears the denominators.

## 5. Weight nine

Here $`b\le1`$. The checker tries all nonempty deficit sets $`L`$, allowing any rows. With one excess it can be placed in cell $`(0,0)`$ for these initial counts, by translating and shearing the low grid. The counts at this stage use only the incidence of the projections, with all five slopes present. A point selecting the excess receives no lower bound at this stage.

Only 100 patterns survive. Each has no excess and two deficient cells in each row. Thus $`t_i>0`$ for every $`i`$, leaving only $`11232`$ and $`12222`$ on the list in §3. At a point with $`a>0`$ put

```math
k=\min\left(4,\sum_{(i,s)\in P_q\setminus L}t_i\right).
```

If $`k\ge2`$ strengthen the demand to $`Z(q)\ge9+k`$. If this inequality failed we would have $`R<0.36+k/25`$, placing the child in the conditional range of §3. Its floor profile would equal $`t`$ and at least $`k`$ full child cells are already known. F is impossible at a deficient cell. In U any selected nondeficient positive row would require $`r_i(s_i)\ge t_i(5-t_i)/5\ge0.8`$, impossible here. In all 100 patterns one horizontal line now has demands totaling at least 50, which contradicts the budget. This excludes nonempty $`L`$.

If $`L`$ is empty and $`b=1`$, the total outside full slots is less than one and every child grid must be covered by full subcells. Translate the excess cell to residue zero of its own row. If this makes an entire row of a child full, there is no need to test that point. When $`b=0`$ the residual is less than two. Two points modulo 25 missed by full slots would share at most one projected slot. Deleting any such shared slot leaves disjoint demands totaling at least two. Hence all child grids except possibly one must be covered. We may take the possible exception to be $`(0,0)`$.

The simultaneous mask test in §7 rules out these possibilities for all twelve profiles, all twenty slope choices and the six cases of no excess or one excess in a specified row.

## 6. Weight eight

Here $`t=01223`$ or $`01331`$ after relabeling the rows. Call a low point **ordinary** if its child full cells cover with sizes exactly $`t_i`$, and **extended** if they cover with sizes $`t_i`$ and one extra overall. A point with $`R<1.4`$ is ordinary or extended by minimality. Each horizontal line has such a point since $`\sum_xR(x,y)<7`$.

If every horizontal line contains an ordinary point, take one per line and apply the transversal test of §7. Otherwise translate a line without ordinary points to $`y=0`$. Its five costs $`R`$ are all at least one, and at least one point is extended. Therefore every point of $`y=0`$ selects at most two excess units, and at most one point selects two. At $`y=0`$ all five selected cells have the same residue $`s=x`$. Thus we can enumerate excess patterns by specifying for each $`s`$ a row, no row, or an unordered pair of rows allowing repetition. We keep the least word under $`s\mapsto as+c`$, $`a\ne0`$, using translation and a common dilation preserving this line. For each pattern try every set $`L`$ in positive rows disjoint from the excess cells.

For a point with $`a>0`$, $`h\le1`$ and $`4-a+h\ge2`$, put

```math
k=\min\left(4,h+\sum_{(i,s)\in P_q\setminus L}t_i\right).
```

Now $`k\ge2`$ and we have the additional demand

```math
Z(q)\ge34+k-25h.
```

Indeed, failure would give $`R<1.36+k/25`$, so §3 applies to the child. It has at least $`k`$ full cells, each row has $`d_i'<5`$ and its floor profile dominates $`t`$. F is impossible by the deficit. In U every selected positive row outside $`L`$ costs at least $`t_i(5-t_i)/5\ge0.8`$. If such a row has an excess it costs at least $`1+t_i(4-t_i)/5\ge1.6`$. An excess in row zero costs at least one. With $`4-a`$ positive rows outside $`L`$, these costs contradict $`R<1.52`$.

At $`y=0`$ every point with $`a=h=0`$ is a gap. Apply the counts of §4, retaining at least one possible ordinary or extended point on each line. The remaining candidates for a required mask cover are all points with $`a=0`$, $`h\le1`$ other than those forced gaps. Branch into gap or cover for these candidates and impose the corresponding gap demands. Only a branch with at least one cover per horizontal line is needed. For the same excess and deficit data we need test only inclusion-minimal retained sets of required covers.

### Two pruning rules

When $`L`$ is empty and $`b\ge4`$, there are at most $`6-b`$ gaps in total. Indeed the residual outside full subcells is less than $`7-b\le3`$. For any three distinct points modulo 25, deleting at most one coordinate from each can make their projections disjoint. Delete a common slot from all three if present. Otherwise orient the three pairs cyclically and delete from each point its possible common slot with the next. The same argument applies to two points. Thus $`7-b`$ uncovered points would contradict the budget. The mandatory gaps at $`y=0`$ leave at most one further gap to try, since at least $`5-b`$ points there have no excess. When one further gap is allowed, dropping an arbitrary candidate also covers the possibility that no further gap occurs.

For all other patterns the checker may rule out a branch by adding nonnegative integer multiples of the demands. It verifies the result against the original demands before pruning. If the largest total coefficient at any cell is at most $`D>0`$ and the combined right side is at least $`DB`$, the demands contradict $`\sum z_j<B`$.

An integer simplex tableau proposes the multipliers, with one column for each demand's incidence vector and one slack column per cell. The system has 25 rows with right side all ones. Each pivot keeps the determinant-scaled inverse basis times the full tableau, including the right side. To see that signed 64-bit arithmetic suffices, each column has Euclidean norm at most $`\sqrt5`$, except the right side of norm five. Hadamard's inequality bounds the basis determinant and ordinary entries by $`5^{25/2}`$ and right-side entries by $`5^{13}`$. The products and differences before exact division are below $`2(5^{13})^2<2^{63}`$. Costs are at most 40. No inference of feasibility is made when this search does not rule out a branch.

## 7. Simultaneous masks and packing

The [mask checker](masks.hpp) uses one five-bit mask for each cell, with $`-1`$ for an unknown mask. At a required point it enumerates all covers of the child grid modulo five with the specified sizes and adds back the carries $`k_i`$ of §4. It never enlarges an assigned mask. Choices for the same cell have to agree exactly.

After the affine relabeling, subtract the constant term of the slope map modulo five from every slope. This translates $`X`$ by a multiple of $`Y`$. A further common shift by a multiple of five puts the slopes in $`[e-2,e+2]`$, $`0\le e\le4`$. Thus $`u c_i\equiv i\pmod5`$ for $`u\in\{1,2,3,4\}`$, giving the twenty choices. In the low-grid cost checks the projections are written $`x+iy`$ by rescaling $`y`$. The mask search uses the actual coordinate $`uy`$ modulo five when calculating carries.

### Common search

For each pattern of required covers, try an incomplete point with the fewest compatible choices. Fully specified points are also tested for consistency. At the first point tried, the averages in $`\mathbb F_5`$ of the first two positive rows' masks may both be set to zero by translating $`X,Y`$ by $`5A,5B`$. All such masks used here have sizes from one to four. If the first point's projections are $`s_i^0`$, the transformation

```math
X\mapsto X+5d(X-x_0),\qquad Y\mapsto Y+5d(Y-y_0)
```

shifts each mask $`C_{i,s}`$ by $`d(s-s_i^0)`$, preserving all first-point masks and all counts. At the second point choose the first positive row with projection different from $`s_i^0`$ and set its mask average to zero in this way. There is such a row since at most one projection agrees between different points. For any consistent assignment to all required points, use the packing bound below.

### Transversal search

For the first case of §6 take an ordinary point $`(f(y),y)`$ on each line. Translate so that $`f(0)=0`$ and use the least function among

```math
g(a(y-b))=a(f(y)-f(b)),\qquad a\ne0,\quad b\in\mathbb F_5.
```

These transformations are translations and common unit dilations on the covering problem. For each of the 41 functions per orientation, start at the origin, choose the other points in order of greatest overlap with already assigned cells, use the same mask normalizations, and apply the packing bound to every compatible assignment.

### Packing bound

Suppose the masks assigned so far specify $`m`$ full slots. At points modulo 25 whose projections avoid those slots, §4 gives a sum of weights at least one. One projection identified as nonfull by the assigned masks can be deleted. Take any multiset of $`N`$ such points with at most one permitted deletion per occurrence. If no remaining slot occurs more than $`D`$ times and $`N\ge D(47-m)`$, with $`N,D>0`$, the total weight is at least $`m+N/D\ge47`$. This contradicts $`5W<47`$.

The checker first tries disjoint packings, allowing a single collision to be deleted when the repeated slot is known nonfull. It tries some different orders if needed. It then tries repeated points, selecting a low-cost inequality at each step with prices increasing with slot usage. The acceptance criterion is always the exact integer counting bound. If the packing search fails, the checker may choose an unassigned cell and prove the bound for each of its 32 possible masks separately. Every assignment in the two searches is either inconsistent or ruled out by these counts. Thus U is impossible at both weights, proving the theorem.

## Replay

Run in this directory. The second includes both local headers.

```sh
c++ -std=c++20 -O3 coefficients.cpp -o ./five624-coeff
./five624-coeff
c++ -std=c++20 -O3 grids.cpp -o ./five624-grids
./five624-grids
```

Expected output

```text
2020160 binary profiles, 30 minimum profiles
14 row orbits, 1686 degree profiles, prefix counts 449454 9226075 20453408 11696490 9232342
10934248 row arrays, F 1393800, U 1006364, noncovering F 1836, outside conditional range 4
PASS
100 final nonempty deficit patterns at weight nine, all excluded
1440 weight-nine mask problems, 322688 nodes
01223 has 38249 residual patterns
01331 has 38293 residual patterns
1052901376 weight-eight counts, 712985 packing LP checks
1532280 total mask problems, 18338308 nodes
1640 normalized transversals, 100310000 assignments
100240115 direct, 43641 reordered, 31090 congestion, 122 split
PASS
```

OpenAI Codex and collaborating AI agents developed the argument and checks under human direction. The [project license](../../../../../LICENSE) covers the code and excludes the written mathematics.
