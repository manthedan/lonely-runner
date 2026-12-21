# From short primitive normals to one ellipse

[Main results and proof index](README.md)

Suppose we designate at least $`cN^3`$ ordered triples of distinct rational vectors in the setting of [the counting estimates](packing.md) with primitive normal of height at most $`C_0N`$. This means that the primitive integer relation

```math
a_1x_1+a_2x_2+a_3x_3=0
```

has $`H=\max_i|a_i|\le C_0N`$. All three coordinates are nonzero since the directions are distinct. We prove that $`\gg N^3`$ designated triples lie entirely in one lattice and in an origin-centered ellipse of area $`O(N)`$ times its covolume.

## 1. Keeping a set with many crossing triples

Add all permutations of the indicated triples. It suffices to prove the assertion after this operation, since a set containing all three entries captures every permutation and the count increases by at most a factor six. Recursively split any current vertex set into nonempty parts $`A,B`$ if fewer than $`c |A||B| N`$ of its ordered triples meet both parts, discarding those crossing triples. Since $`\sum |A||B|\le N^2/2`$ over all splits, at least $`cN^3/2`$ triples remain. Some final part contains at least $`cN^3/4`$ triples per $`N`$ vertices, meaning the number of triples divided by its cardinality is at least $`cN^2/4`$. This part has size $`\gg N`$ and contains $`\gg N^3`$ triples.

Use this part alone. Let $`E`$ be the uniform law of its retained triples $`(X_1,X_2,X_3)`$, and $`P`$ its common marginal. The law $`E`$ is symmetric. The crossing condition on singleton cuts gives

```math
P(x)\asymp 1/N,\qquad E\le C' P^3.
```

For every subset $`A`$ the same condition gives, for some $`\delta>0`$,

```math
E(X_1\in A,\ X_2\notin A)\ge\delta P(A)(1-P(A)). \tag{8}
```

In fact a third of all ordered crossing triples have this orientation. Integrating over threshold sets of a real function $`f`$ gives

```math
\mathbf E_{P^2}|f(X_1)-f(X_2)|
  \le\delta^{-1}\mathbf E_E |f(X_1)-f(X_2)|. \tag{9}
```

Carry out the [coordinate normalization](balance.md) for $`P`$, and use the new coordinates throughout.

## 2. An exact accounting of minor sizes

At a prime $`p`$ set

```math
r_i(p)=\log|t_{X_i}|_p,\qquad s_{jk}(p)=m_p(X_j,X_k)\log p.
```

At the real place set

```math
r_i(\infty)=\log\|S X_i\|,\qquad
s_{jk}(\infty)=-\log|\sin\angle(S X_j,S X_k)|.
```

Use the usual absolute value $`|p|_p=1/p`$. The log absolute value at $`v`$ of the minor $`\det(X_j,X_k)`$ is $`r_j(v)+r_k(v)-s_{jk}(v)`$ in each case.

The signed minors differ from the primitive normal by one rational factor, whose log absolute values sum to zero. Hence

```math
\begin{aligned}
  \log H
  &=\sum_v\left(\sum_i r_i(v)-\min_i\{r_i(v)+s_{jk}(v)\}\right)\\
  &=\tfrac13\sum_i\log B_{X_i}-\sum_v D_v,\\
  D_v&=\min_i\{r_i(v)+s_{jk}(v)\}-\tfrac13\sum_i r_i(v).
\end{aligned} \tag{10}
```

Here $`j,k`$ are always the indices other than $`i`$, and $`\sum_v r_i(v)=\frac12\log B_{X_i}`$.

For the real place use a uniform random origin for the nested dyadic cells, and replace $`s_{jk}(\infty)`$ in $`D_\infty`$ by $`m_\infty(X_j,X_k)\log 2`$. The expected absolute change is bounded by an absolute constant, uniformly for each triple. Indeed for circular distance $`d`$ in turns the true value is $`\log(1/d)+O(1)`$, and the shared depth is at most $`\log_2(1/d)`$. The chance of separation at level $`k`$ is at most $`\min(1,2^k d)`$. Summing this bound for $`2^k d\le1`$ bounds the expected loss in depth. The change in the minimum is at most the sum of the three individual absolute errors.

## 3. Shared cells and scalar differences

Work at one place with depth lengths $`\log q_v`$, now also at infinity. Put

```math
R_v=\max_i r_i(v)-\min_i r_i(v).
```

Write $`L`$ for the total length of cells shared by all three points. Beyond them at most one pair shares extra cells, of total length $`U`$. Fix $`0<\rho\le1/6`$. Then

```math
D_v+\rho R_v\le L+(1/3+\rho)\min(U,R_v). \tag{11}
```

Subtract the smallest $`r_i`$ from all three values, leaving $`0,b,R_v`$ in increasing order. In (10) only one term in the minimum receives the extra $`U`$. After subtracting $`L`$ the minimum is at most $`\min(U,b)`$. Therefore its contribution after the other terms in (11) is at most

```math
\min(U,b)-b/3-(1/3-\rho)R_v\le (1/3+\rho)\min(U,R_v).
```

Choose a fixed small $`\epsilon>0`$ and classify all cells as in [§3 of the counting estimates](packing.md). In (11) pay $`L`$ on every cell containing all three, and $`1/3+\rho`$ times the length of each frequent cell containing exactly two. The remaining cost is at most

```math
R_v\,1_{\{\text{some pair shares a rare cell at }v\}}.
```

Its expectation is $`\ll C'\epsilon\delta^{-1}\mathbf E_E R_v`$. Indeed for pair $`j,k`$ use

```math
R_v\le |r_i-r_j|+|r_i-r_k|.
```

Under $`P^3`$, given $`i,j`$, the probability that $`k`$ shares any rare cell with $`j`$ is at most $`\epsilon`$, since all those cells lie in the first rare cell containing $`j`$. This bounds the first term with the sharing indicator. Exchange $`j,k`$ for the second term and apply domination by $`C'P^3`$ and (9). In particular the estimate is independent of the number of places.

Let $`n`$ count members of the triple in a frequent cell $`A`$ of mass at most $`3/5`$. The expected charge in units of one level is

```math
\begin{aligned}
  E(n=3)+(1/3+\rho)E(n=2)
  &\le P(A)-\tfrac16 E(n\in\{1,2\})\\
  &\le (1-\delta/5)P(A)
\end{aligned}
```

by (8). Real cells of mass greater than $`3/5`$ have depth at most three, at bounded total cost.

## 4. The scalar and the lattice

Sum over all places, using (6) of [the counting estimates](packing.md) for rare cells containing all three. For each angular grid we obtain

```math
\mathbf E_E\sum_v D_v+\frac{\rho}{2}\mathbf E_E\sum_v R_v
  \le(1-\delta/5) S_\epsilon+O(1+\epsilon T)
```

when $`\epsilon`$ is sufficiently small in terms of $`\rho,\delta,C'`$. The implied constant is independent of $`\epsilon`$. Apply (7) there with $`\eta`$ small and fix $`\epsilon,\eta`$ sufficiently small depending on the preceding constants. Averaging over the angular grid restores the original $`D_\infty`$ at bounded cost. Now

```math
\mathbf E_E\sum_v D_v+\frac{\rho}{2}\mathbf E_E\sum_v R_v
  \le(1-\delta/10) T+O(1).
```

But (10), $`\log H\le\log N+O(1)`$ and (2) of the counting estimates give $`\mathbf E_E\sum_v D_v\ge T-O(1)`$. Consequently

```math
T+\mathbf E_E\sum_v R_v=O(1).
```

Apply (9) to every finite-place scalar. For independent $`x,y`$ of law $`P`$ we have

```math
\mathbf E_{P^2}\left[\log^+(B_x/N)
  +\sum_p\big|\log|t_x/t_y|_p\big|\right]=O(1).
```

Fix $`y`$ by averaging and retain a set of mass at least $`9/10`$ where the bracket is bounded by a sufficiently large fixed constant. If $`t_x/t_y=a/b`$ in lowest positive terms the sum is $`\log(ab)`$. Thus all these ratios come from a bounded set. Let $`L`$ be the least common multiple of their denominators, and set $`t=t_y/L`$. The retained points are in $`t\mathbb Z^2`$ and satisfy $`\|S x\|\ll t\sqrt N`$. All three entries are retained on at least $`7/10`$ of the triples of the chosen part by the marginal bound. In the original coordinates this is the required lattice and ellipse.

The retained points also have only $`O(N)`$ distinct pair sums. In lattice coordinates the sums are integral and belong to the doubled ellipse of area $`O(N)`$. It contains the origin and two independent lattice points by the distinct directions and the doubled original points. Triangulate all its lattice points, including collinear points on the sides by subdivision. There are at least the number of points minus two triangles, each of area at least $`1/2`$. This gives the asserted bound.
