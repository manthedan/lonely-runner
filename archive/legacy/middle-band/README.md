# Triangles at intermediate pair heights in a failure of single-grid concentration

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

Let $`V`$ be a list of at most $`N`$ distinct positive integer speeds, of arbitrary height. Use

```math
p_N(U)=\Pr_{t\bmod1}(\|v t\|>1/N\text{ for all }v\in U),
  \qquad H(v,w)=\frac{\max(v,w)}{\gcd(v,w)}.
```

Time is uniform and $`\|\cdot\|`$ is distance to the nearest integer. Single-grid concentration for an almost cover $`p_N(V)\to0`$ means

```math
\min_{g\ge1} p_N(V\cap g[N H_N])\to0
  \quad\text{for every prescribed }H_N\to\infty,
  \qquad g[L]=\{gj:1\le j\le L\}, \tag{1}
```

with integer steps and indices. Keep the same $`N`$ on all sublists.

## 1. A necessary configuration

At each rational center $`n/v`$ elect the least speed in the **original** $`V`$, and denote by $`\omega_v`$ the fraction of its numerators modulo $`v`$ won by $`v`$. Define

```math
D_\xi(V)=\{v\in V:\#\{w\in V\setminus\{v\}:H(v,w)\le N^{1+\xi}\}
  \ge N^{1-\xi}\}.
```

**Theorem 1.** There are absolute $`15/11<a<b<2.702`$ with the following property. Suppose (1) fails on an almost cover. On a subsequence there are constants $`c,\xi>0`$ and sublists $`W\subset V`$ with

```math
E_+(W)=\#\{(u,v,w,z)\in W^4:u+v=w+z\}=o(N^3),
  \qquad \omega_v\ge c\quad(v\in W).
```

There are at least $`cN^2`$ pairwise edge-disjoint triangles on $`W`$, each with at least two vertices outside $`D_\xi(V)`$, and with

```math
N^a\le H_{\min}\le H_{\max}\le N^b,\qquad
H_{\max}/H_{\min}=N^{o(1)} \tag{2}
```

uniformly for their three pair heights. Moreover, for each fixed $`\delta>0`$ there is an interval $`[R,RN^\delta]`$ containing the three pair heights of $`\gg_\delta N^3`$ triangles on $`W`$ with at least two vertices outside $`D_\xi(V)`$. All three heights are still in $`[N^a,N^b]`$. The implied constant can depend on the sequence. Neither $`R`$ nor the triangles need be fixed as $`N`$ varies.

This sharpens the [intermediate pair condition](../medium-pairs/README.md#1-the-obstruction). In particular no information about the pair heights below $`N^a`$ is needed if the number of triangles in this band is $`o(N^3)`$. We do not show that such triangles are impossible in an almost cover.

## 2. Proof and a stronger form

[Product selection](products.md) uses the arbitrary-height mixed identity to obtain an excess in the **pure sparse** cubic. It separates that excess into disjoint products of three sublists with two grid exclusions and one common progression exclusion. [The height cut](height.md) charges the small normalized blocks using the harmonic comparison *after* dividing by the exact triple gcd. The large blocks use the weighted height bound and a rational-plane inverse theorem.

In particular, on the set obtained at the end of [the height cut](height.md#4-what-remains), there are $`\gg N^{2+\nu}`$ distinct ordered triples for some fixed $`\nu>0`$ satisfying (2), with

```math
\frac{\gcd(x_j,x_k)}{\gcd(x_1,x_2,x_3)}=N^{o(1)},\qquad
N^\nu\le\min_{0\ne m\in\mathbb Z^3:\,m\cdot x=0}
\|m\|_\infty\le C_1 N
```

for a fixed constant $`C_1`$ and all pairs $`j,k`$ of distinct positions. The family has positive total excess over the raw product under the interval tests defined in that proof. These conclusions hold under scaling back to the original list, using the pruned sparse list's election for the interval tests. The condition on $`\omega_v`$ always uses the original list. Take $`W`$ to consist of the vertices used, in original units.

The score measure of this family is bounded below by a positive constant. Each unordered pair accounts for $`O(N^{-2})`$ mass, summing the six placements in ordered triples. Greedily select a triangle and delete all triples using its three edges until none remain. This gives the claimed edge-disjoint family, even retaining the two further arithmetic restrictions just stated.

For the density conclusion split $`[a,b]`$ into a fixed number of intervals of length at most $`\delta/2`$ and choose one containing $`\log_N H_{\min}`$ for $`\gg_\delta N^2`$ selected triangles. If its lower endpoint is $`s`$, take $`R=N^s`$. By (2), all their edges have height in $`[R,RN^\delta]`$ for sufficiently large $`N`$. Consider the graph consisting of just these edges. Removing all triangles would require deleting $`\gg_\delta N^2`$ edges. The [triangle removal lemma of Ruzsa and Szemerédi](https://www.its.caltech.edu/~dconlon/RemSurvey.pdf#page=1) gives $`\gg_\delta N^3`$ triangles, padding to $`N`$ vertices if needed. There is no edge between two vertices of $`D_\xi(V)`$. This proves the density conclusion. Newly formed triangles need not have the two further arithmetic properties.

## 3. A uniform test on the input

**Theorem 2.** Fix $`\kappa,\delta>0`$. There exist $`\xi,c,C>0`$ such that for sufficiently large $`N`$ the following conditions imply $`|V\cap g[CN]|>.51N`$ for some $`g`$.

* We have $`p_N(V)<c`$.
* Take $`U`$ to consist of speeds in $`V`$ with $`\omega_v\ge c`$ and fewer than $`\kappa N^2`$ solutions of $`x+y=z+v`$ in $`V^3`$. For each $`R>0`$, fewer than $`cN^3`$ unordered triangles on $`U`$ have at least two vertices outside $`D_\xi(V)`$ and all three heights in $`[N^a,N^b]\cap[R,RN^\delta]`$.

On any almost cover passing the triangle test eventually, a single choice of grid in (1) works simultaneously for every almost-covering sublist.

**Proof.** Otherwise use $`\xi=c=1/j`$, $`C=j`$ and growing sizes as $`j\to\infty`$. This gives an almost cover failing (1) at $`H_N=j`$ along the sequence. Indeed its intersection with each grid of length $`jN`$ has at most $`.51N`$ members and hence [miss probability bounded below](../uniform-turnover/transfer.md#1-a-common-comparison).

Apply Theorem 1. All but $`o(N)`$ vertices of $`W`$ have fewer than $`\kappa N^2`$ representations in the test. The total with last position in $`W`$ is at most $`E_+(W)^{1/4} E_+(V)^{3/4}=o(N^3)`$ by Fourier inversion and Hölder. All vertices of $`W`$ satisfy the winning threshold eventually. Also $`D_{1/j}(V)`$ is contained in the exceptional neighborhood set of Theorem 1 eventually, by monotonicity. Removing $`o(N)`$ vertices destroys only $`o(N^3)`$ triangles, contradicting the test at the interval furnished by that theorem.

Finally $`|V\cap g[CN]|>.51N`$ leaves fewer than $`.49N`$ speeds outside that grid in **any** sublist. The [transfer from one grid](../many-grids/README.md#5-the-same-grid-for-every-sublist) gives the simultaneous conclusion.

## 4. Checks

Run [the checks](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

The script checks 13,650 triples in gcd blocks, 374,182 integer points under changes from rational to integer steps, and 8,645 triangles in graphs of selected edges.

For example, put $`p=101,q=103,r=107`$ and $`x=109pq,y=113pr,z=127qr`$. Use the edge-disjoint triangles

```math
(x,y,12503p),\quad (x,z,12511q),\quad (y,z,12517r).
```

Each of their three pair gcds equals its triangle gcd. The resulting graph also contains $`(x,y,z)`$, whose gcd is one and whose pair gcds are $`p,q,r`$. Thus one cannot just carry the gcd identity over to the triangles formed from different witnesses. The tests do not verify the limiting estimates.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
