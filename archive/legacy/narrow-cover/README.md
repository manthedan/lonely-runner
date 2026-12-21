# Narrow intervals around rational multiples of one speed

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

An almost cover cannot be concentrated within relative distance $`O(1/N)`$ of bounded rational multiples of a common speed. We allow all additive energies and unrestricted heights. We also allow a separate family of short translated progressions, in which case almost coverage must already occur on a single grid among those additional labels.

## 1. Results

Let $`V=V_N`$ consist of at most $`N`$ distinct positive integers. Put

```math
p_N(V)=\Pr_t(\|vt\|>1/N\text{ for every }v\in V)
```

with uniform time modulo one and distance to the nearest integer. An almost cover has $`p_N(V)\to0`$. For $`M>0`$ and integer $`C\ge1`$ put

```math
\mathcal B_C(M)=\left\{v\in\mathbb Z_{>0}:
|v/M-a/b|\le C/N\text{ for some }1\le a,b\le C\right\},
```

where $`a,b`$ are integers. We refer to each of the intervals in this union as a band.

**Theorem 1.** For each fixed $`C`$ there are $`c>0,N_0`$ such that whenever $`N\ge N_0`$,

```math
V\subset \mathcal B_C(M)\text{ for some }M>0
  \quad\Longrightarrow\quad p_N(V)\ge c.
```

For example this applies to all $`V\subset[M,M+CM/N]`$. Even with up to $`cN/4`$ additional speeds, respecting the total size bound, the miss probability is at least $`c/2`$ by the union bound.

Write $`[L]=\{1,\ldots,\lfloor L\rfloor\}`$. A grid is $`g[L]`$ with $`g`$ a positive integer. A translated progression is $`h+g[L]`$ for any integer $`h`$.

**Theorem 2.** Suppose $`V=U\sqcup B`$ almost covers. Assume there exists a sequence $`M=M_N>0`$ such that for every $`\epsilon>0`$ there is a fixed integer $`C`$ with both properties below for all large $`N`$.

* All but $`\epsilon N`$ labels in $`B`$ lie in $`\mathcal B_C(M)`$.
* All but $`\epsilon N`$ labels in $`U`$ lie in at most $`C`$ translated progressions of length $`CN`$.

Then for every prescribed sequence $`H_N\to\infty`$,

```math
\min_{g\ge1}p_N(U\cap g[N H_N])\to0. \tag{1}
```

For each fixed $`C`$ and each grid $`g[LN]`$, each band contains only $`O_C(1+L)`$ labels on the grid. Indeed a nonempty intersection forces $`M/g\le 2C L N`$ eventually, and the band has length $`2CM/N`$. Consequently $`B`$ meets every $`g[LN]`$ in $`o_L(N)`$ labels for fixed $`L`$. Once (1) is known with $`V`$ in place of $`U`$, choose a sufficiently slowly growing $`H'_N\le H_N`$ with $`\sup_g|B\cap g[N H'_N]|=o(N)`$ and drop these labels at cost $`o(1)`$. Taking $`U`$ empty proves Theorem 1 from Theorem 2 by contradiction.

## 2. Argument

The proof uses the [narrow interval theorem](../narrow-spread/README.md). Its geometric argument gives a raw third moment bound for three different bands when **just one** of the positions has additive energy $`o(N^3)`$. We need an exact mixed moment as well, since a single rational center can now support hits from several bands.

* [Three bands](bands.md) proves the extension and describes the possible common centers.
* [Mixed moments](mixed.md) gives equality at a structural selection by comparing it and its complement in a full box. A translation and reflection argument recovers arbitrary interval tests from centered ones.
* [Covering](cover.md) treats the elections, exhaustion of the lists and the shortened interval criterion. We record explicitly which moments of the limiting law are used.

## 3. Checks

Run the finite checks with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

The replay illustrates the divisibilities, rational center comparison, signed tests and the argument for translations. The proof does not rely on the finite examples.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
