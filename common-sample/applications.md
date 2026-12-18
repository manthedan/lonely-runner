# A common small sample after deletions from an almost cover

[Main results and proof index](README.md)

Use the notation and assumptions of [Returns at arbitrary height](../return-orders/README.md), either setting, and fix $`0<\epsilon<.009`$. Let $`b,m_0,B,G`$ be as there. For every fixed $`\eta>0`$ there are constants $`D,C`$ giving

```math
q=G/\gcd(G,D),\qquad W=\{v\in V:q\mid v,\ v\le DB\},
  \qquad p_N(W)<\eta,\qquad |W|\ge m_0.
```

Here $`p_N(W)`$ is the uncovered fraction with radius $`1/N`$.

**Theorem.** For every $`U\subseteq W`$ with $`|W\setminus U|\le (b-\epsilon)N`$, there are $`S\subseteq U`$ and positive integral caps $`H_s`$ such that

```math
|S|\le C\sqrt{\log N},\qquad \sum_{s\in S}H_s\le CN,\qquad
\mathcal B_N(U)\subseteq\left\{\sum_{s\in S}c_s s:
c_s\in\mathbb Z,\ |c_s|\le H_s\right\}. \tag{1}
```

See [the sampling lemma](sample.md) for the signed ball, which includes $`jv`$ for all $`v\in U`$ and $`|j|\le N`$.

## 1. Initial sample

Use §1 of the [return sampling argument](../return-orders/sampling.md), taking $`D,c_0,\delta`$ there. We may also demand $`p_N(W)<\eta`$ since its proof works by contradiction along $`D=i!`$ and proves $`p_N(W)\to0`$ on that diagonal. Choose $`v_1=\max U\ge c_0 B`$ by the number of large speeds in that result. Divide all labels by $`q`$ and take $`M=v_1/q\le D^2 N^{C_0}`$ by its polynomial bound. In the notation of its §2 we may take the cyclic group modulo $`m_1=M`$.

Run its §3 with no angle restrictions. Start with $`S_*=\varnothing`$. At each $`t_j=2^{-j}\log N`$ down to the last $`t_j\ge\sqrt{\log N}`$, use $`a=1/(2N\exp(t_j))`$ and $`Q=\lfloor\exp(\delta\sqrt{t_j})\rfloor`$. Whenever

```math
|P_{S_*}(a)|>(1+2Q)^d Q^{7/\epsilon},
```

there are more than $`(b-\epsilon/2)N`$ effective choices in $`W`$. Here the tests on each label use its quotient by $`q`$ and $`d`$ is fixed as in the cited proof. Choose one in $`U`$ and add it to $`S_*`$. The cardinality drops by a factor at least $`(Q+1)/5^d`$. The logarithm at the start of the stage is $`O(t_j)`$ by the polynomial bound at the first stage, then by the stopping thresholds and maximum-norm packing (8) of the same paper. Hence only $`O(\sqrt{t_j})`$ tests are added, with $`O(\sqrt{\log N})`$ total. At the end, $`a\ge \exp(-2\sqrt{\log N})/(2N)`$ and the final cardinality has logarithm $`O(\sqrt{\log N})`$. Using its (8) one last time proves (2) of [the sampling lemma](sample.md) with $`J=\lceil\sqrt{\log N}\rceil`$. That lemma now gives (1) after restoring $`q`$.

## 2. Deletions without losing the target speeds

Let $`P_v`$ consist of times when the only hit in $`V`$ is by $`v`$, and set $`p_v=|P_v|`$. Given any $`\alpha>0`$, there is $`c>0`$ such that we can retain some $`T\subseteq V`$ with $`\sum_{v\in V\setminus T}p_v\le\alpha`$ and find at least

```math
r=\lfloor cN/\sqrt{\log N}\rfloor
```

pairwise disjoint samples $`S_i\subseteq V\setminus T`$, each with its own fixed caps as in (1), each representing the whole ball $`\mathcal B_N(T)`$. Thus after arbitrary deletion of fewer than $`r`$ labels, including any desired target labels in $`T`$, one of these samples still works simultaneously for every target. There is a single translate depending on the chosen sample for which all the representations are nonnegative and the doubled caps suffice. The translate can be taken at most $`C'\sum_{v\in V}v`$ by the uniform bound $`s\le DB`$ in the samples and $`\sum_{v\in V}v\gg NB`$, the latter by the count of speeds at least $`c_0 B`$. Also $`|T|\ge m_0-\alpha N/4`$ with the same construction. By the private-mass theorem of [Positive sums](../essential/mass.md), when $`\alpha`$ is sufficiently small the surviving private mass is bounded below absolutely.

Indeed take $`\eta=\alpha/2`$. Starting with $`U=W`$, choose a sample using (1), remove it, and repeat $`r`$ times. At every stage we have deleted at most $`Cr\sqrt{\log N}`$ labels, at most $`\min(b-\epsilon,\alpha/4)N`$ for small enough fixed $`c>0`$. The final remainder is $`T`$. Every speed deleted along the way has $`p_v\le2/N`$, and all private sets omitted from $`W`$ lie in its uncovered set. This proves the assertion.

The same disjoint-sample conclusion with $`O(\log N)`$ support and $`r=\lfloor cN/\log N\rfloor`$ also follows directly for arbitrary polynomial-height lists of size at least $`\sigma N`$ for fixed $`\sigma>0`$ (taking $`c`$ small in terms of $`\sigma`$ too) and $`T`$ obtained by deleting at most $`\alpha N/4`$ labels. Apply [the sampling lemma](sample.md) after each deletion. In this case no almost coverage is needed. The bound on the translate is then $`O(N\max V)`$.
