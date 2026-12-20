# Projection at the remaining primes

[Main results and proof index](README.md)

## 1. A divisor bound in an arbitrary residue system

For any positive integer $`D`$, take $`k`$ uniform modulo $`D`$. Fix $`0<\delta<C_0`$. Uniformly over intervals $`I\subset[\delta,C_0]`$ of length $`o(1)`$ and over $`D`$,

```math
\Pr\big(\exists b\mid D:\ b\mid k,\quad\log_N b\in I\big)
  =o(1). \tag{9}
```

We adapt [the short interval divisor argument](../triple-heights/divisors.md). Here there is no bound on $`D`$ or lower bound on a complementary divisor.

By the Chinese remainder theorem we can model the prime exponents of $`(D,k)`$ as independent variables $`Z_p`$ truncated at $`\nu_p(D)`$, where $`\Pr(Z_p\ge j)=p^{-j}`$ for $`j\ge0`$. We need only primes at most $`N^{C_0}`$. Fix $`0<r<\eta<\delta`$ small. Write

```math
U_h=\sum_{p\le N^h} Z_p\log_N p,\qquad
V_r=\sum_{N^r<p\le N^{C_0}}1_{\{Z_p\ge1\}}.
```

By the elementary prime sum and Mertens estimates, $`\mathbb E U_h\ll h`$ for fixed $`h>0`$ and large $`N`$, and $`\operatorname{Var} V_r\le\mathbb E V_r\le\log(1/r)+O_{C_0}(1)`$. Outside probability

```math
O_{C_0}\big(\eta/\delta+r^{1/10}+1/\log(1/r)\big)+o(1)
```

we have $`U_\eta<\delta`$, $`U_r\le r^{9/10}`$, $`V_r\le1.1\log(1/r)`$, and no prime above $`N^r`$ with $`Z_p\ge2`$. Use Markov, Chebyshev and $`\sum_{n>N^r}n^{-2}=o(1)`$.

For a witness $`b`$, choose a prime $`p>N^\eta`$ of $`b`$. Write $`c`$ for the part of $`b/p`$ on primes above $`N^r`$. Then

```math
\log_N p\in I-\log_N c+[-r^{9/10},0].
```

In the union bound over $`p`$, keep only the tests $`Z_p\ge1`$ and existence of such a squarefree $`c`$ from the **other** occupied primes above $`N^r`$, with at most $`1.1\log(1/r)`$ such other primes. The tests on other primes are independent of $`Z_p`$, giving a factor $`1/p`$. After extracting this factor use the same full random sample for every summand. If any remaining test passes there are at most $`1+1.1\log(1/r)`$ occupied primes above $`N^r`$ in this sample, hence at most $`2 r^{-4/5}`$ choices of $`c`$ altogether. For each, the reciprocal prime sum over this interval with $`p>N^\eta`$ is $`O(r^{9/10}/\eta)+o(1)`$ by Mertens. This gives $`O(r^{1/10}/\eta)+o(1)`$. Send $`N`$ to infinity, then $`r,\eta`$ to zero in that order. This proves (9).

## 2. Removing the frequent primes from the reference label

Continue the contradiction to Theorem 1 with (5) and [the set $`\mathcal F`$](levels.md#1-the-primes-to-keep). Let $`D`$ be $`v_0`$ with all prime powers at $`\mathcal F`$ removed and write

```math
v/D=a_v/b_v,\qquad (a_v,b_v)=1.
```

Then $`b_v\mid B_v`$, $`b_v\mid D`$, $`a_v\mid v`$ and

```math
b_v\le N^{2A},\qquad
\#\{p:p\mid a_v\}\ll L^4. \tag{10}
```

For the prime count use $`a_v\mid A_v(v_0/D)`$ and (6). Importantly $`a_v`$ itself can be arbitrarily large.

At primes outside $`\mathcal F`$ there is, except on the negligible event in [Levels §1](levels.md#1-the-primes-to-keep), at most one valuation change among the three hits. Thus $`b_x,b_y,b_z`$ are pairwise coprime, and the part of $`(x,y)/(x,y,z)`$ outside $`\mathcal F`$ is exactly $`b_z`$. Together with [Levels §2](levels.md#2-weighted-level-sum) and a permutation, the failure of Theorem 1 gives probability bounded below of a triple with $`d\ge J`$ and

```math
b_z\ge N^\delta,\qquad (b_z,b_x b_y)=1, \tag{11}
```

for $`\delta=\epsilon/2`$. We may assume $`\delta<2A`$. Use [Windows §2](windows.md#2-a-narrow-event-of-bounded-multiplicity) with label test (11). We take $`B\to\infty`$ sufficiently slowly as specified below. Thus there is probability $`\gg Q^{-2}`$ of a triple with (11) at the narrower radius, without requiring any lower bound on its new $`d`$.

Represent uniform time by $`t=(\theta+k)/D`$, where $`\theta`$ is uniform on $`[0,1)`$ and $`k`$ is uniform on $`\{0,\ldots,D-1\}`$ independently. At a hit put $`m=b_v n-a_v k`$. The exact tests for a proposed $`m\in\mathbb Z`$ are

```math
|\theta-m/a_v|\le r_v,\qquad
m+a_v k\equiv0\pmod {b_v},\qquad
r_v=\frac{T b_v}{QN a_v}. \tag{12}
```

Its original center is $`(m/a_v+k)/D`$. Reduced projected centers $`m/a_v=l/q`$ have $`q\mid a_v`$, and the congruence is equivalent to $`b_v\mid q k+l`$.

We may discard all narrow times with any hit for which $`(a_v,m)>\exp(\sqrt L)`$ at cost $`O(\log L/(Q\sqrt L))`$. Indeed $`(a_v,m)=(a_v,n)`$, and conditional on the hit, $`n`$ is uniform modulo $`v`$. Since $`a_v\mid v`$, the mean log gcd is bounded by

```math
\sum_{p\mid a_v}\frac{\log p}{p-1}\ll\log L
```

by (10), summing trivially for $`p>L^6`$. Use Markov and sum the individual hit probabilities.

## 3. A single projected center

For $`q\ge1`$ and dyadic $`r>0`$, use all labels $`z`$ with

```math
q\mid a_z,\qquad a_z/q\le\exp(\sqrt L),\qquad
r\le r_z<2r,\qquad b_z\ge N^\delta.
```

Omit empty rows. Define $`w_{q,r}`$ as the probability for uniform $`k\bmod D`$ that $`b_z\mid k`$ for at least one such label. Since

```math
\frac{r QNq}{T}\le b_z<\frac{2 r QNq}{T}\exp(\sqrt L),
```

(9) and (10) give $`w_{q,r}\le w_N=o(1)`$ uniformly, independently of $`Q`$.

For fixed $`\theta`$ and at the projected center $`l/q`$ in lowest terms, the probability of activating any of these labels by the congruence in (12) is $`w_{q,r}`$. Indeed $`q`$ is invertible modulo the lcm of the $`b_z`$ here. Moreover, **conditional on activation of a specified pair of hits** with labels $`x,y`$ and given projected numerators $`m_x,m_y`$, the probability of activating some such label satisfying $`(b_z,b_x b_y)=1`$ is at most $`w_{q,r}`$. The conditioning, when possible, fixes a class modulo $`\operatorname{lcm}(b_x,b_y)`$, coprime to the lcm for the remaining candidates. This is where the union probability over a whole row is useful.

## 4. Aggregating over centers

Use the function

```math
Y(\theta)=\sum_{q,r} w_{q,r}
\sum_{\substack{l\in\mathbb Z\\(l,q)=1}}
1_{\{|\theta-l/q|\le 2r\}}.
```

The real lifts count with multiplicity, including for long intervals. By the union bound $`w_{q,r}\le\sum_z 1/b_z`$ over the corresponding row. Each $`z`$ occurs at only one radius scale per $`q`$, so

```math
M=\sum_{q,r}w_{q,r} r\varphi(q)
  \le \sum_z\frac{r_z}{b_z}\sum_{q\mid a_z}\varphi(q)
  \ll 1/Q.
```

There is at most one dyadic scale per denominator in a half-open factor-two range. Hence [Projection cuts (3)](../projection-cuts/scales.md) with interval $`[-2,2]`$ and exponent $`1/2`$ gives

```math
\mathbb E Y=4M,\qquad
\operatorname{Var}Y\ll w_N M+\sqrt{w_N}\, M^{3/2}.
```

Choose $`B\to\infty`$ in the transfer slowly enough that $`e^{16B}=o(\log J)`$ and uniformly over the prime block $`Q w_N=o(1)`$ and $`Q\log L/\sqrt L=o(1)`$. This is possible since the bound $`w_N`$ is uniform over the interval location in (9). The variance and the cost in §2 are then $`o(Q^{-2})`$.

For any fixed $`\lambda>0`$, the event $`Y>\lambda`$ has probability $`o(Q^{-2})`$. At the remaining $`\theta`$, sum over all pairs of proposed hits $`x,y,m_x,m_y`$ at different projected centers which pass their interval tests (12). Conditional on the activation of such a pair, the chance of any remaining third hit satisfying (11) is at most $`Y(\theta)\le\lambda`$ by §3. Integrating the sum of pair activation probabilities over $`\theta`$ gives at most $`O(Q^{-2})`$ by (4), since distinctness of the actual centers is exactly distinctness of these projected centers. Thus the transferred probability is $`O(\lambda Q^{-2})+o(Q^{-2})`$, contradicting its lower bound for small fixed $`\lambda`$. This proves Theorem 1.
