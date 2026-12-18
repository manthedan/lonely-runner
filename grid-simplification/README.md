# Structured selections on a bounded grid

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../README.md)

For a single homogeneous grid of bounded normalized height, we can simplify the speed selection while preserving almost coverage and using no extra speeds. We also bound the degree needed in the approximations by a function of the height alone. This supplies a case left with a fixed tolerance in [Conditioning on the outside hits](../dilation-events/README.md#2-simplifying-an-almost-cover). The argument here uses ordinary Farey intervals and a Gowers inverse theorem.

## 1. The bounded grid

Take fixed $`C\ge1`$ and any positive integer steps $`g_N`$. Use sets $`H=H_N\subseteq[1,CN]\cap\mathbb Z`$ and speeds $`g_N H`$. The uncovered probability for uniform time modulo one is

```math
p_N(H)=\Pr_t(\|v t\|>1/N\text{ for all }v\in H),
```

since multiplying time by $`g_N`$ preserves its law. Call the lists almost covering if $`p_N(H)\to0`$.

Put

```math
T=\lfloor 2C\rfloor,\qquad
p=\min\{q:q\text{ is prime and }q\ge 2C\}.
```

Say that a selection is **structured of degree at most $`s`$** if, with mass $`1/N`$ per grid index, its indicator is approximable in $`L^2`$ to each fixed accuracy for all sufficiently large $`N`$ by [polynomial nilsequences](../nil/inputs.md#1-one-integer-variable) of degree at most $`s`$ and fixed complexity. Complexity may depend on the accuracy, $`C`$ and the sequence. The polynomial coefficients may vary arbitrarily.

**Theorem 1.** If $`H`$ almost covers, then on a further subsequence of any subsequence there are $`H'\subseteq[1,CN]\cap\mathbb Z`$ with

```math
|H'|\le |H|,\qquad p_N(H')\to0
```

whose selection is structured of degree at most $`p-1`$. The replacements may change which speeds are used. If the original list has $`o(N)`$ additional speeds outside the grid one can simply discard those speeds first.

The first step is [a uniform bound on multiples](short.md). In testing coverage we can keep only hits at integer pairs $`(v,n)`$ with $`\gcd(v,n)\le T`$. Indeed the resulting miss probability is $`O_{C,\epsilon}(p_N(H)^{1-\epsilon})`$ for every $`0<\epsilon<1`$. We next [test one pattern per line](cells.md) and then [select patterns on the grid](select.md). Two directions of candidate hits in the same cell have absolute determinant less than $`2C`$ off null boundaries. Reducing modulo $`p`$ thus bounds the number of directions by $`p+1`$, giving the degree bound.

## 2. The patterns in a minimal cover

For every $`u\in[1,CN]\cap\mathbb Z`$ with no prime factor at most $`T`$, use

```math
I(u)=\{m\ge1: m u\le CN,\ \text{every prime factor of }m
\text{ is at most }T\},
  \qquad
\omega(u)=\{m\in I(u):m u\in H\}.
```

These groups partition the grid. With mass $`1/N`$ per root $`u`$, take a joint limit of the patterns and their structured conditional probabilities as in [the root construction](cells.md#1-smooth-multiples). This uses degree at most $`p-1`$. The **support** at a root means the patterns of positive conditional probability given the structured variables on that class $`I`$.

**Theorem 2.** Suppose that on every subsequence no deletion of $`\gg N`$ labels preserves almost coverage. Then almost surely the support is an antichain, with no proper inclusion between its members. If even replacement within the grid cannot save $`\gg N`$ labels while preserving almost coverage on any subsequence, then all its members have the same size.

In the first case the indicator of $`\omega(u)\ne\varnothing`$ is structured of degree at most $`p-1`$ on each fixed root class along the extraction. In the second case the same holds for $`|\omega(u)|`$. Use zero off the indicated class in either assertion. The [proof](select.md#2-minimal-lists) only needs modifications within a single such class.

Unlike [the general antichain theorem](../ray-antichain/README.md#3-a-homogeneous-grid), this uses no pattern coordinates outside the finite group when comparing alternatives. Here one assumes the entire grid selection almost covers on its own.

## 3. Finite checks

Run [the rational checks](check_farey.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_farey.py
```

For every integer pair $`3\le N\le M\le13`$ take $`C=M/N`$. The script uses exact endpoints to test the omitted-multiplicity and bad-denominator bounds on all 163,848 selections in these examples. It also checks 2,244 Farey intervals, including the column coordinates and reduction of primitive directions modulo $`p`$. The limiting results use the proofs above.
