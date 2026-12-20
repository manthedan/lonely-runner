# Propagation and assignment of classes

[Ordinary lines](lines.md) · [Conclusion](finish.md)

## 1. Values on a path

For a projected path take the rational line assigned to its point $`L`$ in [Lines §2](lines.md#2-restoring-all-incidences). Take primitive integer coefficients $`(D_0,D_k,D)`$ for it, with height at most $`P^{2k+5}`$ by crossing the representatives of two distinct points from (15). Every retained incidence satisfies

```math
(D_0,D_k,D)\equiv D(c_{p,0},c_{p,k},1)
\pmod {p^\sharp},\qquad p^\sharp\nmid D.
```

Set $`v_0^*=D_0/D`$, $`v_k^*=D_k/D`$. Since $`L`$ lies on the line, the intermediate values $`v_i^*`$ defined by

```math
r_i(v_i^*+J_{q_i})
  =q_i(v_{i-1}^*+J_{r_i}),\qquad 1\le i\le k \tag{19}
```

are consistent at both ends, by (15). All these fractions have height at most $`P^{10k}`$ by $`k`$ steps with the polynomial size branches in (5).

In each retained incidence,

```math
v_i^*\equiv c_{p,i}\pmod{p^\sharp} \tag{20}
```

by (14), since all $`r_i`$ are units at this prime. Rational residues are taken only when the reduced denominators are units.

At each coarse bin $`v`$ list all values $`v_i^*`$ used there, in any position. The size of the list is

```math
\lesssim P^{1+\rho-\eta}
  =P^{1-u} \tag{21}
```

up to subpowers. Indeed there are $`\lesssim P^{1+\rho}`$ possible pairs of an auxiliary label and a digit modulo its prime at $`v`$ by (9). A listed value agrees with $`\gtrsim P^\eta`$ of these pairs by (20) and by the subpower lift count at a specified digit and projected path. Two distinct rational values agree simultaneously at only subpower many pairs by a nonzero cross determinant and one choice of $`p`$ per $`p^\sharp`$. Thus for list size $`J`$ and total agreement count $`S`$ we have

```math
S^2\lesssim P^{1+\rho}(S+J^2),\qquad S\gtrsim J P^\eta.
```

Since $`2\eta>1+\rho`$ by (18), this gives (21). In particular $`1-u<1/2`$.

## 2. Two prescribed edges

A listed value $`z`$ at $`v`$ prescribes the item $`(v,q,y)`$ counted in $`A_v`$ if

```math
z\equiv-J_q\pmod {q^\sharp}. \tag{22}
```

It suffices to consider labels satisfying (3) from the original graph. For the item $`(v,p,y')`$ this rule uses $`-j_p`$ in place of $`-J_q`$.

We claim that apart from a negligible number of retained incidences, $`v_1^*`$ prescribes the two projected edges labeled $`q_1`$ and $`r_2`$ at $`v_1`$. If the first prescription fails, $`q_1^\sharp`$ divides the denominator of $`v_0^*`$ by (19), since $`r_1`$ is a unit at that prime. Thus given $`v_0^*`$ there are $`\lesssim1`$ choices for $`q_1`$ by (3) and the divisor bound. In the count of paths in the auxiliary graph start at a right vertex, choose one of the $`\lesssim P^{1-u}`$ values at $`v_0`$, and bound all choices by degrees as in (11), except for the step labeled $`q_1`$. At this step there are only subpower choices since each label occurs at most once at a left vertex. This costs a fraction at most

```math
\lesssim P^{1-u}/\ell
```

of (11), saving a power since $`T\le\beta<1/2`$ and $`u>1/2`$.

If the second prescription fails, $`r_2^\sharp`$ divides the denominator of $`v_2^*`$. Solving (19) backwards shows that this denominator divides the product of the denominator of $`v_k^*`$ with $`\prod_{i>2}q_i`$. These factors $`q_i`$ are coprime to $`r_2^\sharp`$, so $`r_2^\sharp`$ divides the endpoint denominator. Count from the last vertex instead, with exactly the same saving. This proves the claim.

## 3. Recovering the degrees

For a coarse bin $`v`$ and a listed value $`z`$ let $`d(v,z)`$ count the items $`(v,q,y)`$ it prescribes. At fixed $`q`$, the residue condition leaves subpower choices of $`J_q`$ by (3) and the bound $`|J_q|\lesssim P`$. At fixed branch this determines $`y`$ within $`\lesssim1/Y`$.

Thus $`d(v,z)\lesssim P`$. Two different values prescribe only $`\lesssim1`$ common items by a nonzero cross determinant and the same branch count. Hence by $`A_v\lesssim P^{1+\rho}`$ and the square of (21),

```math
\sum_z d(v,z)\lesssim P^{1+\rho},\qquad
\sum_z d(v,z)^2\lesssim P^{2+\rho}.
```

At the vertex with $`v_1=v`$ and $`v_1^*=z`$, choose $`p`$ first. By (20), this fixes the digit at that vertex modulo $`p^\sharp`$, giving $`\lesssim1`$ choices for $`y'`$ as in Paths §1. There are at most $`\lesssim d(v,z)^2`$ choices of the two adjacent edges in the auxiliary graph, since their projected items are prescribed and each item with this $`p,y'`$ fixes the row up to subpowers. The remaining choices are bounded by degrees. We obtain

```math
\begin{aligned}
  E&\lesssim P \sum_{v,z} d(v,z)^2
    \,\ell^2 (P^{1+\theta}\ell)^{k-2}\\
  &\lesssim P R P^{2-\delta}\ell^2(P^{1+\theta}\ell)^{k-2},
\end{aligned}
```

using (8). Dividing by (11) gives $`1\lesssim P^{-\delta-\theta}`$ and hence

```math
\theta=\delta=0. \tag{23}
```

## 4. The two original bins

In each retained incidence take the auxiliary edge labeled $`q=q_1`$ at $`v=v_1`$, with original data $`x,p,q,y,y'`$ and value $`z=v_1^*`$. A fixed such edge occurs in at most

```math
\lesssim P\ell^2(P\ell)^{k-2}
```

paths of the chosen length, by the degree bounds and (23). Consequently the retained incidences yield $`\gtrsim RP^2`$ distinct pairs of $`\Omega`$.

The value $`z`$ prescribes both items $`(v,q,y)`$ and $`(v,p,y')`$, by §2 and (20). Discard pairs in which either of these items is prescribed by more than one listed value. Indeed, at $`v`$ there are $`\lesssim P^{2(1-u)}`$ such ambiguous items by (21) and the intersection bound. In either orientation an item gives at most $`\lesssim A_v\lesssim P^{1+\rho}`$ pairs. By (8) the total cost is

```math
\lesssim R P^{-\rho}P^{2(1-u)}P^{1+\rho}
  =o(R P^2)
```

with a power saving since $`u>1/2`$.

For the remaining $`\gtrsim R P^2`$ pairs use

```math
f=(z+J_q)/q,\qquad f'=(z+j_p)/p.
```

These fractions have height at most $`P^{100k}`$ by the bound in §1. By (6),

```math
x^*=\frac{f+I}{p}=\frac{f'+I'}q. \tag{24}
```

The first edge belongs to $`C(y,f)`$ and the other to $`C(y',f')`$. Indeed $`q(f+I)=z+j_p+p I'`$ vanishes modulo $`p^\sharp`$, so (4) holds since $`q`$ is a unit there. Use the symmetric argument for $`f'`$.

At fixed $`y,q`$ the coarse bin $`v`$ has subpower choices by (5), and then the nonambiguity fixes $`z`$. Thus there are $`\lesssim1`$ choices of $`f`$. Likewise $`y',p`$ leave $`\lesssim1`$ choices of $`f'`$. When $`T>0`$, [the choice of $`\Omega`$](setup.md#2-the-pairs-to-be-used) now gives at most $`\lesssim RP\cdot P^{1-\xi}`$ pairs, impossible. We finish with [the case of full label degree](finish.md).
