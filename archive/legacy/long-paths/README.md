# An upper pair height or nearly cubic additive energy

**AI-assisted preprint for independent review, 17 December 2026.** [Repository index](../../../README.md)

Let $`V`$ be a set of at most $`N`$ distinct positive integers of arbitrary size. Write

```math
\begin{aligned}
  p_N(V)&=\Pr_t(\|vt\|>1/N\ \text{for every }v\in V),\\
  E(V)&=\#\{(a,b,c,d)\in V^4:a+b=c+d\},\\
  H(x,y)&=\max(x,y)/\gcd(x,y)
\end{aligned}
```

for uniform time $`t`$ on the circle and distance $`\|\cdot\|`$ to the nearest integer. An almost cover has $`p_N(V)\to0`$ along a sequence $`N\to\infty`$.

The [algebraic branch bound](../branches/README.md#2-an-application-to-almost-covers) gives an upper bound on many pair heights if $`E(V)\le N^{3-\kappa}`$ for fixed $`\kappa>0`$. Here we allow a smaller saving in the energy. Denote the earlier exponent by

```math
\begin{aligned}
  \beta&=(8+c_7+c_8)/5=2.71397957871768\ldots,\\
  c_7&=8528094367435635/3010511040874706,\\
  c_8&=1019577625654783815/372499488388604182.
\end{aligned}
```

## 1. Main theorem

There are absolute $`0<\delta<1/2`$ and $`N_0`$ such that, whenever $`N\ge N_0`$ and $`p_N(V)<\delta`$, at least one of the following holds.

1. At least $`\delta N^2`$ ordered pairs satisfy $`H(x,y)\le N^{\beta-\delta}`$, and for some positive integer $`g`$,

```math
|V\cap g[ N^{\beta-\delta}]|
  \ge N\exp(-O(\log N/\log\log N)).
```

Here $`g[A]`$ consists of the first $`\lfloor A\rfloor`$ positive multiples of $`g`$ and the implicit constant is absolute.
2. The additive energy satisfies

```math
E(V)>N^3\exp(-(\log N)^{1-\delta}).
```

In particular the first conclusion holds under any fixed power saving in the energy and even for some savings smaller than every fixed power. The gap and pair density here are ineffective. The earlier theorem gives [explicit choices](../branches/README.md#2-an-application-to-almost-covers) under its stronger energy assumption. Neither result puts the entire list on the extracted grid.

**Proof.** First work at height $`V\subset[1,N^{C_*}]`$, using the absolute $`C_*`$ from the [fixed height theorem](../fixed-height/README.md). If the pair or energy alternatives without the grid failed for every $`\delta`$, take $`\delta\downarrow0`$ and choose counterexamples at increasing $`N`$. They almost cover and satisfy both (1) and (2) in [the reduction](reduction.md), a contradiction.

The same argument works without a height restriction. In a sequence of such counterexamples extract an almost-covering sublist $`U`$ of normalized height at most $`N^{C_*}`$. Dividing all its speeds by $`\gcd U`$ preserves the miss probability, additive energy and all pair heights. On restriction to a sublist the pair counts and energy can only decrease. Thus the normalized sequence would again contradict the reduction.

To retain the grid assertion too, take a fixed positive margin for the polynomial-height dichotomy just proved, decreasing it below $`1/2`$ if necessary. On its pair alternative, a first label $`x`$ has at least a fixed positive multiple of $`N`$ partners. The values $`\gcd(x,y)`$ divide $`x\le N^{C_*}`$, so one occurs at least $`N\exp(-O(\log N/\log\log N))`$ times. Indeed primes up to $`\sqrt{\log N}`$ contribute at most $`\exp(O(\sqrt{\log N}\log\log N))`$ to the divisor count and there are only $`O(\log N/\log\log N)`$ larger prime factors with multiplicities. Each partner belongs to the grid with this step by the pair height bound. The same grid scales back to the original list on multiplying its step by $`\gcd U`$. Thus on any hypothetical general-height counterexamples for margins tending to zero the polynomial-height dichotomy with its fixed margin gives a contradiction also for the full statement, with a fixed absolute constant in the exponential.

## 2. Proof map

* [From almost coverage to paths](reduction.md) uses the capped excess of triple hits over the independent baseline. It excludes large coefficients by the branch theorem and a short interval of possible divisors of a displacement. A truncation at numerator gcd $`\exp((\log\log N)^3)`$ controls all three pair loads for the remaining coefficients.
* [The path lemma](paths.md) rules out the intermediate coefficient scale $`\log H=(\log N)^{1-o(1)}`$, $`\log H=o(\log N)`$. After removing the pair gcd factors and further locally frequent factors we follow paths of length comparable to $`\log N/\log H`$. The modulus along each path determines a rational slope product. Counting possible intermediate speeds for a specified product contradicts the lower bound on weighted path counts.

## 3. Consequence for a positive fraction of the list

In the absence of the first alternative, a positive fraction of the list lies in disjoint large subsets with small difference sets. More precisely assume $`p_N(V)<\delta/2`$ and the first alternative fails. Put

```math
K=\exp((\log N)^{1-\delta}).
```

Then disjoint subsets $`U_i\subseteq V`$ with $`\sum_i|U_i|\ge\delta N/4`$ may be chosen to satisfy

```math
|U_i|\gg N/K,\qquad
|U_i-U_i|\ll K^9 N. \tag{1}
```

In particular only $`O(K)`$ sets are needed.

Indeed as long as fewer than $`\delta N/4`$ speeds have been removed the rest $`W`$ still satisfies $`p_N(W)<\delta`$ by the union bound. The first alternative still fails. Thus $`E(W)>N^3/K`$. We give the elementary graph argument extracting one subset as in (1).

Put $`\rho=1/(2K)`$. Join $`x,y`$ in two copies of $`W`$ if $`x-y`$ has at least $`\rho N`$ representations as a difference from $`W`$. There are at most $`N/\rho`$ such differences. The other differences contribute at most $`\rho N^3`$ to the energy, so the graph has at least $`\rho N^2`$ edges. Pad the two sides by isolated vertices to size $`N`$.

For a uniform right vertex let $`A`$ be its neighborhood. Call a left pair bad if it has fewer than $`\rho^2 N/100`$ common neighbors. The expected count $`B`$ of ordered bad pairs in $`A`$ is at most $`\rho^2 N^2/100`$, while $`\mathbb E |A|^2\ge\rho^2 N^2`$. Take an outcome with $`|A|^2-50 B\ge \rho^2 N^2/2`$. Keep in $`U`$ the elements of $`A`$ having at most $`|A|/4`$ bad partners there. We have $`|U|\ge |A|-4 B/|A|\gg\rho N`$. For $`x,x'\in U`$, at least half of $`A`$ consists of $`z`$ forming good pairs with both. Thus there are $`\gg\rho^5 N^3`$ walks of length four from $`x`$ to $`x'`$ through such $`z`$.

For fixed endpoints every walk gives a distinct list of four popular differences oriented from left to right, and their alternating sum is $`x-x'`$. Choose one pair of endpoints per difference in $`U-U`$. Counting the lists gives

```math
|U-U|\ll (N/\rho)^4/(\rho^5 N^3).
```

This is (1), and repeating on the remainder proves the assertion.

## 4. Finite checks

Run the [Python script](check_paths.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_paths.py
```

It checks 17,204 normalized relations, 20,000 paths with 140,226 steps, and 1,023 difference graphs. The path checks include the loss in the modulus, the effect of cancelling factors and the recovery congruence for each step. The asymptotic weight comparisons are proved separately.
