# Positive sums after deleting speeds from an almost cover

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Suppose the bad intervals at radius $`1/N`$ almost cover the time circle. For a positive proportion of the speeds $`v`$, delete $`v`$ and any bounded number of other speeds. Nonnegative sums of the remaining speeds still contain an arithmetic progression with step **exactly** $`v`$ and at least $`N+1`$ terms. Each term uses $`O(N)`$ summands from $`O(\log N)`$ distinct speeds. The choice of speeds may vary from term to term.

## 1. Results

For a set $`V`$ of at most $`N`$ distinct positive integers, take $`t`$ uniform on $`\mathbb T=\mathbb R/\mathbb Z`$. Write $`\|\cdot\|`$ for distance to the nearest integer and

```math
\begin{aligned}
  E_v&=\{t:\|vt\|<1/N\},&
  P_v&=E_v\setminus\bigcup_{w\ne v}E_w,&
  p_v&=|P_v|,\\
  \epsilon&=\left|\mathbb T\setminus\bigcup_{v\in V}E_v\right|,&
  \eta&=\sum_{v\in V}p_v,&
  D&=\sum_{v\in V} v.
\end{aligned}
```

Thus $`p_v`$ is the measure of times hit only by $`v`$ using all intervals before any merging. We call these times private. An almost cover has $`\epsilon\to0`$ as $`N\to\infty`$. We impose no upper bound on the speeds.

**Theorem 1.** There exist absolute $`c,\epsilon_0>0`$ and $`N_0`$ such that $`N\ge N_0`$ and $`\epsilon\le\epsilon_0`$ imply $`\eta\ge c`$.

**Theorem 2.** Fix $`\beta>0`$ and a positive integer $`r`$. There exist $`C,\epsilon_0>0`$ and $`N_0`$ such that for $`N\ge N_0`$ and $`\epsilon\le\epsilon_0`$ the following holds. Outside a set $`W\subseteq V`$ with $`\sum_{v\in W}p_v\le\beta`$, each $`v`$ has this property for **every** set $`R\subseteq V`$ with $`v\in R`$, $`|R|\le r`$. There is an integer $`a\ge0`$ such that

```math
\{a+jv:0\le j\le N\}
\subseteq\left\{\sum_{w\in V\setminus R}m_w w:
m_w\in\mathbb Z_{\ge0},\quad
\sum_w m_w\le CN,\quad
\#\{w:m_w>0\}\le C\log N\right\}\cap[0,CD].
```

The starting value $`a`$ may depend on both $`v`$ and $`R`$. In fact one can also impose $`\prod_w(1+m_w)\le N^C`$ separately for each term.

Taking $`\beta=c/2`$, the two theorems give at least $`cN/4`$ choices of $`v`$ as $`p_v\le2/N`$. The same representation bounds up to constant factors allow any fixed multiple of $`N`$ for the length by adding copies of a progression. The starting value can be positive. The Lonely Runner Conjecture remains open.

## 2. Proofs and auxiliary result

[Private mass](mass.md) proves Theorem 1. If almost every time had exactly two hits, dense progressions of multiples would be impossible because they force triple overlaps. In their absence we use the [speed-scale theorem](../scale-mass/README.md) and a count of unmatched departures.

For Theorem 2 we first obtain the bound $`C\sqrt N`$ in place of $`C\log N`$, without any height reduction. The [concentration lemma](factors.md) associates a trigonometric polynomial to a group of deleted speeds. Its squared norm is concentrated on times hit by that group, and its frequencies are concentrated on short sums of the remaining speeds. The [step argument](steps.md) first finds a progression with step a bounded multiple of $`v`$. A translation using a prime power shows how to recover step $`v`$ itself.

To deduce the logarithmic bound, suppose a sequence of almost covers fails Theorem 2 for fixed $`r,\beta`$ at constants tending to infinity. By the [fixed height theorem](../fixed-height/README.md) some sublists $`U\subset V`$ still almost cover with $`\max U/\gcd U\le N^A`$ for an absolute $`A`$. The original private sets of all omitted labels lie in the miss set of $`U`$, so their total mass is $`o(1)`$. The private sets of the remaining labels can only grow under restriction. Apply the result just proved to $`U`$ with $`\beta/2`$ and to deletions $`R\cap U`$. The height of a progression term is bounded by $`C\sum_{w\in U}w\le CD`$.

Fix an order on $`U`$. For each term take a representation using the fewest summands from $`U\setminus R`$, breaking ties by the lexicographically smallest vector of multiplicities. All subvectors $`0\le n_w\le m_w`$ have distinct sums. Indeed a coincidence would let us replace a subvector by another with fewer summands or, at equal length, by a lexicographically smaller one. The full multiplicity vector would improve in the same order. Each subvector sum is a multiple of $`\gcd U`$ and at most the represented term. Thus for support size $`k`$,

```math
2^k\le\prod_w(1+m_w)
  \le1+C\sum_{w\in U}w/\gcd U\le1+C N^{A+1}.
```

This gives $`k=O(\log N)`$ and the product bound upon increasing the constant, contradicting the assumed failures. It proves Theorem 2.

**Arithmetic digit test.** A related [prime-power translation argument](digits.md) gives a prediction statement. At a uniformly chosen private hit of speed $`v`$, hide its position among $`q`$ prescribed translates, with $`2\le q\le N/2`$. The pattern of hits of all speeds other than $`v`$ gives a list of residues containing the true arithmetic digit. An independent uniform residue lands in the list with probability at most

```math
\frac1q+\frac{\min\{N\epsilon,\sqrt{6\epsilon}(\sigma(q)-1)\}}{q\eta},
  \qquad \sigma(q)=\sum_{r\mid q}r.
```

This tends to zero for growing prime powers along almost covers by Theorem 1. The test works at arbitrary valuations of the speeds.

## 3. Verification

Use Python 3.10 or later and the standard library.

```sh
python3 -IB check_progressions.py
python3 -IB check_digits.py
```

The [progression checks](check_progressions.py) cover 8,997 frequency rows, 169,653 finite group inequalities, 16,237 interval constructions, 241,832 translated centers, 2,352 pair overlaps and 17,081 combinations of shifts. The [digit checks](check_digits.py) cover six digit tests with 102,804 lifted preimage intervals and 106,824 time cells, including both bounds for extra acceptances. The limiting arguments require separate mathematical review.
