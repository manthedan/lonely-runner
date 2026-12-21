# Anchoring the labels and narrowing the windows

[Main results and proof index](README.md)

## 1. Choosing one reference label

For positive integers $`v,w`$ use pair height

```math
H(v,w)=\frac{\max(v,w)}{(v,w)}.
```

It satisfies the triangle inequality in logarithms, by multiplying reduced ratios. For any fixed pair $`v,w`$, the probability of hits at distinct centers with $`b\mid D_{vw}`$ is

```math
\ll \frac{T^2}{N^2 b} \tag{4}
```

for any positive integer $`b`$. Indeed $`0<|D_{vw}|\le 2T H(v,w)/N`$. For fixed displacement there is at most one numerator class modulo integer multiples of the vector of labels divided by the pair gcd, hence probability at most $`2T/(NH(v,w))`$ by using the larger label after uniform multiplication of time by that gcd. This proves (4).

Suppose an event given by existence of an ordered triple at three distinct centers with $`D_0\le N^A`$ has probability bounded below along a sequence. Additional conditions on the triple are allowed. We can first retain such an event of probability still bounded below on a sublist having one reference label $`v_0`$ and

```math
v/v_0=A_v/B_v,\qquad (A_v,B_v)=1,\qquad
\max(A_v,B_v)\le N^{2A}. \tag{5}
```

To see this, discard triples whose first label has fewer than $`cN`$ neighbors at pair height at most $`N^A`$. This costs $`O(c)`$ by (4) on the first two labels. For small fixed $`c`$, choose a witnessing triple measurably on the remaining event, for instance in lexicographic order. Averaging over all possible $`v_0`$ gives one such reference label with $`H(v_1,v_0)\le N^A`$ on a set of probability bounded below. Each pair height within the triple is at most $`D_0`$, giving (5) for all three. Use the whole sublist defined by (5).

## 2. A narrow event of bounded multiplicity

Let $`\mathcal E`$ be an arbitrary predicate of three ordered labels, fixed before sampling time. Suppose there is probability bounded below of three hits with distinct centers satisfying $`\mathcal E`$ and $`d\ge J`$, where $`J\to\infty`$. Choose any $`B\to\infty`$ with

```math
e^{16B}=o(\log J),\qquad
\mathcal P_B=\{Q\text{ prime}: B\le\log\log Q<2B\}.
```

Then for some $`Q\in\mathcal P_B`$, there is probability $`\gg Q^{-2}`$ that at radius $`T/(QN)`$ there are three hits with distinct centers satisfying $`\mathcal E`$ and the total number of individual hits is at most a fixed constant $`K`$. The triple at this radius need not satisfy the lower bound on $`d`$.

We give the argument of [Gcd digits, Narrow windows §1](../gcd-digits/narrow.md#1-choosing-a-narrower-window) in this setting. By (4), summed over all label pairs and over powers of primes $`p`$ with $`\log\log p<16B`$, the expected sum over all pairs of individual hits at different centers of the logarithms of these parts of $`|D_{ij}|`$ is

```math
\ll \sum_{p\le\exp(\exp(16B))}\frac{\log p}{p-1}
  \ll e^{16B}.
```

Thus outside a set of measure $`o(1)`$, every triple with $`d\ge J`$ has a common prime factor with log-log at least $`16B`$. By [Common factors, Theorem 1](../common-factors/README.md#1-the-estimates), again outside a set of measure $`o(1)`$, at least $`B/2`$ primes $`Q\in\mathcal P_B`$ divide $`d`$. We also discard any time at which two hits of different centers for some such $`Q`$ each have both label and numerator divisible by $`Q`$. This costs $`O(\sum_{Q\in\mathcal P_B}Q^{-2})=o(1)`$ by (4) at the divided labels and radius.

For $`0<s\le T`$ let $`R_s`$ count individual hits at radius $`s/N`$ on the list in use. Write

```math
\mathcal M_s f=s^{-2}\int_0^1\sum_{\xi\ne\zeta}
f(t,\xi,\zeta)\,dt
```

with ordered distinct hit centers $`\xi,\zeta`$. Let success mean there is a triple satisfying $`\mathcal E`$ at three distinct centers, the first two being $`\xi,\zeta`$. At each of the indicated primes dividing $`d`$, the selection from these two distinguished centers in [Common factors, Projection §2](../common-factors/projection.md#2-the-choice-at-a-prime) preserves all three hits. Success is invariant under the simultaneous translations in [the change of variables (5)](../common-factors/projection.md#3-exact-change-of-variables) and persists on enlarging the selected list to the full one. Applying that identity and summing gives

```math
\sum_{Q\in\mathcal P_B}\frac1Q
\mathcal M_{T/Q}1_{\mathrm{success}}\gg B.
```

The same sum with $`R_{T/Q}^{1/10}`$ instead of the indicator is $`O(B)`$ by [the averaged window estimate (5)](../common-factors/windows.md#2-averaging-over-the-later-primes). We may thus retain $`R_{T/Q}\le K`$ for some sufficiently large fixed $`K`$. Since $`\sum_{Q\in\mathcal P_B}1/Q=B+o(1)`$, one prime gives mass bounded below in this integral. Bounding the number of pairs on the retained event by $`K^2`$ proves the assertion.
