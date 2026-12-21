# Assignments at the two kinds of endpoint

[Incidences](margins.md#3-restoring-all-lifts) · [Graph lemma](README.md#2-graph-form)

## 1. Lists

Use [Prime Paths Assign §1](../prime-paths/assign.md#1-values-on-a-path). For each assigned rational line write its coefficients in the form $`(v_0^*,v_k^*,1)`$, possible by reduction to $`(c_{p,0},c_{p,k},1)`$ at a retained incidence. Propagate values by

```math
r_i(v_i^*+J_{q_i})
  =q_i(v_{i-1}^*+J_{r_i})\qquad(1\le i\le k).
\tag{10}
```

For $`b=1`$, $`v_0^*`$ is now a value at $`y_1`$ and the first identity reads $`v_1^*=q_1 v_0^*-J_{q_1}`$. The formulas for $`A,B,C`$ give consistency with both endpoints, and (6) gives

```math
v_i^*\equiv c_{p,i}\pmod{p^\sharp}
  \qquad (0\le i\le k). \tag{11}
```

All denominators are units there. The heights are at most $`P^{10k}`$ by crossing two points to find the line and using (10), as in the cited argument.

At each vertex list all values used there. At coarse bins $`v`$ put $`z_0=\rho`$, and at original bins $`y_1`$ used as starts when $`b=1`$ put $`z_0=T`$. For either type there are $`\lesssim P^{1+z_0}`$ possible pairs of a prime and a residue digit. Each listed value agrees with $`\gtrsim P^\eta`$ pairs by (11), since a fixed digit and prime determine the lift of a fixed projected path up to subpowers.

Two distinct values agree simultaneously at only subpower many pairs by a nonzero cross determinant. Since $`2\eta>g\ge1+z_0`$ by (9), Cauchy–Schwarz as in the cited proof gives

```math
\#\{\text{listed values}\}\lesssim P^{1+z_0-\eta}.
\tag{12}
```

This saves a power against $`\ell`$, since $`T,z_0<1/3`$ give
$`\eta>(1+z_0)/2>T+z_0`$.

## 2. The interior coarse bin

Use the first two incident edges at $`v_1`$, with labels $`q_1,r_2`$, present even for $`n=3`$. Call an item $`(v,q,y)`$ prescribed by $`z`$ if $`z\equiv-J_q\bmod q^\sharp`$, using a unit denominator. Except at a negligible fraction of incidences both these edges are prescribed by $`v_1^*`$. Indeed if the first prescription fails, $`q_1^\sharp`$ divides the denominator of $`v_0^*`$ by (10). Estimate as in [Prime Paths Assign §2](../prime-paths/assign.md#2-two-prescribed-edges), starting from the left end of the path in its written order. For each possible value in the list there, $`q_1`$ has subpower choices by the divisor bound. At this step the auxiliary path has left degree $`\asymp_*\ell`$ with at most one choice per label. The saving follows from (12). For a failure at $`r_2`$ this prime part divides the denominator of $`v_2^*`$, hence that of $`v_k^*`$, since the other $`q_i`$ are units at the prime. Count in reverse order with the same saving.

At any coarse bin $`v`$ let $`d(v,z)`$ count the items prescribed by a listed value $`z`$. Each label contributes subpower many by its prescribed integer branch, so $`d(v,z)\lesssim P`$. Two distinct values prescribe only subpower many common items. Thus

```math
\sum_z d(v,z)\lesssim P^{1+\rho},\qquad
\sum_z d(v,z)^2\lesssim P^{2+\rho}.
```

Indeed there are $`\lesssim P^{1+\rho}`$ items in total, while the square of the list size saves a power against $`P^{1+\rho}`$ by $`2\eta>1+\rho`$.

Count through $`v_1=v`$ with $`v_1^*=z`$. Each $`p`$ fixes the digit at $`v`$ by (11), hence fixes $`y'`$ up to subpowers. With these choices, a prescribed item specifies the corresponding auxiliary edge up to subpowers by [Prime Paths Bins §1](../prime-paths/bins.md#1-a-centered-projection-estimate). The [degree recovery count](../prime-paths/assign.md#3-recovering-the-degrees) becomes

```math
\begin{aligned}
  E&\lesssim P\sum_{v,z} d(v,z)^2\ell^{2-b}
    (P^{1+\theta}\ell)^{k-2}\\
  &\lesssim P R P^{2-\delta}\ell^{2-b}
    (P^{1+\theta}\ell)^{k-2}.
\end{aligned}
```

The factor $`\ell^{2-b}`$ includes one step from $`y_2`$, and one from $`y_1`$ for $`b=0`$. Dividing by (5) gives $`1\lesssim P^{-\delta-\theta}`$, so $`\delta=\theta=0`$.

## 3. Ambiguous items and the original graph

Take the auxiliary edge labeled $`q=q_1`$ at $`v=v_1`$ with data (3). With $`\theta=0`$ each such edge occurs in $`\lesssim P\ell^{2-b}(P\ell)^{k-2}`$ paths, by counting the other steps in both directions. We therefore have $`\gtrsim RP^2`$ distinct pairs of $`\Omega`$. The listed value $`z=v_1^*`$ prescribes both $`(v,q,y)`$ and $`(v,p,y')`$ by §2 and (11).

We can discard pairs where either item is prescribed by multiple listed values. Indeed at each $`v`$ there are $`\lesssim P^{2(1+\rho-\eta)}`$ ambiguous items by (12) and the intersection bound. Each gives $`\lesssim P^{1+\rho}`$ pairs by $`A_v`$ and subpower multiplicity given both items. It also gives $`\lesssim P^{1+T}`$ pairs. For $`(v,q,y)`$ this follows by choosing $`p`$ and recalling the cap $`\lesssim\lambda`$ at fixed $`p,y`$. For $`(v,p,y')`$ choose $`q`$ and use the cap at $`q,y'`$. Thus using the first bound for even length and the second for odd length, the cost is

```math
\lesssim R P^{-\rho}P^{2(1+\rho-\eta)}
P^{1+(1-b)\rho+bT}
  = R P^{2+g-2\eta}.
```

This saves a power by (9).

Now the [return to the original bins](../prime-paths/assign.md#4-the-two-original-bins) applies unchanged. Indeed put $`f=(z+J_q)/q`$ and $`f'=(z+j_p)/p`$. At fixed $`y,q`$ or $`y',p`$ the remaining possibilities for $`f`$ or $`f'`$ respectively are subpower by the coarse bin spacing and the ambiguity cut. Their heights are at most $`P^{100k}`$. By (3),

```math
(f+I)/p=(f'+I')/q,\qquad
f\equiv-I\bmod p^\sharp,\quad f'\equiv-I'\bmod q^\sharp.
```

For $`T>0`$ the bad-pair condition gives at most $`\lesssim RP\cdot P^{1-\xi}`$ pairs for some fixed $`\xi>0`$, a contradiction. For $`T=0`$ apply [Prime Paths Finish](../prime-paths/finish.md) to the $`\gtrsim R P^2`$ pairs with these assignments. The paired values are exactly the data of its equation (24), and it contradicts the same assignment hypothesis. This proves Lemma 3.
