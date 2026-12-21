# Almost covers with at most 57.59 percent of the speed budget

**AI-assisted preprint for independent review, 17 December 2026.** [Repository index](../../../README.md)

For the common-start Lonely Runner problem, consider a list of at most $`N`$ distinct positive integer speeds. If it uses at most $`0.5759N`$ speeds and covers almost every time at radius $`1/N`$, we can keep almost coverage at a normalized height only an arbitrarily slowly growing factor above linear. The individual speeds in the original list can be arbitrarily large.

## 1. A reduction to nearly linear height

For uniform $`t`$ on $`\mathbb R/\mathbb Z`$ write

```math
p_N(V)=\Pr(\|vt\|>1/N\text{ for every }v\in V),\qquad
g[AN]=\{gj:j\in\mathbb Z,\ 1\le j\le AN\}.
```

An almost cover means a sequence with $`N\to\infty`$ and $`p_N(V)\to0`$. We always use the original $`N`$ when taking sublists.

**Theorem 1.** Suppose $`V`$ is an almost cover and $`|V|\le0.5759N`$. For **every** $`W_N\to\infty`$ there are nonempty sublists $`V'\subseteq V`$ for all sufficiently large $`N`$ with

```math
\boxed{\displaystyle p_N(V')\to0,\qquad \frac{\max V'}{\gcd(V')}\le N W_N.}
```

Dividing all retained speeds by their gcd preserves the uncovered measure by invariance of uniform measure under integer multiplication.

In particular, for every $`\epsilon>0`$ there are fixed $`A,\delta>0`$ such that for all large $`N`$ and $`|V|\le0.5759N`$,

```math
p_N(V)<\delta\quad\Longrightarrow\quad
p_N(V\cap g[AN])<\epsilon\quad\text{for some integer }g\ge1.
```

Otherwise take a sequence of counterexamples with $`A=j`$, $`\delta=1/j`$ and increasing $`N`$. Use Theorem 1 with $`W_N=j`$ along this sequence and $`g=\gcd(V')`$. This also shows why the constant $`A`$ here can depend on the desired accuracy.

Equivalently, to prove an asymptotic positive lower bound for $`p_N(V)`$ uniform over $`|V|\le cN`$ with fixed $`c\le0.5759`$, it suffices to prove one for speeds bounded by $`NW_N`$ for **one** prescribed divergent factor. This reduction leaves that lower bound open in general. It gives no new universal separation constant by itself.

## 2. A quantitative concentration theorem

**Theorem 2.** Let $`1/2\le c\le1`$, $`0<b<1`$, $`1<T\le2`$ and $`d>0`$. Write

```math
k=\lfloor b/(2d)\rfloor,\qquad S_d(b)=k(2d)^2+(b-2dk)^2.
```

Suppose

```math
\frac{1-T^{-2}}{2}>
  (2c-b)(1-T^{-1})+
  \frac{b^2\log T+(1-\log T)S_d(b)}2. \tag{1}
```

Then there are $`A,\delta>0`$ depending only on these parameters such that for all sufficiently large $`N`$,

```math
|V|\le cN,\qquad p_N(V)<\delta
  \quad\Longrightarrow\quad
|V\cap g[AN]|>dN\quad\text{for some integer }g\ge1.
```

Here are some choices satisfying (1). All terminating decimals are exact.

| Upper bound $`c`$ | Forced proportion $`d`$ | $`b`$ | $`T`$ |
|---:|---:|---:|---:|
| $`0.53`$ | $`0.17`$ | $`0.555`$ | $`1.607`$ |
| $`0.55`$ | $`0.119`$ | $`0.615`$ | $`1.496`$ |
| $`0.56`$ | $`0.10`$ | $`0.69`$ | $`1.462`$ |
| $`0.57`$ | $`0.083`$ | $`0.73`$ | $`1.416`$ |
| $`0.5759`$ | $`0.076`$ | $`0.687`$ | $`1.383`$ |
| $`0.6`$ | $`0.0495`$ | $`0.745`$ | $`1.3`$ |
| $`0.625`$ | $`0.0307`$ | $`0.77`$ | $`1.227`$ |
| $`2/3`$ | $`0.0117`$ | $`0.855`$ | $`1.134`$ |
| $`0.7`$ | $`0.0038`$ | $`0.915`$ | $`1.074`$ |
| $`0.74`$ | $`0.000135`$ | $`0.985`$ | $`1.014`$ |

**Deduction of Theorem 1.** The fifth row leaves fewer than $`0.4999N`$ speeds outside $`g[AN]`$. In particular at most this many fail divisibility by $`g`$, and at most this many exceed $`B=gAN`$. Apply the [simultaneous divisor and height theorem](../tight-divisor/README.md#1-any-divergent-bound-on-the-loss) to this single divisor, with divergent normalized loss $`W_N/A`$. It produces the stated sublists.

## 3. Proof of Theorem 2

The two parts are [an integration over radii](spans.md) and [a decomposition into progressions](groups.md). Here is how their estimates combine.

Choose $`\tau,\eta,\delta>0`$ small and $`J\ge1`$ large, and take the enlarged $`A`$ from [the packing inequality](groups.md#2-a-packing-inequality). Suppose $`|V|\le cN`$, $`p_N(V)<\delta`$, and every $`g[AN]`$ holds at most $`dN`$ speeds. Remove the labels which own a fraction below $`\tau`$ of their centers under the least-speed rule in [Section 1 of the decomposition](groups.md#1-a-bounded-collection-of-progressions). For the remaining list $`U`$,

```math
p_N(U)\le\delta+2\tau,\qquad
1-\delta-2\tau\le m=2|U|/N\le2c.
```

We can arrange $`m>b`$. Each interval at speed $`v`$ has length $`\ell_v=2/(Nv)`$. By continuity take $`L`$ so that

```math
x_v=v\min(\ell_v,L),\qquad \sum_{v\in U}x_v=b.
```

The packing inequality gives

```math
\sum_{\substack{v,w\in U\\\max(v,w)/\gcd(v,w)\le JN}}x_vx_w
  \le S_d(b)+8\eta.
```

[The integral estimate](spans.md) now bounds the left side of (1) by its right side plus at most

```math
\delta+2\tau+4\eta+2/J.
```

Choose the parameters so this is strictly below the gap in (1), a contradiction. The dependence of $`A`$ on the auxiliary parameters is harmless since they are fixed before taking $`N`$ large.

## 4. Finite checks

With Python 3.10 or later and assertions enabled, run

```sh
python3 -IB check_spans.py
```

[The script](check_spans.py) certifies the ten rows using a rational upper bound for $`\log T`$ from the series for $`2\operatorname{arctanh}((T-1)/(T+1))`$. It also checks 3,456 integrated pair identities in two ways and 2,880 comparisons with exact lengths of unions of intervals. The finite examples illustrate the argument. The decomposition and the asymptotic passage to nearly linear height are proved separately.
