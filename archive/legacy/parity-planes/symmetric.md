# The symmetric four-stock case

[Main results and proof index](README.md)

This supplements [Theorem A](four-stocks.md). All asymptotics are along the family in that note.

**Theorem B.** Theorem A also holds for $`m=1,-1`$.

Exchanging $`A,B`$ if necessary gives $`m=1`$. Thus $`A=B+C+D`$. We may relabel $`B,C,D`$ freely.

## 1. A common pairing

Use the augmented tuple from Theorem A. Write the exterior projected sum in basis $`B,C,D`$ as $`(x_1,x_2,x_3)`$. If the correction uses $`k`$ copies of $`A`$, the other counts are $`[-x_i-k]`$. Except at $`o(p)`$ values of $`k`$ the mark of this correction must be constant. Its parity changes at the four cuts

```math
-1,\quad -x_1,\quad -x_2,\quad -x_3\pmod p
```

in the step from $`k`$ to $`k+1`$, counting coincident cuts with multiplicities. Indeed the four steps normally sum to $`-2`$, and each wrap changes this by an odd number. Hence in any limiting configuration of these cuts divided by $`p`$ on the circle every location has even multiplicity. Otherwise a cut cluster of odd multiplicity would separate two intervals of different parities, both having lengths bounded below after normalization. Thus each limiting normalized exterior subset sum belongs to one of

```math
L_1=\{(0,z,z):z\in\mathbb R/\mathbb Z\},\qquad L_2,L_3
```

where the last two are its coordinate permutations.

On a subsequence one of these three alternatives holds uniformly up to $`o(1)`$ for every exterior subset. Otherwise choose finitely many witnesses staying a positive distance from the respective lines and partition the exterior by membership in them. Take limits for all cells. All sums of cells must belong to the union. Some two cells have nonzero limits in different lines, since otherwise all witnesses would be on a single line. If these two limits are $`(0,z,z)`$ and $`(w,0,w)`$ after permutation, their sum belongs to the union only if $`w=z=1/2`$. Their sum lies on the third line.

Each of the two cells and their union therefore has coordinates representable as $`p\epsilon_i/2+\rho_i`$ modulo $`p`$, with exactly two ones among the three $`\epsilon_i\in\{0,1\}`$ and $`\rho_i=o(p)`$ real. The residuals add as ordinary reals on these three selections, and each residual sum $`\sum_i\rho_i`$ is integral. Use $`k=\lfloor p/4\rfloor`$. All corrections are available, interior and proper. Their total length is

```math
2p-2k-\sum_i\rho_i.
```

Consequently the exterior mark on each selection is $`1+\sum_i\rho_i`$ modulo two. This contradicts additivity over the two disjoint cells. The common pairing follows.

Relabel so that all limits lie in $`L_1`$. Returning to the basis $`A,B,C`$, the variables of Theorem A are

```math
u=x_1,\qquad v=x_3-x_2,\qquad w=-x_3.
```

Indeed the basis coordinates are $`x_3,x_1-x_3,x_2-x_3`$. We have small signed representatives $`u,v=o(p)`$ uniformly as required. All of Section 1 of Theorem A from that point on applies, as do the definitions and estimates through (3) of Section 2. In particular

```math
|Z|+g=W=t+1+\delta,\qquad
g=\sum_{u_i<0}(-u_i),\qquad
0\le\delta\le\ell-1-E,\qquad \ell\ge1.
```

Here $`Z=\{u_i\le0\}`$. The positive $`u_i`$ satisfy $`\sum_{u_i>0}(u_i-1)=\delta`$. For $`i\in Z`$ the first test has $`K=w_i-A'`$ modulo $`p`$, decreasing by one at each step. Its smallest signed value occurs at $`A'=g_i`$. Hence the small signed representative of $`w_i`$ satisfies

```math
w_i=K_i+g_i=-1+v_i^--e_i,\qquad i\in Z. \tag{8}
```

In particular the absolute sum of these $`w_i`$ is $`o(p)`$.

## 2. The two alternating sums

In this case $`g`$ may be positive. For each selection whose four correction counts have signed representatives $`a_1,a_2,a_3,a_4=o(p)`$, give it weight

```math
(-1)^{|T|}P_a(a_1)P_b(a_2)P_c(a_3)P_d(a_4),
```

with the integer polynomials in Theorem A. The two sums we consider are over $`q=0`$ and $`r=-1`$ respectively, counted once per exterior subset and vector of correction counts. As in Theorem A we restrict the $`r=-1`$ sum at the outset to $`D'\le p-1-d`$, giving the actual range of the second carry test. Other invalid corrections in the two sums have weight zero. All their signed counts are small by the first and second carry tests. As in Theorem A, complementation and odd parity show that these sums are $`1+C_-+C_+`$ and $`C_--C_+`$, where $`C_\pm`$ are the integer weight sums on valid corrections with $`q=0,r=\pm1`$. We show both sums vanish in characteristic zero.

For $`r=-1`$ the argument of Sections 4 and 5 of Theorem A applies as soon as the affine lifts in (7) exist. It needs only $`o(p)`$, in place of $`O(H)`$, for the signed values and differences. Indeed (2) is a small interval and $`M=1`$. This lift is automatic if some $`|v_i|\ge\ell`$, by adjusting the unused coefficient.

The $`q=0`$ sum uses the same reciprocal polynomial with the two stock pairs exchanged. Here are the details. Let $`G=\{i:u_i<0\}`$, write $`T=G\triangle I`$, and set $`\rho_i=|u_i|`$. For $`q=0`$ the available counts for the first two stocks are

```math
A'=j,\qquad B'=g-\rho(I)-j,\qquad 0\le j\le g-\rho(I).
```

On these active selections the other signed counts are

```math
K=w(T)-j,\qquad L'=K+v(T)
```

with a suitable affine lift of $`w(T)`$. Start with the small representative of $`w(G)`$. Each switch at $`i`$ of cost at most $`g`$ changes this by the signed representative of $`\epsilon_i w_i`$, $`\epsilon_i=1-2\mathbf1_{i\in G}`$, which is small by the first carry test. All active prefixes have small representatives, so the affine formula is exact. We require

```math
w(T)+w(X\setminus T)=-a-d-2 \tag{9}
```

as an identity of the affine expressions. A switch with cost above $`g`$ is unused and its coefficient can ensure (9). Under reflection of the switches and $`j\mapsto-a-1-j`$, the other signed counts now map to $`-d-1-K`$ and $`-c-1-L'`$ since $`v(X)=d-c`$. Use Section 5 of Theorem A with the series prefactor $`(1-z)^{-b-1}`$, inner weight $`\binom{a+j}{a}`$, polynomial $`P_c(L')P_d(K)`$ of degree $`t`$, and coefficient at $`g`$. The reciprocal exponent is $`a+b+2-\rho(X)=-2g`$ and the sign is $`(-1)^{H+s+2+t}=-1`$. Hence this coefficient vanishes just as there.

If both sums have an unused coefficient, this proves the theorem. Otherwise every $`w_i`$ has a small signed representative, by the singleton switch test in the sum with no unused coefficient. We next prove that

```math
\sum_{i\in J} w_i=o(p)\quad\text{as ordinary integers, uniformly for every }J\subseteq X. \tag{10}
```

This supplies both affine lifts directly. Indeed, the sum on $`X`$ is then $`-a-d-2`$ by the congruence in Theorem A, which gives (9) and also (7) for $`M=1`$.

## 3. Small sums of the $`w_i`$

The case $`g=0`$ needs none of this argument. Then the proof of Theorem A from the last paragraph of Section 2 on applies unchanged with $`M=1`$. Assume $`g>0`$ and put $`Y=X\setminus Z`$, the positive $`u`$ positions. By (8) only sums over $`Y`$ need to be controlled. In the estimates below, when we evaluate the first carry test with a fixed subset of $`Z`$ and any subset $`J`$ of $`Y`$ of bounded $`u`$-cost, the corresponding $`K`$ is an ordinary sum of the small representatives. Indeed we take switches in $`J`$ successively. The signed $`K`$ remains $`o(p)`$, while each step $`w_i`$, or $`w_i+u_i`$ when using $`A'=-u(T)`$, is $`o(p)`$, so no wrap is possible.

### When $`\ell\le g`$

For $`J\subseteq Y`$ with $`u(J)\le g`$, apply the upper part of (1) to $`G\cup J`$ with $`A'=0`$. In the notation $`\tau_i=|v_i|`$, (8) gives

```math
w(J)\le |G|+E+\tau(J).
```

In fact $`K=w(G)+w(J)\le -1+\max(0,-v(G)-v(J))`$. Next apply the lower part of (1) to $`Z\cup J`$ with $`A'=g-u(J)`$. Before adjoining $`J`$ the two signed values were

```math
K_Z=-W-E+\sum_Zv_i^-\le-d+\ell-1,\qquad
L_Z=-W-E+\sum_Zv_i^+\le-c+\ell-1.
```

They change by $`w(J)+u(J)`$ and $`w(J)+u(J)+v(J)`$. Thus $`w(J)\ge-\ell-u(J)-\tau(J)`$. Each positive $`u_i`$ is at most $`1+\delta\le\ell\le g`$. Partition any subset of $`Y`$ into groups of cost at most $`g`$, with $`O(1+(s+g)/g)`$ groups by the consecutive greedy construction. These bounds sum to $`O(s+g+\tau(X))=o(p)`$.

### When $`\ell>g`$ and $`\tau(Y)\le 8\ell`$

At most eight positions in $`Y`$ have cost $`\tau_i\ge\ell`$, each with $`w_i=o(p)`$. The rest of any subset of $`Y`$ may be partitioned into $`O(1)`$ groups of cost at most $`\ell-1`$, splitting also by sign of $`v_i`$. For each group the ordinary sum of the $`w_i`$ is $`o(p)`$, by switching this group from the positive-$`v`$ set in the second carry test with $`j=0`$. All prefixes are active and give small $`\alpha`$ by (2), so the sums cannot wrap. This proves (10) in this case.

### When $`\ell>g`$ and $`\tau(Y)>8\ell`$

Let $`z_0`$ be the number of positions of $`Z`$ with $`v_i=0`$. Then

```math
\sum_{i\in Z,\,v_i\ne0} (|v_i|-1)
  =t+2\ell-\tau(Y)-|Z|+z_0
  \le z_0-5\ell.
```

There are at least $`z_0-g-E\ge z_0-2\ell`$ positions in $`Z`$ with $`u_i=v_i=e_i=0`$. Call them available unit shifts. Each has $`w_i=-1`$.

Assume $`L_Z\ge-c`$, using (1). If only $`K_Z\ge-d`$ holds, exchange $`C,D`$. The transformation sends $`v_i`$ to $`-v_i`$ and $`w_i`$ to $`w_i+v_i`$, so proves the original (10) as well. Thus

```math
\sum_Z v_i^+\ge d+1+\delta+E.
```

In particular $`K_Z\le-d`$ since $`\tau(Y)>8\ell`$ and $`\tau(X)=t+2\ell`$.

Take $`S=\{i\in Z:v_i>0,\ v_i-1-e_i\ge0\}`$. The removed positive terms cost at most the sum of their $`e_i`$, so $`v(S)\ge d+1`$. Write

```math
g_*=\sum_S g_i,\qquad E_*=\sum_S e_i,\qquad h_*=\sum_S(v_i-1-e_i).
```

There are at least $`h_*`$ available unit shifts by the preceding bound on the excess of $`|v_i|`$.

Choose $`A'=0`$, $`B'=g_*`$, and adjoin $`h_*`$ unit shifts to $`S`$. This makes $`L'=0`$, $`K=-v(S)`$, hence gives available counts $`C'=0,D'=p-v(S)`$. The projected zero has length $`p+g_*-E_*`$. It is nonempty and proper, so $`E_*<g_*`$. If $`h_*\ge g_*`$ use $`A'=g_*`$, $`B'=0`$ and only $`h_*-g_*`$ shifts. The length $`p-E_*`$ is impossible. Thus

```math
0\le E_*<g_*,\qquad 0\le h_*<g_*.
```

On $`S_0=\{i\in S:u_i=0\}`$ we must have $`v(S_0)\le d`$. Otherwise the first construction on $`S_0`$ gives length at most $`p`$. The other elements of $`S`$ have total $`v`$ at most $`g_*+E_*+h_*<3g_*`$. Adding the removed terms gives $`\sum_Zv_i^+\le d+3g_*+E`$. In particular $`\delta<3g_*`$ and $`L_Z\le-c+3g_*`$.

Now for any $`J\subseteq Y`$ with $`u(J)\le g_*`$, the upper test on $`(S\setminus S_0)\cup J`$ with $`A'=0`$ gives $`w(J)\le2g_*+\tau(J)`$, by (8) and the positivity of $`v`$ on $`S`$. The lower test on $`Z\cup J`$ with $`A'=g-u(J)`$ gives $`w(J)\ge-4g_*-\tau(J)`$ by the improved bounds on $`K_Z,L_Z`$. At most three positive $`u_i`$ exceed $`g_*`$, by $`\delta<3g_*`$. Each has $`w_i=o(p)`$. Partition the remaining part of any subset of $`Y`$ greedily into groups of $`u`$-cost at most $`g_*`$. The resulting bound is $`O(g_*+s+g+\tau(X))+o(p)=o(p)`$.

This proves (10) and hence both reciprocal cancellations. The integer relations $`1+C_-+C_+=0=C_--C_+`$ are incompatible. This finishes Theorem B.
