# Anchor determinants and a single grid below exponent 129/94

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

We count short relations among primes by taking determinants against one primitive vector. This rules out large families of lattice incidences in the multiplier graph used to test concentration of integer speeds.

## 1. Results

**Single-grid theorem.** Fix $`s<129/94`$. Let $`V`$ consist of at most $`N`$ distinct positive integers. For uniform $`t\bmod 1`$ use

```math
p_N(W)=\Pr\{\|v t\|>1/N\text{ for every }v\in W\},\qquad
g[L]=\{g j:j\in\mathbb Z,\ 1\le j\le L\}.
```

Here $`\|\cdot\|`$ denotes distance to the nearest integer. Suppose $`p_N(V)\to0`$ and only $`o(N^3)`$ triples of labels in $`V`$ have **all three** pair heights $`\max(v,w)/\gcd(v,w)`$ above $`N^s`$. Then for every $`H_N\to\infty`$,

```math
\min_{g\in\mathbb Z_{>0}} p_N\big(V\cap g[N H_N]\big)
  \longrightarrow0.
```

In particular this holds under $`\max V/\gcd V\le N^s`$. The general single-grid question and the exact Lonely Runner conjecture remain open.

**Multiplier theorem.** [Theorem 1 and Corollaries 2–3 of Active Lifts](../active-lifts/README.md#1-results) hold for every fixed

```math
4/11<\alpha<35/94.
```

Explicitly, allow uniform factors $`N^{o(1)}`$ in $`\lesssim,\gtrsim,\asymp_*`$. Use

```math
1\le h,P\le N^{\alpha+o(1)},\quad
K=hP^2,\qquad Y=Nh,\qquad X=PY.
```

Take $`\asymp_*K`$ rows $`x`$ on the circle with spacing $`\gtrsim1/X`$. For some fixed $`c_0>0`$ assume that for every finite family of pairs $`(e,U)`$ with $`e`$ a positive integer and $`U\ge1`$,

```math
\#\{x: |x-b/e|\le U/X\text{ for some }(e,U),\ b\in\mathbb Z\}
  \lesssim N^{-c_0}\left(K+\sum_{(e,U)} eU\right).
```

From a partition of the circle into equal intervals of width $`\asymp_*1/Y`$ choose $`\lesssim h\ell^2`$ bins, where $`1\le\ell\lesssim P`$. If each row has $`\gtrsim\ell`$ distinct positive integer labels $`p\asymp_*P`$ with $`p x\bmod1`$ in the chosen bins, then $`\ell\lesssim1`$.

In particular let $`V\subseteq[1,N^{1+\alpha}]`$ consist of at most $`N`$ distinct positive integers with at most $`N^{3-\kappa}`$ solutions to $`a+b=c+d`$ in $`V`$ for some fixed $`\kappa>0`$. For uniform time take all hits $`|v t-n|\le1/N`$ with $`v\in V`$ and $`n\in\mathbb Z`$. The expected number of ordered triples of hits at three distinct centers $`n/v\bmod1`$ equals $`(2|V|/N)^3+o(1)`$, and $`p_N(V)`$ stays bounded below.

## 2. Proof

The graph statement up to $`\alpha<10/27`$ follows from [Finer Rows](../finer-rows/README.md#1-results). For the rest use its two graphs, and the projection and reversal of [Paired Lattices](../paired-lattices/README.md#2-strategy).

1. [A determinant count](incidences.md) gives the new estimate for index-$`p`$ lattices. At a typical primitive vector $`y`$, determinants with points on its incident lattices are products of a prime from a short list and a small multiplier. Short arithmetic progressions on the other lattices give too many relations among these primes.
2. [Grouping the two sides of a path](groups.md) applies the estimate to rational candidates. It forces a large family of legs having a common prime and residue at a given middle vertex.
3. [High degree](high.md) uses this repetition for a second lift of the graph with the same system on both sides. [Unequal degrees](mixed.md) uses the projected weight to allow a power number of repetitions at a finer cell, and counts several candidates on a reverse path.

For the two corollaries of Active Lifts use [the transfer and weighted reduction of Finer Rows](../finer-rows/README.md#1-results). For $`H^{1/\alpha}\le N\le H^C`$ with fixed $`C>3`$, we have

```math
1/\alpha>94/35>2.68,\qquad
H^2/N\le H^{-.68},\qquad H^5/N^2\le H^{-.36}.
```

Thus the transfer still has the required $`1/\alpha>2.6`$ and both strict power gaps. In the weighted reduction at $`0<\gamma<\mu-1\le\alpha`$, the required $`h,P`$ have upper exponents $`\mu-1,\gamma`$, and $`\gamma<1/2`$.

Finally use [the angular substitution of Explicit Grid](../explicit-grid/README.md#2-using-the-angular-estimate). The preceding inequalities suffice for its first step including the requirement $`1/\alpha>5/2+1/20`$. The deletion step uses $`h_1 M\le H^2\le N^{2\alpha}<N^{3/4}`$. For any $`0<\alpha_0<\alpha`$, starting at $`H\le N^{\alpha_0}`$ permits all the indicated subpower enlargements within $`N^\alpha`$. In the positive-power normal cutoff $`0<\gamma\le.9\theta`$ and $`\theta\le\alpha_0`$ give $`1+\gamma<1+\theta<1+\alpha`$. This proves Lemma 2 there with the extended range. In [the pair-height argument](../explicit-grid/README.md#3-the-pair-height-obstruction), choose

```math
\max(s,15/11)<a<A<1+\alpha_0<1+\alpha<129/94
```

and leave the two upper cutoffs there unchanged. We get its Theorem 3 for any fixed $`15/11<a<129/94`$ and hence the stated single-grid theorem.

## 3. Checks

Run [the finite diagnostics](check.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check.py
```

The first check uses 232 primitive anchors, 13,396 neighbors and 1,302 pairs sharing a determinant. It tests 69,856 other lattices counted over the choices of anchor, giving 7,904 ordered collinear triples and 9,228 short-relation records, with 88 projected records of multiplicity greater than one.

The short-step check exercises 374,852 starts with their steps, 456,336 hits and 798,880 triples, including 113,198 with the shorter side below the index range. The parameter check uses rational arithmetic in 44 determinant comparisons, 242 initial and high-degree cases, and 726 mixed cases, including the limiting equality of (1). The asymptotic results use the proofs.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
