# Rational speeds and retained mass

[Main results and proof index](README.md)

## 1. Simultaneous finite bounds

Use the [original medians](README.md), with $`G=\prod_p p^{m_p}`$, and put

```math
b_v=\frac{G}{\gcd(G,v)},\qquad
\Lambda(G)=1+\sum_{p\mid G}\frac{\log p}{p}.
```

A speed relative to $`G`$ is a rational $`v/G`$ in lowest terms with denominator $`b_v`$. Thus $`e_p(v)=\nu_p(b_v)`$ in [the weights proposition](weights.md).

**Theorem 3.** For every $`\eta>0`$ there are constants $`C<\infty`$, $`\gamma>0`$, $`\delta>0`$ and $`N_0`$ such that, for $`N\ge N_0`$ and $`d(V)<\delta`$, one can keep a sublist $`W`$ with $`d(W)<\eta`$ such that

```math
\begin{aligned}
  v&\le CB,\qquad b_v\le\exp(C\Lambda(G)) &&(v\in W),\\
  \sum_{v\in W:\,p\mid b_v}\exp(\gamma\nu_p(b_v))
  &\le CN/p &&(\text{every prime }p).
\end{aligned} \tag{14}
```

We may in addition require $`M(W)>1+\epsilon`$ for some absolute $`\epsilon>0`$. In particular at $`p>CN`$ all labels retained are divisible by $`p^{m_p}`$, without any relaxation.

**Proof.** It suffices to work on a further subsequence of any almost cover. Indeed failure of uniformity would give counterexamples with $`C=N_0=i`$ and $`\delta=\gamma=1/i`$. Increasing $`C`$ and decreasing $`\gamma`$ only relax the required estimates.

Take a [minimal retained sublist](joint.md#2-a-minimal-retained-sublist) $`U`$. It has mass greater than $`1+\epsilon_0`$ eventually for some absolute $`\epsilon_0>0`$, by [Theorem 1](README.md) applied to $`U`$ with its inherited masks. Fix $`0<\eta'<\min(\eta,\epsilon_0)/10`$. Apply [(9)](weights.md) at tolerance $`\eta'`$ to get $`U'`$, $`C_1`$ and $`\gamma`$. Then

```math
\sum_{v\in U'} \log b_v
  =\sum_p(\log p)\sum_{v\in U'}e_p(v)
  \le (C_1/\gamma)N\Lambda(G).
```

Discard at most $`\eta'N`$ labels to impose the first-line denominator bound of (14) by Markov. By [(8)](joint.md#3-the-simultaneous-theorem) we can also impose the real upper bound there at cost at most $`\eta'N`$ labels for large $`N`$. Take $`C`$ large enough to cover all three bounds. The total loss in retained mass and hence in coverage is at most $`6\eta'`$. This proves the theorem with $`\epsilon=\epsilon_0/4`$.

More generally the same proof of (14) works with the alternative thresholds of [Theorem 2](README.md) when their exception masses are at most one, using finitely many nonzero $`m_p`$ at each $`N`$.

## 2. The logarithmic loss

In particular along any almost cover and for every $`R_N\to\infty`$,

```math
d\{v\in V:v\le R_N B,\quad
\log b_v\le R_N\Lambda(G)\}\longrightarrow0. \tag{15}
```

Indeed (14) suffices for each fixed accuracy once $`R_N\ge C`$.

One always has $`\Lambda(G)\ll1+\log\log(3G)`$. For completeness, the binomial coefficient $`\binom{2n}{n}\le4^n`$ is divisible by the product of the primes between $`n`$ and $`2n`$. Summing over dyadic intervals gives $`\sum_{p\le X}\log p/p\ll1+\log X`$. Take $`X=\max(2,\log G)`$, and use $`\sum_{p\mid G,\ p>X}\log p/p\le\log G/X`$. This proves the estimate. For particular $`G`$ the expression $`\Lambda(G)`$ can be smaller.

## 3. Ordinary coverage at bounded denominator

We distinguish the following consequence for ordinary intervals. Write

```math
p_N(W)=\Pr(\|vt\|>1/N\text{ for all }v\in W).
```

Let $`U`$ be any minimal sublist for **retained** almost coverage as in [Joint §2](joint.md#2-a-minimal-retained-sublist). Let $`A\subseteq U`$ be any sublist minimal for **ordinary** almost coverage, using the same minimum-density construction with $`p_N`$ in place of $`d`$. Such a sublist exists on a further subsequence by that argument, since $`p_N(U)\le d(U)\to0`$. We claim

```math
\lim_{D\to\infty}\limsup_N
  \frac1N\#\{v\in A:b_v>D\}=0. \tag{16}
```

At each fixed prime the exponents on $`U`$ have a vanishing tail by [Joint §3](joint.md#3-the-simultaneous-theorem). For any $`K_N\to\infty`$ put $`Q=\prod_{p>K_N} p^{m_p}`$. By [(12)](weights.md#1-the-first-deficient-level) each individual prime power in this product fails on $`o(N)`$ labels of $`A`$, uniformly. The [finite simultaneous divisibility estimate](../digit-avoidance/README.md#1-the-estimate-for-speeds) implies $`p_N\{v\in A:Q\mid v\}\to0`$, so all but $`o(N)`$ labels of $`A`$ are multiples of $`Q`$ by ordinary minimality. Hence in the double limit only a vanishing fraction fail some condition at a prime above $`K`$, by the diagonal criterion used for (3). This proves (16).

An alternative proof of this last ordinary coverage conclusion uses the [simultaneous theorem by winning mass](../projection-cuts/README.md#2-simultaneous-restrictions-by-winning-mass) on $`A`$ with its own election. Indeed each failure mass at $`p>K_N`$ is at most twice its normalized count. In that theorem take an admissible loss parameter supported on primes at most $`K_N`$, so the divisor $`Q`$ is unchanged. The retained and ordinary arguments should be distinguished. In (15) one keeps the actual chosen intervals. In (16) intervals won upon repeating the election are allowed.
