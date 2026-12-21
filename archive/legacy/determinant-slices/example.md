# Failure of the elected bound for a single list

[Main results and proof index](README.md)

For every $`A>0`$ there is a single homogeneous presentation of horizontal dimension two and a list of at most $`N`$ positive speeds, with limiting winning mean $`t>0`$ on $`[-1,1]`$, for which the independent contribution to the third factorial moment is greater than

```math
A t^3. \tag{5}
```

All speeds are polynomially bounded and all but $`o(N^2)`$ pairs have reduced height above $`N^4`$. The same list and the same election are used in all three positions. We impose no covering condition.

The construction arranges that many rational competitors suppress most of the one-point mean. Nevertheless a triple on the determinant slices $`\pm1`$ survives every such exclusion. The density of the list can be very small and depends on $`A`$.

## 1. Prime pairs

For any $`H>0`$ and $`\eta>0`$ there are three disjoint finite families of pairs of primes $`(q,p)`$, with no prime repeated anywhere, such that in each family

```math
q<p,\qquad
\sum 1/p> H,\qquad
\sum \log^2(p/q)<\eta. \tag{6}
```

Indeed at every sufficiently large integer $`k`$ divide $`[2^k,2^{k+1})`$ into $`k^4`$ equal intervals on the logarithmic scale. Pair consecutive primes in each interval without reuse. The omitted primes have total reciprocal sum at most $`\sum k^4/2^k<\infty`$. In each pair the two reciprocals differ by a factor less than two. The sum of $`1/p`$ over the larger members thus diverges by the divergence of the reciprocal prime sum. In a single dyadic block the sum of the logarithmic gaps is at most $`\log 2`$ and each gap is at most $`(\log 2)/k^4`$. Their squared sum over a sufficiently late tail is arbitrarily small, as required.

In family $`i`$ with $`s_i`$ pairs form the set $`\mathcal M_i`$ of $`2^{s_i}`$ integers $`m`$ obtained by choosing one prime from each pair and multiplying the choices. Write

```math
D_i=\prod\sqrt{pq}
```

using that family. For any fixed $`\delta>0`$ choose $`\eta`$ sufficiently small in (6) so that at least half the members satisfy

```math
|\log(m/D_i)|<\delta. \tag{7}
```

Indeed the logarithm has mean zero and variance $`\frac14\sum\log^2(p/q)`$ for the uniform choice.

## 2. The list

Take $`N=M^2`$, $`M\to\infty`$, and use

```math
B=I_2/M,\qquad v(j)=N^5j_1+j_2.
```

The presentation has no bounded nonzero relation since such a relation would require $`|j_2|\ge N^5`$.

Choose three small open balls $`U_i\subset\mathbb R^2`$ with closures in the positive first-coordinate half-plane, in disjoint angular sectors. For every $`X`$ with columns $`X_i\in U_i`$, require

```math
1<a_1(X)<11/10,\qquad
|a_2(X)|+|a_3(X)|<a_1(X)-1, \tag{8}
```

where $`a_i`$ are the signed minors in [the formula](README.md#2-the-formula). This is possible using centers $`(1,0)`$ and $`(1/10,21/20)`$ for $`U_2,U_3`$ and a sufficiently small positive multiple of $`(1,1)`$ for $`U_1`$. Let $`y_i`$ be the three centers. Choose $`\delta>0`$ so small that $`e^u y_i\in U_i`$ for all $`|u|\le\delta`$, then use (6) and (7).

Fix $`L\ge 3`$ larger than all the chosen primes and set $`P=\prod_{\ell\le L,\ \ell\ {\mathrm{prime}}}\ell`$. For family $`i`$ use all primitive integral pairs $`b`$ such that

```math
|Bb-y_i/D_i|<c\,2^{-s_i/2},\qquad
b\equiv b_i^*\bmod P
```

where $`b_1^*=(1,1)`$, $`b_2^*=(1,0)`$ and $`b_3^*=(0,1)`$. Take **all** labels with indices

```math
j=m b,\qquad m\in\mathcal M_i.
```

Take the fixed constant $`c>0`$ sufficiently small for the following. All positions $`Bj`$ lie in the indicated disjoint angular sectors of positive first coordinate, and $`Bj\in U_i`$ whenever (7) holds. This is possible by the choice of $`\delta`$ and finiteness of the families. The horizontal indices are distinct since $`b`$ is primitive, $`m>0`$ and the sectors are disjoint. They lie in a fixed bounded window with positive lower bound on first coordinate. Hence the map $`v`$ is injective and positive on them for sufficiently large $`M`$. Two nonparallel indices have speed gcd dividing their nonzero determinant, hence $`O(N)`$, whereas their speeds are $`\gg N^{11/2}`$. Each index has only boundedly many parallel partners, with bound depending on the fixed families. This proves the pair assertion.

By the shrinking mesh, for each family the limiting size divided by $`N`$ is

```math
\alpha=\frac{\pi c^2}{P^2}
\prod_{\ell>L,\ \ell\ {\mathrm{prime}}}
(1-\ell^{-2})>0.
```

Decrease $`c`$ if needed so $`3\alpha<1`$. Each multiplier has the same fraction of its family's labels. For any one multiplier the normalized horizontal data have uniform physical law on the corresponding ball and independently the finite law of $`m b`$ obtained by choosing a uniform integral pair $`b`$ subject to the specified residues and primitivity at every prime. These statements follow first with primitivity tested at bounded primes, then by letting the bound grow. In a box of side $`O(M)`$ the nonzero pairs divisible by any given positive integer $`a\ll M`$ have count $`O(M^2/a^2)`$, so the omitted tail is negligible.

## 3. The first moment

A label $`v(mb)`$ with $`p`$ chosen from a pair $`(q,p)`$ has a smaller competitor $`v((qm/p)b)`$. Thus a necessary condition for a hit to win is that the vertical numerator be indivisible by every larger prime chosen in forming $`m`$. At a single label the uniform numerator density of this test is the product of $`1-1/p`$ over those choices. Averaging over all multipliers in family $`i`$ gives

```math
\prod_{(q,p)}(1-1/(2p))\le e^{-H/2}.
```

Consequently $`t\le6\alpha e^{-H/2}`$. Also $`t>0`$ since in each family the smallest multiplier has no parallel competitor of smaller speed, and competitors at independent columns have no coincident centers in the limiting law by [the pair calculation](../pair-incidence/positions.md#1-uniform-integrability). Proportional extended columns require proportional horizontal indices. All uses of the election are justified by [the compact exhaustion argument](README.md#3-elections).

## 4. The third moment

Take ordered triples with one member per family in family order, using only multipliers satisfying (7). Their three horizontal masses are each at least $`\alpha/2`$. Under the product of the corresponding normalized horizontal laws at each prime $`\ell\le L`$ at most one of the three multipliers is divisible by $`\ell`$. The other two horizontal columns are independent modulo $`\ell`$ by the prescribed residues. At $`\ell>L`$ the three columns modulo $`\ell`$ are independent uniform nonzero vectors. The probability of deficient rank is $`1/(\ell+1)^2`$ since the second and third vectors would have to lie on the line of the first. Thus

```math
\Pr(g(J)=1)\ge1-\sum_{n>L}(n+1)^{-2}
  \ge1-1/L.
```

For $`g(J)=1`$ use the terms $`k=\pm1`$ in (2). Every such triple survives the election. Indeed the three original extended columns in this homogeneous factor form an integral lattice basis. A smaller label at the same center would give a column with the same center in the bounded window. Independent coincidences have zero probability in the limiting law, and a smaller positive rational multiple of any of these primitive columns cannot be integral. Equivalently, on either determinant slice each vertical integer is coprime to the content of its horizontal pair.

By (8), for every $`z_2,z_3\in[-1,1]`$ the equation $`a(X)\cdot z=\pm1`$ has its solution $`z_1`$ in $`[-1,1]`$. Each section has coarea mass $`4/a_1(X)`$. These triples alone therefore contribute at least

```math
8(\alpha/2)^3 \frac{10}{11}(1-1/L).
```

Dividing by $`t^3`$ gives a lower bound at least $`e^{3H/2}/400`$. Choosing $`H`$ sufficiently large proves (5).
