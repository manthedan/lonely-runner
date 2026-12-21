# A pair of preimages

[Main results](README.md#2-a-graph-lemma) · [Previous chapter](factors.md)

## 1. The claim needed from a lift

Use the graph and parameters from [Factors §§1–4](factors.md), with row labels $`\mathcal L_x`$. Recall $`b\le 2s`$ from (6). Fix a sufficiently small $`\delta>0`$ such that

```math
4b+2\delta<\gamma,\qquad
2b+\mu+\delta<\gamma. \tag{10}
```

Indeed $`\gamma\ge 2-s`$ and $`s<1/5`$.

At an original row $`x`$ consider the following list of real fractions $`x^\circ`$, with $`x`$ represented in $`[0,1)`$. Include all reduced fractions of denominator $`d`$ for which some dyadic $`U\ge1`$ satisfies

```math
d U\le K H^{2b+\delta},\qquad |x-x^\circ|\le U/X,\qquad
n_d(U)\ge d U H^{-2b-\delta}. \tag{11}
```

Use the original occupancy counts of the graph entering [Factors §1](factors.md#1-the-allowed-parameters), before the last deletions. Later we will only need a subpower list on retained rows.

Consider an arbitrary family $`\Omega`$ of pairs

```math
((x,p,y),q), \qquad q\in\mathcal L_x,
```

where $`(x,p,y)`$ is an edge with label $`p`$ at row $`x`$ and bin $`y`$. Assume $`|\Omega|\gtrsim K\ell^2`$. For a bin $`y`$ and label $`q`$ write $`\Omega_{yq}`$ for the edges giving such pairs. An ordered tuple consists of $`y,q`$ and two edges $`(x_i,p_i,y)\in\Omega_{yq}`$, $`i=1,2`$. Write $`I_i`$ for their branches, so $`p_i x_i-y=I_i+O(1/Y)`$ with $`y`$ the bin center.

**Lemma 4.** We may choose $`\tau\ge0`$ and a collection of $`\gtrsim K P^3 H^\tau/\lambda^2`$ ordered tuples with the following property. Every subcollection of $`\gtrsim K P^3 H^\tau/\lambda^2`$ tuples contains a tuple with list elements $`x_i^\circ`$ satisfying

```math
p_1 x_1^\circ-I_1=p_2 x_2^\circ-I_2. \tag{12}
```

This statement is sequential. We may first pass to a subsequence to make the choices. The property must then hold even on further subsequences for sufficiently large $`H`$.

## 2. Coarse bins and tuples

In $`\Omega`$ discard pairs for which $`p^\sharp,q^\sharp`$ have a common factor. This costs $`o(|\Omega|)`$ since each $`p`$ excludes $`\lesssim P H^{-\theta}`$ choices of $`q`$ by counting multiples, and $`\theta>t`$. Use coarse bins $`z`$ at width comparable to $`P/Y`$ for the product $`q y`$ modulo one. Write $`m_{p,z}`$ for the number of original bins $`b'`$ with $`p b'`$ at distance $`\lesssim P/Y`$ from $`z`$. Use $`A_z=\sum_p m_{p,z}`$ over all positive integers in the common range $`\asymp_*P`$. Allow fixed common subpower factors large enough to include $`(q,y)`$ and every $`(p,b')`$ with $`(x,p,y)\in\Omega_{yq}`$ and $`q x`$ in $`b'`$. Thus by [Compression (3)](compression.md#1-a-shortest-label-scale),

```math
\sum_z A_z^2+P\sum_{p,z}m_{p,z}^2\lesssim R P^2 H^\zeta,
  \qquad R=K/\lambda^2,\qquad
\zeta=\max(\beta-2t,0). \tag{13}
```

Indeed $`R P/Y\asymp_* H^{\beta-2t}`$. Also $`\sum_z A_z\lesssim R P`$.

For each $`(q,y)`$ with $`q y`$ in $`z`$ we have $`|\Omega_{yq}|\lesssim A_z`$. Indeed $`(p,b')`$ determines $`x`$ up to subpower choices from

```math
\|p x-y\|,\ \|q x-b'\|\lesssim1/Y.
```

Subtract one solution and cross multiply to obtain exactly proportional nearest integers, since $`P/Y`$ saves a power. Thus the possibilities for $`x`$ are within $`\lesssim1/X`$ of $`\gcd(p,q)\lesssim1`$ translates of one point. Use row spacing.

If $`\zeta>0`$, set $`\tau=0`$ and retain all $`(q,y)`$ for which $`|\Omega_{yq}|\gtrsim P`$, with a common cutoff retaining at least half the pairs. This is possible since there are $`\lesssim R P`$ choices and $`K\ell^2=R P^2`$.

If $`\zeta=0`$, choose a dyadic band $`A_z\asymp_* P H^\tau`$ retaining $`\gtrsim R P^2`$ pairs. Since $`\sum_z A_z\lesssim R P`$, we have $`\tau\ge0`$. Among these bins there are $`\lesssim R P H^{-\tau}`$ possibilities for $`(q,y)`$ by (13). Hence we can require

```math
|\Omega_{yq}|\asymp_* P H^\tau,\qquad
m_{q,z}\lesssim H^\tau,
```

still retaining $`\gtrsim R P^2`$ pairs. For the second cut use $`\sum m_{q,z}^2\lesssim R P`$. In detail, the number of choices $`(q,y)`$ violating the cut at threshold $`L`$ is at most $`\lesssim RP/L`$, each accounting for $`\lesssim P H^\tau`$ pairs. Take $`L`$ a sufficiently large subpower times $`H^\tau`$.

In either case take all tuples from the retained pairs requiring also $`(p_1^\sharp,p_2^\sharp)=1`$. For each first edge this excludes $`\lesssim P H^{-\theta}\lambda`$ second edges by the multiplicity bound in [Factors §4](factors.md#4-the-surviving-labels). This is negligible compared to $`P`$ since $`\theta>t`$. This proves the stated lower bound on tuples in Lemma 4. We now consider **any** subcollection retaining this bound.

## 3. At a fixed pair of labels

First group by the ordered edge pair, forgetting $`q`$. At fixed $`(p_1,p_2)`$ there are $`\lesssim R\lambda^2=K`$ possible edge pairs. Retain a common dyadic count $`J`$ of values of $`q`$ per edge pair, keeping $`\gtrsim K P^3 H^\tau/\lambda^2`$ tuples. Then for some $`a`$,

```math
J\asymp_* P H^{-2t+a},\qquad
\tau\le a\le t.
```

The lower bound follows by counting all pairs, the upper bound by $`J\lesssim\ell`$. There are $`\gtrsim K P^2 H^{-a+\tau}`$ distinct edge pairs retained.

For each such edge pair put

```math
\Sigma=p_1 p_2,\qquad T=P X=P^2 Y.
```

Choose $`0\le j<\Sigma`$ satisfying $`j\equiv I_i\bmod p_i^\sharp`$ by coprimality, once per edge pair independently of $`q`$. Set

```math
w_i=(j-I_i)/p_i\bmod1,\qquad u=(y+j)/\Sigma.
```

The $`w_i`$ have subpower denominators by (9). We have, as in [the simultaneous preimage construction](../fixed-margin/lifts.md#1-fine-scales),

```math
x_i\equiv p_{3-i}u-w_i+O(H^{o(1)}/X)\pmod1. \tag{14}
```

Group by $`(p_1,p_2,w_1,w_2)`$, called a system. There are $`\lesssim P^2`$ systems. Use left cells at width comparable to $`1/T`$ for $`u`$ modulo one. A cell in a system determines the edge pair up to subpower choices, by (14), by $`y=\Sigma u\bmod1`$ and by spacing. Keep one representative edge pair per left cell. Keep a common dyadic number $`K'`$ of occupied left cells per system accounting for $`\gtrsim K P^2 H^{-a+\tau}`$ representative pairs. Thus

```math
\begin{gathered}
K'\asymp_* K H^{-c'},\qquad 0\le c'\le a-\tau,\\
\#\{\text{systems retained}\}\gtrsim P^2 H^{-a+\tau+c'}.
\end{gathered}
```

At each representative retain its $`J`$-scale set of labels $`q`$, each giving an edge to a right cell at width comparable to $`P/T=1/X`$ containing $`v=q u\bmod1`$. All cells on each side come from a single equal partition. Use the cell centers as vertices, so there is one edge at most at each left vertex and label.

## 4. The total number of right cells

For each occupied right cell of a system take a contributing tuple. With $`b_i`$ the original bin of $`q x_i`$ and $`z`$ the coarse bin of $`q y`$, we have modulo one

```math
\Sigma v=q y,\qquad
p_{3-i}v=b_i+q w_i+O(H^{o(1)}/Y).
```

The two pairs $`(p_i,b_i)`$ were counted in $`A_z`$. For these data and the subpower choices of $`w_i,q w_i\bmod1`$ write

```math
v=(z+j')/\Sigma+O(H^{o(1)}/X)\pmod1
```

with $`j'`$ modulo $`\Sigma`$, interpreting $`z`$ as a bin center.

The two formulas for $`p_{3-i}v`$ determine $`j'`$ modulo $`p_i`$ since $`P/Y`$ saves a power. This leaves subpower choices for $`j'`$ and the right cell. Thus the total number of right cells in all systems together is

```math
\lesssim \sum_z A_z^2\lesssim R P^2 H^\zeta.
```

Fix one retained system with at most

```math
\lesssim R H^{\zeta+a-\tau-c'}
\asymp_* K' H^{\zeta+a-\tau-2t} \tag{15}
```

right cells. This system has $`\asymp_* K' J`$ edges.

For $`\zeta=0`$, a fixed right cell and label $`q`$ have multiplicity $`\lesssim H^\tau`$. Indeed $`q y`$ is determined up to $`\lesssim P/Y`$ by $`\Sigma v`$, so there are subpower choices of $`z`$. For each one there are $`\lesssim H^\tau`$ original bins $`y`$ since $`m_{q,z}\lesssim H^\tau`$. Each $`b_i`$ is determined up to subpower choices by $`p_{3-i}v`$ and $`q w_i`$. Now $`p_i,q,y,b_i`$ give subpower choices of $`x_i`$ by the same proportionality as in §2. This proves the multiplicity bound since we used one $`u`$ per edge pair.

## 5. Degrees of the lifted graph

To summarize, use parameters

```math
Z=P H^{\tau-\zeta},\qquad
w=2t+\zeta-a-\tau=b-a-\tau,\qquad
J Z\asymp_* P^2 H^{-w}. \tag{16}
```

In particular $`0\le w\le b<\theta`$. For $`\zeta>0`$ we have the stronger $`w\le b=\beta\le s`$. By (15) the right count is $`\lesssim K' J/Z`$.

For $`\zeta>0`$, apply (3) on the left vertices with $`K',T,P`$ in place of $`J,T,L`$ there. Since $`K'P/T\lesssim K/X`$, we can discard edges of multiplicity above a sufficiently large subpower times $`P/J`$ at fixed right vertex and label, retaining $`\gtrsim K'J`$ edges. Thus for either value of $`\zeta`$, the multiplicity at fixed right vertex and label is

```math
\lesssim (Z/P) H^w\asymp_* P/J.
```

For $`\zeta=0`$ it is actually $`\lesssim Z/P`$ by §4.

Use left and right vertices $`u,v\in[0,1)`$ at cell centers from now on, retaining the tuples on record at their edges. An edge labeled $`q`$ has integer branch $`I`$ with

```math
q u-v=I+O(H^{o(1)} P/T).
```

All rough parts $`q^\sharp`$ are squarefree. After any restriction retaining $`\gtrsim K'J`$ edges, we can iteratively prune to minimum degrees $`\gtrsim J,Z`$ on left and right respectively, losing at most half the retained edges, by the vertex bounds. In any bounded length path count we can require all rough parts pairwise coprime. Indeed a previous label excludes $`\lesssim P H^{-\theta}`$ labels by counting multiples. On the left this is negligible by $`J\gtrsim P H^{-2t}`$, and on the right by the multiplicity estimate and $`w<\theta`$.

We next [force rational approximations on these finer cells](paths.md).
