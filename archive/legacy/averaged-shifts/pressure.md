# A lower bound in terms of the uncovered measure

[Main results and proof index](README.md)

## 1. Statement

Use the setting of [Theorem B](application.md#2-a-family-alternative). Write $`S=\bigcup_i U_i`$. Here impose also

```math
\max_{g\ge1}|W\cap g[CN]|=o_C(N)
  \quad(C>0\text{ fixed}).
```

Pass to limits with

```math
p_N(S)\to P,\qquad M_V(W)\to m.
```

**Proposition.** If $`P>0`$, then

```math
m\ge1+P^2/2. \tag{1}
```

Thus the [bound at a nearby missed time](../grid-span/anchor.md#1-the-clipping-kernel) holds for the entire family of colored progressions. Its proof for grids uses tests at several fixed displacements. We give a version which needs only [the averaged theorem with simultaneous approximation](maximal.md#1-a-maximal-version).

By [the large reduced ratio reduction](../grid-span/decomposition.md#3-preparing-the-remaining-centers) we can delete from $`W`$ a sublist of original winning mass $`o(1)`$ so that in the remaining $`W`$ all but $`o_C(N^2)`$ pairs have $`\max(v,w)/\gcd(v,w)>CN`$, for each fixed $`C`$. Continue to use the original winning masks. No other deletions are made, and the retained winners together with $`S`$ still almost cover. The first moment and the moving-end formula apply to this $`W`$ and all bounded tests approximable in the sense of [the maximal theorem](maximal.md). Indeed any fixed approximation can be made with finitely many factors and fixed levels. Throughout we use a common finite prefix of factors when combining finite approximations. In particular the indicator $`F`$ of missing $`S`$ is approximable by the [same truncation](application.md#2-a-family-alternative) as in Theorem B. Applying the first moment at the original time against $`F`$ gives $`m\ge1`$ if $`P>0`$.

Use [the reference argument](../grid-span/anchor.md) unchanged except for two averaging steps. We recall its notation and give all the modifications. For $`0<b\le m`$ put

```math
\ell_v=\frac{2}{Nv},\quad a_v=\min(\ell_v,L),\quad
z_v=(\ell_v-a_v)/2,\quad
K(h)=\sum_{v\in W}|E_v|\mathbf1_{|h|\le a_v/2},
```

where $`E_v`$ are the retained numerators and $`L>0`$ is chosen so the mass $`b_N`$ of $`K`$ tends to $`b`$. Sample $`k`$ independent real displacements $`h_i`$ from the density $`K/b_N`$. Put $`d_i=|h_i|`$. At time $`t`$ take the closest displacement for which $`F(t+h_i)=1`$, if any. Denote the indicator of choosing $`j`$ by $`A_j(t)`$.

Only [the bound (2) at the two test times](../grid-span/anchor.md#2-testing-at-nearby-times) and [the passage from (6) to (7) at the exposed ends](../grid-span/anchor.md#4-the-ends-and-the-cancellation) require a conditional first moment at shifted times. We prove these estimates **after averaging** in $`h_1,\ldots,h_k`$. Every other estimate is deterministic at fixed displacements with uniform errors, or already averaged over these displacements.

## 2. Partitioning the displacements

Fix $`k`$ and choose an integer $`J`$. Partition the absolute displacements into $`J`$ intervals of probability $`1/J`$ each, using continuity of their law. Split each interval by the two signs and call the resulting sets bins. Except with probability at most $`\binom{k}{2}/J`$ all absolute displacements occupy different intervals. On fixing a tuple of bins with different absolute intervals the order by distance is fixed, and

```math
A_j(t)=F(t+h_j)\prod_{d_i<d_j}(1-F(t+h_i)).
```

When integrating $`A_j`$ over such a tuple the displacement measures are independent, each restricted to one interval. Thus this integral is an approximable test of $`t`$, by [the mixture formula](maximal.md#2-consequences) and products. Use the original density restricted to each bin without renormalization.

For fixed $`j`$ we can impose a bounded number of further interval restrictions on $`h_j`$, using only bins entirely within each allowed set. The error is supported on at most a bounded number of straddling bins, with total probability $`O(1/J)`$. We allow the endpoints to depend on other deterministic parameters, including the row $`v`$ and the displacement from a moving end. The estimate is applied at fixed values of those parameters. A straddling bin is discarded before applying the approximation.

## 3. Costs at the two test times

In (2) of the reference argument the near-center count at time $`t`$ has deterministic error windows once the expansion factor $`s`$ is fixed. Every row with $`z_v>0`$ is slow. Therefore we can directly apply the first moment after integration of $`A_j`$ over each fixed tuple of bins as in §2.

For the fast count at $`t+h_j`$, impose $`a_v<2d_j`$ by the bin restriction. For every tuple this now selects a deterministic subset of rows. First integrate the factors of $`A_j`$ at $`i\ne j`$ to obtain an approximable bounded function $`B_N(t)`$. Change variable to $`u=t+h_j`$ in the time integral. The multiplier of the fast count at $`u`$ after the last displacement integral is

```math
F(u)\int_{\mathrm{bin}_j}
B_N(u-h)\,\frac{K(h)}{b_N}\,dh.
```

It is approximable by the same mixture formula and thus the count can again be replaced by its mean.

For either computation the cost from repeated absolute intervals is $`O_k(1/J)`$ by the uniform bound on the integral of the full count at each displacement. For the fast threshold the straddling bins can differ by row. Take absolute values, discard all bounded tests, integrate the individual row counts over time and then use the $`O(1/J)`$ bound for each row. The summed row means are at most two at the original radius. The same error bounds hold with the counts replaced by their means. These estimates are uniform for the expansion factor $`1<s\le T\le2`$. At fixed $`J,k`$ sum the finitely many bin estimates, then send $`J\to\infty`$. This proves the averaged version of (2) in the reference argument.

## 4. Costs at the exposed ends

In (6) of the reference argument, write $`e=n/v\pm s/(Nv)`$ and $`r=t-e`$. The factor $`A_j(e+r)`$ appears with either a constant or $`F(e)`$ at the end itself. In the right-end term the restrictions are

```math
a_v\ge2d_j,\qquad -s a_v/2\le r\le-h_j,
```

and in the left-end term they are

```math
a_v\ge2d_j,\qquad -h_j\le r\le s a_v/2.
```

In the subtracted terms also require $`|r|>d_j`$. At fixed $`v,r,s`$ each list restricts $`h_j`$ to a bounded union of intervals. Keep whole bins as in §2. In each fixed tuple the conditions left on $`r`$ describe a bounded union of intervals in $`[-s a_v/2,s a_v/2]`$ with endpoint Lipschitz constants at most $`1/(Nv)`$ in $`s`$. Indeed first require the whole bin to be slow at $`v`$, then impose the bound on $`r`$ from the extreme endpoint of the bin and, if present, split the $`|r|`$ condition using the largest absolute endpoint. Intersections clip these intervals and empty pieces can have equal endpoints.

After integration over this tuple, $`A_j(e+r)`$ becomes an approximable function of $`e+r`$, the same function for each $`v,r,s`$. Therefore [the moving-end formula](maximal.md#2-consequences) allows replacement of $`e`$ by a uniform time in these tests. This gives exactly the procedure of the reference proof on the restricted domains. Repeated and straddling bins in this step cost $`O_k(1/J)`$ both before and after this replacement. Indeed at every fixed $`v,r,s`$ the exceptional displacement probability is $`O_k(1/J)`$, all tests are bounded by one, the $`r`$ intervals have total length at most $`s a_v`$ for each orientation and $`\sum_v |E_v|a_v=b_N`$. Again send $`J\to\infty`$ after the averaging formula for each fixed tuple.

This justifies (6) to (7) after averaging. Hence [the cancellation using one extra sample](../grid-span/anchor.md#4-the-ends-and-the-cancellation) gives, with $`I_T=(1-T^{-2})/2`$ and $`J_T=1-1/T`$,

```math
I_T\big(bP-b/(k+1)\big)
  \le J_T m-I_T+\tfrac12 b^2\log T.
```

Divide by $`I_T`$ and send $`T\downarrow1`$, then $`k\to\infty`$. This gives $`m-1\ge bP-b^2/2`$, so $`b=P`$ proves (1).
