# Repetitions forced by a determinant count

[Main results and proof index](README.md)

Use [Finer Rows](../finer-rows/README.md#1-results), retaining its formula numbers and writing (FR 3) for its third formula, for example. We give all the changes of range. Superscripts and inequality symbols allow uniform subpower factors as there.

## 1. Initial ranges

Argue by contradiction at fixed $`10/27\le\alpha<35/94`$, so

```math
.30\le\beta_0=3-1/\alpha<11/35,\qquad
\omega=5\beta_0-1<4/7.
```

Use [the normalization and completion](../finer-rows/ranges.md) with this $`\beta_0`$. Write $`\nu=\lim\log_P N,\ \beta=3-\nu,\ k=2+\lim\log_P h,\ t=\lim\log_P(P/\ell)`$ after taking subsequences. The scales are

```math
\begin{aligned}
  &K=hP^2\asymp_*P^k,\qquad R=K(\ell/P)^2\asymp_*P^{k-2t},\\
  &Y=Nh\asymp_*P^{k+1-\beta},\quad X=PY,\quad T=PX.
\end{aligned}
```

The normalization works since $`\nu>2.6`$, and [the margins at four edges](../active-lifts/normalize.md#3-the-comparison-for-four-edges) apply with all their loss parameters $`t,\rho_0<1/3`$. In fact $`k\le2+(3-\beta)\alpha`$ and $`t,\rho_0\le\max(0,\beta)`$. For $`\beta\le0`$ we have $`k=2`$ in the remaining case, and for $`0<\beta<1/4`$ both margins are positive by $`1-4\beta>0`$ and $`4-k-3\beta\ge 2-3\alpha-3/4>0`$. This gives

```math
1/4\le\beta\le\beta_0,\qquad
2\le k\le2+(3-\beta)\alpha<3.025,\qquad
k+c\beta\le 3+c\beta_0\quad(c\ge1).
\tag{5}
```

The last inequality follows by maximizing at $`\beta_0`$. The second margin remains positive since $`4-k-3\beta\ge1-3\beta_0>0`$. Using (FR 5) with its proof, and (FR 6) by the same completion comparison since $`\beta<1/3`$, the alternatives are now

```math
\begin{array}{ll}
  \text{high degree:}&0\le t\le2\beta-1/2<.13,\\
  \text{mixed:}&1/4\le t\le\beta,\qquad
    0\le\sigma\le\min(2t-1/2,\beta-t).
\end{array}
\tag{6}
```

Here $`\sigma`$ is the coarse-bin exponent of (FR 5).

In the high degree case use [High degree §§1–2](../finer-rows/dense.md#1-systems-of-paired-rows), with the changes in [the next chapter](high.md). In the mixed case use [Graphs §§1–3](../finer-rows/graphs.md), the system selection and the few-right-vertices argument as specified in [the mixed chapter](mixed.md). In both cases we explain there how to reach the following common setting.

## 2. The common candidate problem

In one system take $`\asymp_*P^s`$ middle vertices $`u`$ in the first graph $`A`$, of degree $`\asymp_*P^j`$ with $`j>0`$. A leg consists of one edge to a vertex $`v`$ on the right and another back to $`u_*`$ in the graph $`U`$. Use distinct primes $`p,q\asymp_*P`$ and integer branches

```math
q u-v=I+O(P^{o(1)}/X),\qquad
p u_*-v=J_p+O(P^{o(1)}/X).
```

The right degree in $`U`$ has exponent $`\rho`$, and the number of legs at each $`u`$ is $`\asymp_*P^J`$, where $`J=j+\rho`$. A fixed label at $`u`$ has subpower multiplicity. So does a fixed label and branch at $`v`$ in $`U`$. The branches have absolute size $`\lesssim P`$.

We start after [Candidates §§1–2](../active-lifts/candidates.md#1-the-records), where the case of one candidate matching $`\gtrsim P^J`$ legs at each of $`\gtrsim P^s`$ vertices has already been excluded. Thus at $`\gtrsim P^s`$ vertices there are $`\gtrsim P^{2J}`$ ordered pairs of legs, called paths, each with an assigned matching candidate. Assign just one per path. The candidates at $`u`$ are reduced fractions $`x=n/b`$ with

```math
1\le b\lesssim W,\quad
|n-bu|\lesssim W/T,\qquad W^2/T\lesssim P^{1+\omega}.
```

A match means $`p\nmid b`$ and $`x\equiv z\bmod p`$ where

```math
z=(I-J_p)/q\bmod p.
```

Here $`W`$ may depend on the system. At each middle vertex group **all** the legs by the pair $`(p,z)`$. A group has size $`\lesssim P^j`$, since a first edge fixes $`J_p\bmod p`$ in the group, with subpower branching. We claim there is a common dyadic group-size band of exponent $`a`$ with

```math
a>J-1,\qquad a\le j,
\tag{7}
```

carrying $`\gtrsim P^J`$ legs at each of $`\gtrsim P^s`$ middle vertices.

## 3. Matching on both sides

First take dyadic group-size bands of exponents $`a_1,a_2`$ for the first and second legs of the assigned paths, preserving the vertex and path exponents. At each such vertex count for every candidate all the legs it matches within each band, whether assigned to it or not. Choose simultaneous dyadic bands of exponents $`J-\tau_1,J-\tau_2`$ for these two counts and $`m`$ for the number of such candidates. Keep the same vertex and assigned path exponents. These choices use only polynomial bounds, and we take subsequences for the exponents. Each side $`i`$ carries $`\gtrsim P^J`$ legs since each leg accounts for at most $`\lesssim P^J`$ paths on that side.

A leg matches at most $`\lesssim P^\omega`$ candidates by the index-$`p`$ lattice count of [Candidates §3](../active-lifts/candidates.md#3-candidates-at-one-vertex). Each candidate accounts for at most $`\lesssim P^{2J-\tau_1-\tau_2}`$ assigned paths. Therefore

```math
\tau_1+\tau_2\le m,\quad m-\tau_i\le\omega,
  \qquad 0<\tau_i\le\omega.
\tag{8}
```

Zero loss on either side would be the single-candidate case excluded above.

Suppose both $`a_i\le J-1`$. Put $`H_i=J-a_i\ge1`$. At a fixed retained vertex the groups on side $`i`$ give at most $`\lesssim P^{H_i}`$ different lattices

```math
n\equiv bz\bmod p
```

of index $`p`$ in $`\mathbb Z^2`$. Each candidate in our bands belongs to $`\gtrsim P^{H_i-\tau_i}`$ of them. Two distinct groups share at most one such candidate. Indeed the intersection has index $`\asymp_*P^2`$ whereas the centered parallelogram has area $`\lesssim P^{1+\omega}`$, and the integer vectors $`(b,n)`$ are primitive with $`b>0`$. Since $`H_i-\tau_i>0`$, counting pairs of groups gives

```math
m+2(H_i-\tau_i)\le 2H_i.
```

By (8) this forces $`\tau_1=\tau_2=\tau`$ and $`m=2\tau`$.

Now use [the determinant lemma](incidences.md) with $`J`$ there equal to $`H_1\ge1`$. The $`\asymp_*P^{2\tau}`$ candidates supply $`\gtrsim P^{H_1+\tau}`$ incidences on the first side, impossible since $`\omega<4/7`$. Taking a side with $`a_i>J-1`$ proves (7).
