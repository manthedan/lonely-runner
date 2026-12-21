# Many narrow windows force central triples with a large second minimum

[Main results and proof index](README.md)

Use the setup of [Prime windows](prime-windows.md) and the [transport theorem](transport.md). All weights below come from actual hits. Proposition 1 uses no covering or energy assumption.

Let $`V\subset[1,N^C]`$ consist of at most $`N`$ distinct positive integers with $`C`$ fixed. At each center use the least speed as winner, writing $`X_Q`$ for the winner count at radius $`1/(QN)`$. Put

```math
F(m)=(m)_2\mathbf1_{m\ge3},\qquad
A(Q)=Q^2\mathbb E F(X_Q).
```

Here $`(m)_2=m(m-1)`$, so $`A(Q)\le4`$ by the distinct-center pair bound. At a simultaneous hit of three distinct winners with speeds $`\mathbf v=(x,y,z)`$, use a common lift of time and let $`\mathbf n`$ be the vector of their integer numerators. Put

```math
G=\gcd(x,y,z),\qquad \mathbf b=\mathbf v/G,\qquad
\mathbf A=\mathbf b\times\mathbf n,\qquad k=\gcd(A_1,A_2,A_3).
```

**Proposition 1.** The following three properties of a sequence of such lists are equivalent. Constants in different properties may differ. In each case the assertions need only hold for all sufficiently large $`N`$.

1. For some $`b>1`$, $`0<\alpha<\beta<1`$, and $`c>0`$, at least $`c\log N`$ of the geometric scales $`Q=N^\alpha b^j\in[N^\alpha,N^\beta]`$ have $`A(Q)\ge c`$.
2. There are nonnegative measurable scores on ordered triples of distinct winners at the original radius, with total integral $`\ge c>0`$ and all three pointwise pair sums at most one. At every scored hit $`k\ge N^\delta`$ for a fixed $`\delta>0`$.
3. For some $`c,\lambda>0`$ we have $`A(Q)\ge c`$ simultaneously for every real $`1\le Q\le N^\lambda`$.

For a triple let $`h,h_2`$ be the least sup norm bounds containing respectively one nonzero and two linearly independent integer relations perpendicular to $`\mathbf v`$. These minima allow zero coefficients. A hit is central for a shortest relation $`\mathbf a`$ if $`\mathbf a\cdot\mathbf n=0`$.

**Proposition 2.** Suppose $`E(V)\le N^{3-\kappa}`$ for fixed $`0<\kappa<1`$ and these equivalent properties hold. There is a weighted family of the type in [Triple heights, Theorem 2](../triple-heights/README.md), possibly with new positive constants, having all the following additional properties.

* All hits used are central for their unique shortest relation up to sign. Every pair of positions has load at most one and the individual displacement bound of [the raw surplus proposition](../triple-heights/central.md).
* For a fixed $`\sigma>0`$ one has $`h_2\ge N^{1+\sigma}`$ on the family. Its total weight is $`\gg N^2`$.
* The weight can be realized at every radius $`1/(QN)`$, $`1\le Q\le N^\sigma`$, using winner hits with the same central direction. The individual speed-triple weights are unchanged after square normalization. The pair bounds continue to hold, with $`R_Q=H/(QN)`$ in the individual displacement bound for a pair of height $`H`$.

These propositions concern the weighted narrow statistic, which may include unbounded multiplicities. Their application to actual almost covers is given in §4.

## 1. Prime residue classes at an ordinary time

Fix $`\eta=\alpha/2`$ in property 1. At a target time $`t`$ and a prime $`p\ge N^\eta`$, restrict to winners with $`p\nmid v`$, writing $`m_v`$ for their numerators. Split them into classes by

```math
-m_v/v\bmod p.
```

The partition is independent of a common lift. A class of size $`m\ge3`$ gives every ordered triple of distinct members score $`1/(m-2)`$. Each fixed pair costs one in that class and the total score in the class is $`F(m)`$. Every determinant of two members is divisible by $`p`$, and since all three speeds are prime to $`p`$, so is $`k`$. A pair with a nonempty class contribution lies together only at primes dividing its positive displacement $`d\le2N^C`$. Thus the sum of these pointwise scores over all primes has each pair sum $`O_C(1/\eta)`$.

At a source time $`s`$ let $`C_p(s)`$ count the winners prime to $`p`$ at radius $`1/(pN)`$. At $`t`$, the classes just defined are exactly the lists counted by $`C_p`$ on the $`p`$ lifts of $`t`$ under multiplication by $`p`$. The integrated total score from this prime is therefore

```math
p\,\mathbb E F(C_p).
```

Choose a fixed $`L`$ large enough that $`[Q/L,Q]`$ contains $`\gg Q/\log Q`$ primes. The elementary prime bounds used in the transport proof suffice. For every scale in property 1, all these primes exceed $`N^\eta`$ for large $`N`$. At a source $`s`$, choose for each ordered pair in $`F(X_Q)`$ any one additional winner. The three winners still hit at radius $`1/(pN)`$ since $`p\le Q`$. For all but $`O_C(1/\eta)`$ primes in this interval the three speeds are units modulo $`p`$, so the chosen pair counts in $`F(C_p)`$. Thus

```math
\sum_{Q/L\le p\le Q}p\,\mathbb E F(C_p)
  \gg\frac{Q^2}{\log N}\,\mathbb E F(X_Q)
  \gg\frac1{\log N}.
```

Each prime is used in only $`O_{b,L}(1)`$ intervals. Summing gives positive total integral and dividing by a fixed cap gives property 2. The transport theorem with $`K=1`$ gives property 3, since every transported triple still uses three winners. Property 3 implies property 1 directly.

## 2. Selecting the central triples

Take the single retained family $`w^*`$ of the transport theorem for property 2. Write $`T=QN`$ with $`Q`$ a fixed positive integer and let $`J_T`$ be the raw probability of three hits at distinct centers at radius $`1/T`$. Every transported score is at most a constant $`C_1`$. For every set $`\mathcal B`$ of speed triples this gives

```math
\sum_{\mathcal B}\int w^*\ \le\ C_1 Q^2\sum_{\mathcal B} J_T.
\tag{1}
```

The left side is independent of $`Q`$. The individual [short-relation estimates (2)–(3)](../short-relations/README.md#2-the-contribution-of-a-triple) at $`T`$ bound the right side for $`h>L_0N`$ by

```math
O_{C_1}(1/L_0+1/Q).
```

Indeed for $`h\le T/4`$ use $`8/(T^2h)`$, and otherwise use $`O(1/T^3)`$. Choose $`L_0,Q`$ sufficiently large constants to retain positive total integral at $`h\le L_0N`$.

For a shortest relation $`\mathbf a`$ the integer $`\mathbf a\cdot\mathbf n`$ has magnitude at most $`3L_0`$ and is divisible by $`k`$. To see divisibility, choose an integer vector $`\ell`$ with $`\mathbf b\cdot\ell=1`$. Then $`\mathbf A\times\ell=\mathbf n-(\mathbf n\cdot\ell)\mathbf b`$. Since $`k\ge N^\delta`$, we have $`\mathbf a\cdot\mathbf n=0`$ for large $`N`$. The centers are distinct, so every coordinate of $`\mathbf A`$ is nonzero. Every shortest relation is now parallel to $`\mathbf A`$, and by primitivity is $`\pm\mathbf A/k`$. With $`D=\max(x,y,z)/G`$ we have

```math
kh\le 2D/N,\qquad h_2\ge D/(2h)\ge kN/4.
\tag{2}
```

The second inequality follows from the cross product of two independent relations. In particular $`h_2\ge N^{1+\delta}/4`$.

Small normalized heights $`D\le N^{1+10^{-6}}`$ cost $`o(1)`$. Those with $`\min(x,y,z)\le T G`$ use $`o(N^2)`$ pairs for each fixed $`Q`$ by the elementary exceptional-pair estimate of [Small normalized heights](../triple-heights/low.md). Use the original pointwise pair bounds on these pairs. For the others apply that paper's Lemma 1 at parameter $`T`$, enlarging the height cutoff to $`T^{1+10^{-6}}`$. Its hypotheses follow from $`|V|\le N\le T`$ and $`E(V)\le T^{3-\kappa}`$. The resulting upper bound in (1) is at most

```math
C_1 Q^2\left(8N^3/T^3+o(1)\right)=8C_1/Q+o_Q(1).
```

Send $`N`$ to infinity at fixed $`Q`$ and then let $`Q`$ tend to infinity. The small-height set on the left is fixed throughout.

## 3. Removing unequal speed scales and unequal gcds

The following detail is needed because the transported scores only have pointwise pair caps. There is no assumed individual bound inversely proportional to the full winner count.

Let $`\tau(v)`$ denote the number of positive divisors of $`v`$. Write $`D_N=\max_{v\in V}\tau(v)=N^{o(1)}`$ with $`D_N=1`$ if $`V`$ is empty. Choose a possibly different transport scale

```math
Q=\lceil D_N^2(\log(2N))^5\rceil,\qquad T=QN.
```

It still lies in the transport range. All costs below are for scores at radius $`1/T`$, multiplied by $`Q^2`$ to give the original cost. For any sublist the raw count $`R`$ at this radius has $`\mathbb E R^2\le N^{o(1)}`$. Indeed the distinct-center part is at most $`4N^2/T^2`$. The coincident-center part, including the diagonal, is at most

```math
\frac2T\sum_{u,v}\frac{(u,v)}{\max(u,v)}\ll ND_N/T
```

by summing divisors of the larger speed first. This applies also to sublists divided by a common divisor.

**One fast label.** Fix $`\epsilon>0`$ and take a dyadic product with two slower labels bounded by $`B_0`$ and the third at least $`N^\epsilon B_0`$. Partition time into cells of length $`1/\lceil T B_0 N^{\epsilon/2}\rceil`$. The sliding average and endpoint estimates of [A single faster speed](../triple-heights/fast.md) give, for a suitable origin, an $`L^2`$ error $`N^{-\epsilon/4+o(1)}`$ in replacing the cell average of the fast raw count by its mean. The count of slower endpoint neighborhoods of radius one cell has $`L^2`$ norm at most $`N^{-\epsilon/4+o(1)}`$ as well. In fact, with $`\Delta`$ the cell length, the sliding variance and the second moment of the endpoint count in that proof are bounded respectively by

```math
O\left(\frac{ND_N}{\Delta T^2 N^\epsilon B_0}\right),
  \qquad O\left(\Delta^2N^2 B_0^2+\Delta B_0ND_N\right).
```

Both are at most $`N^{-\epsilon/2+o(1)}`$ at this choice of $`\Delta`$.

Slower hits failing to cover a whole cell cost $`o(1)`$ even after the factor $`Q^2`$ and summing the dyadic products. Fix such a hit and the fast label and sum the score over the other slow label with the pair cap. Apply Cauchy to the product of the endpoint and raw counts. On each cell let $`P`$ count the slower labels with an interval containing the cell and at least one such slower hit at a distinct center. This count is bounded by the raw count and has mean at most $`4N^2/T^2`$ by counting ordered pairs. The remaining sum of scores is at most $`C_1 P`$ times the fast raw count, by the same pair cap. Replacing the latter by its mean thus gives normalized cost $`O_{C_1}(1/Q)+N^{-\epsilon/4+o(1)}`$ per dyadic product. The $`O_C(\log^3 N)`$ products cost $`o(1)`$.

**A large pair gcd relative to the triple gcd.** Suppose $`g=(x,y)`$ and $`g/(g,z)\ge N^\epsilon`$. Write $`n_g`$ for the number of multiples of $`g`$ in $`V`$. With $`0<\rho<\min(\epsilon/4,1/4)`$, pairs with $`n_g<N^{1-\rho}`$ number at most $`N^{2-\rho+o(1)}`$ by listing the divisors of $`x`$. Use the original pair bound. Only $`N^{\rho+o(1)}`$ remaining $`g`$ are possible.

Condition on $`\theta=gt\bmod1`$. In the divided core of multiples of $`g`$, let $`P_g(\theta)`$ count raw labels having another core hit at a distinct center. This is the same test on every lift. It has mean at most $`4n_g^2/T^2`$ and $`L^2`$ norm $`N^{o(1)}`$. The pointwise pair cap for $`x,z`$ bounds the total score by $`C_1 P_g`$ times the raw count on all eligible $`z`$. The conditional $`L^2`$ estimate [Different pair gcds §1](../triple-heights/gcd.md#1-conditional-raw-counts) at $`T`$ permits replacement of that count by its mean with error $`N^{-\epsilon/2+o(1)}`$. Indeed the variance bound there is $`O(N^{1+o(1)}/(T N^\epsilon))`$ with our threshold $`N^\epsilon`$. After normalization and summing over $`g`$ the error is $`N^{\rho-\epsilon/2+o(1)}=o(1)`$. Finally the total normalized main term is

```math
\ll_{C_1}\frac{1}{Q N^2}\sum_g n_g^2
  \le \frac{O_{C_1}(D_N)}{Q}=o(1).
```

Overcounting here is harmless. Apply this argument in all three roles.

Letting $`\epsilon`$ tend to zero sufficiently slowly gives the speed comparability and pair gcd conditions of the [raw surplus proposition](../triple-heights/central.md). In detail, the dyadic cutoff leaves the two largest speeds within a factor $`4N^\epsilon`$ of each other. Since each pair gcd is at most $`GN^\epsilon`$, every pair height $`H`$ satisfies $`1\le D/H\le4N^{2\epsilon}`$. The lower bound $`H\ge N^{1+\kappa-o(1)}`$ follows from the energy deletion in §1 of [Prime windows](prime-windows.md). Give each triple weight

```math
w_{xyz}^{\mathrm{tot}}=c_*N^2\int w^*_{xyz}
  =c_*(QN)^2\int W_{xyz,Q},\qquad
0<c_*\le \frac{1}{8\max(1,C_1)},
```

using the transport identity throughout its range. The count of nonzero multiples of the central direction in [Short relations (2)](../short-relations/README.md#2-the-contribution-of-a-triple) gives $`w_{xyz}^{\mathrm{tot}}\le1/h`$ directly since centrality is known. For a fixed pair of height $`H`$ at radius $`1/T`$ with $`T=QN`$, put $`R_Q=H/T`$. Any individual positive displacement $`d\le2R_Q`$ has probability at most $`4/(TH)`$ by [the pair estimate](prime-windows.md#1-the-original-pair-surplus). Its weight summed over completions is therefore at most

```math
c_*C_1 T^2\,\frac4{TH}=\frac{4c_*C_1}{R_Q}\le \frac1{2R_Q}.
```

This gives the displacement estimate and, by summation, the load bound one. The same bounds hold for the original scores $`w^*`$ at $`Q=1`$ with $`C_1`$ replaced by one.

The [coefficient ratio estimate](../energy-exponent/ratios.md) gives $`h\ge N^{\kappa/2-o(1)}`$ after negligible deletion. At this stage the hypotheses used by [Modular paths](../triple-heights/modular.md) and [Divisors in short exponent intervals](../triple-heights/divisors.md) all hold. Their upper height and second minimum bounds follow with constants chosen for this positive mass. The latter proof temporarily discards individual hits of total weight $`o(N^2)`$. Thus the original weight on triples violating the numerical cutoffs is at most the bound there plus $`o(N^2)`$. Keep the entire original mass of each surviving speed triple. Random coloring then enforces three disjoint roles while preserving a positive fraction of the weight. Formula (2) and transport give the additional assertions of Proposition 2 with any sufficiently small $`0<\sigma<\min(\lambda,\delta)`$, using $`\delta`$ from property 2 and $`\lambda`$ from the transport theorem.

## 4. Consequence for almost covers

Suppose the normalized list satisfies the hypotheses of [prime windows](prime-windows.md). If property 3 of Proposition 1 holds on a subsequence, Proposition 2 produces central triples with $`h_2\ge N^{1+\sigma}`$ there. Otherwise, for every fixed geometric ratio $`b>1`$ and fixed $`0<\alpha<\beta<1`$, the number of scales in property 1 with $`A(Q)`$ above any fixed threshold is $`o(\log N)`$. Apply the [prime-window theorem](prime-windows.md) with $`b=1+10^{-4}`$ and threshold $`1/65`$. Its second alternative must then occur at $`\gg_{\alpha,\beta}\log N`$ scales whenever $`0<\alpha<\beta<\kappa`$ and $`\log(\beta/\alpha)`$ is sufficiently large.
