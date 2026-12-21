# Scaling on a residue class and a real interval

[Inverse theorem](inverse.md) · [Main statements](README.md)

Take the degree-pruned graph of [Inverse §5](inverse.md#5-completion). We prove that a translated integer progression of length $`N^{1+o(1)}`$ contains $`N^{1-o(1)}`$ vertices of one side. We retain the loss convention of that chapter until §4.

For $`x\in X`$ put $`T_x=t+bx\asymp_* NH^2`$. The number of vertices with specified $`x\bmod c`$ and $`T_x`$ in an interval of length $`\lesssim NHc`$ is $`\lesssim V`$ by the local multiplicity bound. For $`y\in Y`$ a specified residue modulo $`b`$ suffices for this multiplicity bound. Also $`|x|,|y|\lesssim NH`$.

## 1. The auxiliary primes

Passing to subsequences, either $`V\lesssim1`$ or $`V\ge D^\epsilon`$ for some fixed $`\epsilon>0`$. In the first case use $`L=1`$ alone. In the second take primes $`L\in[V,2V]`$ not dividing $`bc`$.

For $`\gtrsim V`$ choices of $`L`$, we may delete vertices and edges retaining $`\gtrsim N^2`$ edges, so that

* each $`x\bmod c`$ and bin of $`T_x`$ has multiplicity $`\lesssim1`$ within each class of $`x\bmod L`$,
* each $`y\bmod b`$ has multiplicity $`\lesssim1`$ within each class of $`y\bmod L`$,
* every edge has $`(p,L)=1`$ in its fixed representation.

Indeed these conditions hold already for $`L=1`$ in the first case. Otherwise there are $`\gtrsim V`$ primes by the prime number theorem and $`\log N\lesssim1`$. At most $`\lesssim NV`$ pairs of different vertices on each side are equal in the original classes, including the bin on $`X`$. For any such pair, only $`\lesssim1`$ primes also divide the difference. The same divisor bound applies to each $`p`$. Thus for a positive proportion of primes the total further collisions number $`\lesssim N`$ and $`\lesssim N^2/V`$ edges violate the last condition. Delete all classes of excessive multiplicity with a sufficiently large cutoff $`D^{o(1)}`$ and delete those edges. The costs are negligible since each vertex has degree $`\lesssim N`$. All bounds can be taken uniform on the retained primes.

Fix such an $`L`$. Retain $`\gtrsim N^2`$ edges with the two small gcds $`h_c=(T_x,c)`$ and $`h_b=(t+cy,b)`$ fixed. Use the unit residues

```math
C=c/h_c,\quad B=b/h_b,\qquad
u_x=T_x/h_c\bmod C,\quad v_y=(t+cy)/h_b\bmod B.
```

A unit residue modulo one simply has one possible value. Given $`h_c`$, $`u_x`$ specifies $`x\bmod c`$, and similarly $`v_y`$ specifies $`y\bmod b`$. The number of vertices in each class modulo $`L`$ is $`\lesssim H`$ on either side. On $`X`$ use the $`\lesssim H/c`$ possible bins and $`c`$ residues.

## 2. Pairing with a real bound on the shift

Follow the [restricted Cauchy argument](../interior-lifts/inverse.md#4-pairing-and-the-restricted-cauchy-inequality). Pair edges represented with the same $`fz`$, obtaining $`\gtrsim N^2 P V`$ ordered pairs by Cauchy since there are $`\lesssim ND`$ values. We may require both multipliers to have size $`\asymp_* P`$ and gcd $`\lesssim1`$. Indeed the cost of a multiplier below $`P/K`$ or a gcd above $`K`$ is $`\lesssim ND V^2P^2/K`$ by the product multiplicity and summation over common divisors. Take $`K=D^{o(1)}`$ sufficiently large. Divide out the gcd and write $`p,q`$ for the resulting multipliers. They satisfy

```math
q(T_x+cy)=p(T_{x'}+cy'),\qquad
q u_x=p u_{x'}\bmod C,\quad q v_y=p v_{y'}\bmod B.
```

By coprimality $`p,q`$ are units modulo $`BC`$ and still coprime to $`L`$. For fixed $`p,q`$ let $`A_j`$ count pairs $`x,x'`$ satisfying the first modular equality and $`qT_x-pT_{x'}=cj`$, and $`B_j`$ count pairs $`y,y'`$ satisfying the second modular equality and $`p y'-q y=j`$. In both counts impose

```math
|j|\le R NH(p+q).
```

No original vertex quadruple is counted twice in the paired lower bound because representations were fixed. Thus $`\sum A_j B_j\gtrsim N^2PV`$ summed over $`p,q,j`$. For fixed $`p,q`$ both $`\sum_j A_j`$ and $`\sum_j B_j`$ are $`\lesssim NV`$. On $`X`$, given $`x`$, we know both the residue of $`x'`$ and an interval of length $`\lesssim NHc`$ for $`T_{x'}`$ by the bound on $`j`$. On $`Y`$ use the residue alone.

One side therefore has sum of squares $`\gtrsim N^2PV`$. For $`X`$, require in the squared counts that $`x_1\equiv x_2\bmod L`$ on the first vertices of the two pairs. This costs at most $`L`$ by Cauchy. The diagonal costs $`\lesssim NVP^2`$, negligible since $`VP/N=1/D`$. Thus we have $`\gtrsim N^2 P`$ choices with

```math
\begin{gathered}
x_1\ne x_2,\quad x_1\equiv x_2\bmod L,\qquad
x'_1\ne x'_2,\quad x'_1\equiv x'_2\bmod L,\\
q(x_1-x_2)=p(x'_1-x'_2),\qquad
q u_{x_i}=p u_{x'_i}\bmod C,\qquad
|q T_{x_i}-p T_{x'_i}|\lesssim P NHc.
\end{gathered} \tag{5}
```

Here we used $`(p,L)=1`$. If instead the large sum of squares is on $`Y`$, use the analogous argument with $`Y,v_y,B`$ and no final real inequality. This gives the purely modular case of the proof below.

## 3. Edge types

On $`X`$, for each ordered pair of different vertices $`x,x'`$ in one class modulo $`L`$ and each allowed $`p\asymp_* P`$ dividing $`x-x'`$, put

```math
w=\frac{x-x'}{Lp},\qquad r=\frac{u_x}{p},\quad s=\frac{u_{x'}}p
  \quad\bmod C.
```

Require $`(p,LC)=1`$. Include two more entries $`r_*,s_*`$ in the type, obtained by rounding the respective positive numbers

```math
\frac{P T_x}{p NH^2},\qquad
  \frac{P T_{x'}}{p NH^2}
```

up to the next multiples of $`c/H`$, allowing equality. Both are $`\asymp_*1`$. On $`Y`$ use the same construction with $`B`$ as modulus, omitting the real entries.

Write $`R(T)`$ for the occurrence count of type $`T`$. We have

```math
\sum_T R(T)\lesssim NH,\qquad
\max_T R(T)\lesssim VP,\qquad
\sum_T R(T)^2\gtrsim N^2P. \tag{6}
```

For the first bound each vertex has $`\lesssim H`$ partners and each difference $`\lesssim1`$ divisors. For the second, a type and scale determine the two residues and intervals of length $`\lesssim NHc`$ on $`X`$, leaving $`\lesssim1`$ choices per class. For the third, pair the occurrences at scales $`p,q`$ given by (5). These determine all the data including $`j`$. Their types agree in all discrete entries, and the corresponding rounded real entries differ by $`\lesssim c/H`$ by the last inequality in (5). Each type has only $`\lesssim1`$ such neighbors, with this bound also in reverse. The inequality $`2ab\le a^2+b^2`$ therefore gives the last assertion. On $`Y`$ the two types agree exactly.

Retain types with $`R(T)\ge VP/K`$ for a sufficiently large $`K=D^{o(1)}`$. By (6) they have $`\gtrsim NH`$ occurrences and number at most $`\lesssim HD`$. To a type on $`X`$ associate the two ratios $`s/r\bmod C`$ and $`s_*/r_*`$, rounding the latter to bins of width $`c/H`$. On $`Y`$ use just the ratio modulo $`B`$. A given ratio record has $`\lesssim N`$ occurrences. In fact given $`x`$ the record specifies $`x'\bmod c`$ and an interval of length $`\lesssim NHc`$ for $`T_{x'}`$, using $`T_{x'}/T_x=s_*/r_*+O(D^{o(1)}c/H)`$. Thus there are $`\lesssim1`$ choices of $`x'`$ in the class of $`x`$, then $`\lesssim1`$ scales.

Drop ratio records with more than $`D^3`$ retained types. Drop also all occurrences whose reversal was dropped. Reversal interchanges the two real entries and the two residue entries and negates $`w`$, so it preserves the popularity test. At most $`\lesssim H/D^2`$ records cost $`\lesssim NH/D^2`$ occurrences before reversal, hence this loss is negligible. Choose one scale on each remaining unordered pair and keep both orientations. The resulting simple graph has $`\gtrsim NH`$ edges within classes modulo $`L`$.

## 4. A tube for the scale vectors

We now allow $`N^{o(1)}`$ losses. Use $`X`$ for the selected side in either case. The graph has at least $`VH^4N^{-o(1)}`$ ordered simple four-cycles. Indeed the vertex sets in each class have size at most $`HN^{o(1)}`$. With $`e`$ edges in one class, Cauchy twice on degrees and codegrees gives at least $`e^4 H^{-4}N^{-o(1)}`$ closed walks. Sum by convexity, subtracting $`O(VH^3N^{o(1)})`$ walks with repetitions.

Write $`T_i`$ for the oriented type from $`x_i`$ to $`x_{i+1}`$ at scale $`p_i`$, with indices read cyclically modulo four. The modular ratios multiply to one. Where we also have real ratios, their product equals one up to $`N^{o(1)}c/H`$, since the underlying real ratios telescope and their sizes and inverses are at most $`N^{o(1)}`$. Thus the first three types leave only $`N^{o(1)}`$ choices for the last ratio record and therefore for the last type. At most $`H^3N^{o(1)}`$ type tuples occur. Retain tuples supporting at least $`VH N^{-o(1)}`$ cycles apiece, using half the average as threshold.

For any such tuple the scale vectors satisfy

```math
\sum_i w_i p_i=0,\qquad
s_i p_i=r_{i+1}p_{i+1}\bmod C,\qquad
|s_{*,i} p_i-r_{*,i+1}p_{i+1}|\le cN^{o(1)}. \tag{7}
```

The purely modular version replaces $`C`$ by $`B`$ and omits the real inequality. In either version there are at least $`H N^{-o(1)}`$ distinct vectors. Indeed a vector gives the residues and, in the mixed case, the bins up to $`N^{o(1)}`$ choices, hence at most $`N^{o(1)}`$ cycles per class.

The rational span $`U_0`$ has dimension $`1\le k\le3`$ by the first identity in (7). We claim that its primitive Plücker coordinates have size at most $`N^{o(1)}`$. Here is the extra step for unequal moduli. In the mixed case all the points, including the origin, lie in a tube of radius $`cN^{o(1)}`$ about a line, inside a ball of radius $`H N^{o(1)}`$. Indeed solve the successive real inequalities in (7) for the last three coordinates in terms of the first. The ratios and reciprocals used are all $`N^{o(1)}`$. Project orthogonally to $`U_0`$ over the reals. The image of the central line has dimension at most one, so the convex hull has $`k`$-volume at most

```math
H c^{k-1}N^{o(1)}.
```

Meanwhile the modular congruences in (7) force every maximal minor of every full simplex of these points to be divisible by $`C^{k-1}`$, by subtracting multiples of the first row of the minor from its remaining rows. The volume of a nondegenerate simplex is at least $`C^{k-1}\|\pi\|_2/k!`$ for the vector $`\pi`$ of primitive Plücker coordinates, exactly as in [the lattice calculation](../rectangle-inverse/cycles.md#4-counting-and-measuring-four-cycles). Triangulating with all points supplies at least $`H N^{-o(1)}`$ nondegenerate simplices. Since $`c/C\le N^{o(1)}`$, this proves the claim. In the purely modular case use $`H^k N^{o(1)}`$ for the volume bound and $`B^{k-1}`$ for the divisibility, with the same result.

## 5. One step on many classes

Fix the first two types and scales and the span $`U_0`$, keeping at least $`VH N^{-o(1)}`$ cycles. There are at most $`H^3 N^{o(1)}`$ choices. Indeed the first two types cost at most $`H^2N^{o(1)}`$ and the primitive coordinates give only $`N^{o(1)}`$ possible spans. Once $`p_1`$ is chosen, in the mixed case $`p_2`$ is specified modulo $`C`$ **and** within an interval of length $`cN^{o(1)}`$ by (7). Hence it has $`N^{o(1)}`$ choices. In the other case the congruence modulo $`B`$ suffices. Within each class modulo $`L`$ the first three vertices have at most $`N^{o(1)}`$ possibilities. The quantity $`(x_1-x_3)/L=w_1p_1+w_2p_2\ne0`$ is the same in all these cycles.

Apply the [projection argument](../interior-lifts/inverse.md#5-one-step-across-many-classes). When projection of $`U_0`$ on coordinates three and four has rank two, (7) as a linear identity on $`U_0`$ determines $`w_3,w_4`$ uniquely. Thus $`x_4=x_3-Lw_3p_3`$. If projection has rank one, the ratio $`p_3/p_4`$ has height $`N^{o(1)}`$ by the minor bound, so $`h=(p_3,p_4)\ge H N^{-o(1)}`$. This divides $`(x_1-x_3)/L`$. Fix $`h`$ at subpower cost. Now $`x_4\equiv x_3\bmod Lh`$ and $`|x_4|\le NH N^{o(1)}`$.

Thus given the first three vertices the completions lie on a translated progression of length $`H N^{o(1)}`$ with step $`L d_L`$, where $`d_L=|w_3|`$ or $`h`$, common across all classes. Here $`L=V N^{o(1)}`$ also when $`L=1`$. Since any one class has at most $`H N^{o(1)}`$ retained cycles, there are at least $`V N^{-o(1)}`$ classes with $`H N^{-o(1)}`$ different completions each at some first three vertices. Hence at least $`NH N^{-o(1)}`$ pairs have positive difference in $`L d_L[1,H N^{o(1)}]`$.

If $`V=N^{o(1)}`$, fixing one first triple already proves the claim. Otherwise take a further subsequence with $`H=N^{\alpha+o(1)}`$, $`\delta\le\alpha<1`$. Use $`V N^{-o(1)}`$ primes $`L`$ giving the same side. Every difference is nonzero of polynomial magnitude, so it occurs for at most $`N^{o(1)}`$ primes. Thus $`N^{2-o(1)}`$ pairs have differences in the union of these progressions. The [energy argument with varying primes](../interior-lifts/inverse.md#6-varying-the-prime) applies unchanged. Briefly, take at most $`N`$ differences occurring $`N^{1-o(1)}`$ times each and retaining $`N^{2-o(1)}`$ pairs. They have additive energy $`N^{3-o(1)}`$ by counting four-cycles on the pairs realizing them. The [short-index energy theorem](../high-steps/dilates.md#2-the-energy-consequence) puts $`N^{1-o(1)}`$ of those differences on a single grid of length $`N^{1+o(1)}`$. Fix the lower vertex on $`N^{1-o(1)}`$ such pairs. This proves the claim on any subsequence, and hence in full by taking the subpower losses sufficiently slowly.
