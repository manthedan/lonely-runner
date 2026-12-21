# Deleting speeds by local divisibility frequencies

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

At the top speed scale we can remove a part whose divisibility frequencies avoid zero, one and reciprocals of prime powers. The sampling law and decorrelation hypotheses apply only on that part. The rest of the list can have arbitrary divisibility patterns, including frequency zero. We prove a formula for the change of miss probability, with shared centers allowed. There is no height bound.

## 1. A local deletion theorem

Let $`V=V_N`$ be a list of at most $`N`$ distinct positive integers, $`N\to\infty`$. At uniform time $`t`$ modulo one write

```math
p_N(W)=\Pr(\|vt\|>1/N\text{ for all }v\in W),
  \qquad W\subseteq V.
```

At each rational center $`n/v`$ in $`W`$ elect the least speed in $`W`$ giving that center. Let $`m_N(W)`$ be the sum of lengths of its elected intervals, of length $`2/(Nv)`$ at speed $`v`$ and counted modulo one. Use $`p_N^{\mathrm{old}}(W)`$ for the miss probability using only the intervals of $`W`$ elected on the full list $`V`$. Write $`\alpha_v`$ for the fraction of numerators modulo $`v`$ at which $`v`$ is elected on $`V`$.

Fix $`H\subseteq V`$, put $`L=V\setminus H`$, and assume the [top scale condition](../poisson-deletion/README.md#1-statement) at some $`B=B_N>0`$,

```math
\lim_{K\to\infty}\limsup_{N\to\infty}
  \frac{|V\cap(KB,\infty)|+|H\cap(0,B/K)|}{N}=0. \tag{1}
```

Use the closed set

```math
E=\{0,1\}\cup\{1/q:q\text{ a prime power},\ q\ge2\}.
```

Take for each $`N`$ a probability law on finitely many positive integers $`D`$, and set

```math
d(S)=\Pr(D\mid v\text{ for every }v\in S),\qquad
a_v=d(\{v\}),\qquad w(D)=\sum_{p\mid D,\ p\text{ prime}}1/p.
```

Our hypotheses on $`H`$ are

```math
\begin{aligned}
  &\sup_{D\text{ in the support}} w(D)=o(1),\\
  &\sum_{v,w\in H}\alpha_v\alpha_w
    |d(\{v,w\})-a_va_w|=o(N^2),\\
  &\lim_{\delta\downarrow0}\limsup_N
    \frac1N\sum_{v\in H:\operatorname{dist}(a_v,E)<\delta}\alpha_v=0.
\end{aligned} \tag{2}
```

For simpler sufficient conditions replace every $`\alpha_v`$ in (2) by one.

**Theorem.** Under (1) and (2),

```math
\begin{aligned}
  p_N(V)&=p_N(L)\exp\!\big(-[m_N(V)-m_N(L)]\big)+o(1),\\
  p_N^{\mathrm{old}}(L)&\le e^2 p_N(V)+o(1).
\end{aligned} \tag{3}
```

More generally, for each $`\epsilon>0`$ one may omit a subset $`U\subseteq H`$ with $`\sum_{v\in U}\alpha_v\le\epsilon N`$ and partition the remainder into a fixed finite number of pieces depending on $`\epsilon`$. It suffices that each piece satisfies (2) with its own law and the original $`\alpha_v`$, or instead satisfies the [denominator condition (2)](../poisson-deletion/README.md#1-statement) with its own integer $`G`$. No compatibility is needed between the pieces.

In particular, if $`p_N(V)\to0`$ then the original winners from $`L`$ still almost cover. The exponential factor in (3) uses the **gain** in total elected length, which can be smaller than $`m_N(H)`$.

## 2. A restriction on a minimal almost cover

Recall that an almost cover is [minimal](../divisor-profiles/packing.md#3-minimal-sublists-and-a-common-prime) if every almost-covering sublist on any subsequence discards only $`o(N)`$ labels. Take such a list and $`H`$ satisfying (1). On $`H`$ take any countable collection of sequences of laws satisfying the first two conditions of (2). For each label record the frequencies $`a_{v,i}`$ of these laws.

In every weak limit of the measures

```math
\frac1N\sum_{v\in H}\delta_{(a_{v,i})_i}
```

almost every vector has all entries in $`E`$. Moreover all entries strictly between zero and one are powers of the reciprocal of **one prime**, which may depend on the vector.

Indeed for a single law any positive limiting mass away from $`E`$ would give a sublist of positive normalized size on a subsequence at distance bounded below from $`E`$. It inherits (1) and satisfies (2), contradicting minimality by (3). For two laws take the lcm of independent draws. The joint containment probabilities multiply, the roughness cost $`w`$ is subadditive under lcm, and the absolute error in the second condition of (2) is at most the sum of the two errors, pointwise before weighting. Thus products of corresponding coordinates must also belong to $`E`$. Countably many applications give the assertion.

This local restriction does not require the frequency-zero mass elsewhere in the list to be small. The [global profile theorem](../divisor-profiles/README.md#2-the-profile-theorem) gives stronger restrictions in some cases with small frequency-zero mass. We have not excluded reciprocal prime powers on a general local part.

## 3. Proof and checks

* [Fixed periods](periods.md) adds primitive numerator residues to the [Poisson limit from divisibility frequencies](../panel-poisson/README.md). This lets one observe every label at the times of a chosen sublist.
* [All roots at a given time](bands.md) proves separation in one valuation band and combines the bands. Its distinct-time estimate for a common finite-prime coordinate needs no reduced pair height assumption.
* Run the [finite checks](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

The checks illustrate the marking, the exact arithmetic of the distinct-time bound and the deletion comparison. The limit arguments are separate.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
