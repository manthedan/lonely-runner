# Projection and separate branch vertices

[Pair family](setup.md#2-the-pairs-to-be-used) · [Paths](paths.md)

## 1. A centered projection estimate

Use the notation

```math
x,p,q,y,y',v
```

for a pair of $`\Omega`$, where $`p x,q x`$ modulo one belong respectively to the original bins $`y,y'`$, while $`p q x`$ belongs to $`v`$, a member of an equal partition with width comparable to $`P/Y`$. All points and bin centers are in $`[0,1)`$. Thus $`\|q y-v\|,\|p y'-v\|\lesssim P/Y`$. In particular we have

```math
\begin{aligned}
  p x-y&=I+O(P^{o(1)}/Y), & q x-y'&=I'+O(P^{o(1)}/Y),\\
  q y-v&=J_q+O(P^{1+o(1)}/Y), & p y'-v&=j_p+O(P^{1+o(1)}/Y)
\end{aligned} \tag{5}
```

with integer branches. Here $`J_q`$ is fixed at $`(v,q,y)`$ and $`j_p`$ at $`(v,p,y')`$. The identity

```math
q I+J_q=p I'+j_p \tag{6}
```

is exact by integrality since $`P/Y`$ saves a power.

At each $`(v,q,y)`$ the choice of $`(p,y')`$ determines the pair up to subpower multiplicity. Indeed (3) and the prime restriction give $`(p,q)\lesssim1`$.

For the difference of two solutions $`x`$, the nearest integers after multiplication by $`p`$ and $`q`$ are exactly proportional by $`P/Y`$ saving a power. Thus all solutions are confined to the $`\lesssim1/X`$ neighborhoods of $`(p,q)`$ translates of one point, and we use row spacing.

Let $`m_{p,v}`$ count original bins $`y'`$ with $`\|p y'-v\|\lesssim P/Y`$ and put $`A_v=\sum_p m_{p,v}`$ over all positive integers in the common label range. Use fixed common subpower factors large enough to include every occurrence in (5), for either role. Define

```math
\zeta=\max(0,\beta-2T).
```

The [centered projection estimate](../dense-completion/completion.md#1-a-centered-estimate) applies to the $`\lesssim R`$ original bin centers, since $`P/Y`$ saves a power. As $`R P/Y=P^{\beta-2T+o(1)}`$, it gives nonnegative errors with

```math
\begin{aligned}
  m_{p,v}&\lesssim P^\zeta+E_{p,v},
  &\sum_{p,v} E_{p,v}^2&\lesssim R P,\\
  A_v&\lesssim P^{1+\zeta}+F_v,
  &\sum_v F_v^2&\lesssim R P^2.
\end{aligned} \tag{7}
```

The second line follows by Cauchy–Schwarz in $`p`$. Also $`\sum_v A_v\lesssim R P`$ by counting all pairs of a bin and a label with subpower neighboring choices.

## 2. The coarse bin range

Choose a dyadic band $`A_v\asymp_* P^{1+\sigma}`$ accounting for $`\gtrsim R P^2`$ pairs of $`\Omega`$. Since each $`v`$ accounts for at most $`\lesssim A_v^2`$ pairs, we have $`\sigma\ge0`$.

Put

```math
\rho=\max(\zeta,\sigma),\qquad
\delta=\begin{cases}
  \rho&\text{if }\sigma>\zeta,\\
  0&\text{if }\sigma\le\zeta.
\end{cases}
```

Then

```math
\#\{v\text{ in use}\}\lesssim R P^{-\rho-\delta},
  \qquad\sum_{v\text{ in use}} A_v\lesssim R P^{1-\delta}.
\tag{8}
```

Indeed when $`\sigma>\zeta`$, the errors $`F_v`$ in (7) must supply $`A_v`$ on these bins, giving the bound $`R P^{-2\rho}`$ on their number. Otherwise if $`\zeta>0`$ there are only $`O(Y/P)\lesssim R P^{-\zeta}`$ bins in the partition. At $`\sigma=\zeta=0`$ use $`\sum A_v\lesssim R P`$ and $`A_v\gtrsim P`$. This proves (8) in all cases.

For further comparisons note that $`\delta\le T`$. Each triple $`(v,q,y)`$ accounts for $`\lesssim P\lambda`$ pairs by the bin degree at $`y`$. Their number is at most the second bound of (8), and the total pair count is $`\gtrsim RP^2`$. In particular $`0\le\rho\le\beta`$ since $`T\le\beta`$.

After discarding few pairs we have

```math
m_{p,v}, m_{q,v}\lesssim P^\rho. \tag{9}
```

For example take a threshold $`L`$ above $`P^\rho`$ by a sufficiently large subpower factor. A triple $`(v,p,y')`$ with $`m_{p,v}>L`$ uses a term where $`E_{p,v}`$ supplies $`m_{p,v}`$ up to subpowers.

There are $`\lesssim RP/L`$ such triples by (7), each accounting for $`\lesssim A_v\lesssim P^{1+\rho}`$ pairs. This proves the first cut, and the other follows in the same manner.

Also require that each remaining triple $`(v,q,y)`$ occurs on $`\gtrsim P^{1+\delta}`$ pairs, with the common cutoff taken sufficiently small up to subpowers. This preserves $`\gtrsim R P^2`$ pairs by (8). For any $`y`$, all pairs together number $`\lesssim P\lambda\ell=P^2`$, using first the bin and then the row degree. Thus there are at most $`\lesssim P^{1-\delta}`$ remaining triples at each $`y`$.

## 3. The projected graph and the auxiliary graphs

Project to a graph with left vertices $`y`$, right vertices $`v`$ and one edge labeled $`q`$ per remaining triple $`(v,q,y)`$. Its degrees are

```math
\lesssim P^{1-\delta}\quad\text{on the left},\qquad
  \lesssim P^{1+\rho}\quad\text{on the right}.
```

The second bound follows from $`A_v`$. At fixed label the bounds are $`\lesssim1`$ on the left by (5), and $`\lesssim P^\rho`$ on the right by (9).

Use $`p`$ as the auxiliary label. Make a bipartite graph with each remaining pair as an edge, labeled $`q`$, from $`(p,x,y)`$ to $`(p,v,y')`$. Thus the same $`p`$ persists along any path. We keep **distinct** vertices at a fixed $`p,v`$ for different possible bins $`y'`$. In this auxiliary graph the left degrees are at most $`\lesssim\ell`$ and the right degrees at most $`\lesssim P^{1+\rho}`$ by $`A_v`$ and §1. At a fixed label the multiplicities are at most one on the left, and $`\lesssim P^\rho`$ on the right by (9) and §1.

The number of left vertices is at most $`\lesssim P R\lambda`$ by the original multiplicity, and the number of right vertices is at most $`\lesssim R P^{1-\delta}`$ by (8). Retain a dyadic band of right degrees $`P^{1+\theta+o(1)}`$ accounting for $`\gtrsim RP^2`$ edges. Then

```math
\delta\le\theta\le\rho,\qquad
\#\{\text{right vertices}\}\asymp_* R P^{1-\theta}.
\tag{10}
```

By the vertex counts, iteratively pruning vertices with too few edges lets us retain $`\gtrsim RP^2`$ edges with all positive degrees

```math
\asymp_*\ell\quad\text{on the left},\qquad
\asymp_*P^{1+\theta}\quad\text{on the right}.
```

Indeed use thresholds small enough up to subpowers to lose at most half the edges. Equation (10) still holds on the remaining right vertices of positive degree.

We next [count paths in the auxiliary graph](paths.md), using the same projected graph as before these degree restrictions.
