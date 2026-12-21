# Assigning rational approximations at two passes

[Main results and proof index](README.md)

We strengthen [the sparse family argument](../sparse-paths/paths.md), called *Sparse*. Its rational approximations at the endpoints of the paths can now have overlapping windows. We control this by counting the possible denominators at the opposite endpoint. The [ambiguity lemma](ambiguity.md) supplies the specific bound used here.

## 1. Statement

Use the same label, divisor, energy and size assumptions as in Sparse, with

```math
N\ge P^{7/2+\xi},\qquad 0<\xi<1/2,\qquad c=1/2-\xi/2,\qquad
0<\epsilon<\min(.0001,\xi/100),\qquad P^{\kappa/8}\le H\le P.
```

We may decrease $`\xi`$ initially to put it in the indicated range. In particular $`N\ge P^{4-c+\xi/2}`$ and $`1-2c>0`$. In one role we have $`H/P\le h\le H`$, $`1\le Q\le H`$, $`Y=Nh`$, $`M=H/Q`$, and

```math
B_Q(\theta)=H^{-1}\sum_{m\asymp M}c_m F(m\theta),
  \qquad F(t)=N^{-1}\sum_{Y/2<v\le Y} f(v)e(vt).
```

Here $`c_m,f(v)`$ are bounded up to subpower losses. The notation $`\lesssim`$ allows such losses, equivalently $`P^{o(1)}`$ or $`H^{o(1)}`$. For a reduced rational $`a_0/q`$ define

```math
U(\theta,a_0/q)=\max(1,YM\|\theta-a_0/q\|).
```

Thus $`U=\max(1,|u'|)`$ in the usual real coordinate on a rational arc. Our rational windows have

```math
qU\le D_*:=hH^2P^\epsilon/Q^3. \tag{1}
```

Take any measurable set of angles for which **every** rational satisfying (1) has

```math
q^2 U>Nh P^{-4\epsilon}. \tag{2}
```

Angles with no such rational are allowed.

Suppose the integral of $`|B_Q|^3`$ over this set against $`NH^2\,d\theta`$ is at least $`\mu H^{-o(1)}`$ along a sequence. Passing to a subsequence, we obtain the following data.

* There is a dyadic level $`|B_Q|\asymp\delta=H^{-p+o(1)}`$. For $`\mu=H^{-y+o(1)}`$, $`Q=H^{z+o(1)}`$ we have $`y+z\le p\le1-z`$.
* There are a family $`\mathcal Q`$ of denominators and fixed dyadic ranges $`U\asymp U_*`$ and $`(m,q)\in[G,2G)`$. Each retained angle has an assigned rational with $`q\in\mathcal Q`$ in the chosen band satisfying (1) and (2). At the angle we have

```math
\left|\frac1H\sum_{\substack{m\asymp M\\G\le(m,q)<2G}}
c_m F(m\theta)\right|\gtrsim\delta. \tag{3}
```

The retained angles still contribute at least $`\mu H^{-o(1)}`$ to the original normalized cubic. In particular one may bound this contribution using the restricted sum on those rational windows, summing with multiplicity.
* At least one of the two estimates holds,

```math
\sum_{q\in\mathcal Q}qU_*\lesssim h H^{1+p}/Q,\qquad
\sum_{q\in\mathcal Q}qU_*/G^2\lesssim h H/Q. \tag{4}
```

For smooth multiplier coefficients the estimates of [finite resolution](finite.md) therefore give a power saving on this whole set. Indeed failure of every fixed power saving would supply a sequence as above.

## 2. Paths in a selected set of cells

We give the modifications of Sparse, keeping its notation for all graph parameters and limiting exponents. First make the selection of Sparse §1 on the original sum, with all multipliers. Use the cells of that proof of length comparable to $`1/(YM)`$ and at most $`1/(10YM)`$. Restrict to a separated family of cells, each carrying comparable measure of the chosen level. We may thin to any subpower fraction of the cells and, within them, of that measure. We take one representative per cell. In particular $`K`$, the number of cells or equivalently of representatives, satisfies

```math
K=H^{k+o(1)},\qquad k\ge\max(0,k_0),\quad
k_0=3p-y-z-\rho,\qquad H/h=H^{\rho+o(1)}.
```

Here and below limits of exponents are taken after subsequences. The lower bound for $`\delta`$ and the upper bound for $`K`$ in Sparse §1 were obtained before any multiplier restriction and still apply.

Call a cell ambiguous if at least two distinct rational points satisfy (1) somewhere in the cell, possibly at different angles. Thin to cells all of the same kind. We use a first graph on all multipliers and a second graph after a dyadic multiplier restriction. The second selection can require new representatives, still one in each selected cell. The original level exponent $`p`$ is unchanged. In each graph one can optionally prescribe one denominator $`q_0\le H^{O(1)}`$ per starting copy in the coprimality conditions, as in Sparse (5).

We detail the estimates used in either graph. The step construction and two prunings are those of Sparse §2, with the same dyadic left divisor scale $`B=H^{b+o(1)}`$ and path scale $`RD=H^{w+o(1)}`$ within a graph. These parameters and the following length $`j`$ may change between the applications. Put

```math
\begin{aligned}
  E_j&=(3-j)(p-b)+b,\qquad L_j=2b+j(p-b+\sigma+k-k_0+w),\\
  S&=L_j-k=jw-E_j+y+z+\rho+j\sigma+(j-1)(k-k_0),\\
  d&=b+2jw-S,\qquad X=(RD)^j,\qquad Z=YM/B.
\end{aligned}
```

Here $`\sigma=(\kappa-y-2a)_+`$ with $`\lambda=H^{-a+o(1)}`$ the inner level. We have $`0\le b\le p-a-z`$, $`0\le w\le1-z-b`$. Use the lengths of Sparse §3. When $`2w>p`$ take $`j=2`$. When $`2w\le p`$ and $`3w>b`$ take $`j=3`$. Otherwise take the least $`j\ge4`$ with $`jw>b`$, treating $`w=0`$ as in Sparse. We obtain

```math
S>0,\qquad
d\le E_j+b+jw-y-z-\rho\le\min(3-3z,2+p)-y-z-\rho. \tag{5}
```

For the second upper bound, $`E_j+b+jw`$ is $`p+b+2w`$ for $`j=2`$, at most $`2b+3w\le2+w\le5/2`$ for $`j=3`$ and at most $`2b+1-z`$ for $`j\ge4`$. At $`j=3`$ the bound $`2+p`$ follows also from $`w\le p/2`$.

We still have $`X^2/Z=o(1)`$. Indeed $`Z\ge H^{5-c-z-b-o(1)}`$ by $`h\ge H/P`$, whereas $`2jw+z+b\le4`$ in all three cases. Also $`Z\ge H^{6-c-\rho-z-b-o(1)}`$ and

```math
3jw-6+c+\rho+z+b-S=jw+d-6+c+\rho+z\le-1+c.
```

Thus the rank three count $`O_j(X^3/Z)`$ per pair of copies is smaller by a power than $`H^S`$.

## 3. Retained pairs and their weights

Write $`W=(D_A D_B)^j`$ in the degree notation of Sparse §2. There are $`H^{k+o(1)}`$ surviving copies, at most a subpower number per cell, and each starting copy has at least $`W H^{-o(1)}`$ admissible paths. The total at either end of a copy, before coprimality restrictions, is $`O_j(W)`$ by the degree upper bounds and reversal of the step graph. By the inverse-branch count of Sparse §2, a fixed integer triple $`(A,V,n)`$ on a pair of copies has multiplicity at most

```math
H^{o(1)} B^{2j-2}(C/D)^j\lesssim W/H^{L_j}. \tag{6}
```

The last inequality is exactly the comparison giving Sparse (6), using $`D_A D_B\gtrsim D_1D_2`$.

At each starting copy discard the rank three pairs and pairs with fewer than $`H^{S-o(1)}`$ distinct slopes. We retain at least $`W H^{-o(1)}`$ paths there. Indeed the rank three estimate gives a fixed power saving by (6), and the subpower factor in the threshold for the slopes can be taken sufficiently small using (6), the $`H^{k+o(1)}`$ possible terminals and the subpower multiplicity of a slope among triples in rank at most two. Thus each retained ordered pair of copies has rank two. Give it weight the number of its retained paths. If $`J`$ is its number of distinct slopes, its weight is

```math
\lesssim WJ/H^{L_j}. \tag{7}
```

Both ends of this pair have rational assignments $`a_i/q_i`$ for $`i=0,j`$ by Sparse §4. These points satisfy the exact equations after multiplication by the respective left divisors $`b_i\asymp B`$. Specifically,

```math
\begin{gathered}
0<|\Delta|\ll_j X^2/J,\qquad
q_i\mid b_i\Delta,\qquad
\|\Delta b_i\theta_i\|\ll_j X^2/(JZ),\qquad q_0\mid A b_0 q_j,\\
q_i\max(1,YM\|\theta_i-a_i/q_i\|)
  \ll_j (b_i,q_i)X^2/J\lesssim H^d.
\end{gathered} \tag{8}
```

For the stronger gcd factor here, the two-equation solution gives error $`O_j(X^2/(YM J|\Delta|))`$ at $`\theta_i`$, and $`q_i/(b_i,q_i)`$ divides $`|\Delta|`$. The last divisibility in the first line holds for every triple on the pair. Since $`d\le3-\rho-4z-y`$, (1) holds with room to spare over the entire cell around each endpoint. The change in $`U`$ within a cell is bounded by a factor two.

## 4. Two applications

Use the first graph on all multipliers. In unambiguous cells every assigned rational is unique already, and (8) shows that one exists on each surviving cell. In ambiguous cells let $`v=\lim\log_H(YM)`$ and $`\eta_0=1-2c`$. The limit is finite on a subsequence by rational spacing in (1). Use the [ambiguity lemma](ambiguity.md) to retain at least $`K W H^{-o(1)}`$ total weight of pairs whose assigned rationals at both ends belong to a family $`\mathcal F_1`$ of denominator and dyadic offset pairs. In this notation a pair $`(q,U_0)`$ records the denominator and the band $`U_0\le U<2U_0`$ of the assigned rational at the representative point. The lemma gives

```math
\sum_{(q,U_0)\in\mathcal F_1}qU_0
  \lesssim H^{(k+v-\eta_0)/2}.
```

The lemma can involve repeating the path selection on the same graph.

Take the cells occurring as starts of these pairs. They number at least $`K H^{-o(1)}`$ by the degree bound and copy count. Assign to each such cell one of its starting rationals. Every angle in the original selected subset there satisfies (1) and (2) at that rational. Pigeonhole dyadic ranges of $`q,U`$ and then of $`(m,q)`$ as in Sparse §1 to obtain (3), keeping a subpower fraction of the original contribution. If needed restrict to a new dyadic range for the relative measures in the cells. As in Sparse §1, measures below a sufficiently small fixed negative power of $`H`$ relative to the cell length can be discarded. Counts and measures therefore retain the same limiting exponents.

Build the second graph with these representatives, using only the multipliers from (3). Prescribe in the coprimality condition the denominator chosen for the cell in the first application. Thus every path from that cell has $`(A,q_0)\lesssim1`$ for this prescribed denominator, and also $`(c_1x_1,q_0)\lesssim1`$ in the first step notation of [Short paths, §2](../energy-height/nonrational.md#2-path-data). In ambiguous cells apply the lemma again, now obtaining a family $`\mathcal F_2`$ with the same weighted bound, since $`k,v`$ are unchanged. The pair weight retained is at least $`KWH^{-o(1)}`$ in the notation of this second graph.

We justify the identification of the rational assignments across both applications. In unambiguous cells this is immediate. Otherwise the last part of the lemma shows that at most $`H^{k-\eta_0+o(1)}`$ cells can meet two distinct reduced fractions in $`\mathcal F_1\cup\mathcal F_2`$, allowing offsets up to twice the corresponding dyadic parameters. Indeed the weighted bound also holds for the union. Each assigned rational is tested at its own representative in the cell. Remove all pairs meeting such cells, at either end. The degree upper bound and subpower copy multiplicity make this loss negligible. Every remaining assignment at either end now agrees with the one prescribed at its cell. This includes the actual reduced numerator. In particular each terminal copy has just one assigned denominator.

## 5. Summing the denominators

In the second graph take starting copies of remaining weight at least $`WH^{-o(1)}`$. There are $`K H^{-o(1)}`$ distinct cells represented, by taking the threshold sufficiently small on the subpower scale. Let $`\mathcal Q`$ be the set of their prescribed denominators. For each such start one has

```math
(q_0,b_0)\asymp G
  \quad\text{up to subpower factors},\qquad
G\lesssim H^b,
```

since the first multiplier is $`b_0 c_1 x_1`$, with $`(c_1 x_1,q_0)\lesssim1`$. By (7)–(8), the number of terminal copies used by that start is at least

```math
H^{L_j-o(1)}q_0 U_* /(G X^2).
```

By $`q_0\mid A b_0 q_j`$ and $`(A,q_0)\lesssim1`$, each terminal copy is used with at most $`G H^{o(1)}`$ distinct starting denominators. Indeed $`q_0`$ is a divisor of $`q_j`$ times an integer $`\lesssim G`$. Summing over one starting copy per denominator gives

```math
\sum_{q\in\mathcal Q}qU_*/G^2\lesssim
H^{2jw-S}\le H^{E_j+jw-y-z-\rho}. \tag{9}
```

For $`j=2`$, $`E_j+jw=p+2w\le p+2-2b`$, so we can absorb $`G^2`$ and obtain the first bound in (4). For $`j=3`$ we have $`E_j+jw=b+3w\le1+2w\le2`$. For $`j\ge4`$ use $`E_j+jw\le b+1-z\le2`$. These give the second bound in (4). The selected cells still supply the required measure at the original and restricted levels. This proves the extraction.
