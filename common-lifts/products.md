# Isolated pairs on products of prime intervals

[Main results and proof index](README.md)

For any fixed number of prime factors, we obtain a product set of dilates from the almost-cover hypothesis when the narrow triple statistic fails to persist. At suitable source times, a proportion $`1-o(1)`$ of products preserve the same two winners and no others on every proper subproduct. A positive fraction of these products have additional winners at the full product, with disjoint sets of additional speeds.

Assume the polynomial normalization, almost cover and low energy of [Prime windows](../prime-windows/prime-windows.md). Use the [counts and assumptions](README.md#1-counts-and-assumptions). At each hit center the least speed is the winner, and $`X_u`$ counts winners at radius $`1/(uN)`$. Write $`M=\mathbb E X_1`$, $`B=13/2`$, $`(m)_2=m(m-1)`$ and

```math
F(m)=(m)_2\mathbf1_{m\ge3},\qquad A(u)=u^2\mathbb E F(X_u).
```

Assume there is no subsequence with $`A(u)\ge c`$ for all real $`1\le u\le N^\lambda`$ for any fixed $`c,\lambda>0`$. By [the narrow-window criterion, Proposition 1](../prime-windows/bridge.md), on any fixed geometric grid between fixed powers of $`N`$ with exponents in $`(0,1)`$ there are only $`o(\log N)`$ scales above any fixed positive threshold. In particular for fixed $`b>1`$ and $`0<a<d<1`$, the sum of $`A(u)`$ over successive geometric scales $`u=N^a b^j\le N^d`$ is $`o(\log N)`$. This follows from the absence of a positive density of scales above any fixed positive threshold, since $`A(u)\le4`$. By monotonicity of $`F(X_u)`$ the same holds for geometric scales with any initial endpoint in this range.

**Theorem.** Fix a positive integer $`k`$ and $`k`$ pairwise disjoint closed exponent intervals $`[\alpha_i,\beta_i]\subset(0,\kappa)`$ with

```math
\sum_i\beta_i<\kappa,\qquad \log(\beta_i/\alpha_i)\ge 10^6 k
  \quad\text{for each } i.
```

Such choices exist for every $`k`$. Set $`b=1+10^{-4}`$, $`b_0=b^{1/k}`$. In each coordinate take successive intervals $`[P_i,b_0P_i)`$ inside $`[N^{\alpha_i},N^{\beta_i}]`$, starting at $`N^{\alpha_i}`$. Write $`\mathcal P_i`$ for the set of primes in an interval, $`\mathcal Q`$ for the set of products $`q=p_1\cdots p_k`$ in a box $`\prod_i\mathcal P_i`$, and $`Q=\prod_i P_i`$. Products specify their tuples uniquely.

There are at least $`c(\log N)^k`$ boxes with $`|\mathcal P_i|\ge cP_i/\log N`$ in every coordinate such that with probability at least $`c/Q^2`$ the following hold at the same uniform source time $`s`$. Here $`c>0`$ may depend on the fixed intervals, $`C`$ and $`k`$.

**Source.** At $`s`$ we have $`X_Q=X_{bQ}=2`$. Denote these two winners by $`x,y`$.

**Proper divisors.** A subset $`\mathcal G(s)\subseteq\mathcal Q`$ contains $`1-o(1)`$ of the products, uniformly in such sources and boxes. For each $`q\in\mathcal G(s)`$ one has $`(q,xy)=1`$. For **every** proper divisor $`r\mid q`$, including one, the only winners at $`rs`$ at radius $`r/(qN)`$ are $`x,y`$.

**Full products.** For $`q\in\mathcal G(s)`$ the winners at $`qs`$ at radius $`1/N`$ consist of $`x,y`$ and a set of $`Z_q`$ additional speeds. In a real lift of $`s`$, each additional speed $`z`$ has numerator $`m`$ satisfying $`|zqs-m|\le1/N`$ and $`(m,q)=1`$. The sets of additional speeds are disjoint across $`q\in\mathcal G(s)`$. Moreover

```math
\frac1{|\mathcal Q|}\sum_{q\in\mathcal G(s)} \min(B,Z_q)
  \ge M+\frac1{100}.
\tag{1}
```

In particular a positive fraction of all product tuples have at least $`\lceil M+1/200\rceil`$ additional winners each, with the isolation assertion on every proper divisor. For every fixed positive integer $`m`$ these tuples contain a product of $`m`$ choices in each of the first $`k-1`$ coordinates and a positive fraction of all choices in the last coordinate. Any coordinate can play the last role.

## 1. The surplus on product boxes

Use the notation $`I_{xy},d,R`$ of [Prime windows §1](../prime-windows/prime-windows.md#1-the-original-pair-surplus). Let $`\mathcal R_i`$ be the primes in the whole exponent interval for coordinate $`i`$. Write

```math
L_i=\sum_{p\in\mathcal R_i}1/p,\quad
\omega_i(d)=\#\{p\in\mathcal R_i:p\mid d,\ p\nmid xy\},\quad
L=\prod_i L_i,\quad \Omega(d)=\prod_i\omega_i(d).
```

Take $`\sum_i\beta_i<\gamma<\kappa`$. On pairs with $`H>N^{1+\gamma}`$, average first over the integers $`1\le d\le\lfloor2R\rfloor`$ with uniform probability. We get

```math
\mathbb E_d\Omega=L+o(1),\qquad
\mathbb E_d\Omega^2\le\prod_i(L_i^2+L_i).
```

The first uses the disjoint prime supports and a total floor error $`O(N^{\sum_i\beta_i-\gamma})`$. Exclusions of divisors of $`xy`$ have total reciprocal weight $`o(1)`$ in each coordinate. For the second use the upper bound by reciprocal divisibility for each least common multiple. There is a term $`L_i`$ when the two choices coincide, and at most $`L_i^2`$ for distinct choices.

As in the proof of [Prime windows (6)](../prime-windows/prime-windows.md#2-many-divisors-of-a-typical-active-pair), the displacement bound and the negligible cost of the remaining pairs give

```math
\sum_{x\ne y}\int I_{xy}\,(\Omega/L-1)^2
  \le 8\left(\prod_i(1+1/L_i)-1\right)+o(1).
```

The exceptional pairs have bounded $`\Omega`$ because each prime used exceeds a fixed power of $`N`$ and $`d`$ is polynomially bounded. Cauchy applied to the original pair surplus with $`f(n)=\min(B,(n-2)_+)`$ now gives

```math
\frac1L\sum_{x\ne y}\int I_{xy}\,\Omega(d)(f(X_1)-M)
  \ge\frac8{17}-B\sqrt{32\left(\prod_i(1+1/L_i)-1\right)}-o(1)
  >\frac13.
```

Indeed $`L_i=\log(\beta_i/\alpha_i)+o(1)`$ by the reciprocal prime sum estimate. Thus $`\prod_i(1+1/L_i)-1\le \exp(10^{-6})-1+o(1)`$.

For any product $`q`$ let $`C_q(s)`$ count winners at radius $`1/(qN)`$ with speeds prime to $`q`$. At a target pair hit with $`q\mid d`$ and $`(q,xy)=1`$ there is a unique source lift under multiplication by $`q`$ for which both adjusted numerators are divisible by $`q`$. The two congruences coincide because $`q\mid d`$ and both speeds are units. Dividing the numerators by $`q`$ preserves their gcds with their respective speeds, so both winner statuses are preserved. The converse follows by multiplying by $`q`$. Each such source counts with Jacobian $`q`$ in the target integral. As in [Prime windows §3](../prime-windows/prime-windows.md#3-the-prime-lifts), this gives

```math
\frac1L\sum_q\frac{T_q}q>\frac13,\qquad
T_q=q^2\mathbb E\big[(C_q(s))_2(f(X_1(qs))-M)\big],
  \qquad |T_q|\le4B.
\tag{2}
```

Here the sum initially uses the full prime ranges. In each coordinate the last incomplete interval has reciprocal prime mass $`O(1/\log N)`$. Every box has reciprocal product mass $`\ll(\log N)^{-k}`$ by the same prime upper bound. Consequently $`\gg(\log N)^k`$ boxes have reciprocal mass $`\gg(\log N)^{-k}`$ and reciprocal weighted average $`T_q`$ at least $`1/4`$. Indeed a positive total reciprocal mass must have this average, and the union of boxes with mass below $`\epsilon(\log N)^{-k}`$ costs $`O(\epsilon)`$. Each chosen box then has the asserted lower bound on its prime counts, by bounding all other coordinate masses above.

On such a box let $`\langle\cdot\rangle`$ denote the average with weights $`q/\sum_{q\in\mathcal Q} q`$. Since $`Q\le q<bQ`$,

```math
Q^2\mathbb E\left\langle(C_q)_2(f(X_1(qs))-M)\right\rangle
  \ge\frac1{4b^2}.
\tag{3}
```

## 2. Excluding third winners at all proper subproducts

For a nonempty subset $`I`$ of the $`k`$ coordinates let $`u=\prod_{i\in I}p_i`$ and $`r=q/u`$. Call a product bad for $`I`$ at $`s`$ if $`X_u(rs)\ge3`$. We claim

```math
\sum_q q\,\mathbb E\big[(C_q(s))_2\mathbf1_{\{X_u(rs)\ge3\}}\big]
  \ll \sum_u \frac{A(u)}u=o(1).
\tag{4}
```

The sum over $`q`$ again uses the full prime ranges, and the sum on the right uses the selected coordinates only.

To see the inequality, move to $`t=qs`$ and fix an ordered pair $`x,y`$ of winners there. Its contribution uses $`q\mid d`$ and $`(q,xy)=1`$. At fixed $`u`$, there are only $`O(1)`$ possible remaining $`r`$ since every prime in the ranges exceeds $`N^{\min_i\alpha_i}`$ and $`d\le2N^C`$. The intermediate time $`rs`$ is exactly the unique lift of $`t`$ under multiplication by $`u`$ determined by the pair. It is independent of $`r`$. The pair wins at this lift at radius $`1/(uN)`$, and the bad event requires at least three winners there. Integrating over the lifts now bounds the sum by a constant times $`\sum_u u\mathbb E F(X_u)`$, as claimed. The factor $`q`$ on the left and the factor $`u`$ here are precisely the two Jacobians.

For the limit in (4), the products $`u`$ range between two fixed powers $`N^a,N^d`$ with $`0<a<d<1`$. Those in any interval $`[U,2U)`$ have reciprocal sum $`O(1/\log N)`$. Fix all but one coordinate, use the prime upper bound on the remaining interval of ratio at most two, then sum the bounded reciprocal masses of the fixed coordinates. Also $`A(u)\le4A(U)`$ in this interval. The geometric sum at the start of this note proves the limit.

Use all $`2^k-1`$ nonempty $`I`$, and put $`D_q(s)=1`$ if any of their bad events occurs and zero otherwise. By (4),

```math
\sum_q q\,\mathbb E[(C_q)_2 D_q]=o(1).
```

Thus after omitting $`o((\log N)^k)`$ of the boxes selected in §1, we have uniformly there

```math
Q^2\mathbb E\langle(C_q)_2D_q\rangle=o(1).
\tag{5}
```

Indeed the latter expression is at most the corresponding box contribution in the preceding sum divided by the reciprocal mass of that box, since

```math
\frac{Q^2}{\sum_{q\in\mathcal Q}q}\le \frac1{\sum_{q\in\mathcal Q}1/q}.
```

The selected boxes have reciprocal mass $`\gg (\log N)^{-k}`$. Use a threshold tending to zero sufficiently slowly.

Let $`\mathcal H=\{X_Q=X_{bQ}=2\}`$. On $`\mathcal H`$ the proportion of products failing $`(q,xy)=1`$ is $`o(1)`$ uniformly, since in each coordinate only $`O(1)`$ primes can divide $`xy`$ while the coordinate sizes grow. Every other product has $`C_q=2`$. By (5), after removing a subset of $`\mathcal H`$ with probability $`o(Q^{-2})`$, the remaining sources $`\mathcal H'`$ each have $`1-o(1)`$ of the products coprime to $`xy`$ with $`D_q=0`$. Denote these products by $`\mathcal G(s)`$. The two averages, uniform and weighted, are comparable by $`b`$ for nonnegative tests.

For such a product, at every $`rs`$ with $`r\mid q`$ both labels still win at radius $`r/(qN)`$ since the errors multiply by $`r`$ and the gcd of each numerator with its speed is unchanged. If $`r<q`$, the choice $`u=q/r`$ forbids any other winner there. Any third winner at $`qs`$ with numerator divisible by a prime $`p\mid q`$ would win at $`(q/p)s`$ at radius $`1/(pN)`$. Indeed a slower competitor at its divided center would also have competed before division. This contradicts isolation. All additional winners therefore have numerators prime to $`q`$. If one label occurred for distinct products $`q,q'`$, its phase at $`s`$ would be within $`1/(qN)`$ and $`1/(q'N)`$ of distinct reduced fractions of denominators $`q,q'`$. This is impossible by $`q+q'<N`$.

## 3. Retaining the excess and obtaining a product set

In (3) the contribution from $`X_Q\ge3`$ is bounded above by $`B A(Q)=o(1)`$ uniformly on the boxes under consideration. To justify this last estimate, note that $`u=q`$ is included in (4), and one may also discard $`o((\log N)^k)`$ boxes with $`A(Q)`$ above a threshold tending slowly to zero. Indeed $`Q=N^{\sum_i\alpha_i} b_0^{\sum_i j_i}`$ for integer coordinate indices $`j_i`$. Each sum of indices has $`O((\log N)^{k-1})`$ representations, and the geometric sum assumption applies.

The remaining sources outside $`\mathcal H`$ cost at most $`4B(1-b^{-2})+o(1)`$ in the normalized expression by [Prime windows (5)](../prime-windows/prime-windows.md#1-the-original-pair-surplus), since $`\sum_i\beta_i<\kappa`$. The removed part of $`\mathcal H`$ costs $`o(1)`$. On $`\mathcal H'`$ omit the $`o(1)`$ fraction of products outside $`\mathcal G(s)`$, at normalized cost $`o(1)`$ since $`Q^2\Pr(\mathcal H)\le2`$. Denote the uniform average on the left of (1) by $`V(s)`$. Replacing the weighted average of the nonnegative capped counts by the uniform one costs at most $`B(b-1)`$ pointwise. We conclude

```math
2Q^2\mathbb E[\mathbf1_{\mathcal H'}(V(s)-M)]
  \ge \frac1{4b^2}-4B(1-b^{-2})-4B(b-1)-o(1)>\frac15.
```

As $`V\le B`$ and $`Q^2\Pr(\mathcal H')\le2`$, the intersection of the event (1) with $`\mathcal H'`$ has probability at least $`c/Q^2`$. The threshold $`\lceil M+1/200\rceil`$ follows since the remaining products contribute at most $`M+1/200`$ individually to the uniform average.

For the product set assertion, take the dense subset of tuples just obtained, of relative size $`\rho>0`$. Select $`m`$ independent first coordinates uniformly with replacement. The expected density of common completions in the other coordinates is at least $`\rho^m`$ by Jensen. The probability of repetition tends to zero, so $`m`$ distinct choices leave density at least $`\rho^m/2`$. Iterate until only the last coordinate remains. This proves the assertion.
