# Simultaneous divisibility restrictions with progression terms

[Main results and proof index](README.md)

## 1. Statement

Use an almost cover $`V`$ and the original winning masses as in [Theorem 1](README.md). For each $`N`$ take any finite family $`\mathcal Q_N`$ of prime powers $`q=p^e`$, $`e\ge1`$. For every member write

```math
E_q=\{v\in V:q\nmid v\}=S_q\sqcup W_q.
```

Require the following hypotheses uniformly in $`q`$.

1. The $`S_q`$ are tight in progressions with the same bounds $`K_\epsilon`$ for every member of the family.
2. We have $`\max_{r\bmod q}|S_q\cap(r+q\mathbb Z)|=o(N)`$.
3. For every fixed $`C>0`$,

```math
\min\left(\sup_g |E_q\cap g[CN]|,\
  \sup_{g,h}|S_q\cap(h+g[CN])|\right)=o_C(N).
```

4. We have

```math
M_V(W_q)+\tfrac12 M_V(S_q)\le1+o(1). \tag{1}
```

**Theorem 2.** Put $`Q=\operatorname{lcm}\mathcal Q_N`$, with empty lcm one. If $`L_N`$ is any sequence of positive integers eventually divisible by each fixed positive integer, then

```math
p_N\big(V\cap (Q/\gcd(Q,L_N))\mathbb Z\big)\to0.
```

If the least prime occurring tends to infinity one may impose $`Q`$ itself, since one can take $`L_N`$ coprime to $`Q`$. The conclusion also allows additional divisibility conditions with the ordinary winning mass of their exceptions at most $`1+\delta`$ as in [Projection cuts, Theorem 2](../projection-cuts/README.md#2-simultaneous-restrictions-by-winning-mass), appending their moduli to the lcm. The size restriction there can be imposed at the same time.

One may replace (1) throughout by the following hypothesis for fixed $`D`$ and $`\epsilon>0`$,

```math
M_V(W_q)+|(S_q)_D|/N\le1-\epsilon, \tag{2}
```

using the smaller-competitor test of [Theorem 1](README.md#1-a-weighted-inequality). The criteria can be mixed among members of the family.

## 2. An individual prime power

Fix any positive integers $`A_N`$ eventually divisible by every fixed positive integer. We claim that the core of multiples of $`q/\gcd(q,A_N)`$ almost covers, uniformly in $`q`$. Otherwise choose a sequence of failing members with the uncovered probability bounded below. Pass to subsequences as needed. In hypotheses 3 and 4 we can use a fixed alternative on the sequence. For hypothesis 3, if neither choice is immediately uniform in $`C`$, take a slowly increasing common $`C_N`$ at which the minimum is still $`o(N)`$, then fix the choice attaining it.

If $`p\to\infty`$, the projection hypothesis on $`W_q`$ at $`G=q`$ follows since its distinct reduced denominators are positive powers of $`p`$ with reciprocal sum at most $`1/(p-1)`$. The event $`F_N`$ of missing all multiples of $`q`$ in $`V`$ is a test on $`Gt`$ and has measure bounded below. On this event, except for the uncovered set of $`V`$, a winner from $`E_q`$ hits. Thus [Theorem 1](README.md) contradicts (1) or (2).

It remains to take a fixed $`p`$. Put $`a=\nu_p(A_N)\to\infty`$. We may assume $`e>a`$ since otherwise the relaxed core is all of $`V`$. Let

```math
\epsilon_N=\max_{r\bmod q}|S_q\cap(r+q\mathbb Z)|/N.
```

Choose integers $`j\to\infty`$ slowly with $`j\le a`$ and $`p^j\epsilon_N\to0`$. Among the last $`j`$ valuations immediately below $`e`$, take disjoint strips of length $`b=\lfloor\sqrt j\rfloor`$. There are $`\lfloor j/b\rfloor`$ such strips, so one contains $`o(N)`$ labels of $`V`$. Write it as $`[f-b,f)`$ and take $`G=p^f`$.

The event of missing the multiples of $`G`$ has probability bounded below since $`f\ge e-a`$. Delete from the nonmultiples of $`G`$ those in the chosen strip and call the rest $`E`$. Restrict $`S_q,W_q`$ to $`E`$. Winning intervals of $`E`$ still cover the event except on a set of measure $`o(1)`$, since the discarded labels have total length $`o(1)`$. The remaining nonmultiples have distinct reduced denominators among the powers $`p^i`$ for $`i\ge b`$, whose reciprocal sum tends to zero. Every residue class modulo $`G`$ contains at most $`p^j\epsilon_N N=o(N)`$ labels from $`S_q`$. All other hypotheses pass to the restricted lists. In (2) this uses that the competitors are still drawn from the original $`V`$. Theorem 1 again gives a contradiction. This proves the claim.

## 3. Taking the lcm

Choose $`A_N`$ eventually divisible by every fixed integer with $`A_N^2\mid L_N`$. For example use the largest factorial whose square divides $`L_N`$. Each relaxed core has more than $`.51N`$ labels eventually, uniformly over the family, by Section 2 and [the common-start measure bound](../uniform-turnover/transfer.md#1-a-common-comparison). Thus the ordinary exceptions to each relaxed condition have winning mass at most $`.98`$. Apply [the simultaneous projection theorem](../projection-cuts/README.md#2-simultaneous-restrictions-by-winning-mass) to these relaxed conditions with loss $`A_N`$, including any additional conditions in the statement. Take the size bound to be the maximum of $`V`$ if none is prescribed.

The lcm of the relaxed prime powers is $`Q/\gcd(Q,A_N)`$. A second loss of $`A_N`$ gives $`Q/\gcd(Q,A_N^2)`$, which is a multiple of $`Q/\gcd(Q,L_N)`$. This divisibility comparison holds prime by prime also with the additional conditions, which suffer only the second loss. Enlarging the sublist preserves almost coverage, proving the result.
