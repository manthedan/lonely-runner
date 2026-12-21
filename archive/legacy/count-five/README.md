# Stability through 7N/3 from a count of multiples of five

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

One unconditional count of speeds divisible by five suffices for a stability test at this height. In particular no distributional hypothesis is needed within any residue class. A second criterion uses the counts at five and seven together.

## 1. Statements

Let $`N`$ include a stationary observer. For a set $`V`$ of at most $`N`$ distinct positive integer speeds use

```math
p_N(V)=\Pr_t(\|vt\|>1/N\ \text{for every }v\in V),
  \qquad m_j=|V\cap j\mathbb Z|,
```

where $`t`$ is uniform on the circle and $`\|\cdot\|`$ denotes distance to an integer. Put

```math
\begin{aligned}
  W_N&=V\setminus\{v>2N:\gcd(v,6)=1\},\\
  G_N&=N-|W_N|,\qquad
    A_N=|\{v\in V:v>2N,\ \gcd(v,210)=1\}|.
\end{aligned}
```

**Theorem.** Assume $`p_N(V)\to0`$ and all but $`o(N)`$ speeds are at most $`7N/3`$. Then

```math
\begin{aligned}
  A_N&\ge \tfrac{3663}{4375}G_N-o(N),\\
  |W_N\cap5\mathbb Z|&\le N/5-\tfrac{881}{2625}G_N+o(N),\\
  m_5&\le N/5-\tfrac{2269}{13125}G_N+o(N),\\
  m_5+m_7&\le \tfrac{12}{35}N-\tfrac{7894}{13125}G_N+o(N).
\end{aligned} \tag{1}
```

The last count uses both contributions from a multiple of 35.

**Stability.** Under the same assumptions either one of the lower bounds

```math
m_5\ge N/5-G_N/6-o(N),\qquad
m_5+m_7\ge \tfrac{12}{35}N-\tfrac35G_N-o(N)
\tag{2}
```

suffices for

```math
\min_{g=1,2}\big|V\mathbin\triangle g\{1,\ldots,N-1\}\big|=o(N).
```

In particular $`m_5\ge (1/5-o(1))N`$ suffices. By the [sharp estimate on the template distance](../template-stability/README.md), the symmetric difference is then at most $`2\log^*N+O(1+N\sqrt{p_N(V)})`$.

**Clearance.** There are $`\epsilon>0`$ and $`N_0`$ such that for $`N\ge N_0`$ and $`|V|=N-1`$, if at most $`\epsilon N`$ speeds exceed $`7N/3`$ and either inequality of (2) holds with error $`-\epsilon N`$, there is a time with $`\|vt\|\ge1/N`$ for every $`v`$. The unrestricted $`7N/3`$ problem remains open in this work.

## 2. Proof

We use the [counts on the two sides of twice the number of runners](../bounded-height/below-two/README.md). The [comparison](comparison.md) tracks the mean missing width below two. A product estimate for two truncated widths gives a quadratic lower bound on the change in conditional price. Above two a cap on the possible loss from reflection improves the coefficient of that same change. Together they force the counts even if the selection depends arbitrarily on all digits of every prime.

To pass from (1) to (2), either lower bound forces $`G_N=o(N)`$ by strict comparison of the rational coefficients. Hence the list has $`N-o(N)`$ speeds and only $`o(N)`$ speeds above $`2N`$ prime to six. Adjust the size to $`N-1`$ with $`o(N)`$ changes, each costing at most $`2/N`$ in missed measure, and use [the consequence of branching](../bounded-height/below-two/README.md#2-why-small-upper-mass-gives-stability). Restoring the changes preserves stability. The bound on distance applies to the original lists.

If the clearance assertion failed we could take a sequence with $`N\to\infty`$, $`\epsilon\to0`$ and no such time. These lists have $`p_N=0`$, so (2) gives stability. The [replacement theorem](../bounded-height/replacement.md) now gives the required time, a contradiction.

## 3. Checks

Run the [rational comparisons](check_counts.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_counts.py
```

This checks the polynomial identity, strict bounds and final linear comparisons. The transfer from the earlier results and the analytic estimates are written proofs.

OpenAI Codex and collaborating AI agents developed the argument and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
