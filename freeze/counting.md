# Completing the count by conditioning on pairs

[Main results and proof index](README.md)

Start with the [prepared family](preparation.md), using $`T`$, $`B=\log T`$, $`H=\exp T`$ there. The [recovery lemma](recovery.md#1-statement) applies. For any fixed $`\zeta>0`$, except at most $`N^2\exp(-\delta T)`$ weight for some fixed $`\delta>0`$ at each ordered pair position, the normalized coefficient of the moving label is one of at most $`K\exp(\zeta T)`$ choices given the pair. This follows by summing the loads at that pair. Taking $`\zeta`$ to zero sufficiently slowly, delete negligible weight so that for all six orders only $`\exp(o(T))`$ choices are needed. We retain at least $`N^2/(3B^2)`$ weight. No further restriction can increase the number of choices.

At fixed $`x,y`$, the three factors $`u_x,u_y,u_z`$ and the two normalized coefficients $`a_x',a_y'`$ determine $`a_x,a_y`$. Then $`a_z'`$ is a signed admissible divisor of the nonzero integer $`a_x x+a_y y`$. By [the first divisor count](preparation.md#1-divisors-of-the-normalized-coefficients) it has only $`\exp(o(T))`$ choices. It fixes $`a_z`$ and $`z`$. Thus given the three factors, **each pair has only $`\exp(o(T))`$ completions**.

## 1. A portion with expansion

Use natural logarithms and take $`\delta_0=B^{-40}`$. Form the disjoint union of the three label sets. Split any current block whenever the weight of its internal triples crossing a cut is less than $`\delta_0 N`$ times the size of the smaller side. Delete the crossing triples. Stop processing blocks smaller than $`NB^{-10}`$.

By charging each cut to its smaller side the total crossing loss is $`O(\delta_0 N^2\log B)`$, since a charged label enters a block at most half as large. The final small blocks carry total weight at most $`3N^2 B^{-10}`$ by summing the squares of their sizes using any one of the constant pair bounds. There are at most $`3B^{10}`$ larger blocks. Thus we can fix a remaining block of total weight $`M\ge N^2 B^{-15}`$.

Sample a triple inside this block with probability proportional to weight. Denote the marginal laws on labels by $`P_i`$, where $`i`$ ranges over the three roles. Each label has internal weight at least $`\delta_0 N`$ by its singleton cut, and at most $`N`$ since it belongs to some pair position of load at most one. Any such pair will be called bounded. The joint law on a bounded pair is at most $`\delta_0^{-2}`$ times the product of its marginals by $`M\le N^2`$.

At a cut of the labels into low and high, write $`b`$ for the crossing probability and $`v`$ for the low probability in the average of the three marginal laws. We have

```math
b\ge3\delta_0\min(v,1-v).
```

Indeed there are at least $`3vM/N`$ low labels and at least $`3(1-v)M/N`$ high labels, and no further cut was possible.

## 2. Changes in valuations

Write the three speeds as $`x_i`$, and set $`s_i(p)=v_p(x_i)`$. Use primes $`p\le T^A`$ with $`A=1000/\epsilon`$, choosing an arbitrary valuation threshold separately at each such prime. Call the two sides low and high, with every high valuation strictly larger. For $`i\ne j`$,

```math
\sum_{p\le T^A}(\log p)\,\mathbb E\left[
  \mathbf1_{\{s_i(p)\text{ low}\}}\,\Pr(s_j(p)\text{ high}\mid x_i)^2\right]\ll T.
\tag{3}
```

To see this, further condition on $`x_l`$ in the third position, then take the expectation of the square. This increases it by conditional Jensen. Given $`x_i,x_l`$, draw two independent completions, denoting the second by a tilde. For distinct slopes the nonzero determinant

```math
a_i\widetilde a_l-\widetilde a_i a_l
```

is divisible by every prime for which $`s_i`$ is low and both $`s_j,\widetilde s_j`$ are high. Indeed eliminate $`x_l`$ from the two equations. The sum of their logarithms is bounded by $`\log 2+2T`$. The probability of equal slopes is at most $`N^2\exp(-\epsilon T/5)/M`$, by the [fixed-ratio bound](preparation.md#2-the-cost-at-a-fixed-ratio). At each pair use that the sum of squared conditional slope probabilities is at most the maximum, then average over pairs. Even after multiplication by $`T^A A\log T`$ this is negligible. This proves (3).

At each prime choose a median of the valuation in the average marginal law, with fractions $`\ell_p,r_p`$ strictly below and above. Apply (3) to the two cuts just below and just above this median. At each prime and cut the six ordered terms sum to at least $`4b^2/(6v)`$ if $`v>0`$, by Cauchy, since their first powers sum to $`2b`$. Each crossing triple gives two ordered pairs from low to high. Thus for $`K_p=\ell_p+r_p^2`$,

```math
\sum_{p\le T^A} K_p\log p\ll B^{80}T. \tag{4}
```

Indeed at $`v=\ell_p`$ the lower bound is $`\gg \delta_0^2\ell_p`$, and at $`v=1-r_p`$ it is $`\gg\delta_0^2 r_p^2`$.

## 3. Possible prime supports

For $`p\le T^A`$ let $`m_p`$ denote the chosen median. Split $`u_i`$ into three factors

```math
u_i=L_i R_i S_i.
```

Here $`L_i`$ consists of the prime powers in $`u_i`$ on primes $`p\le T^A`$ with $`s_i(p)<m_p`$, $`R_i`$ of those with $`p\le T^A`$ and $`s_i(p)\ge m_p`$, and $`S_i`$ of the rest. Write $`\eta=1/(10A)`$.

After losing a vanishing fraction of the weight in the block, we may impose the following restrictions for every role and pair. The implied sums are over primes up to $`T^A`$.

```math
\begin{aligned}
  \sum_{s_i<m_p}\log p &\le B^{180} T,\\
  \sum_{s_i,s_j>m_p}\log p &\le B^{180} T,\\
  \sum_{s_i>m_p}p^{-1/2+\eta}&\le T^{.9}.
\end{aligned} \tag{5}
```

Indeed the first follows by Markov from (4). For the second, when both labels are strictly above the median, either all three are above it, or $`p\mid u_l`$ at the remaining position. All three being above has probability at most $`9B^{80}r_p^2`$ by any bounded pair. This holds even if $`i,j`$ is the pair with the weaker load bound. The remaining sum per triple is at most $`\log u_l\le T`$. Thus (4) gives expectation $`O(B^{160}T)`$. For the last restriction use Cauchy and (4) to bound the expectation by

```math
3\left(\sum r_p^2\right)^{1/2}
  \left(\sum_{p\le T^A}p^{-1+2\eta}\right)^{1/2}
  \ll_\eta B^{40} T^{1/2+A\eta}.
```

This is $`o(T^{.9})`$.

## 4. Combining three counts

Restrict to common dyadic bands for $`h`$ and the nine factors $`L_i,R_i,S_i`$. There are polynomially many choices in $`T`$, so we may do so while keeping weight at least $`N^2\exp(-o(T))`$. Write $`h_0`$ for the lower endpoint of the band for $`h`$ and use $`\bar L_i,\bar R_i,\bar S_i`$ for the upper endpoints on factors.

For any finite set of primes $`\mathcal Q`$ and $`\sigma>0`$ the number of integers up to $`D`$ supported on these primes is at most

```math
D^\sigma\prod_{p\in\mathcal Q}(1-p^{-\sigma})^{-1}. \tag{6}
```

Fix a pair $`x_i,x_j`$ with complementary position $`l`$. The following are upper bounds for the choices, allowing a factor $`\exp(o(T))`$ throughout.

* Each of $`L_i,L_j,R_l`$ costs only this allowed factor. For $`L_i,L_j`$ the first line of (5) gives at most $`O(B^{180}T)`$ possible primes. For $`R_l`$, a prime dividing it requires both $`s_i,s_j>m_p`$ since $`v_p(u_l)=(\min(s_i,s_j)-s_l)_+`$. Use the second line of (5). For any fixed $`0<\sigma<1`$, the logarithm of the product in (6) is $`O_\sigma((B^{180}T)^{1-\sigma})=o(T)`$ by summing over the smallest integers. Let $`\sigma`$ tend to zero after taking the limit.
* For $`R_i`$ use $`\bar R_i^{1/2-\eta}`$ and for $`R_j`$ use $`\bar R_j^{1/2-\eta}`$. Every prime divisor of $`R_i`$ has $`s_j>m_p`$ and conversely with the roles exchanged. The last line of (5) bounds the logarithm of the product in (6) by $`O_\eta(T^{.9})`$ at $`\sigma=1/2-\eta`$.
* For $`L_l`$ use $`\bar L_l^{1-\eta}`$. The corresponding product in (6) has logarithm $`O_\eta(T^{A\eta})`$ over all primes up to $`T^A`$.
* For each $`S_k`$ use $`\bar S_k^{1/10}`$. Indeed $`u_k`$ divides $`x_i x_j`$ for all three $`k`$. There are $`O_C(\log N)=O_C(T^{1/\epsilon})`$ possible primes exceeding $`T^A`$, giving bounded product in (6) at $`\sigma=1/10`$.

Let $`Q_{ij}`$ be the product of these displayed powers. By the initial completion observation and the weight bound $`1/h_0`$, the total weight on the chosen bands is at most

```math
N^2\exp(o(T))Q_{ij}/h_0.
```

Compare with the lower bound and multiply the three resulting inequalities. The factors $`R_i`$ occur twice with exponent $`1/2-\eta`$, and each $`L_i`$ occurs just once with exponent $`1-\eta`$. Hence

```math
h_0^3\le\exp(o(T))\prod_{i<j}Q_{ij}
  \le\exp(o(T))\left(\prod_k \bar L_k\bar R_k\bar S_k\right)^{1-\eta}
  \le\exp(o(T))h_0^{3(1-\eta)}.
```

The last inequality uses the fixed number of dyadic losses and $`u_i\le h`$. This is impossible since $`\log h_0\ge T/2-O(1)`$. The theorem follows.
