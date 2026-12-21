# Independent counts at several rational scales

[Main results and proof index](README.md)

## 1. A shifted law

Keep [the hypotheses of the conditional law](README.md#1-the-law), including (1) there, for one list. Use $`a`$ colors, with $`a`$ fixed. Color $`l`$ counts its hits at $`t+u_l`$ with its own intervals, masks and sublist, obeying the conditions there separately. The shifts can be random, jointly independent of $`t`$. Let $`X_l^*`$ be the color counts with means $`m_l`$. Use the prime groups $`A_i`$ and $`H`$ of the proof of that law. Suppose for distinct colors the expected number of groups with a hit of both colors tends to zero. Then

```math
\mathbb E\,d_{\mathrm{TV}}\left(
  \mathcal L((X_l^*)_{l\le a}\mid Ht, (u_l)_{l\le a}),
\bigotimes_{l\le a}\mathrm{Pois}(m_l)\right)\to0. \tag{1}
```

Indeed, reveal the shifts at the start of the filtration. Apply [the martingale calculation](README.md#4-the-martingale-calculation) separately to each color. Translation by a fixed amount preserves the projection fields and their conditional expectation operators commute with translation, so these estimates hold with no uniformity cost. In every group record at most one color, using the first present if several occur. The expected total loss is $`o(1)`$ by the assumption on two colors and the negligible factorial pairs within one group for a single color. For each color $`l`$, its group indicator projected onto $`\mathcal F_i`$ in group $`i`$ therefore gives $`D_{il}`$ with the same summed approximation as in [§5](README.md#5-the-conditional-law). The predictable probabilities $`a_{il}=P_{i-1}D_{il}`$ have sum $`m_l+o_{L^1}(1)`$ over $`i`$, and the sum of expected squares tends to zero.

In the generating function proof use $`1-\sum_l(1-z_l)D_{il}`$ and its conditional expectation $`1-\sum_l(1-z_l)a_{il}`$, with $`0<z_l<1`$. They are nonnegative by exclusivity. Stop using the same rules on $`\sum_l a_{il}`$ and $`\sum_l m_l`$. Telescoping, the bounded stopped martingale and the convergent denominator give joint convergence of generating functions in mean absolute difference to the product. The same coefficient argument gives (1).

## 2. A criterion for two shifted observations

Write $`\mathcal K(Q)`$ for the subgroup of order $`Q`$ on the time circle. Suppose $`u_l-u_{l'}`$ is uniform on a translate of $`\mathcal K(Q)`$, or a mixture of such laws. A sufficient condition for the required negligible simultaneous occurrence in the same group is

```math
\omega_Q=\Pr_{j\bmod Q}\{\exists v\in V:\ Q/\gcd(Q,v)\mid j\}=o(1). \tag{2}
```

One may first omit $`o(N)`$ labels, since the expected number of affected group observations is $`o(1)`$. Uniformity of (2) is understood if the modulus varies within the mixture.

In fact the expected product of the two counts restricted to group $`i`$ is bounded by the product of the $`L^2`$ norms of the two unshifted group counts projected onto $`Qt`$. To see this, first absorb one shift into uniform time. Integration over the difference projects the second count and one may therefore project the first before using Cauchy–Schwarz. Each squared norm is

```math
O_R(b_i^2+\omega_Q b_i),\qquad b_i=|A_i|/N.
```

Use [the distinct-center estimate](README.md#3-projection-estimates) for the first term. At each projected center the total weight is at most $`\omega_Q`$, by [the congruence for the lifts](../projection-cuts/projection.md#1-repeated-centers), giving the second term. The sum is $`o(1)`$. This proof allows the two colors to have different masks. Also (2) persists on replacing $`Q`$ by a multiple, since all individual orders only increase under divisibility.

## 3. A sampling lemma

Suppose $`G\le N^C`$ and two lists of at most $`N`$ labels satisfy

```math
\frac{G}{(G,v)}\le N^{o(1)}\quad(v\in A),\qquad
  \frac{G}{(G,w)}\ge N^\epsilon\quad(w\in B),
```

where $`(a,b)=\gcd(a,b)`$ and $`\epsilon>0`$ is fixed. There is a divisor $`Q\mid G`$ such that $`Q`$ divides all but $`o(N)`$ labels in $`A`$, and (2) holds for $`B`$ after removing $`o(N)`$ labels.

If $`B`$ is empty use $`Q=1`$. Otherwise sample $`k\to\infty`$ independent prime powers $`p^j\mid G`$, $`j\ge1`$, with replacement, each with probability $`\log p/\log G`$. These probabilities sum to one. Take $`k`$ sufficiently slow, so $`k\le\log\log N`$ and $`k\max_{v\in A}\log(G/(G,v))=o(\log N)`$, with empty maximum zero. Put $`Q`$ equal to their least common multiple. Each $`v\in A`$ fails a sampled divisibility test with probability at most

```math
k\log(G/(G,v))/\log G=o(1).
```

For $`w\in B`$ a single sample fails with probability at least $`\epsilon/C`$. The cases with

```math
1<p^j/(p^j,w)< k^2
```

have total weight $`O(k^2\log(2k)/\log G)=o(1)`$, by summing the possible exponents above $`\nu_p(w)`$ at each $`p\le k^2`$. Thus with probability $`1-o(1)`$ a given $`w`$ has a sampled quotient at least $`k^2`$. Choose samples giving $`o(N)`$ exceptions altogether by expectation. Each remaining $`w`$ has an order modulo $`Q`$ divisible by one of the at most $`k`$ powers

```math
p^{\lceil 2\log k/\log p\rceil}
```

corresponding to the sampled primes, of size at least $`k^2`$. This gives $`\omega_Q\le1/k`$ by the union bound. The same argument treats any fixed number of target lists simultaneously.

We can insist, again after $`o(N)`$ deletions from $`A`$, that

```math
p^{\nu_p(v)-\nu_p(Q)+1}\ge k^2
  \qquad(p\mid Q,\ v\in A). \tag{6}
```

Indeed, in addition to failed tests, for each $`v`$ exclude samples with $`j\le\nu_p(v)`$ but $`p^{\nu_p(v)-j+1}<k^2`$. Their weight per draw is $`O(k^2\log(2k)/\log G)`$ by the same short exponent count. This is still negligible after $`k`$ draws. In particular for any admitted count on $`A`$, the probability of a change under any fixed translation in $`\mathcal K(Q)`$ is $`o(1)`$, uniformly in the translation. This follows by changing one prime at a time and using the [inactive-prime estimate](README.md#4-the-martingale-calculation). At most $`k`$ primes are used. Hence any bounded test of that count differs in $`L^1`$ by $`o(1)`$ from its average over $`\mathcal K(Q)`$.

## 4. Several rational scales

Consider a fixed number $`b`$ of lists $`V_j`$ as in [the conditional law](README.md#1-the-law), each satisfying its own (1) there with $`G_j\le N^C`$. Assume also

```math
v/G_j\le N^{1+o(1)}\quad(v\in V_j),\qquad
H(G_i,G_j):=\max(G_i,G_j)/(G_i,G_j)\ge N^\epsilon\quad(i\ne j) \tag{3}
```

for some fixed $`\epsilon>0`$. Use any eligible count $`X_j`$ on each list, with mean $`m_j`$.

**Theorem.** The joint law has total variation distance $`o(1)`$ from $`\bigotimes_j\mathrm{Pois}(m_j)`$. The same holds in expected conditional total variation given $`G_0t`$ if $`G_0\le N^C`$ satisfies

```math
G_0/(G_0,G_j)\ge N^\epsilon
  \quad(1\le j\le b). \tag{4}
```

Order the steps so $`G_1\ge\cdots\ge G_b`$. Write $`v=G_j n/d`$ in lowest relative terms with $`d=N^{o(1)}`$, $`n\le N^{1+o(1)}`$. For $`0\le i<j`$ put $`a=G_i/(G_i,G_j)`$, omitting index zero in the unconditional case. Then $`a\ge N^\epsilon`$ and

```math
G_i/(G_i,v)\ge a/(a,n).
```

Indeed $`v\mid G_j n`$. The number of $`v`$ with $`(a,n)>N^{\epsilon/2}`$ is at most $`N^{1-\epsilon/2+o(1)}`$, by summing over the subpower many divisors of the polynomially bounded $`a`$ and possible $`d`$. We may discard these labels. Apply §3 to each $`i\ge1`$ with targets all later $`j`$. We get $`Q_i\mid G_i`$ dividing all remaining $`V_i`$ labels after $`o(N)`$ deletions, with (2) for all later lists. Take $`Q_0=G_0`$ if used. Condition (2) for this modulus follows from the union bound over its subpower many divisors since each remaining order is at least $`N^{\epsilon/2}`$. All deleted sets cost $`o(1)`$ by their first moments.

Write $`F(t)=z^{X_b(t)}-\exp((z-1)m_b)`$ for $`0<z<1`$. For each earlier index let $`B_i`$ be any real-valued function bounded by one in absolute value and invariant under translations in $`\mathcal K(Q_i)`$. For $`i\ge1`$ this allows the subgroup averages of all functions of $`X_i`$ so bounded, hence those functions themselves at $`o(1)`$ cost in the correlation by (6). At index zero any bounded test of $`G_0t`$ can be used directly. If there are $`r`$ earlier indices, repeated Cauchy–Schwarz gives

```math
\left|\mathbb E_t F(t)\prod_i B_i(t)\right|^{2^r}
  \le
  \mathbb E_{t,h}\prod_{\omega\in\{0,1\}^r}
F\big(t+\textstyle\sum_i\omega_i h_i\big). \tag{5}
```

Here the $`h_i`$ are independent, uniform on $`\mathcal K(Q_i)`$. Indeed to delete one factor average the other factors over translations in its group, apply Cauchy–Schwarz and expand the square. Absorb the first shift into $`t`$, leaving a uniform difference. Each remaining factor and its translate can again be grouped as a single bounded invariant function for its own subgroup, with earlier shifts as parameters. This proves (5) inductively, taking Cauchy–Schwarz also over earlier shift parameters.

Two different vertices have shift difference uniform on the subgroup whose order is the lcm of the $`Q_i`$ where their indices differ. Thus (2) applies for each pair, and (1) gives a limit zero on the right of (5) when $`r>0`$. For $`r=0`$ use the single-list law directly. Removing $`X_b`$ from the product of generating functions this way and iterating proves the theorem by the same generating function argument. The estimate against every bounded $`G_0t`$ test gives the required $`L^1`$ convergence of conditional generating functions.

For a countable family with a common bound on the scaled errors, with (3) on each fixed finite subfamily and $`\lim_{k\to\infty}\limsup_N N^{-1}\sum_{i>k}|V_i|=0`$, the sum of the counts is again asymptotically Poisson in total variation with parameter the sum of their means. Use the finite result first, bounding both tails by their first moments. In particular a union of such lists with total size at most $`N`$ misses a set of measure at least $`e^{-2}-o(1)`$ at radius $`1/N`$, by electing separately in each.
