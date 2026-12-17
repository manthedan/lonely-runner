# An obstruction to concentration at polylogarithmic scales

[Main results and proof index](README.md)

The [conditional-divisibility example](boolean.md) prevents a direct extension of [Transfer §3](../common-periods/transfer.md#3-what-is-required-of-the-far-rows) to arbitrary slowly growing scales for general lists of polynomial height.

Fix $`A,\nu>0`$. For every sufficiently small fixed $`\gamma>0`$ and all sufficiently large $`N`$ there are a set $`V`$ of at most $`\gamma N/8`$ distinct positive integers $`v\le N^{1+\nu}`$ and a rational angle $`\vartheta=1/s`$ with the following properties. We can take $`X=(\log N)^A`$ throughout.

```math
|v\vartheta-a/b|>X/N
  \qquad (v\in V,\ 1\le b\le X,\ a\in\mathbb Z).\tag{1}
```

Nevertheless, for **any** probability distribution $`\sigma`$ on integer shifts, the averaged union function

```math
U_\sigma(t)=\mathbb E_{j\sim\sigma}
\mathbf1_{\exists v\in V:\ \|v(t+j\vartheta)\|\le1/N}
```

satisfies $`U_\sigma(t)\ge\gamma/2`$ on a set of times of measure bounded below by a positive constant depending only on the fixed parameters. Thus it exceeds $`2|V|/N`$ there by at least $`\gamma/4`$. The same holds with the radius halved. This excludes the requested majorization even for modulus one. The example does not satisfy an almost-cover hypothesis, and leaves open the transfer restricted to almost covers.

## 1. The list

Choose a fixed integer $`m>4A/3`$. With $`\kappa=\min(\nu/2,1/8)`$, take $`P=2^n`$ the largest power of two with $`P^4\le \kappa\log N/4`$. Use the sets $`\mathcal P,\mathcal P_1,\mathcal D,\mathcal H`$ and the integers $`L,T`$ from the chosen shell of the [divisibility example](boolean.md) at $`P,m`$. Let $`f,W`$ be as there and fix $`\gamma`$ small enough for (5) there. Write

```math
K=|\mathcal H|,\qquad
s=\prod_{p\in\mathcal P_1}p,\qquad M=sL.
```

Every $`h\in\mathcal H`$ divides $`M`$ with $`h=(h,L)d`$ for some $`d\in\mathcal D`$. In particular $`K,T\le M`$. By bounding primes using the central binomial coefficient as in the example, $`\log M\le4 P^4`$ and hence $`M\le N^\kappa`$.

Set

```math
B=M\left\lfloor\frac{\gamma N}{8KM}\right\rfloor,\qquad
\mathcal A=\{a:B\le a<2B,\ (a,M)=1\},\qquad
V=\{Ma/h:a\in\mathcal A,\ h\in\mathcal H\}.
```

Then $`B\sim\gamma N/(8K)`$ and $`B\ge M^2`$. The speeds are distinct since the part coprime to $`M`$ recovers $`a`$. Each is at most $`2BM\le N^{1+\nu}`$, and $`2|V|/N\le\gamma/4`$. The reduced denominator of $`v\vartheta=La/h`$ is $`d\in[P^{3m},P^{4m})`$. Since $`X=o(P^{3m})`$, the left side of (1) is at least $`1/(XP^{4m})\gg X/N`$ with ratio tending to infinity. This argument works for every angle $`D/s`$ with $`(D,s)=1`$.

We use

```math
\sum_{a\in\mathcal A}\varphi(a)/a\gg B.\tag{2}
```

Indeed $`\varphi(M)/M\gg1`$ by the prime reciprocal upper bounds. We have exactly $`B\varphi(M)/M`$ choices of $`a`$. For each prime $`p\le2B`$ outside $`M`$ the number of these divisible by $`p`$ is at most $`(B/p+O(M))\varphi(M)/M`$, by counting integers coprime to $`M`$ in the divided interval. Now $`\varphi(a)/a\ge1-\sum_{p\mid a}1/p`$, and $`\sum_p1/p^2\le\sum_{n\ge2}1/n^2<1`$. The errors total $`O(M\log B)=o(B)`$, proving (2).

## 2. Conditional hit probabilities

Write $`t=(x+y)/s`$ with $`x`$ uniform on $`[0,1)`$ and $`y`$ independently uniform modulo $`s`$. At each $`a`$ consider the set $`F_a`$ of $`x`$ for which an integer $`k`$ satisfies

```math
|La x-k|\le T/(2N),\qquad (k,a)=1,\qquad f(k\bmod L)\ge\gamma.
```

Here $`T\le M`$, so the nearest integer is unique for large $`N`$. These conditions on $`k`$ are periodic modulo $`La`$. By CRT and (5) of the example,

```math
|F_a|=\frac{T}{N}\frac{\varphi(a)}a \Pr(f\ge\gamma)
  \ge \frac{\gamma K}{2N}\frac{\varphi(a)}a,
```

using $`W\ge K/(2T)`$. Thus $`\sum_a|F_a|\gg1`$ by (2).

For $`x\in F_a`$, the integer $`k+La y`$ is uniform modulo $`M`$ subject to being $`k`$ modulo $`L`$, since $`(a,s)=1`$. Whenever it is divisible by some $`h\in\mathcal H`$, we have

```math
|Ma t-(k+La y)|\le T/(2N)\le h/(2N),
```

so speed $`Ma/h`$ hits even with the halved radius. The probability given $`x`$ of this divisibility event is $`f(k\bmod L)\ge\gamma`$. Jointly with $`x\in F_a`$ call this event $`J_a`$.

The hit center witnessing $`J_a`$ is $`(k+La y)/(Ma)`$ modulo one. Its reduced denominator has part coprime to $`M`$ equal to $`a`$ since $`(k,a)=1`$. Hence different $`a`$ with $`J_a`$ true give distinct rational centers. The number of $`J_a`$ true at a time is bounded by the count of hits after retaining the widest interval at each rational center in $`V`$. The latter has second moment at most six by [the unshifted pair estimate](../common-periods/returns.md#1-pair-expansion). Consequently

```math
\gamma^2\int\!\left(\sum_a\mathbf1_{F_a}\right)^2
  \le \mathbb E\left(\sum_a\mathbf1_{J_a}\right)^2\le6
```

by conditional Jensen. Cauchy–Schwarz gives $`|\bigcup_a F_a|\gg1`$.

For each $`x`$ in this union the probability of a hit at $`t`$ given $`x`$ is at least $`\gamma`$. Shifting by $`j/s`$ preserves this conditional law, so $`\mathbb E(U_\sigma\mid x)\ge\gamma`$ there for every $`\sigma`$. Since $`0\le U_\sigma\le1`$, we have $`U_\sigma\ge\gamma/2`$ on a set of measure $`\gg1`$, proving the assertion for both radii.

## 3. Stability and arithmetic sparsity

The same conclusion holds for any $`D/s`$ with $`(D,s)=1`$, since the argument only needs invariance of $`x`$ and uniformity of $`y`$. For a distribution supported on $`|j|\le H`$, $`H\ge1`$, take even a perturbed angle $`\vartheta'`$ satisfying

```math
|\vartheta'-D/s|\le 1/(2NH\max V).
```

The original half-radius hit implies a full-radius hit at $`\vartheta'`$. The stronger separation in §1 preserves (1) under this perturbation. Deleting $`o(N)`$ speeds changes the full-radius averaged union in $`L^1`$ by $`o(1)`$, uniformly over shift laws, by the union bound. Thus after such deletions the lower bound $`U_\sigma\ge3\gamma/8`$ still holds on a set of measure bounded below.

Even before deletions, for every fixed $`C>0`$ the pair count and additive energy satisfy

```math
\#\{(v,w)\in V^2:\max(v,w)/(v,w)\le CN\}=o(N^2),
```

```math
\#\{(v_1,v_2,v_3,v_4)\in V^4:v_1+v_2=v_3+v_4\}=o(N^3).
```

For the proof take a uniform random $`h\in\mathcal H`$. For any prime $`p`$ its probability of dividing $`h`$ is $`O_m(n^3/P)`$. Indeed uniform counting in the dyadic shell is comparable within a factor of two to weighting by $`1/h`$. We arranged $`W\gg E_r/n^2`$. For $`p\in\mathcal P`$ the total reciprocal weight of its multiples before restriction to the shell is at most $`\mu E_{r-1}/p`$, and $`E_{r-1}\ll r E_r`$ by the argument for [Boolean (4)](boolean.md). For $`p\in\mathcal P_1`$ the corresponding bound is $`O_m(E_r/p)`$ by the prime reciprocal upper bound. Every $`h`$ has $`r+m=O_m(n)`$ prime factors. Hence two independent choices are coprime with probability $`1-o(1)`$.

For a pair of speeds with coprime $`h,h'`$,

```math
\frac{\max(v,w)}{(v,w)}
  =\frac{\max(a h',a'h)}{(a,a')}\ge\frac{BT}{(a,a')}.
```

For two independent uniform values in $`\mathcal A`$ the probability that $`(a,a')>U`$ is $`O(1/U)`$ for $`U\ge1`$ by summing $`O(B^2/k^2)`$ over common divisors $`U<k<2B`$ and using $`|\mathcal A|\gg B`$. Also $`K/(2T)\le W\le\mu E_r\to0`$ since $`E_r\le\lambda^r/r!`$. Thus $`BT/N\to\infty`$, proving the pair assertion. In particular no progression of multiples $`g[CN]`$ can contain a positive fraction of the speeds.

For three independent speeds the three $`h_i`$ are pairwise coprime with probability $`1-o(1)`$. Then $`a_1/h_1+a_2/h_2-a_3/h_3`$ has reduced denominator $`h_1h_2h_3>2T`$ and cannot equal $`a_4/h_4`$ from the list. The exceptional triples determine at most one fourth speed each. This proves the energy bound. It is a little-oh estimate and makes no assertion of a fixed power saving.
