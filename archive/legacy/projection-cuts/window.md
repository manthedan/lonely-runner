# Thin divisor windows and the least denominator

[Main results and proof index](README.md)

Use [Theorem 1](README.md#1-the-projection-theorem), write $`Z`$ for its count, and assume the nonempty list has speeds at most $`X`$. Put

```math
D_0=\min_{v\in V}d_v,\qquad M_0=\max(1,X/(NG)),\qquad
\sigma=\frac{\log\log(e^e M_0 D_0)}{\log D_0}.
```

We take $`D_0\ge2`$. Write

```math
\gamma=1-\frac{1+\log\log 2}{\log 2}=0.08607\ldots.
```

**Proposition.** For every $`0<\epsilon<\gamma/2`$,

```math
\|\overline Z-\mathbb E Z\|_2
  \ll_{R,\epsilon}\sigma^{\gamma/2-\epsilon}.
```

In particular we have concentration as $`D_0\to\infty`$ whenever

```math
X\le NG\exp(D_0^{o(1)}).
```

For each fixed $`\alpha>0`$ the [counterexample](heights.md#5-varying-the-height-above-the-threshold) permits $`X\le NG\exp(D_0^\alpha)`$ while the variance stays bounded below.

The arithmetic question in §1 is classical. [Ford's introduction](https://arxiv.org/pdf/math/0401223#page=2) records the qualitative estimate of Erdős and the history of the exponent $`\gamma`$. [Ford's Theorem 1(v)](https://arxiv.org/pdf/math/0401223#page=5) gives the stronger order $`\delta^\gamma(\log(2/\delta))^{-3/2}`$ on $`(Y,Y^{1+\delta}]`$ in the range below for large $`Y`$, on taking the density limit. Including the left endpoint changes the density by at most $`1/Y`$. We include an elementary proof of the weaker bound we need. The application to projections in §§2–3 uses an average over the original numerators to place the relevant denominators in these windows.

## 1. Probability of a divisor in a thin window

Let $`j`$ have the uniform law at all finite moduli. Thus valuations at distinct primes are independent, with $`\Pr(\nu_p(j)\ge i)=p^{-i}`$ for integers $`i\ge0`$. Only finitely many primes will be used in any one calculation. We prove that for $`Y>1`$ and $`1/\log Y\le\delta\le1/2`$,

```math
\Pr(\exists d\mid j:\ Y\le d\le Y^{1+\delta})
  \ll_\eta \delta^{\gamma-\eta}
```

for each $`0<\eta<\gamma`$.

For $`U\ge e`$ let $`L_U=\sum_{p\le U}\nu_p(j)\log p`$, with all sums over $`p`$ in this chapter taken over primes. Then

```math
\mathbb E\exp(L_U/(2\log U))=
  \prod_{p\le U}\frac{1-1/p}{1-p^{-1+1/(2\log U)}}\ll1.
```

Indeed the logarithm is $`O((\log U)^{-1}\sum_{p\le U}(\log p)/p)=O(1)`$ by the Chebyshev estimate. Fix $`\lambda=\eta/2`$. At cost $`O(\exp(-\delta^{-\lambda}/2))`$ we can assume

```math
L_{Y^\delta}\le\delta^{1-\lambda}\log Y,\qquad
L_{Y^{\delta^\lambda}}<\log Y.
```

Let $`m`$ count prime factors of $`j`$ in $`(Y^\delta,Y^{1+\delta}]`$ with multiplicity. Set

```math
r=\frac1{\log 2},\qquad m_0=r\log(1/\delta).
```

By independence,

```math
\mathbb E r^m=\prod_{Y^\delta<p\le Y^{1+\delta}}
  \frac{1-1/p}{1-r/p}\ll\delta^{1-r}.
```

Here the log of the product is $`(r-1)\sum 1/p+O(1)`$, with $`\sum 1/p=\log(1/\delta)+O(1)`$ on this range by the prime reciprocal estimate. Hence

```math
\Pr(m>m_0)\ll r^{-m_0}\delta^{1-r}=\delta^\gamma.
```

In the remaining event a divisor in our window has the form $`pbc`$ with

```math
p>Y^{\delta^\lambda},\qquad c\le Y^{\delta^{1-\lambda}},
```

where $`b`$ is a divisor made from primes above $`Y^\delta`$ after one occurrence of $`p`$ is removed. For each possible $`p`$ remove that occurrence from $`j`$. The probability law restricted by $`p\mid j`$ becomes $`1/p`$ times the original law on the remaining valuations, by the geometric distribution of $`\nu_p`$.

Therefore, after a union bound over $`p`$, we may work with a single uniform remaining set of valuations. Its corresponding count $`m`$ must be at most $`m_0-1`$, and there are at most $`2^m`$ choices for $`b`$. For each, the admissible values of $`\log p/\log Y`$ lie in one interval of length at most $`\delta+\delta^{1-\lambda}`$ above $`\delta^\lambda`$. Its prime reciprocal sum is $`O(\delta^{1-2\lambda})`$. Indeed on a log interval $`[u,u+v]`$, $`u\ge1`$, splitting the primes into ranges of ratio at most two gives $`O((1+v)/u)`$ by the Chebyshev estimate. Here $`u\ge\delta^\lambda\log Y`$ and $`\delta\log Y\ge1`$.

The remaining probability is at most

```math
O(\delta^{1-2\lambda})\,\mathbb E[2^m1_{\{m\le m_0\}}]
  \ll\delta^{1-2\lambda}(2/r)^{m_0}\delta^{1-r}
  =\delta^{\gamma-\eta}.
```

This proves the window estimate.

## 2. A moment bound on the original numerators

For each speed take $`n`$ uniform modulo $`v`$ and write $`h=\gcd(n,a_v)`$. For $`D\ge D_0`$ put

```math
k=\log(e^8 M_0 D^4),\qquad \beta=\frac1{4\log k}.
```

We claim

```math
\frac1N\sum_{D\le d_v<D^2}\mathbb E_n h^\beta\ll 1.
```

In this group $`a_v\le N M_0 D^2`$, and each $`a`$ occurs at most $`D^2`$ times, since $`a,d`$ determine $`v`$. As $`a_v\mid v`$, the prime power components of the gcd are independent. Bounding by untruncated geometric valuations gives

```math
\mathbb E_n h^\beta
  \le\prod_{p\mid a_v}\frac{1-1/p}{1-p^{-1+\beta}}.
```

Primes $`p\le k^2`$ cost $`O(1)`$ in total, as in §1 with $`U=k^2`$. The remaining subproduct is bounded by

```math
F(a_v),\qquad
F(a)=\prod_{\substack{p\mid a\\p>k^2}}(1+2p^{-1+\beta}).
```

Here $`p^{-1+\beta}\le e/k^2`$ for $`p>k^2`$.

For any $`A\ge1`$,

```math
\sum_{a\le A}F(a)^k
  \le A\prod_{p>k^2}
  \left(1+\frac{(1+2p^{-1+\beta})^k-1}{p}\right)
  \ll A.
```

For the first inequality expand with the prime divisibility indicators at each integer and bound the count of multiples of each squarefree product $`b`$ by $`A/b`$. The log of the product on the right is $`O(k\sum_{p>k^2}p^{-2+\beta})=O(1)`$ since $`k p^{-1+\beta}`$ is bounded. Thus the sum of $`F(a_v)^k`$ over the group is $`O(N M_0 D^4)`$. Hölder's inequality and $`|V|\le N`$ bound the displayed mean in the claim by $`O((M_0 D^4)^{1/k})=O(1)`$.

## 3. Applying the window estimate

It suffices to consider $`\sigma`$ sufficiently small, since [Theorem 1](README.md#1-the-projection-theorem) gives a uniform bound. Take $`0<\eta<\gamma`$ small and put

```math
b=\sigma^{1-\eta}.
```

Discard centers with $`h>d_v^b`$. This condition depends only on $`v`$ and $`\gcd(n,v)`$. In the group $`D\le d_v<D^2`$, §2 and Markov's inequality bound the discarded fractions summed over speeds and divided by $`N`$ by

```math
O\left(\exp\left(-\frac{b\log D}{4\log k}\right)\right).
```

Use $`D=D_0^{2^i}`$ for integers $`i\ge0`$. Then $`\log k\ll(1+i)\log\log(e^e M_0 D_0)`$ and $`2^i/(1+i)\gg 2^{i/2}`$. Thus the sum over all groups is

```math
\ll\sum_{i\ge0}\exp(-c 2^{i/2}\sigma^{-\eta})
  \ll_\eta \sigma^2
```

for an absolute $`c>0`$. As in [the height estimate](heights.md#1-cutting-at-an-original-divisor), the projected contribution of these rows has $`L^2`$ norm $`O_R(\sigma)`$.

For the remaining rows at a fixed projected center of reduced denominator $`q`$ and in one speed range $`L<v/G\le2L`$, we have

```math
L<\frac{q h}{d_v}\le 2L,\qquad
Y:=\frac q{2L}\le d_v\le (2Y)^{1/(1-b)}.
```

If there is any such row then $`Y\ge D_0^{1-b}/2`$, so $`b\log Y\ge1`$ for $`\sigma`$ sufficiently small since $`1/\log D_0\le\sigma`$. In particular $`(2Y)^{1/(1-b)}\le Y^{1+4b}`$.

By [the congruence at a projected center](projection.md#1-repeated-centers), its weight on this range is at most the probability that some participating $`d_v`$ divides a uniform residue modulo $`G`$. This probability is unchanged on lifting to a uniform residue system at all finite levels. By §1 the weight is $`O_\eta(b^{\gamma-\eta})`$ for each $`0<\eta<\gamma`$. Applying Theorem 1 to the kept count, the full centered norm is

```math
\ll_{R,\eta} \sigma
  +b^{(\gamma-\eta)(1/2-\eta)}.
```

Taking $`\eta`$ sufficiently small depending on $`\epsilon`$ proves the proposition.
