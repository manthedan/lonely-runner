# The dominant prime in each multiplier

[Main results and proof index](README.md)

Take $`0<\delta<10^{-3}`$ with $`100\delta\le\eta(2/5)`$ in [the pairing lemma](pairing.md). Use the [two-cap assumptions](README.md#2-two-bounds-with-the-same-anchor), and write

```math
\nu=\mu-2\ge1/2-\delta,\qquad A=1+\nu-\alpha,\qquad
L=\alpha-A=2\alpha-1-\nu,\qquad H=(1+\nu)/2.
```

We prove that $`\alpha\ge H`$ and each multiplier has a prime of exponent at least $`A`$.

## 1. A dichotomy for all divisors

By [the uniform loss](pairing.md#1-uniform-loss-at-exponent-one), $`\alpha\le1-100\delta`$. Also $`\alpha\ge\nu`$ by coefficient recovery. In particular

```math
L\le 1/2-199\delta,\quad
A\ge1/2+99\delta,\quad
\nu-L\ge198\delta,\quad A-\nu\ge100\delta.
```

For any divisor of $`|c|`$ of exponent $`\rho\ge\nu`$, apply [the pairing lemma](pairing.md#2-an-arbitrary-tag) with $`d`$ the complementary divisor. In its notation $`e\ge\nu`$, so $`\beta=e+\rho\ge1-2\delta`$. Consequently $`\beta\ge\mu-1`$ by (4). Thus $`\rho\ge\mu-1-e\ge A`$. Taking the whole multiplier gives $`\alpha\ge A`$ or $`\alpha\ge H`$, so $`L\ge0`$. The conclusion for divisors of $`|b|`$ is symmetric.

For any $`d\mid |c|`$ with $`\tau=[d]<\alpha`$, take the maximal specified $`F`$ of the pairing lemma. The divisor $`|b|/F`$ has exponent $`e\ge\nu`$, hence $`e\ge A`$ by the preceding argument. We conclude that

```math
f=[F]\le L. \tag{6}
```

This holds for **every** specified divisor of $`|b|`$ given $`x,y,d`$, by first restricting to a family carrying it. If $`\tau\le L`$ then $`\rho=\alpha-\tau\ge A`$, so again $`\beta\ge\mu-1`$, giving $`f\le L-\tau`$. If $`\tau>L`$ then $`\beta=2\alpha-\tau-f<\mu-1`$, giving $`\beta\le1-100\delta`$. In summary,

```math
\begin{aligned}
  \tau\le L&\quad\Longrightarrow\quad f\le L-\tau,\\
  L<\tau<\alpha&\quad\Longrightarrow\quad f\ge2\alpha-1-\tau+100\delta.
\end{aligned} \tag{7}
```

The second line for the maximal choice is incompatible with $`\tau\le\nu`$ by (6). Together with the conclusion for divisors of exponent at least $`\nu`$ this proves

```math
\text{every divisor of either multiplier has exponent }
  \le L\ \text{or}\ \ge A. \tag{8}
```

Each assertion applies also to divisors chosen on any later large restriction. In particular violations of (8) by a fixed positive exponent gap are negligible, by choosing a violating divisor on each edge and taking limiting exponents.

We will need an intersection property. Take $`d,d'\mid |c|`$ of exponents strictly between $`L`$ and $`\alpha`$ with $`t=[(d,d')]\le L`$. Take assignments $`F_d,F_{d'}`$ as in the second line of (7) on a common large restriction. Their gcd is specified separately by $`x,y,d`$ and $`x,y,d'`$ by listing divisors. By [the intersection rule](../tagged-paths/factors.md#1-combining-many-small-factors), the gcd is specified by $`x,y,(d,d')`$ on a further large restriction. The rule needs only the cap on $`c`$. By (7) its exponent is at most $`L-t`$. Hence

```math
[\operatorname{lcm}(F_d,F_{d'})]
  \ge 4\alpha-2-[d]-[d']-L+t+200\delta
  \ge 3\alpha-2-L+200\delta>L. \tag{9}
```

The last inequality uses $`3\alpha-2-2L=2\nu-\alpha\ge98\delta`$. The lcm is specified by $`x,y,\operatorname{lcm}(d,d')`$ by listing both divisors of the last parameter. Thus (6) forces

```math
[\operatorname{lcm}(d,d')]=\alpha. \tag{10}
```

## 2. Three primes and the assignments

Call a multiplier exceptional if its largest prime has exponent below $`A`$, hence at most $`L`$. Suppose $`c`$ is exceptional. We give the reduction to three prime factors from [the earlier proof](../one-anchor/anchor.md#1-the-prime-factors-of-an-exceptional-multiplier), with (6)–(10) in place of the earlier divisor bounds.

Put $`\Delta=A-L=\alpha-2L\ge298\delta`$. List the prime factors of $`|c|`$ above $`N^{\Delta/2}`$ and take limiting exponents. The list is bounded and we may assume no repetitions there, by (2) summed over divisibility by large squares. Keep the primes of exponent at least $`\Delta`$. A subset of the kept primes is small if its product has exponent at most $`L`$, large otherwise. Adjoining the omitted primes to a small set leaves it small. Indeed each omitted exponent is bounded strictly below $`\Delta`$, so multiplying in succession could not cross the gap in (8). Formally a crossing would have a first product above $`L+\Delta/2`$ in logarithmic exponent and one may take limits for that product and its predecessor.

Exactly one of every pair of complementary subsets is small, since $`2L<\alpha<2A`$. Singletons are small. Distinct minimal large subsets have intersection small, are both proper and have products of exponent below $`\alpha`$. By (10) their union has exponent $`\alpha`$. Their complements, the maximal small subsets, are therefore disjoint and partition the kept primes. There must be at least three parts, since two small complementary sets are impossible. A pair from two parts is large, so its complement lies in just one part. This forces three singleton parts. By the same union property the omitted cofactor has exponent zero. Thus

```math
|c|=s_c P_1P_2P_3,\qquad [s_c]=0,\qquad
\Delta\le u_i=[P_i]\le L,\qquad
\sum_i u_i=\alpha.
```

In particular $`\alpha\le3L`$ gives $`\alpha\ge9/10-3\delta/5`$.

For distinct indices $`i,j,k`$ set $`d_i=P_jP_k`$ and take $`F_{d_i}`$ as in (7). By (9) any two of these assignments have lcm of exponent greater than $`L`$. Each assignment itself has exponent at most $`L`$ by (6). If $`|b|`$ had a prime of exponent at least $`A`$, the three assignments would divide the complementary factor of exponent at most $`L`$, a contradiction. Hence $`b`$ is exceptional too, so has three prime factors of positive exponent as just proved.

Write $`h_0=1-\alpha`$. The exponent of $`F_{d_i}`$ is at least $`u_i-h_0+100\delta`$ by (7). Its gcd with $`F_{d_j}`$ has exponent at most $`L-u_k`$ as in (9). Removing both overlaps leaves exponent at least

```math
u_i-h_0+100\delta-(L-u_j)-(L-u_k)
  =\Delta-h_0+100\delta>0,
```

since $`\Delta-h_0=1+2\nu-2\alpha\ge198\delta`$. Thus each assignment contains a prime missing from both others. There are exactly three primes of positive exponent, so each contains exactly one. We can write

```math
|b|=s_b Q_1Q_2Q_3,\qquad [s_b]=0,\qquad
v_i=[Q_i]\in[\Delta,L],\qquad v_i\ge u_i-h_0+100\delta.
```

On a further large family $`Q_i`$ is specified by $`x,y,P_j,P_k`$. It cannot be specified by $`x,y,P_j`$ alone since

```math
v_i+u_j\ge\alpha-L-h_0+100\delta
  =\nu+100\delta>L,
```

contradicting (7) if such a specification existed. The same applies with $`j,k`$ interchanged. By the intersection rule again neither of the other two primes can be specified by $`x,y,P_j,P_k`$ on a large family. All assertions apply in reverse at $`x,z`$ as well, possibly with a different assignment of indices.

## 3. Maximum height and the entropy argument

At the same limiting $`\mu`$ choose a counterexample of maximal limiting $`\alpha`$, as in [the maximal-height construction](../one-anchor/anchor.md#3-a-maximal-height-and-pair-projections). One may keep the original fixed polynomial upper bound on the labels. The diagonal choice works because the gap between $`L`$ and $`A`$ in every candidate is at least $`298\delta`$, the exponent losses can be sent to zero and the speed comparisons form a closed condition. Fix $`G`$ globally as in [Pairing §1](pairing.md#1-uniform-loss-at-exponent-one), before using any shared-label pair or tuple. Color the six prime roles disjointly as there, using distinctness from the square and gcd deletions.

Pair at $`x,y,d_i`$ as in [the pairing lemma](pairing.md#2-an-arbitrary-tag), with the maximal specified divisor $`F_{d_i}`$. Its exponent is $`v_i`$. Thus the new multipliers have exponent

```math
\beta=\alpha+u_i-v_i\le1-100\delta.
```

Their prime factors have exponents at most $`L`$ of the original family, hence strictly below $`1+\nu-\beta`$. The new graph is exceptional. Maximality gives $`u_i\le v_i`$ for each $`i`$, so $`u_i=v_i`$ for all three by equality of the sums. The application can start from any further large restriction of this maximal graph.

For precision, the projected graph uses the same assignment as [equation (3) in the earlier proof](../one-anchor/anchor.md#3-a-maximal-height-and-pair-projections) up to subpower factors. Indeed $`P_j,P_k`$ are coprime to $`X`$ and $`F_{d_i}`$ consists of $`Q_i`$ and a subpower factor. Thus its two prime lists in the order **own, opposite** at $`x,z_1`$ are

```math
(Q_{j,2}, Q_{k,2}, P_{i,1}),\qquad
(Q_{j,1}, Q_{k,1}, P_{i,2}).
```

The second subscript indicates the original edge. By maximality the new graph also has height exponent $`\alpha`$ and the same assignment conclusion of §2. The two primes $`Q_{j,1},Q_{k,1}`$ are known from the first edge, so they cannot specify $`Q_{j,2}`$ or $`Q_{k,2}`$ by the paired non-specification in the proof of (5). Thus they specify $`P_{i,1}`$ given $`x,z_1`$. This gives the aligned reverse assignment by [the transfer argument](../one-anchor/anchor.md#4-alignment-and-transfer-in-a-projected-graph). If a different pair of prime arguments could specify it, the intersection rule would reduce them to a single one, already excluded in §2. The two alternatives for predicting the other own primes in that transfer argument follow unchanged by permuting the remaining pair assignments in the projected graph, using equality of the exponents of matched primes. The same statements hold for a marginal of pair histories dominated up to subpowers by the pairing weights, with large total, as required for repeated sampling.

We now use [Resampling the three prime assignments](../one-anchor/arrays.md). Here are the parameter checks for the new range.

* Sections 1–3 there use only the alignment and transfer just proved, non-specification by single primes, the two caps and the size bounds on the prime exponents. Their entropy argument gives $`u_i=v_i=u=\alpha/3`$ for every index.
* The collision calculations of §§4–5 there use the speed and coefficient gcds and the cross-determinant count at fixed $`x,G`$ and two endpoints. That count is the spacing argument of [Pairing §1](pairing.md#1-uniform-loss-at-exponent-one) at provisional height $`4u`$, without using the last weight estimate there. Each original fixed label triple has aggregate weight at most $`N^{-\alpha+o(1)}`$ by that same paragraph since $`2\alpha<\mu`$.
* Section 4 needs $`\min(4u-1,\mu-1-4u)>u/2`$. We have $`u\ge 3/10-\delta/5>2/7`$ and $`9u/2=3\alpha/2\le3/2-150\delta<\mu-1`$. Section 5 then gives $`4u\le1+(8u-\mu)_+`$, impossible since $`1<4u\le4/3<\mu-1`$.

Thus neither multiplier is exceptional, proving the dominant prime assertion.
