# Second assignments on bounded paths

[Main results and proof index](README.md)

Use the [retained records](entropy.md#3-pointwise-cost-on-a-positive-portion) with the fixed assignments witnessing (2). All asymptotic estimates are within the selected band, so $`h\le H\le N^{2C}`$. The two caps (1) persist on every subfamily.

## 1. Fixing one vertex and its assigned value

Call the three roles $`x,y,z`$ with coefficients $`a,b,c`$, in any order. Write $`t_x,t_y,t_z`$ for the assigned values. At each fixed $`(x,t_x)`$ use the bipartite graph on pairs $`(y,t_y)`$ and $`(z,t_z)`$, placing an edge with its weight for each corresponding record. Parallel edges are allowed. Define

```math
D_y=x t_y-y t_x,\qquad D_z=x t_z-z t_x.
```

The two equations imply $`bD_y+cD_z=0`$ in the group. The orders of the two elements are greater than $`N^L`$.

We can retain inside disjoint clusters, in each such graph, edges of a positive fraction times $`H^{-\xi}`$ of the total current weight, up to a negligible additive error. The clusters have radius at most

```math
K=\left\lceil\frac{(2C+20)\log N}{\xi S}\right\rceil
```

in the graph when chosen.

Indeed repeatedly discard vertices of current weighted degree below $`N^{-C-10}`$, including between successive cluster choices. Across all graphs there are at most $`2N^2H^{2\xi}`$ vertices counted with their anchors, so this costs $`O(N^{-8-C/2})`$ total. In a nonempty remaining graph choose a root with positive degree and take balls of radii from zero through $`K`$. Their volumes, measured by the sum of the current weighted degrees, are between $`N^{-C-10}`$ and $`2N`$ by the pair cap. At some step the volume increases by a factor at most $`H^\xi`$. Keep all edges inside the larger ball and remove it as a cluster. All edges touching the smaller ball lie inside, so at least half the smaller volume is kept while at most the larger volume is removed. This proves the assertion.

## 2. Exact integer ratios

Let $`D_0`$ be the group element attached to the root of a cluster. Using a path from the root of length at most $`K`$, assign each vertex a pair of nonzero signed integers $`(A_y,B_y)`$ or $`(A_z,B_z)`$ with absolute values at most $`H^K`$, such that

```math
B_yD_y=A_yD_0,\qquad B_zD_z=A_zD_0.
```

Start with $`(1,1)`$ at the root. Each step uses the relation of the edge, multiplying the two entries by coefficients with appropriate signs. Make no cancellation of common factors in the group.

For every retained edge the integer $`b A_y B_z+c A_z B_y`$ annihilates $`D_0`$. Its absolute value is at most $`2H^{2K+1}<N^L`$ by the choices of $`K,L`$. Therefore

```math
b A_y B_z+c A_z B_y=0
```

as an equality of integers. By primitivity in the original equation, $`\gcd(b,c)\mid x`$. This gives

```math
b\mid x A_z B_y,\qquad c\mid x A_y B_z. \tag{7}
```

The same integer pairs are used for a given assigned vertex in the graph regardless of the edge. All integers occurring on the right are of polynomial size in $`N`$.

## 3. Short lists for the divided coefficients

At each fixed $`x,z`$ there are at most $`H^{2\xi}`$ choices of $`(t_x,t_z)`$. For each choice the value of $`x A_z`$ in (7) is fixed. Discard records with

```math
\gcd(C_y,x A_z)>H^{10\xi}.
```

Each such gcd is admissible as a divisor of the admissible number $`C_y`$. Thus there are at most $`H^{o(1)}`$ possible gcds per choice, by [the divisor bound](entropy.md#1-admissible-divisors), and (1) makes the total loss at most $`N^2 H^{-8\xi+o(1)}`$.

Now fix $`x,y`$. For each of at most $`H^{2\xi}`$ choices of $`(t_x,t_y)`$ the value of $`B_y`$ is fixed. After removing a factor at most $`H^{10\xi}`$, the integer $`C_y`$ divides $`B_y`$ by (7). Its remaining factor is admissible. Thus the list of possibilities for $`C_y`$ at $`x,y`$ has size at most $`H^{12\xi+o(1)}`$. By the same argument with $`y,z`$ exchanged we may also insist on such a list for $`C_z`$ at $`x,z`$.

Perform the whole construction successively with each of the three anchoring roles. Earlier list restrictions persist under passage to smaller families. Each clustering keeps at least $`H^{-\xi}/2`$ of the input weight after the small-degree deletion, and each subsequent discard costs at most $`N^2 H^{-8\xi+o(1)}`$. Starting at $`N^2 H^{-o(1)}`$, this leaves total weight $`M_*\ge N^2 H^{-4\xi}`$ for large $`N`$. At any two fixed labels the two corresponding divided coefficients are now each on a list of size at most $`H^{12\xi+o(1)}`$.

## 4. Final comparison

Use the primed law of (6) for this family. Given $`x_j,x_k`$, the coefficients determine the entire record, since $`a_i\ne0`$ and we fixed one assignment per record. Every record has probability at most $`1/(hM_*)`$. Hence

```math
\mathcal H'(a_1,a_2,a_3\mid x_j,x_k)
  \ge\log M_*+\mathbb E'\log h-2\log N
  \ge\mathbb E'\log h-4\xi S. \tag{8}
```

For an upper bound, specify $`u`$ and the three signs. Give $`C_j,C_k`$ from the lists of §3. Now $`C_i`$ is an admissible divisor of the known nonzero polynomial-sized integer $`a_j x_j+a_k x_k`$, leaving only $`H^{o(1)}`$ possibilities. Thus the entropy in (8) is at most

```math
\mathcal H'(u\mid x_j,x_k)+24\xi S+o(S).
```

Sum over the three pairs and use (6). This gives

```math
\eta/3\le84\xi+o(1),
```

which is false for $`\eta=10^{-6}`$ and $`\xi=10^{-12}`$. This proves Theorem 1.
