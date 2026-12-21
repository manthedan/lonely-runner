# Selected and unrestricted pairs at common coarse bins

[Normalization](normalize.md#4-order-of-limits) · [Lift](systems.md) · [Paths](counts.md)

## 1. Selected pairs

After (6) the scales are, up to subpowers,

```math
\begin{gathered}
K=P^k,\qquad 2\le k\le3,\qquad
X=P^{k+1.75},\qquad Y=P^{k+.75},\\
\ell=P^{.75},\qquad \lambda=P^{.25},\qquad
R=P^{k-.5}.
\end{gathered}
```

In this chapter every count given by a power or every stated degree allows the same uniform subpower factors. All exact identities of labels, residues and incidences retain their ordinary meanings.

Take the chosen $`\Omega`$ from [Normalization §3](normalize.md#3-the-comparison-for-four-edges) with $`\sigma=\rho_0=0`$, of size $`\asymp_* P^{k+1.5}`$. Each selected pair at $`x`$ uses first label $`q`$ with bin $`b`$, second label $`r`$ with bin $`y`$. Both labels are prime, and (3) holds at fixed $`b,r`$. Use the coarse bin $`z`$ assigned to $`q r x\bmod1`$. At $`z`$ record an adjacency

```math
a=(r,b),\qquad c_1=(q,y).
```

Both are counted in $`A_z\lesssim P`$ since $`r b,q y`$ lie within $`\lesssim P/Y`$ of $`z`$. There are only subpower many possible bins $`b`$ at $`z,r`$ and $`y`$ at $`z,q`$ by the cuts on $`m_{r,z},m_{q,z}`$. The multiplicity per adjacency is subpower by the two coprime labels.

Thus we have $`\asymp_*P^{k-.5}`$ such bins $`z`$ by the chosen band bound of [Prime Paths Bins §2](../prime-paths/bins.md#2-the-coarse-bin-range) and the adjacency count. We can take $`\asymp_*P`$ vertices $`a`$ per $`z`$ each with $`\asymp_*P`$ selected neighbors $`c_1`$. This follows by discarding degrees or bin counts below sufficiently small subpower fractions of the upper bounds.

Also require that each $`b`$ in these $`a`$ has $`\asymp_*P^{1.25}`$ incoming original edges. In fact there are $`\lesssim R`$ such bins in all, each edge supporting $`\lesssim\ell`$ selected pairs, and $`R P^{1.25}\ell\asymp_*P^{k+1.5}`$. Thus the low-degree deletion can be taken first.

## 2. Adding unrestricted choices

At each such vertex $`a=(r,b)`$ use every original edge $`(x_*,h,b)`$ with $`h\ne r`$. Put $`y_*`$ equal to the bin containing $`r x_*\bmod1`$, whether or not $`r`$ was selected there. This gives an unrestricted adjacency at $`z`$ from $`a`$ to

```math
d_1=(h,y_*).
```

We have $`\|h y_*-z\|\lesssim P/Y`$ by the location of $`r b`$. The multiplicity at each $`a,d_1`$ is subpower by coprimality. Excluding $`h=r`$ cost only $`\lesssim P^{.25}`$ choices by the original multiplicity bound. Thus these adjacencies have count $`\asymp_*P^{1.25}`$ at each $`a`$ and $`\asymp_*P^{k+1.75}`$ in total. Each triple $`(x_*,h,r)`$ contributes at most subpower times since $`r,b`$ admit subpower many $`z`$.

Discard pairs $`(x_*,r)`$ giving excessive multiplicity at fixed $`(r,y_*)`$. Indeed the sum over $`(r,y_*)`$ of squared preimage counts for all original rows is $`\lesssim P^{k+1}`$ by [centered projection (2)](../dense-completion/completion.md#1-a-centered-estimate), since $`KP/X`$ saves a power. Each $`(x_*,r)`$ is used in $`\lesssim P^{.75}`$ adjacencies. A sufficiently large subpower threshold therefore retains $`\gtrsim P^{k+1.75}`$ adjacencies while making each multiplicity $`\lesssim1`$. Fix these surviving row and multiplier pairs, and let $`M(y_*)`$ count them over all $`r`$ at this bin. We keep this definition even under later restrictions.

Choose common dyadic bands for

```math
M(y_*)\asymp_*P^{c'},\qquad
\#\{a\text{ at }z\text{ adjacent to }d_1\}
\asymp_*P^c
```

carrying $`\gtrsim P^{k+1.75}`$ unrestricted adjacencies. We have $`.25\le c\le c'\le1`$. Indeed at fixed $`z,h`$ there are $`\lesssim P`$ possible bins $`y_*`$ by the proximity to $`z`$ and bin spacing. Thus there are $`\lesssim P^{k-.5+2}`$ choices of $`(z,d_1)`$, giving the lower bound. At a fixed $`h,y_*`$ each $`(x_*,r)`$ counted by $`M`$ fixes $`a`$ and leaves subpower many possible $`z`$. The fixed $`(r,y_*)`$ bound gives $`c'\le1`$.

In fact $`c'=c`$. The number $`D_*`$ of $`y_*`$ in this selection satisfies $`D_*\lesssim P^{k+1-c'}`$. The sum over these bin centers and the chosen $`z`$ of all incidences $`\|h y_*-z\|\lesssim P/Y`$ is at least $`\gtrsim P^{k+1.75-c}`$. Apply [centered projection (3)](../dense-completion/completion.md#1-a-centered-estimate), with $`J_*\asymp_*P^{k-.5}`$ coarse bins. This gives

```math
P^{k+1.75-c}\lesssim D_* J_* P^2/Y+P\sqrt{D_* J_*}
  \lesssim P^{k+1.75-c'}.
```

In the last inequality the exponents on the right are at most $`k+1.75-c'`$ and $`k+1.25-c'/2`$, respectively, and $`c'\le1`$.

Retain only rows $`x_*`$ occurring with $`\gtrsim P`$ different $`r`$ in the chosen band, preserving the exponent of the count by the upper bound $`\lesssim P^{.75}`$ per pair $`(x_*,r)`$. Every such row still has these witnesses in the original band if we use only some adjacencies later. Write $`n_e(U)`$ for the number of these original rows within $`U/X`$ of a reduced fraction of denominator $`e`$. We have

```math
n_e(U)P\lesssim e U P^c
  \qquad (e,U\ge1). \tag{18}
```

Indeed the selected $`r`$ map each of these rows to a bin within $`\lesssim U/Y`$ of a fraction of denominator $`e`$, allowing unreduced fractions. There are $`\lesssim e U`$ bins, each with $`\lesssim P^c`$ witnesses by the fixed definition of $`M`$.

## 3. Two common neighbors

By the upper bounds on the number of vertices and their degrees we can again keep $`\asymp_*P^{k-.5}`$ coarse bins with $`\asymp_*P`$ vertices $`a`$ each, having $`\asymp_*P^{1.25}`$ unrestricted neighbors each. These vertices $`a`$ were originally chosen for their selected degree. Keep their full selected adjacencies from §1, independently of the restrictions in §2. Thus they still have $`\asymp_*P`$ selected neighbors each. At one such $`z`$ the number of unrestricted neighbors $`d_1`$ in use is at most $`\lesssim P^{2.25-c}`$, by their degree band before later deletions and the upper bound $`\lesssim P^{2.25}`$ on all unrestricted adjacencies at $`z`$.

At this $`z`$ let $`A(a,a')`$ and $`U(a,a')`$ count common selected and common unrestricted neighbors, respectively, between two vertices on the $`a`$ side. We may count without multiplicity, keeping actual row witnesses. We claim

```math
\sum_{a,a'} A(a,a')U(a,a')
\gtrsim P^{3.25+c}. \tag{19}
```

Indeed $`\gtrsim P`$ different selected vertices each have $`\gtrsim P`$ neighbors among the retained $`a`$ by the degree bounds. For any such vertex, these $`a`$ together have $`\gtrsim P^{2.25}`$ adjacencies to the unrestricted vertices. The sum of squares of their unrestricted neighbor counts, summed at the unrestricted vertices, is at least $`\gtrsim P^{4.5}/P^{2.25-c}`$ by Cauchy–Schwarz. This proves (19).

Pairs with the same label $`r`$ cost $`\lesssim P^{1+1+1.25}`$ in (19) since the bin $`b`$ has subpower choices there. Also $`A(a,a')\lesssim P`$ and $`\sum_{a,a'} U(a,a')\lesssim P^{2.25+c}`$ by the upper bound on the unrestricted degrees at $`d_1`$. Across all the retained $`z`$, select a common dyadic band retaining the exponent in (19) after summation. Thus take ordered pairs of vertices with different prime labels $`r_1,r_2`$, with

```math
A(a,a')\asymp_*P,\qquad
U(a,a')\asymp_*P^\rho,\qquad
\rho=.25+c+D,\quad D\ge0.
```

The lower bound on $`\rho`$ follows from the $`\lesssim P^2`$ pairs per bin. Their total number up to subpowers is $`P^{k+1.5-D}`$ using both bounds in (19).

## 4. Fixing a system

At each such pair with its common coarse bin use the [lift](systems.md) for $`r_1,r_2`$, with right vertex indexed by $`b_1,b_2,z`$. Each common selected neighbor contributes an edge of a graph $`A`$ with label $`q`$ and each common unrestricted neighbor an edge of a graph $`U`$ with label $`h`$. Each neighbor gives the common bin $`y`$ or $`y_*`$ and thus a left vertex in its graph, with actual row witnesses chosen for both adjacencies. At this point right degrees are $`\asymp_*P`$ in $`A`$ and $`\asymp_*P^\rho`$ in $`U`$. In $`A`$ the right multiplicity at one label is subpower by the bound at $`z,q`$ in §1. In $`U`$ it is $`\lesssim P^{.25}`$ by [Systems §1](systems.md#1-the-vertices).

For a fixed system and $`b_1`$ there are subpower choices of $`z`$ by $`\|r_1 b_1-z\|\lesssim P/Y`$, then subpower choices of $`b_2`$ by the fixed-label count at $`z`$. Thus each system has $`\lesssim P^{k-.5}`$ right vertices. In each system there are $`\lesssim P^k`$ left vertices of $`A`$, by the original bin count and the two multiplicities $`\lesssim P^{.25}`$ at $`y,r_i`$. Across all systems the left count of $`U`$ is at most

```math
\sum_{y_*} M(y_*)^2
  \lesssim P^{k+1+c}
```

using only the selected band in the sum. The total number of $`U`$ edges is $`\asymp_* P^{k+1.75+c}`$, and the degree at each $`U`$ left vertex is at most $`\lesssim P^{.75}`$ since the label is selected at both its rows.

Choose a dyadic system size retaining $`\asymp_*P^{k+1.5-D}`$ right vertices, on $`\asymp_*P^{2-e}`$ systems. Thus $`0\le e\le D`$, the second bound by the per-system right count. Choose one such system with at most the average left count of $`U`$ among them. Put

```math
d=D-e,\qquad r=k-1+c+e.
```

This system has $`\asymp_*P^{k-.5-d}`$ right vertices and $`\lesssim P^r`$ left vertices in $`U`$. Its $`U`$ edge count is

```math
\asymp_* P^{k-.5-d+\rho}=P^{r+.75}.
```

By degree pruning we may retain $`\gtrsim P^{r+.75}`$ edges of $`U`$ with left degree $`\asymp_*P^{.75}`$ and right degree $`\asymp_*P^\rho`$ on the vertices in use. Keep all selected edges incident to the surviving right vertices. Thus the right degree in $`A`$ remains $`\asymp_*P`$ there.

We now [count paths with unrestricted endpoints](counts.md).
