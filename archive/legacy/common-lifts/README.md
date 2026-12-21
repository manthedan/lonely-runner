# Common translates and simultaneous returns in Lonely Runner almost covers

**AI-assisted preprint for independent review, 17 December 2026.** [Repository index](../../../README.md)

How can the same two speeds be involved in many overlaps with different third speeds? We study this question for an almost cover with a fixed power saving in additive energy. Starting from two centers at their least positive separation, we find a whole interval of consecutive dilates with one common translate. In a separate construction we keep the dilates unshifted and track individual winning speeds as the radius decreases.

[Consecutive dilates](affine.md) · [Simultaneous returns](compression.md) · [Prime dilates](branches.md) · [Products of primes](products.md) · [Mixed scores](mixed.md) · [Local examples](examples.md)

## 1. Counts and assumptions

Let $`N\to\infty`$ and $`V=V_N`$ consist of at most $`N`$ distinct positive integer speeds. Take time $`s`$ uniform on $`\mathbb R/\mathbb Z`$, and let $`\|t\|`$ denote distance to the nearest integer. Assume

```math
\begin{aligned}
  p_N(V)&=\Pr(\|vs\|>1/N\text{ for every }v\in V)\longrightarrow0,\\
  E(V)&=\#\{(x,y,z,w)\in V^4:x+y=z+w\}\le N^{3-\kappa}
\end{aligned}
```

for some fixed $`0<\kappa<1`$. Work with $`V\subset[1,N^C]`$ for fixed $`C`$. For unbounded input speeds first take the sublist supplied by the [fixed-height theorem](../fixed-height/README.md) and divide it by its gcd. The hypotheses still hold with the original $`N`$. All counts and winners below refer to the resulting list.

A **raw hit** by $`v`$ at radius $`\rho<1/2`$ means $`|vs-n_v|\le\rho`$ in a real lift, with integer numerator $`n_v`$. Its center is $`n_v/v`$ modulo one. The **winner** there is the least speed with this center. Its interval contains all the others at the same center. Write $`X_Q(s)`$ for the number of winners hitting at radius $`1/(QN)`$ and $`M=\mathbb E X_1\le2`$. An ordered pair with distinct centers has positive integer displacement

```math
d_s=\frac{|x n_y-y n_x|}{g},\qquad
g=\gcd(x,y),\qquad H=\frac{\max(x,y)}g,\qquad R=\frac HN.
```

For a triple $`x,y,z`$, let $`h,h_2`$ be the least sup norm bounds giving one nonzero and two independent integer relations, respectively. Factors $`N^{o(1)}`$ allow uniform subpower losses, in either direction in two-sided comparisons.

## 2. Two ways to choose the source time

**A single translate throughout an interval.** Fix $`0<\gamma<\kappa`$. For $`\gg N^2`$ ordered pairs with $`H\ge N^{1+\gamma}`$ there are source sets of measure $`\gg H^{-2}`$ per pair. The source errors are $`O(1/H)`$ and $`d_s=1`$. Choose $`0<a<b\le2`$ from a fixed finite list, common to the selected sources and pairs for each $`N`$. Then both labels hit at radius $`1/N`$ throughout

```math
t_d=ds+j/g,\qquad d\in\mathcal I=\mathbb Z\cap[aR,bR).
```

At each selected source, for $`\gg g`$ residues $`j\bmod g`$ the subset $`I_j\subset\mathcal I`$ on which both labels win has size $`\gg R`$ and

```math
\frac1{|I_j|}\sum_{d\in I_j}\min(13/2,X_1(t_d)-2)\ge M+c
```

for a fixed $`c>0`$. Each such average uses a single $`j`$.

A second application of [the same transfer lemma](affine.md) may select different pairs, sources and translates. For each selected $`s,j`$ there are $`\gg R`$ dilates giving triples at three distinct centers, with $`y,z`$ winning and $`x`$ a raw hit. For some scale

```math
N^{\kappa/2-o(1)}\le L\ll N,\qquad L^2\le H N^{o(1)},
```

one obtains at least $`L N^{-o(1)}`$ different dilates with distinct third speeds $`z_d`$ and distinct reduced denominators $`q_d=L N^{o(1)}`$. The target numerator $`m_{z_d}`$ in the lift $`t_d`$ gives

```math
\frac{m'_d}{q_d}=\frac{m_{z_d}-jz_d/g}{d},\qquad
  \left|z_d s-\frac{m'_d}{q_d}\right|\le\frac1{aH}.
```

Each of these triples has $`L\le h<2L`$ and a primitive relation of height at most $`hN^{o(1)}`$, with coefficient of absolute value $`e_* q_d`$ at the third speed. The integer $`e_*\le N^{o(1)}`$ is common. The winner statement here applies at $`t_d`$. The fraction alone gives only a raw approximation at $`q_ds`$.

**Unshifted dilates.** The [simultaneous return theorem](compression.md) selects its own $`\gg N^2`$ ordered pairs with $`H\ge N^{1+\kappa-o(1)}`$ and source times of measure $`\gg H^{-2}`$ per pair. At these sources the errors are at most $`N^{o(1)}/H`$, the displacement satisfies $`1\le d_s\le N^{o(1)}`$, and $`y`$ wins. There are at least $`R N^{-o(1)}`$ squarefree integers $`w\le2R`$ coprime to $`xy`$ giving actual triples at $`ws`$ at radius $`1/N`$, with $`y,z`$ winning and $`x`$ a raw hit.

For a scale $`A`$ with the same bounds as $`L`$ above, these witnesses supply at least $`A N^{-o(1)}`$ distinct integers $`q=A N^{o(1)}`$ and distinct third speeds $`z_q`$. Each comes from a factorization $`w=q r_q`$, with $`r_q=(R/A)N^{o(1)}`$. At $`qs`$ and radius $`1/(r_q N)`$, all three speeds hit at distinct centers and $`y,z_q`$ win. There are primitive relations

```math
a_q x+b_q y=q e_* z_q,\qquad
a_q n_x+b_q n_y=e_* m_q,\qquad (m_q,q)=1,
```

where $`m_q`$ is the third numerator at $`qs`$ and $`e_*\le N^{o(1)}`$ is a single positive integer. Here $`A\le h<2A`$ and the relation height is at most $`hN^{o(1)}`$. If $`R/A\ge N^\delta`$ for some fixed $`\delta>0`$, the direction is uniquely shortest up to sign.

[Sections 6–7](compression.md#6-a-displacement-one-consequence) move the source to displacement exactly one. On a set of source times $`s'`$ of measure at least $`H^{-2}N^{-o(1)}`$ per pair, at least one of the two labels wins at its source center. There are $`A N^{-o(1)}`$ distinct third winners on distinct unshifted dilates $`q's'`$ at radius $`(A/H)N^{o(1)}\le N^{-1+o(1)}`$. The original two labels hit there, with no winner claim for them at these dilates.

## 3. Prime dilates and products

Define the normalized pair count in the presence of a third winner by

```math
A(Q)=Q^2\mathbb E[(X_Q)_2\mathbf1_{X_Q\ge3}],\qquad (m)_2=m(m-1).
```

Here $`A(Q)`$ denotes a count, and the scale $`A`$ in §2 is a separate parameter. By the [pair estimate](../prime-windows/prime-windows.md#1-the-original-pair-surplus) it is bounded by four.

**Persistent triples.** Suppose on a subsequence $`A(Q)\ge c`$ for every real $`1\le Q\le N^\lambda`$ for some fixed $`c,\lambda>0`$. On this subsequence [Prime dilates](branches.md) gives $`\gg\log N`$ dyadic intervals $`[P,2P)\subset[N^\eta,N^{1-\eta}]`$ with prime sets $`\mathcal P`$ of size $`\gg P/\log N`$. Here $`\eta>0`$ is fixed. The same intervals work for every $`1\le Q\le N^{\lambda'}`$ for some fixed $`\lambda'>0`$. Let $`Y_{p,Q}(s)`$ count winners at $`ps`$ at radius $`1/(QN)`$ whose numerators are prime to $`p`$. There are source sets $`\mathcal S`$ with $`X=X_{PQ}(s)\ge2`$ on them and

```math
(PQ)^2\mathbb E[(X)_2\mathbf1_{\mathcal S}]\gg1,\qquad
  \frac1{|\mathcal P|}\sum_{p\in\mathcal P}Y_{p,Q}(s)\gg X-1
  \quad(s\in\mathcal S).
```

At each such source a positive fraction of its ordered winner pairs return with an additional winner for a positive fraction of primes. The additional labels are distinct across primes. Each count $`Y_{p,Q}`$ has ordinary mean at most $`2/Q`$. The measure statement weights sources by ordered pairs and permits unbounded multiplicities. The proof of this branch uses the energy and persistence assumptions without almost coverage.

**Absence of persistence.** Suppose no such subsequence exists. Fix a positive integer $`k`$ for the number of prime factors. The [product theorem](products.md) specifies disjoint exponent ranges and gives $`\gg(\log N)^k`$ boxes of prime choices with products $`\mathcal Q\subset[Q,bQ)`$, $`b=1+10^{-4}`$. With probability $`\gg Q^{-2}`$ the same two labels win alone at radii $`1/(QN)`$ and $`1/(bQN)`$. For a subset $`\mathcal G(s)`$ containing a proportion $`1-o(1)`$ of the products, these labels win alone at $`rs`$ at radius $`r/(qN)`$ for every proper divisor $`r`$ of each $`q\in\mathcal G(s)`$. At $`qs`$ at radius $`1/N`$ both still win, and the additional winner sets of sizes $`Z_q`$ are disjoint across these good products. They satisfy

```math
\frac1{|\mathcal Q|}\sum_{q\in\mathcal G(s)}\min(13/2,Z_q)\ge M+1/100.
```

**Mixed scores.** The [mixed alternative](mixed.md) uses the original triples with one possible discarded hit. It splits according to whether a fixed positive amount of score on a subsequence has a polynomially large gcd of the three normalized determinants. In that case the prime conclusion uses source pairs consisting of a raw hit and a winner at a different center. Otherwise the product construction yields a family with $`h_2=N^{1+o(1)}`$ and at least $`N^{2+\kappa-o(1)}`$ different triples. This alternative does not presume that the first two labels are isolated from all other winners.

## 4. Proof map

1. [Consecutive dilates](affine.md) proves an exact change of variables for bounded signed pair tests. It applies this to the [one-displacement surplus](../short-relations/moments.md) and separately to [the raw surplus](../triple-heights/central.md).
2. [Simultaneous returns](compression.md) removes most of the displacement, then divides out a common factor of the three hit determinants. A separate Chinese remainder argument preserves third winners at adjacent sources.
3. [Prime dilates](branches.md) combines [the narrow-window criterion](../prime-windows/bridge.md), [transport](../prime-windows/transport.md) and [a divisor estimate](../triple-heights/divisors.md). The selected prime divides a coefficient of the relation and remains coprime to the determinant gcd after transport.
4. [Products of primes](products.md) averages the [prime-window surplus](../prime-windows/prime-windows.md) over product boxes and tests for a third winner at every proper divisor.
5. [Mixed scores](mixed.md) uses the two preceding arguments on the raw surplus. Its pair mass counts a raw first label and a winning second label at a different center.
6. [Local examples](examples.md) realize the winner patterns at individual sources and illustrate why the mass estimates matter.

These results give necessary structure. They leave open whether almost covers with the stated energy bound exist and do not settle the Lonely Runner conjecture.

## 5. Exact finite checks

Run in this directory with standard Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_affine.py
python3 -IB check_compression.py
python3 -IB check_lifts.py
python3 -IB check_products.py
```

* [check_affine.py](check_affine.py) compares 7,391 target cells with 21,800 transformed cells. There are 20,816 nonzero integral entries over three tests, including 6,544 for the signed test. It verifies 28,492 triple identities and 912 translate permutations, with 156 changes to individual sums.
* [check_compression.py](check_compression.py) checks 41,624 pair lifts, 436 pair integrals and 80,092 triples including 1,840 discarded first labels. There are 320,368 adjacent lifts, 209,736 Chinese remainder tests and 208,108 preserved adjacent winner cases.
* [check_lifts.py](check_lifts.py) independently compares 42,240 integrals with a time-varying signed test and verifies 33,760 translate permutations. It checks 104,988 primitive relations, 14,984 nonintegral shifts at the third speed, 21,194 mixed lifts and 1,060 prime switches followed by a pair lift. It includes 478 local prime winner lists and eight exclusions of primes dividing the auxiliary parameter in the example.
* [check_products.py](check_products.py) checks 38,604 composite source lifts, 786 intermediate lifts and 16 integral identities. It includes 156 isolated proper-divisor tests, 52 full products and 3,237 prime activations with complete winner lists over seven in-range parameter choices.

These exact computations test the finite identities and examples. The asymptotic estimates use the proofs above.
