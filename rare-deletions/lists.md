# Keeping many deletions with frequent keys

[Main results and proof index](README.md)

Suppose Theorem 2 fails on a subsequence. Take a fixed $`K`$ sufficiently large that, on a time event of probability bounded below, we may select one triple as in (3) with

```math
R_T\le K,\qquad
|x t-n_x|,\ |y t-n_y|\ge c_0 T/N
```

for fixed $`c_0>0`$ sufficiently small, using first moments. Thus the three hits have ranks at most $`K`$. Choose one witnessing prime $`p`$ per selection. Use the dyadic bands $`\mathcal P(P)`$ of Keys, with $`P`$ varying between selections. At all primes $`q\ge P_N`$ with $`x\in X_q`$ exclude divisibility at $`q`$ of any of the three hits. A divisible $`x`$ costs $`O(q^{-1-a})`$ by first moments. A divisible $`y`$ or $`z`$ costs as little by the divided pair bound with $`x`$ restricted to $`X_q`$. The sum tends to zero. Impose the same test with $`y,Y_q`$.

Fix parameters

```math
\Delta=\tfrac14\min(a,\kappa-1+2a),\qquad
0<\epsilon<\Delta/1000.
```

## 1. Pairing rows

We record a consequence of [Weighted Rows, Theorem 2](../weighted-rows/README.md#1-statement). At width $`T`$ the total measure of any collection of pairs of rows of ranks at most $`K`$, counting ordered hits at distinct centers, is bounded by

```math
O_{C,T,K}(\log\log P)\sum m_i m_j+O(P^{-10}), \tag{11}
```

where $`m_i=2T\varphi(c)/(Nx)`$ for $`i=(x,c)`$ and the sum is over those row pairs. The assertion also holds when weighting the row pairs by numbers in $`[0,1]`$. Indeed the interval radius in time is $`T/(Nx)\le T/(Nc)`$, so two distinct centers with equal denominator $`c`$ cannot both occur. Apply [the last paragraph of the pair bound](../weighted-rows/pairs.md#3-summing-the-exceptions), sampling one of the first $`K`$ ranks independently at each denominator. Their possible total mass is bounded.

In particular suppose at each dyadic $`P`$ each $`x`$-row $`i`$ has an arbitrary set $`\mathcal B_i`$ of primes in $`\mathcal P(P)`$.

* If $`|\mathcal B_i|\le P^{a-\epsilon}`$, the probability of a selected pair with $`y\in Y_p`$ for some $`p\in\mathcal B_i`$ is $`o(1)`$. Indeed at each such row the total mass of the qualifying $`y`$-rows is at most $`O(P^{-\epsilon})`$ by (2).
* For arbitrary sizes, except with probability $`o(1)`$ at most half the primes of the selected row's set satisfy $`y\in Y_p`$. Apply (11) with weight the fraction of such primes, taken as zero for an empty set. Its product-measure integral is at most $`O(P^{-a})`$.

These deletions are simultaneous over all dyadic bands, since the two bounds before summing are $`O((\log\log P)(P^{-\epsilon}+P^{-a})+P^{-10})`$. Both assertions hold with the two roles exchanged.

## 2. Restricting the deletion lists

At the first anchor $`x`$ form lists $`\mathcal L_i`$ as in [Keys §1](keys.md#1-row-lists), initially taking at each $`P`$ all primes of $`\mathcal P(P)`$ with $`x\in X_p`$ and $`\nu_p(c)=\nu_p(x)`$. By (2) the integral of the list size on individual hits is $`O(P^{1-a})`$. Empty the lists of size above $`P^{1-a+\epsilon}`$, losing probability $`O(P^{-\epsilon})`$ at each $`P`$ and hence negligible probability overall. On the remaining selections the chosen prime $`p`$ is in $`\mathcal L_i`$ in its band.

Start with $`m=1-a+\epsilon`$. At each step the current lists have sizes at most $`P^m`$. We work on a selected event with probability bounded below, on which this chosen $`p`$ is in the list of its band, with $`p\mid u`$ and $`y\in Y_p`$. In particular $`m\ge a-\epsilon`$ by the first consequence of (11). Use

```math
\theta=\min(1,2-2m)-\epsilon>0.
```

Apply [Lemma 3](keys.md#1-row-lists). Keeping only the $`\mathcal H_i`$ in place of the $`\mathcal L_i`$ preserves that prime on the selected event, after losing negligible probability simultaneously at all bands. If rows with $`|\mathcal H_i|\ge P^{m-\epsilon}`$ in the band of the chosen prime occur on a selected event of positive limiting probability along a subsequence, restrict to those and stop. Otherwise empty those lists and repeat with $`\mathcal L_i`$ the remaining $`\mathcal H_i`$ and with $`m-\epsilon`$ in place of $`m`$. This terminates in a bounded number of steps by $`m\ge a-\epsilon`$.

In that band we obtain

```math
a-\epsilon\le m\le 1-a+\epsilon,\qquad
P^{m-\epsilon}\le|\mathcal H_i|\le P^m. \tag{12}
```

The list $`\mathcal H_i`$ lies on the original row. For at least half of this list, after removing a further negligible time event, $`y\notin Y_q`$ by §1. At all those primes $`q`$ we have $`\nu_q(x)>\nu_q(y)`$.

Furthermore we may retain at least $`\tfrac13P^{m-\epsilon}`$ primes satisfying

```math
\nu_q(x)>\nu_q(y)=\nu_q(z). \tag{13}
```

Any failures of the equality when $`\nu_q(x)>\nu_q(y)`$ force one label to have uniquely lowest valuation, so the relative gcd ratio at the other two has a factor $`q`$. By Theorem 1 with $`\eta=a/2`$ we may assume simultaneously for all three pairs and all these bands that at most $`P^{a/2}`$ primes in the band divide such a ratio, since $`P^+(d)\ge P_N^\kappa`$.

Repeat the argument on this retained event with $`y`$ as first anchor, starting from its full lists. Both anchors now have their own data (12) and at least the stated number of primes in their own lists satisfying (13) in the appropriate orientation. The two exponents $`m`$ need not be equal.

## 3. The final set of keys

For each dyadic $`P`$ and at either anchor take the frequent keys at its stopping step. Extend this set by including $`(b/r,l)`$ whenever $`(b,l)`$ is present and

```math
r\mid b,\qquad r\text{ prime},\quad
r\le Z=\exp((\log P)^{100}).
```

Take two successive rounds of this operation, retaining previous keys and ignoring repetitions. By (8) the original frequent keys have total weight at most $`P^{m-\theta+o(1)}`$. Each round increases the total by at most a factor $`1+\sum_{r\le Z,\ r\text{ prime}}1/(r-1)=P^{o(1)}`$. Thus the resulting set $`\mathcal B`$ at that anchor satisfies

```math
\sum_{(b,l)\in\mathcal B}
  \frac{\varphi(b)}{N2^l}\le P^{m-\theta+o(1)}. \tag{14}
```

For the actual anchor row $`i=(x,c)`$, a prime $`q\in\mathcal H_i`$ yields a key

```math
(c/q,\lfloor\log_2(x/q)\rfloor)
```

in the set after at most one round, by removing the optional factor $`V_0`$ in the definition of the records. One further division by a prime at most $`Z`$ is then allowed. This is the reason for using two rounds.
