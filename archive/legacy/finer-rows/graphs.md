# Common neighbors with unequal degrees

[Ranges](ranges.md) · [Four-step counts](counts.md)

Use (2)–(6) with $`t\ge1/4`$. Every exponent stated for a count or degree allows uniform subpower factors. We repeatedly select dyadic bands carrying the full exponent of a count. This works by the polynomial bounds, passing to subsequences for the scale exponents. When deleting low degrees using vertex count bounds, a sufficiently small common subpower fraction of the indicated average suffices.

## 1. Two sets of neighbors

Use the [construction in Active Lifts](../active-lifts/mixed.md#1-selected-pairs) with the following counts. Write $`q,r`$ for the selected pair, $`b,y`$ for its bins. At the coarse bin $`z`$ of $`q r x`$, record an adjacency between

```math
a=(r,b),\qquad c_1=(q,y).
```

Both are counted by $`A_z`$ with $`m_{r,z},m_{q,z}\lesssim P^\sigma`$ by §1 of [Ranges](ranges.md). The adjacency multiplicity is subpower by coprimality as in [Prime Paths, Bins §1](../prime-paths/bins.md#1-a-centered-projection-estimate).

We have $`\asymp_* R P^{-2\sigma}`$ coarse bins, by the square bound $`\sum_z A_z^2\lesssim R P^2`$ and the number of adjacencies. Keep this many coarse bins each with $`\asymp_*P^{1+\sigma}`$ vertices $`a`$ each having $`\asymp_*P^{1+\sigma}`$ distinct selected neighbors $`c_1`$. Indeed both counts have these upper bounds and the total saturates their product with the bin count. First we can require that each $`b`$ used in $`a`$ has $`\asymp_*P^{1+t}`$ original edges. The deletion costs little by the bound on bins and because each original edge has $`\lesssim\ell`$ partners.

At such $`a`$ add an unrestricted adjacency to $`d_1=(p,y_*)`$ for every original edge $`(x_*,p,b)`$ with $`p\ne r`$, where $`y_*`$ contains $`r x_*\bmod1`$ in the whole partition. Thus $`p`$ is selected at $`x_*`$ and $`r`$ need not be. There are $`\asymp_*P^{1+t}`$ such adjacencies at $`a`$ and

```math
\asymp_*P^{k+2-t-\sigma} \tag{7}
```

in all, since $`p=r`$ costs $`\lesssim P^t`$ per $`a`$. Multiplicity at given $`a,d_1`$ is again subpower. We have $`\|p y_*-z\|\lesssim P/Y`$. Each $`(x_*,r)`$ is used $`\lesssim P^{1-t}`$ times since $`p`$ is an original edge and $`r,b`$ leave only subpower choices of $`z`$.

Restrict to $`(x_*,r)`$ of multiplicity $`\lesssim P^\sigma`$ at given $`r,y_*`$. Indeed [centered projection (2)](../dense-completion/completion.md#1-a-centered-estimate) on all rows at scale $`X`$ gives a squared count $`\lesssim P^{k+1}`$ by $`K/Y\lesssim1`$. A threshold above $`P^\sigma`$ by a sufficiently large subpower thus loses little in (7). For each $`y_*`$ let $`M(y_*)`$ count the surviving $`(x_*,r)`$ there, keeping this definition after all further deletions. Select dyadic bands

```math
M(y_*)\asymp_*P^{c'},\qquad
\#\{a\text{ adjacent to }d_1\text{ at }z\}\asymp_*P^c
```

carrying (7). Then

```math
t+\sigma\le c\le c'\le1+\sigma,\qquad
0\le E=c'-c\le\beta-t. \tag{8}
```

For the first inequalities, at each $`z`$ there are $`\lesssim P^2`$ possible $`d_1`$ by the proximity to $`z`$ and bin spacing. Compare (7) with this total bound. Also $`p`$ and $`(x_*,r)`$ determine $`a`$, and we have the fixed-$`r`$ multiplicity cap. For the last inequality the number $`D_*`$ of $`y_*`$ in the band is $`\lesssim P^{k+1-c'}`$. Count incidences of these bins with the chosen coarse bins via $`p`$. By [centered projection (3)](../dense-completion/completion.md#1-a-centered-estimate),

```math
\begin{aligned}
  P^{k+2-t-\sigma-c}
  &\lesssim D_* R P^{-2\sigma}P^2/Y + P\sqrt{D_* R P^{-2\sigma}}\\
  &\lesssim P^{k+2+\beta-2t-2\sigma-c'}
    +P^{k+3/2-t-\sigma-c'/2}.
\end{aligned}
```

Thus $`E\le\max(\beta-t-\sigma,(c'-1)/2)\le\beta-t`$ by (6).

Discard rows $`x_*`$ with too few different $`r`$ in this band, retaining (7) and at least $`\gtrsim P^{1-\sigma}`$ such $`r`$ for each row in use. This follows from the upper bound $`P^{1-t}`$ per $`(x_*,r)`$ and the original row count. For the remaining original rows define $`n_b(U)`$ as their number within $`U/X`$ of a reduced fraction of denominator $`b`$. As in [Active Lifts (18)](../active-lifts/mixed.md#2-adding-unrestricted-choices),

```math
n_b(U) P^{1-\sigma}\lesssim b U P^{c'}
  \qquad (b,U\ge1). \tag{9}
```

Indeed each of the $`r`$ takes such a row within $`\lesssim U/Y`$ of a fraction with denominator $`b`$, allowing unreduced fractions. There are $`\lesssim bU`$ possible bins, and each has $`\lesssim P^{c'}`$ witnesses counted in $`M`$.

## 2. Pairing the vertices

We can keep $`\asymp_*R P^{-2\sigma}`$ coarse bins $`z`$, each with $`\asymp_*P^{1+\sigma}`$ vertices $`a`$ having $`\asymp_*P^{1+t}`$ distinct unrestricted neighbors each. This follows by the upper bounds and (7), keeping one witness per adjacency. Retain their full selected neighborhoods independently. At each such $`z`$ the number of distinct $`d_1`$ in use is $`\lesssim P^{2+t+\sigma-c}`$ by the earlier degree band and the total unrestricted count at $`z`$.

Let $`A(a,a')`$ and $`U(a,a')`$ count common selected and unrestricted neighbors at $`z`$. Then

```math
\sum_{a,a'} U(a,a')\lesssim P^{2+t+\sigma+c},\qquad
\sum_{a,a'} A(a,a')U(a,a')\asymp_* P^{3+t+2\sigma+c}. \tag{10}
```

The upper bounds use the unrestricted degree cap $`P^c`$ at $`d_1`$ and $`A\lesssim P^{1+\sigma}`$. For the lower bound take $`\gtrsim P^{1+\sigma}`$ selected neighbors each adjacent to $`\gtrsim P^{1+\sigma}`$ retained vertices $`a`$, by the count and upper bounds. For each such neighbor these $`a`$ give $`\gtrsim P^{2+t+\sigma}`$ unrestricted adjacencies. Their squared counts at $`d_1`$ sum to at least $`\gtrsim P^{2+t+\sigma+c}`$ by Cauchy–Schwarz.

Pairs with the same label $`r`$ cost at most $`\lesssim P^{3+t+3\sigma}`$ in the second sum by the bound on $`m_{r,z}`$. This saves a power since $`c\ge t+\sigma`$. Choose common dyadic bands in the aggregate second sum retaining its exponent over all $`z`$. Thus the two vertices use distinct $`r_1,r_2`$, and

```math
A(a,a')\asymp_*P^\theta,\quad \theta=1+\sigma,\qquad
U(a,a')\asymp_*P^\rho,\quad \rho=t-\sigma+c+D,\quad D\ge0. \tag{11}
```

Indeed the first sum of (10) forces the exponent $`\theta`$, then at most $`\lesssim P^{2+2\sigma}`$ pairs per $`z`$ give the lower bound for $`\rho`$. The retained pairs, including their $`z`$, number $`\asymp_*P^{k+2-2t-D}`$ in total.

## 3. One system of two primes

Fixing $`r_1,r_2`$ gives a system. Each retained pair with that system gives a right vertex $`v`$ indexed by $`b_1,b_2,z`$. Use exactly the [two-preimage lift](../active-lifts/systems.md#1-the-vertices). For a selected common neighbor $`(q,y)`$ choose the two witnessing original rows $`x_1,x_2`$ and let $`u`$ be the lifted left vertex. If $`K_i`$ is the branch for $`r_i x_i-y`$, then $`u=(y+M_0)/(r_1 r_2)`$ where $`M_0`$ is the simultaneous residue of $`K_i`$ modulo $`r_i`$, between 0 and $`r_1r_2-1`$. Use the analogous endpoint $`u_*`$ for each unrestricted neighbor $`(p,y_*)`$. Thus the two graphs $`A,U`$ have equations

```math
q u-v=I+O(P^{o(1)}/X),\qquad
p u_*-v=J_p+O(P^{o(1)}/X), \tag{12}
```

with integral branches. Local counts at resolution $`T`$ for the left vertices and $`X`$ for the right are subpower by the cited lift, as are multiplicities at fixed left vertex and label or at fixed right vertex, label and branch. At fixed right vertex and label the multiplicity is $`\lesssim P^\sigma`$ in $`A`$ by the bound on $`m_{q,z}`$ and $`\lesssim P^t`$ in $`U`$ by the original multiplicity at $`b_1,p`$ and coprimality at the other row.

At any one right vertex, a rational $`v^\circ`$ of height $`\le P^{900}`$ cannot give

```math
v^\circ\equiv-I\bmod q \tag{13}
```

at $`\gtrsim P`$ distinct selected labels. Indeed [Systems §2](../active-lifts/systems.md#2-returning-assignments-to-the-rows) gives the common original value $`r_2v^\circ-L_1'`$ at $`b_1`$ with second label $`r_1`$, violating (3). That computation uses only (12) and coprimality, and $`t>0`$ here.

At each system the number of right vertices is $`\lesssim R P^\sigma`$, since $`b_1`$ determines $`z`$ up to subpowers and then $`m_{r_2,z}\lesssim P^\sigma`$. The left count in $`A`$ is $`\lesssim R P^{2t}=P^{k+o(1)}`$ by the number of target bins and the two multiplicities there. The total left count of $`U`$ across all systems is at most $`\sum M(y_*)^2\lesssim P^{k+1+c'}`$ on the chosen band.

Retain a dyadic system size on $`\asymp_*P^{2-e}`$ systems preserving the aggregate right count from §2. Choose one system with $`U`$ left count at most the average among them. Write $`d=D-e`$, so $`e\ge0`$ and $`d\ge-\sigma`$. There are $`\asymp_*P^{k-2t-d}`$ right vertices, of degrees $`\asymp_*P^\theta`$ in $`A`$ and $`\asymp_*P^\rho`$ in $`U`$. The left count of $`U`$ is $`\lesssim P^{k-1+c'+e}`$. Since its left labels are selected at both rows, the left degree is $`\lesssim P^{1-t}`$. Take a common left degree band of exponent $`l`$ retaining the full edge count in $`U`$, and prune low degrees. With $`P^r`$ denoting the new endpoint count up to subpowers, we have

```math
\begin{gathered}
r+l=k-2t-d+\rho=k-t-\sigma+c+e,\\
1-\beta-\sigma\le1-t-\sigma-E\le l\le1-t.
\end{gathered} \tag{14}
```

Indeed the left count bound forces the lower bound. The right degree exponent stays $`\rho`$ by the original upper bound and vertex count. For this pruning the degree band gives a left count bound by the original edge count divided by the lower end of the band. Iteratively deleting too-low degrees on both sides therefore costs arbitrarily little up to subpower factors.

Keep all selected edges at the surviving right vertices. This completes the construction.
