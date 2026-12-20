# Paths with an original bin allowed at one end

[Graph lemma](README.md#2-graph-form) · [Margins](margins.md)

## 1. The two graphs

We recall the inputs from Prime Paths, retaining its notation. Suppose Lemma 3 fails. First take the [minimal graph and pair family](../prime-paths/setup.md). Use exponents to base $`P`$ from here on, with

```math
\nu=1/[P],\qquad \beta=3-\nu,\qquad a=\nu[h],
  \qquad \lambda=P/\ell,\qquad R=K/\lambda^2,\qquad
T=\log_P\lambda+o(1).
```

The minimizing argument gives

```math
0<\beta<1/n,\qquad 0\le T\le\beta,\qquad
0<a\le(3-\beta)h_n. \tag{2}
```

Indeed minimize $`[P]`$ keeping the new upper bound with fixed slack, and then $`[\lambda]`$, retaining the fixed lower bound on $`[\ell]`$, the assignment exponent and $`[h]`$. The argument in Setup applies unchanged. Its strict comparisons use $`[P]<1/2`$ and $`P^{1.2}K/X`$ saving a power, which hold since $`\nu>8/3`$. For the entropy choice in Setup §2 with $`T>0`$ use any sufficiently large fixed number of independent labels, unrelated to $`n`$.

Each retained label $`p`$ has a prime divisor $`p^\sharp`$ with $`p/p^\sharp\lesssim1`$. At each original bin $`y`$ and fixed label $`p`$ there are $`\lesssim\lambda`$ rows with an edge to the bin at that label. The family $`\Omega`$ has $`\gtrsim RP^2`$ pairs $`p,q`$ at rows $`x`$, with $`p^\sharp\ne q^\sharp`$ and one possible first label $`p`$ per prime $`p^\sharp`$. Each pair supplies data

```math
\begin{aligned}
  p x-y&=I+O(P^{o(1)}/Y),& q x-y'&=I'+O(P^{o(1)}/Y),\\
  q y-v&=J_q+O(P^{1+o(1)}/Y),&
  p y'-v&=j_p+O(P^{1+o(1)}/Y),\\
  q I+J_q&=p I'+j_p, &&
\end{aligned} \tag{3}
```

where $`v`$ is the coarse bin center for $`p q x`$, at width comparable to $`P/Y`$, and the branches are integral. The [bad-pair condition](../prime-paths/setup.md#2-the-pairs-to-be-used) at $`T>0`$ will be used at the end.

Apply [Prime Paths Bins](../prime-paths/bins.md), giving a projected graph and an auxiliary graph. All uses there of the numerical hypotheses follow from (2). In particular $`P/Y`$ saves a power. The parameters $`\rho,\delta,\theta`$ satisfy one of

```math
\begin{array}{lll}
  \delta=\theta=\rho, & 0\le\rho\le T,\\
  \delta=0,& \rho=(\beta-2T)_+,& 0\le\theta\le\rho.
\end{array} \tag{4}
```

The projected edges $`(y,q,v)`$ have degrees $`\lesssim P^{1-\delta}`$ at the $`\lesssim R`$ original bins $`y`$, and $`\lesssim P^{1+\rho}`$ at the $`\lesssim R P^{-\rho-\delta}`$ coarse bins $`v`$. At $`v`$ there are in total $`\lesssim P^{1+\rho}`$ items, which are the possible triples $`(v,q,y)`$ counted by $`A_v`$ there, including the items in the opposite role $`(v,p,y')`$. At fixed $`p,v`$ or $`q,v`$ in use the number of such bins $`y'`$ or $`y`$ respectively is $`\lesssim P^\rho`$.

Each auxiliary edge is a pair, with label $`q`$, from $`(p,x,y)`$ to $`(p,v,y')`$. After pruning there are $`\gtrsim RP^2`$ edges with degrees $`\asymp_*\ell`$ on the left and $`\asymp_*P^{1+\theta}`$ on the right. At any fixed label $`q`$ the multiplicities are at most one on the left and $`\lesssim P^\rho`$ on the right. The projection of this edge is $`(y,q,v)`$.

## 2. Counts at fixed endpoints

Use auxiliary paths of length $`n=2k-b`$ whose projection is

```math
v_0\xrightarrow{r_1} y_1 \xrightarrow{q_1} v_1
\xrightarrow{r_2} y_2 \xrightarrow{q_2} v_2
  \longrightarrow\cdots\xrightarrow{q_k} v_k
```

for $`b=0`$. For $`b=1`$ omit the first edge, starting at $`y_1`$, and put $`r_1=1,\ J_{r_1}=0`$ in all formulas. Denote the start vertex in the projection by $`s`$, equal to $`v_0`$ or $`y_1`$. The branch $`J`$ at an edge is from (3). Require pairwise distinct large primes of the actual edge labels, also different from $`p^\sharp`$. This omits a negligible fraction by the degree and multiplicity bounds and $`\rho,T<1/3`$.

The counts of auxiliary paths and projected paths are respectively $`\asymp_* E`$ and $`\lesssim E_0`$, where

```math
\begin{aligned}
  E&=R P^{1-\theta}\ell^{-b}(P^{1+\theta}\ell)^k,\\
  E_0&=R P^{-\rho-\delta}P^{-b(1-\delta)}
    (P^{2+\rho-\delta})^k.
\end{aligned} \tag{5}
```

Indeed count in reverse order from the right end. The number of auxiliary right vertices is $`\asymp_* R P^{1-\theta}`$. The last step in this reverse ordering, when present, uses the left degree.

Use digits $`c_{p,i}=-j_p`$ at each right vertex, and for the original start when $`b=1`$ put $`c_{p,0}=-I`$ there. We have

```math
r_i c_{p,i}\equiv q_i c_{p,i-1}+C_i\pmod{p^\sharp},
  \qquad C_i=q_i J_{r_i}-r_i J_{q_i}. \tag{6}
```

This is [the branch identity](../prime-paths/paths.md#1-paths-and-branches), with the odd first step following directly from (3).

At a fixed projected path and $`p`$, prescribing any one digit modulo $`p^\sharp`$ leaves subpower choices of auxiliary lift. Indeed (6) gives every digit. Each right digit recovers $`y'`$ up to subpowers and then $`x`$ at each incident edge as in the cited proof. All edges have a right vertex. Thus the multiplicity at a fixed projected path and $`p`$ is $`\lesssim P^\rho`$ by the last vertex. It is **also** $`\lesssim P^T`$, since at the first $`y_1`$ and fixed $`p`$ there are $`\lesssim\lambda`$ possible rows $`x`$, each determining the digit at $`v_1`$ by (3). Write

```math
w=\min(T,\rho).
```

Associate the point $`L_*`$ to the projected path by

```math
A=\prod_i q_i,\qquad B=\prod_i r_i,\qquad
C=\sum_i\left(\prod_{j<i} r_j\prod_{j>i}q_j\right) C_i,\qquad
L_*=(A:-B:C).
```

Then $`(A,B)\lesssim1`$ and

```math
A c_{p,0}-B c_{p,k}+C\equiv0
\pmod{p^\sharp}. \tag{7}
```

Use the [reconstruction in Prime Paths](../prime-paths/paths.md#2-the-projective-point). At fixed endpoints each projective point has height at most $`P^{k+2}`$ and determines the projected path up to subpower multiplicity. For $`b=1`$ factor $`A,B`$ as there. Since $`y_1`$ is fixed and $`q_1`$ known, we have subpower choices for $`v_1,J_{q_1}`$. Subtract the first term of $`C`$ and continue the same reconstruction at $`v_1`$.

## 3. Number of residue lines

At each endpoint pair keep one projected path with most lifts per point. A lift is called an incidence. Choose common dyadic ranges for the $`P^{\eta+o(1)}`$ incidences per point, then for the $`P^{m+o(1)}`$ points per endpoint pair in use, keeping $`\gtrsim E`$ incidences. From (5) and the bound $`R^2 P^{-(2-b)(\rho+\delta)}`$ up to subpowers on the number of endpoint pairs, we get

```math
\begin{aligned}
  \eta&\ge1-(k-b)T-(k-1)(\rho-\theta)+(k+1-b)\delta,\\
  m+\eta&\ge n-1-a-(k-b-2)T+(k-1)\theta+(2-b)(\rho+\delta).
\end{aligned} \tag{8}
```

Define

```math
u=\eta-w,\qquad g=1+bT+(2-b)\rho.
```

Every point has $`\gtrsim P^u`$ distinct auxiliary primes by the new lift multiplicity and the single choice of $`p`$ per $`p^\sharp`$. At given endpoints, (7) uses $`\lesssim P^g`$ possible pairs of a prime and a residue line. Indeed at a fixed prime the final vertex gives $`\lesssim P^\rho`$ digit choices. The first gives $`\lesssim P^\rho`$ for $`b=0`$ and $`\lesssim P^T`$ for $`b=1`$ by the original bin multiplicity. We now [compare these exponents](margins.md).
