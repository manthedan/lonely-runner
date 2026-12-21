# An upper bound on the measure of simultaneous large Fourier values

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Consider two exponential sums evaluated at integer multiples of a common uniform angle. For one sum the union bound over multipliers through $`H`$ naturally costs $`H`$ times the square-integral bound. We prove a power saving over that estimate when both sums must be large and the ratio of the multipliers has large reduced height. The sums can be identical. No assumption on their additive energies is needed.

## 1. Event theorem

Write $`e(t)=\exp(2\pi i t)`$, use probability Haar measure on the circle and denote distance to the nearest integer by $`\|\cdot\|`$. For positive integers $`m,n`$ put $`R_{m,n}=\max(m,n)/\gcd(m,n)`$.

**Theorem.** Fix $`C>0`$ and $`0<\tau<1/2`$. Set

```math
\xi=\tau/10^4,\qquad \delta=\tau\xi^3/10^6.
```

Let $`N^\tau\le H\le N^{1-\tau}`$, and let $`V_1,V_2\subset[1,N^C]`$ be sets of at most $`N`$ integers each. For fixed coefficients $`|f_i(v)|\le 1`$ put

```math
F_i(t)=N^{-1}\sum_{v\in V_i}f_i(v)e(vt).
```

For all sufficiently large $`N`$, the set of $`\theta`$ admitting a pair of positive integers $`m,n`$ with

```math
m,n\le H,\qquad R_{m,n}\ge N^\tau,\qquad
|F_1(m\theta)|,\ |F_2(n\theta)|\ge N^{-\delta} \tag{1}
```

has measure less than $`H N^{-1-\delta}`$. When $`H\le N^{1/2}`$ one may increase $`\delta`$ to $`\xi^3/10^6`$.

Allowing nonzero multipliers of either sign costs at most a factor four by conjugation, using absolute values in the height. The measure bound survives a union over $`N^{o(1)}`$ choices of coefficient lists with a subpower loss. For coefficients bounded by $`N^{o(1)}`$, use threshold $`N^{-\delta/2}`$ and divide through by the bound.

An intermediate inverse result will be useful. A large sum of the integrals of the squared products forces many frequencies in each list to belong to a short arithmetic progression, with the same step for both lists. The [interval-product inverse theorem](../grid-inverse/energy.md#1-weighted-statement) supplies this step. For the resulting progressions we estimate the measure of the union over multipliers directly. Keeping all multiplicities would lose the power saving, as the example at the end of §2 shows.

## 2. A quantitative inverse for the summed squares

**Proposition.** Work in the ranges of §1. Here the Fourier coefficients can even depend on the individual multiplier, still with absolute value at most one. Suppose, along a sequence tending to infinity, that

```math
\sum_{m,n\le H:\ R/2< R_{m,n}\le R}
\int |F_1(m\theta) F_2(n\theta)|^2\,d\theta
\ \ge\ (H/N)N^{-\alpha-o(1)}, \tag{2}
```

where $`0\le\alpha\le 5\delta`$, $`N^\tau\le R\le 2H`$. The sums use positive integers. On passing to a subsequence let $`R=N^{\lambda+o(1)}`$, $`\tau\le\lambda\le 1-\tau`$. Then for all sufficiently large $`N`$ on that subsequence there is a common positive integer step $`g`$ so that, for each $`i`$, a translate of the progression of that step and length

```math
N^{1+0.8(1-\lambda)\xi+o(1)}
```

contains at least

```math
N^{1-0.3(1-\lambda)\xi^2-\alpha-o(1)} \tag{3}
```

members of $`V_i`$. In particular length at most $`N^{1+\xi}`$ and count at least $`N^{1-\xi^2}`$ suffice. The two translates can differ.

**Proof.** Put

```math
w_i(x)=N^{-1}\#\{(v,v')\in V_i^2:v-v'=x\},
  \qquad U_i(k)=\sum_{r=1}^{\lfloor R\rfloor}w_i(rk),\qquad k\ge1.
```

Write $`m=dr,n=ds`$, $`(r,s)=1`$, using parentheses for the gcd. By expanding the square, taking the absolute values of the coefficients after integration, and solving $`r x+s y=0`$ in integers, the integral for this pair is at most

```math
N^{-2}\left(1+2\sum_{k\ge1}w_1(sk)w_2(rk)\right).
```

For each reduced pair in (2) there are at most $`2H/R`$ choices of $`d`$. The term 1 contributes $`O(HR/N^2)`$, negligible. Thus

```math
\sum_{k\ge1}U_1(k)U_2(k)\ge RN^{1-\alpha-o(1)}. \tag{4}
```

We have $`0\le U_i\le R`$ and $`\sum_k U_i(k)\le N^{1+o(1)}`$, since each nonzero difference has polynomial size and hence at most $`N^{o(1)}`$ divisors. Discard all $`k`$ with either $`U_i(k)<R N^{-\alpha-o(1)}`$, choosing the subpower factor small enough to retain half of (4). On the remaining set put $`w(k)=U_2(k)/R`$, using zero elsewhere. Then

```math
0\le w\le1,\qquad
\sum_k w(k)\le (N/R) N^{o(1)},\qquad
\sum_k w(k) U_1(k)\ge N^{1-\alpha-o(1)}. \tag{5}
```

For $`T=\lfloor R\rfloor`$ let $`r_*(x)=\sum_k w(k)\sum_{1\le |j|\le T}{\mathbf{1}}_{x=jk}`$, and let $`S(t)=\sum_{v\in V_1}e(vt)`$. By (5),

```math
N^{2-\alpha-o(1)}
  \le \int \widehat r_*(t)|S(t)|^2\,dt
  \le E(r_*)^{1/4}\left(\int |S(t)|^{8/3}\,dt\right)^{3/4}
  \le E(r_*)^{1/4}N^{5/4}.
```

Here $`\widehat r_*(t)=\sum_x r_*(x)e(xt)`$, $`E(r_*)=\int|\widehat r_*|^4`$, and the last bound uses $`|S|\le N`$, $`\int|S|^2\le N`$. Thus $`E(r_*)\ge N^{3-4\alpha-o(1)}`$.

Apply the [interval-product inverse theorem](../grid-inverse/energy.md#1-weighted-statement) with base scale $`N_0=N/R`$, integer part allowed, interval length $`T=N_0^{\lambda/(1-\lambda)+o(1)}`$, parameter $`\theta=\xi`$, and exponent $`\epsilon=\xi^3/256`$. Its conditions hold by (5), $`\xi<\min(\lambda/(1-\lambda),1/2)`$ and $`4\alpha<(1-\lambda)\epsilon`$. For this last inequality use $`4\alpha\le20\delta`$ and $`1-\lambda\ge\tau`$, or $`1-\lambda\ge1/2`$ when using the larger $`\delta`$. Its product scale $`2TN_0`$ is comparable to $`N`$. This gives $`g`$ with

```math
\sum_{g\mid k,\ k\le gN_0^{1+0.8\xi}}w(k)
  \ge N_0^{1-0.3\xi^2}.
```

For every such $`k`$ with $`w(k)>0`$, both $`U_i(k)`$ exceed the threshold used after (4). Summing and using the divisor bound again, we obtain for each $`i`$

```math
\sum_{g\mid x,\ 1\le x\le g R N_0^{1+0.8\xi}}w_i(x)
  \ge R N^{-\alpha-o(1)} N_0^{1-0.3\xi^2}.
```

Fixing a suitable $`v'`$ in the definition of $`w_i`$ proves (3).

**Example.** Translation preserves the difference profiles and Fourier magnitudes, transporting the coefficients along with each input set. Take both sets to be intervals of length $`N`$ starting at $`\lceil N^{4/3}\rceil`$, with coefficients all one. For $`R=H`$ a positive proportion of pairs $`m,n\le H`$ are coprime with $`m>H/2`$. For instance the number of noncoprime pairs in this rectangle is bounded by

```math
\sum_{2\le d\le H}(H/(2d)+1)H/d
  \le (H^2/2)\sum_{d\ge2}d^{-2}+O(H\log H)
```

and the series is less than one. On $`|\theta|\le 1/(10NH)`$ both magnitudes stay bounded below for every such pair, by removing the translation phases. This gives (2) with $`\alpha=0`$. Yet a grid $`g\{1,\dots,\lfloor N^{1+o(1)}\rfloor\}`$ meeting either interval must have $`g\ge N^{1/3-o(1)}`$, so contains at most $`N^{2/3+o(1)}+1`$ of its elements.

## 3. Removing progression pieces

Suppose (1) has measure at least $`HN^{-1-\delta}`$ along a sequence. In each $`V_i`$ remove translated progression pieces greedily while possible, of length at most $`N^{1+\xi}`$ and containing at least $`N^{1-\xi^2}`$ remaining labels. Assign to each removed piece the labels just removed and their original coefficients. There are at most $`N^{\xi^2}`$ pieces on each side. Denote the residual sums by $`F_{i,0}`$, still normalized by $`N`$.

We can restrict (1) to angles witnessed by $`m,n`$ where both residual contributions are below $`N^{-\delta}/2`$, retaining measure at least $`HN^{-1-\delta}/2`$. Otherwise, for some side, its residual and the other full sum would witness the original height condition with both Fourier magnitudes at least $`N^{-\delta}/2`$ on a set of measure at least $`HN^{-1-\delta}/4`$. Squaring the product and summing over the possible witnesses gives (2) at some dyadic $`R`$ with $`\alpha=5\delta`$, contrary to §2 on that residual.

Thus for each retained witness there is a pair of removed pieces, one per side, whose Fourier magnitudes are each at least $`N^{-2\xi^2}`$. Also we can require

```math
\min(m,n)\ge H N^{-\xi}. \tag{6}
```

Indeed the measure discarded by either small multiplier is $`O((H/N)N^{-\xi+2\delta})`$ by Parseval and a union bound on that full sum.

For a pair of removed pieces write their steps as $`g a,g b`$, with $`(a,b)=1`$. Partition $`R_{m,n}`$ dyadically as in §2. Put $`m=dr,n=ds`$ in lowest terms. Then $`d\le2H/R`$ and by (6)

```math
R N^{-\xi}/2\le r,s\le R.
```

Each piece on step $`g_i`$ is a translated polynomial sum $`e(u_i t)G_i(g_i t)`$ with degree at most $`N^{1+\xi}`$ for $`G_i`$. We use the following elementary observation, also after changing the step. If the degree is at most $`N^{1+v}`$, the set $`|G_i|\ge N^{-2\xi^2}`$ is covered by $`O(N^{v+7\xi^2})`$ arcs of radius $`1/N`$. Indeed $`\|G_i'\|_\infty\le2\pi N^{1+v}`$, so around centers of a maximal $`1/N`$-separated subset the magnitude stays at least half that threshold on disjoint intervals of length $`\gg N^{-1-v-2\xi^2}`$. Integrate the square and use $`\int |G_i|^2\le1/N`$. This even gives $`O(N^{v+6\xi^2})`$ centers.

For positive $`u,v`$ and any $`\beta,\beta'`$ the set

```math
\|u y-\beta\|,\ \|v y-\beta'\|\le 1/N
```

has measure $`O(N^{-2}+ (u,v)/(N\max(u,v)))`$. To see this divide by the gcd using Haar invariance and use the larger of the coprime multipliers for the first condition. At its inverse branches the other center values form a translated complete grid. The second condition allows only $`O(1+\max(u,v)/((u,v)N))`$ branches.

## 4. Unequal steps

Take $`A=\max(a,b)\ge N^{100\xi}`$. Discard multipliers with $`(a,n)\ge N^{10\xi}`$ or $`(b,m)\ge N^{10\xi}`$. The steps have polynomial size since each removed piece contains two distinct labels. The count of exceptional $`n`$ or $`m`$ is at most $`H N^{-10\xi+o(1)}`$ by the divisor bound. Parseval on the corresponding piece at threshold $`N^{-2\xi^2}`$ charges at most

```math
(H/N)N^{-10\xi+4\xi^2+o(1)}
```

per pair of pieces. On the rest we have $`(ar,bs)=(a,s)(b,r)\le N^{20\xi}`$ since $`(a,b)=(r,s)=1`$. For any one pair of centers $`\beta,\beta'`$ from the coverings of §3, put $`y=dg\theta`$ and use the two-multiplier bound there with $`u=ar,v=bs`$. Since $`\max(ar,bs)\ge A R N^{-\xi}/2`$, summing over the $`O(HR)`$ triples $`d,r,s`$ costs

```math
O\left((H/N)(R/N+N^{-79\xi})\right).
```

The centers cost at most $`O(N^{2\xi+14\xi^2})`$, retaining a power saving well beyond $`\delta`$ and the $`N^{2\xi^2}`$ pairs of pieces.

## 5. Comparable steps and near-rational centers

For $`A<N^{100\xi}`$ use the common step $`g`$ on both sides, increasing degrees to at most $`N^{1+101\xi}`$. Both coverings together cost $`O(N^{204\xi})`$. For any chosen pair of centers we need

```math
\|r y-\beta\|,\ \|s y-\beta'\|\le1/N,
  \qquad y=dg\theta. \tag{7}
```

The feasible pairs must satisfy $`\|s\beta-r\beta'\|\le2R/N`$. If there are at most $`R^2 N^{-500\xi}`$ such coprime pairs with $`R/2<\max(r,s)\le R`$, the two-multiplier bound for each pair and the $`O(H/R)`$ choices of $`d`$ give cost $`O((H/N)N^{-500\xi})`$.

For the other case we use an elementary fact on short intervals.

**Filling lemma.** Suppose $`A\subset\{1,\ldots,\lfloor R\rfloor\}`$ has size $`M\ge 2`$. There is an integer $`1\le q\le R/(M-1)`$ such that every $`qj`$, $`|j|\le R`$, is a sum of at most $`8R/(M-1)`$ members of $`A-A`$.

Take $`L=\max A-\min A`$, $`q=\gcd(A-A)`$, with the gcd positive. Then $`L\ge q(M-1)`$. Modulo $`L/q`$, the symmetric set $`(A-A)/q`$ generates the group, contains zero, and has at least $`M-1`$ different residues, by subtracting the minimum. The distance between any two residues using this set for steps is at most $`3(L/q)/(M-1)`$. Indeed along a shortest path, taking every third vertex starting at the first gives disjoint translates of the step set. A shorter segment between two such vertices would shorten the path. Thus $`qj`$ is congruent modulo $`L`$ to a sum of $`k\le 3R/(M-1)`$ differences. To obtain equality use at most $`qR/L+k`$ additional copies of $`\pm L`$. This proves the lemma.

Now suppose more than $`R^2 N^{-500\xi}`$ coprime pairs satisfy the feasibility condition. Some fixed $`r`$ has more than $`R N^{-500\xi}`$ choices of $`s`$, and conversely. For that fixed $`r`$ any two such $`s,s'`$ satisfy $`\|(s-s')\beta\|\le 4R/N`$. The filling lemma gives $`q\le N^{501\xi}`$ such that

```math
\|j q\beta\|\le 4R N^{501\xi}/N\qquad(1\le j\le R).
```

Here $`R N^{-500\xi}\to\infty`$ and $`R\le 2N^{1-\tau}`$, so the right side tends to zero. If all the first $`J`$ positive multiples of $`t`$ lie within $`\rho<1/4`$ of an integer, then $`\|t\|\le\rho/J`$. Indeed the nearest integers differ at successive steps by the nearest integer to $`t`$. Apply this with $`J=\lfloor R\rfloor`$ and repeat the argument with the roles reversed to obtain

```math
1\le q,q'\le N^{501\xi},\qquad
\|q\beta\|,\ \|q'\beta'\|\le8 N^{501\xi}/N.
```

Set $`D=qq'`$. Every pair in (7) now satisfies

```math
\|D r y\|,\ \|D s y\|\le 9 N^{1002\xi}/N.
```

The nearest integers $`j,k`$ therefore have
$`|s j-r k|\le18 N^{1002\xi}R/N=o(1)`$ by $`R\le2N^{1-\tau}`$. Since $`r,s`$ are coprime we have $`j=r\ell,k=s\ell`$ for one integer $`\ell`$. Hence $`\|Dy\|\le18 N^{1002\xi}/(RN)`$. This last event is independent of the particular pair $`r,s`$. Summing over $`d`$ costs only

```math
O((H/N)N^{-2\tau+1002\xi}).
```

The two estimates in this section absorb the $`O(N^{204\xi})`$ center pairs, at most $`N^{2\xi^2}`$ pairs of progressions and the logarithmic number of dyadic ranges. Together with §4 they contradict the retained measure in §3. This proves the theorem.

## 6. Interpretation of the scale

Consider three sums as in §1 and a fixed $`0<\tau<1/2`$. Outside a set of measure at most $`3H N^{-1-\delta}`$ every choice of three positive multipliers $`m_i\le H`$ with $`|F_i(m_i\theta)|\ge N^{-\delta}`$ has

```math
\gcd(m_1,m_2,m_3)\ge \max_i m_i\, N^{-2\tau}.
```

Indeed if $`m_1`$ is largest, $`m_1/\gcd(m_1,m_2,m_3)`$ is the least common multiple of $`m_1/(m_1,m_2)`$ and $`m_1/(m_1,m_3)`$.

In a cubic integral normalized by $`NH^2`$, three functions of magnitude at most $`H^{-1} N^{o(1)}`$ on the exceptional set therefore contribute at most $`N^{-\delta+o(1)}`$ there. Applying this observation to sums over multipliers would still require a separate argument to control contributions from small inner Fourier values. No hypothesis of almost coverage or conclusion about the Lonely Runner Conjecture is part of the theorem.

## 7. Finite checks

Run the [checker](check.py) using Python 3.10 or later with assertions enabled.

```sh
python3 -IB check.py
```

It tests the pair identities, the energy comparison, the elementary angular bounds and the interval filling lemma by exact integer or rational computations. It also checks the numerical margins for the exponents. The limiting assertions use the proofs above.
