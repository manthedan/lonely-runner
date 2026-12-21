# Records of paths with many auxiliary choices

[Two graphs](bins.md#3-the-projected-graph-and-the-auxiliary-graphs) · [Ordinary lines](lines.md)

## 1. Paths and branches

Take paths of length $`2k`$ between right vertices in the auxiliary graph of [Bins §3](bins.md#3-the-projected-graph-and-the-auxiliary-graphs). Require all the $`2k`$ edge labels to have pairwise distinct large prime parts, which also differ from $`p^\sharp`$. This costs negligibly since a fixed prime part allows $`\lesssim1`$ labels by (3), and the multiplicities at one label save a fixed power against the degrees, by $`\rho\le\beta<1`$.

The resulting number of paths is

```math
\asymp_* E,\qquad
E=R P^{1-\theta}(P^{1+\theta}\ell)^k. \tag{11}
```

The projection forgets the auxiliary label, the row at each left vertex and the bin $`y'`$ at each right vertex. Write the $`i`$th pair of steps in the projected graph as

```math
v_{i-1}\xrightarrow{\ r_i\ } y_i
\xrightarrow{\ q_i\ } v_i,\qquad 1\le i\le k.
```

By (8) and the projected graph degrees the number of projected paths is at most

```math
\lesssim R P^{-\rho-\delta}
(P^{2+\rho-\delta})^k. \tag{12}
```

Use the integer digit $`c_p=-j_p`$ at a right vertex $`(p,v,y')`$, as in (5). The possible digits at $`(p,v)`$ are given by its various $`y'`$. At any auxiliary edge, (6) gives

```math
c_p+J_q\equiv -q I\pmod{p^\sharp}.
\tag{13}
```

Thus along the path, writing $`c_{p,i}`$ at its right vertex over $`v_i`$ and $`J_{r_i},J_{q_i}`$ at the two projected edges through $`y_i`$, we have

```math
r_i c_{p,i}\equiv q_i c_{p,i-1}+C_i\pmod{p^\sharp},
  \qquad C_i=q_i J_{r_i}-r_i J_{q_i}. \tag{14}
```

Indeed the branch $`I`$ is shared at their left vertex in the auxiliary graph.

A fixed projected path and auxiliary label $`p`$ have at most $`\lesssim P^\rho`$ lifts to the auxiliary graph. More precisely, given also the digit modulo $`p^\sharp`$ at **any one** of the right vertices, the bound is $`\lesssim1`$. Indeed (14) determines all the other digits modulo $`p^\sharp`$ since the coefficients are units there. This determines each $`j_p`$ up to subpower choices by (3) and its size. At each such branch $`p y'-v=j_p+O(P^{1+o(1)}/Y)`$ leaves subpower choices of $`y'`$ by spacing. Now each edge has its $`p,q,v,y,y'`$ specified, which leaves subpower choices of $`x`$ by [Bins §1](bins.md#1-a-centered-projection-estimate). The first assertion follows since there are $`\lesssim P^\rho`$ starting choices of $`y'`$ by (9).

## 2. The projective point

With the projected path associate

```math
\begin{aligned}
  A&=\prod_i q_i,\qquad B=\prod_i r_i,\\
  C&=\sum_i \left(\prod_{j<i}r_j\right)
    \left(\prod_{j>i} q_j\right) C_i,\qquad
    L=(A:-B:C).
\end{aligned} \tag{15}
```

Then $`(A,B)\lesssim1`$ by (3) and the distinct large primes. The primitive representative of $`L`$ has height at most $`P^{k+2}`$. At each lift, (14) implies

```math
A c_{p,0}-B c_{p,k}+C\equiv0\pmod{p^\sharp}.
\tag{16}
```

Primitive reduction preserves this relation since $`p^\sharp\nmid A B`$.

With endpoints $`v_0,v_k`$ fixed, $`L`$ leaves subpower choices of projected path. First recover $`A,B,C`$ up to subpower choices by $`(A,B)\lesssim1`$ and factor $`A,B`$ to recover all labels at the same cost. The formula for $`C`$ modulo $`r_1^\sharp`$ fixes $`J_{r_1}`$ there, since its coefficient $`A`$ is a unit and all other terms vanish. Thus we have $`\lesssim1`$ choices for $`J_{r_1}`$ by (3) and its size, hence for $`y_1`$ by (5). The label $`q_1`$ and bin $`y_1`$ allow $`\lesssim1`$ choices of $`v_1`$ and its branch $`J_{q_1}`$. Now subtract $`(\prod_{j>1}q_j)C_1`$ from $`C`$ and divide by $`r_1`$, obtaining the analogous integer for the remaining path. Repetition proves the bound.

## 3. Exponents for the incidences

At each ordered pair $`v_0,v_k`$ and point $`L`$ retain only a projected path with the most lifts. Count its lifts as **incidences**. By §2 the cost is a subpower. Choose a common dyadic scale $`P^{\eta+o(1)}`$ for the number of incidences per projected path. Next keep a common dyadic scale $`P^{m+o(1)}`$ for the number of selected paths per ordered endpoint pair in use. These selections can retain $`\gtrsim E`$ incidences.

From the ratio of (11) to (12), and from (11) divided by the square of the endpoint count bound in (8), we have

```math
\begin{aligned}
  \eta &\ge 1-kT+(k+1)\delta-(k-1)(\rho-\theta),\\
  m+\eta &\ge 2k-1-a-(k-2)T+2(\rho+\delta)+(k-1)\theta.
\end{aligned} \tag{17}
```

Define

```math
u=\eta-\rho,\qquad g=1+2\rho.
```

For a point these exponents give respectively a lower bound for the power count of distinct auxiliary labels and an upper bound for that of all possible auxiliary labels with their two endpoint digits. The first follows from the lift multiplicity in §1, in particular $`u\le1`$. The second uses (9) at each endpoint. We claim

```math
2u>g,\qquad m>3(g-u). \tag{18}
```

If $`\delta=\rho`$, then $`\theta=\rho`$ too by (10), so (17) gives

```math
\begin{aligned}
  2u-g &\ge 1-2kT+2(k-1)\rho,\\
  m-3(g-u)&\ge2k-2-a-(3k-2)T+(3k-4)\rho.
\end{aligned}
```

Both are positive since $`T\le\beta<1/(2k+2)`$ and $`2k-2-a>3/2`$.

Otherwise $`\delta=0`$, $`\rho=\zeta=\max(0,\beta-2T)`$. Thus

```math
\begin{aligned}
  2u-g &\ge 1-2kT-(2k+2)\rho,\\
  m-3(g-u)&\ge2k-2-a-(3k-2)T-(2k+5)\rho.
\end{aligned}
```

For $`0\le T\le\beta`$, each negative combination of $`T,\rho`$ on the right is minimized at either $`T=0`$ or $`T=\beta`$. At these ends the loss is less than one in the first inequality and less than $`3/2`$ in the second, using $`k\ge3`$. This proves (18).

We use the two strict inequalities to [place the projective points on ordinary lines](lines.md).
