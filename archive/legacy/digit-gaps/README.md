# Conditional amplification on gaps and predictions of numerator digits

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Let $`V=A\sqcup B`$ be at most $`N`$ distinct positive integer speeds with $`N\to\infty`$. Use uniform time on $`\mathbb T=\mathbb R/\mathbb Z`$ and put

```math
p_N(C)=\Pr(\|vt\|>1/N\text{ for every }v\in C).
```

Here $`\|x\|`$ denotes distance to the nearest integer. Suppose

```math
p_N(A)\ge\gamma>0,\qquad p_N(V)\to0.
```

The goal is to measure how well a sublist of $`B`$ hits gaps left by the other labels, with a test using only a gap indicator and individual incidences. We give an obstruction to failure of [single-grid concentration](../many-grids/README.md#2-a-criterion-in-measure). We do not know whether the obstruction is possible.

## 1. Amplification on a common set of times

Elect the least speed at each rational center $`m/v`$ in the original list $`V`$. Count a hit from a speed $`v`$ only at a center it wins. Write $`\chi_v`$ for this elected indicator at radius $`1/N`$, and $`\omega_v`$ for its winning fraction among the numerators modulo $`v`$. Thus $`\Pr(\chi_v=1)=2\omega_v/N`$.

For $`S\subseteq B`$ consider the event $`g_S=1`$ that $`A`$ misses and no elected hit occurs in $`B\setminus S`$. Use ordinary misses for $`A`$ and keep the original election throughout. Write $`X_T=\sum_{v\in T}\chi_v`$, $`f(S)=\Pr(g_S=1)`$.

**Theorem 1.** For any fixed $`a>1`$ there is a deterministic $`S`$ with $`f(S)\ge\gamma e^{-2a}`$ and $`|S|\gg N`$, such that simultaneously

```math
\Pr(X_T=0\mid g_S=1)\le e^{-2a|T|/N}\quad(T\subseteq S),
  \qquad
\Pr(\chi_v=1\mid g_S=1)\ge \frac{2}{N}(a-o(1))\quad(v\in S).
```

The same conclusion holds using $`\sum_{v\in T}\omega_v`$ and $`2\omega_v/N`$ in place of $`|T|`$ and $`2/N`$ respectively, with a possibly different $`S`$.

There is an inverse-size refinement. Fix $`0<\varepsilon\le1`$. On a subsequence, for arbitrarily large **fixed** $`a`$, the two displayed inequalities hold with

```math
\frac{\varepsilon}{16a}\le\frac{|S|}{N}\le\frac1a,
  \qquad f(S)\gg_{\varepsilon,\gamma} a^{-\lceil4/\gamma\rceil}.
```

On the conditional time circle $`g_S=1`$ we can assign one active elected speed in $`S`$ to each time except for at most an $`\varepsilon`$ fraction of times, with exactly equal assigned measures for all these speeds.

The [proof](erasing.md) maximizes $`f(S)`$ with an exponential penalty, with an extra denominator for the assignment. No pair conditions or assumptions on the heights are required.

## 2. A word hidden in the numerator

Assume further that $`H(v,w)=\max(v,w)/\gcd(v,w)`$ satisfies

```math
\#\{(v,w)\in B^2:H(v,w)\le RN\}=o(N^2)
  \qquad(R>0\text{ fixed}).
```

**Theorem 2.** For the cardinality choice in Theorem 1 and some prime $`p`$ in a fixed two-element set, a positive fraction of the full $`N`$ labels belong to $`S`$ and have the following property. The prime may be selected for each $`N`$.

Write $`v=p^e u`$ with $`p\nmid u`$. We have $`u\ge\sqrt v`$ and $`v>N^{1/2}`$. Take $`m=\ell u+n`$ uniform among the elected numerators modulo $`v`$ with $`0\le m<v`$, $`0\le n<u`$. Independently take $`z`$ uniform on $`[-1,1]`$. The secret is

```math
a_K=-n/u\bmod p^K,\qquad K=\lfloor\log_p u\rfloor.
```

The only observation is a table of bits

```math
Y_k(i)=g_S\left(\frac{1}{p^e}
  \left(\ell+\frac{n/u+i}{p^k}\right)+\frac{z}{Nv}\right),
  \qquad 1\le k\le K,\quad 0\le i<p^k.
```

The times are withheld. For each digit given the true prefix, the true continuation has uniformly positive expected score excess over a uniform digit, using just the corresponding bits as scores. The mutual information between $`a_K`$ and this table is $`\gg\log v`$, both unconditionally and conditionally on $`\ell,z`$. The same information order holds with a record of only $`K`$ bits if the encoder can use the preceding secret digits when sampling each bit.

This is an experiment with locations depending on the hidden numerator. There is no assertion of causal prediction in physical time. In fact a single discrepancy with one prime average drives all $`K`$ digit scores.

* [The prime comparison](prime.md) removes the numerator restrictions involving $`p`$ at small cost, then uses the marked pair law on the enlarged intervals. It allows arbitrary valuations.
* [The word experiment](digits.md) uses a permutation of the numerators after the modification, followed by a relative entropy calculation.

## 3. Scope and limitation

Single-grid concentration asks whether for each $`H_N\to\infty`$ a list with $`p_N(V)\to0`$ has a sublist $`V\cap g[1,NH_N]`$ still almost covering, for some integer $`g=g_N\ge1`$. We use intervals of integer labels inside the brackets.

[Application to a sparse remainder](scope.md) shows that failure implies the two theorems apply with $`A`$ containing the labels with many low-height neighbors. In fact one can also require $`E(B)=o(N^3)`$ for additive energy, few representations of each $`v\in B`$ in $`x+y=z+v`$ even with $`x,y,z\in V`$, and many intermediate-height neighbors for each such $`v`$. After minimizing the covering list, any positive-density part of this remainder can play the role of $`B`$ by moving the other labels into $`A`$.

[A translated progression example](example.md) has a positive centered score and the word prediction property even with a substantial probability that the whole list misses. Its pairs outside the low-height neighborhoods have high reduced height. Its additive energy is large. This shows a limitation of using a fixed positive digit score alone.

## 4. Checks

Run the following exact finite diagnostics with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check_penalties.py
python3 -IB check_digits.py
~~~

The [penalty test](check_penalties.py) exhausts nonempty binary laws on three labels with equal weights on the included patterns. It checks both penalties, constrained sizes, product inequalities and fractional assignments with rational parameters. The [digit test](check_digits.py) checks the projection, modified numerator masks, lift permutations, shift averaging and one-bit sums. The asymptotic proofs are separate.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
