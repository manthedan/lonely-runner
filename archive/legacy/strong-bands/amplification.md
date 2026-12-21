# Many opposite coefficients at each of many pairs

[Main results and proof index](README.md)

## 1. Preparing one family

Throughout this chapter restrict to (1) and (2) in the [statement](README.md). We use two earlier constructions, specifying the ranges in which they enter. As in [the conditional entropy estimate](../rank-menus/entropy.md) take a band

```math
S/2\le\log h\le S,\qquad
(\log N)^{1/2000}\le S=o(\log N),\quad H=e^S,\quad B=\log S
```

with weight at least $`N^2 B^{-2}`$. Call a family large if its weight is at least $`N^2 H^{-o(1)}`$. The smaller losses here, measured relative to $`H`$, concern the original records before increasing the coefficients.

Write $`C_i=|a_i|/u_i`$. We can require that each $`C_i`$ has part on primes $`\le\exp(B^2)`$ at most $`\exp(\sqrt S)`$. Call integers through $`H`$ with this property admissible. Any integer of positive magnitude bounded by a fixed power of $`N`$ has at most $`H^{o(1)}`$ admissible divisors. We can also require

```math
(C_i,x_j x_k)\le H^{o(1)},\qquad
(a_i,a_j)\le H^{o(1)},\qquad
\max x_i\le H^4\min x_i. \tag{6}
```

At fixed $`x_i,x_j`$ the weight with a prescribed ratio $`a_i/a_j`$ is at most $`H^{-\rho}`$ with $`\rho=1/10000`$.

Indeed the smooth part condition is [admissibility](../rank-menus/entropy.md#1-admissible-divisors). All the other statements follow from [preparing the coefficients and slopes](../freeze/preparation.md), with $`\epsilon=1/2000`$, using the weaker smooth cutoff $`\exp(S/B)`$ there. Those estimates use (1), the size and height bounds and primitivity. No lower bound on pair height is needed in that preparation. The deletions there cost $`o(N^2 B^{-1000})`$.

Use [the pointwise restriction on the conditional probabilities](../rank-menus/entropy.md#3-pointwise-cost-on-a-positive-portion). This gives a large subfamily on which **every** positive-weight restriction obeys

```math
\sum_{\{i,j\}}\mathcal H(u\mid x_i,x_j)
  \le 3\mathbb E\log h-10^{-6} S/3, \tag{7}
```

using probability proportional to the restricted weights, natural logarithms and $`u=(u_1,u_2,u_3)`$. Here and below the restriction may choose any subset of the records, keeping the assigned weights. We can impose (6) before the pointwise restriction by the loss bounds above in the band selection, or impose it immediately after. In the latter order the kept weight before (6) is at least a fixed fraction of $`N^2 B^{-600}`$ by that proof.

## 2. Statement of amplification

On **any large restriction** in §1, for any fixed $`0<\gamma<1/2`$, put $`Y=N^\gamma`$. After passing to a subsequence one can find $`N^{2-o(1)}`$ distinct starting pairs $`x,y`$ in two fixed roles. For each starting pair there are $`Y^{1-o(1)}`$ distinct positive integers $`|c|`$ occurring in equations

```math
ax+by+cz=0,\qquad
0<|a|,|b|,|c|\le Y N^{o(1)},\quad
|b|,|c|\ge Y N^{-o(1)},\quad (b,c)\le N^{o(1)}. \tag{8}
```

Here $`x,y,z`$ denote labels and $`a,b,c`$ the new signed integer coefficients. Both $`y,z`$ come from the same role. The starting pairs occur on the restriction, and every $`z`$ is a neighbor of its $`x`$ there.

## 3. Finding a coefficient of low load

Fix $`\zeta=10^{-9}`$. At an ordered pair $`x_i,x_j`$ call the weight with a given signed value $`a_j/u_j`$ its load. Some order admits a large collection of records with load below $`H^{-\zeta}`$ on their value. Otherwise the records with all loads at least $`H^{-\zeta}`$ retain a large portion along a subsequence. Equivalently, if the latter collection is never large, one of the six orders gives the claim by pigeonholing.

On that putative large portion, fix $`x_i,x_j`$ and $`u`$. Each of the two coefficients $`a_i,a_j`$ has at most $`H^\zeta`$ choices by (1). Now $`C_k`$ divides $`a_i x_i+a_j x_j\ne0`$, so there are at most $`H^{o(1)}`$ choices of $`a_k`$ including sign. These data determine the record. Under normalized weights on the portion, the conditional entropy of the record given $`x_i,x_j`$ is thus bounded by

```math
\mathcal H(u\mid x_i,x_j)+2\zeta S+o(S).
```

On the other hand this conditional entropy is at least $`\mathbb E\log h-o(S)`$ since $`w\le1/h`$, total weight is at least $`N^2 H^{-o(1)}`$, and the pair entropy is at most $`2\log N`$. Sum over all three pairs to contradict (7).

## 4. Paths at one anchor

Use the large collection just found, writing $`x,y`$ for that ordered pair and $`z_*`$ for the third position. Use the bipartite graph at $`x`$ between the other two positions. For clarity write $`b',c'`$ for the original signed coefficients at $`y,z_*`$ divided by the respective $`u_i`$. We use [freezing](../freeze/paths.md) and [the local factors](../freeze/recovery.md#2-divisors-and-the-choice-of-local-factors) on this graph. We recall exactly what is needed.

* For $`M_v=x/(x,v)`$ and $`M_*`$ the gcd of $`M_v`$ over neighbors $`v`$ of $`x`$ in a component, one has $`M_v/M_*=N^{o(1)}`$ there.
* Edges are assigned once to pairs of copies of the incident vertices. Each copy has a fixed factor $`F_v`$ dividing its original normalized coefficient, so the two signed residuals of an edge are $`r_y=b'/F_y`$ and $`r_{z_*}=c'/F_{z_*}`$. A large family remains, with residual sizes $`H^{e_1+o(1)},H^{e_2+o(1)}`$ in the two positions and $`E=(e_1+e_2)/2\ge\zeta/2`$ on a subsequence.
* Each occupied copy has weight between $`H^{-3\sigma}`$ and one, where $`\sigma\to0`$. The weight there with the incident residual a multiple of $`d>H^\eta`$ is at most $`H^{-100\sigma}`$ for suitable $`\eta\to0`$, $`\sigma\le\eta^2`$, $`\sigma S\to\infty`$. With the opposite residual a multiple of $`d`$ the weight is at most $`1/d`$ by (1). The admissible divisor count through $`N^{10}`$ is $`H^{o(\sigma)}`$.

The hypotheses for freezing are $`u_i\le H`$ and polynomial labels. Those for the copy construction in the cited §2 are the large family of low loads, (1), admissibility and the pairwise gcd bounds (6). The requirement of heights above quadratic in the later endpoint argument of that paper is unused here.

Choose one occupied copy at each available starting pair. There are $`N^{2-o(1)}`$ such pairs by (1). Run paths of even length

```math
m=(\gamma+o(1))\log N/(E S)
```

from each chosen copy. Give a path the product of edge weights. Restrict both new residuals to have gcd at most $`H^\eta`$ with the product of all preceding absolute residuals. This product is at most $`N^{2\gamma+o(1)}`$. At each step the lost weight is at most $`H^{o(\sigma)}(H^{-100\sigma}+H^{-\eta})=o(H^{-3\sigma})`$ by listing admissible divisors. Thus from each start the total weight is at least $`(H^{-3\sigma}/2)^m=N^{-o(1)}`$.

Write $`P,R`$ for the products of the signed departing and arriving residuals. By alternation and the two restrictions

```math
|P|,|R|=Y N^{o(1)},\qquad (P,R)=N^{o(1)}.
```

Indeed the gcd increases by at most $`H^{2\eta+o(1)}`$ per step, including the within-step cost from (6). At a prescribed value of $`R`$ the weight from the given start is at most $`Y^{-1}N^{o(1)}`$. The list of signed arriving residuals has at most $`(2 H^{o(1)})^m=N^{o(1)}`$ choices by admissibility. Each list costs at most $`1/|R|`$ by summing recursively at the visited copies with the opposite divisor bound.

## 5. Returning to integer equations

As in [equations at the endpoints](../relative-grid/records.md#3-equations-with-shorter-coefficients), put $`n_v=v/(x,v)`$. Each edge satisfies

```math
b'n_y+c'n_{z_*}\equiv0\pmod{M_*}
```

because $`M_*`$ divides the gcd of the two $`M_v`$ there, equal to $`x/(G u_y u_{z_*})`$ for that triple's common gcd $`G`$. Multiply through the path without cancellation modulo $`M_*`$. The fixed factors at the copies give, for the final label $`z`$,

```math
P F_y n_y-R F_z n_z=C_* M_*.
```

This is an equality for some integer $`C_*`$. Since $`n_v/M_v=v/x`$ lies between $`H^{-4}`$ and $`H^4`$, the choices

```math
a=-C_*,\qquad b=P F_y M_y/M_*,\qquad c=-R F_z M_z/M_*
```

give (8) except possibly $`a=0`$. For each value of $`|c|`$ the weight from the specified start is at most $`Y^{-1} N^{o(1)}`$ by $`R\mid c`$ and the subpower divisor bound on polynomial integers. If $`a=0`$, then $`|c|/(b,c)\mid y`$, so there are only $`N^{o(1)}`$ such values per start. Discard these paths. The remaining distinct values at each start prove §2.
