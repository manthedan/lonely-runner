# Common valuation levels and progressions of growing rank

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

We sharpen a [relative gcd estimate](../relative-primes/README.md#1-relative-gcds) when the common displacement exceeds every fixed power of $`\log N`$. The original speeds may be arbitrarily large. We keep track of a prime replacement even if both the old and the new prime divide all selected labels to high powers.

## 1. The relative gcd

Use at most $`C N`$ distinct positive integer labels $`v`$, with $`N\to\infty`$ and fixed $`C,T>0`$. At a uniform time $`t\bmod1`$, using one real lift, take hits $`|v t-n_v|\le T/N`$ with $`n_v`$ integral. For triples of hits at distinct centers $`n_v/v`$ put

```math
\begin{aligned}
  G&=(x,y,z),\qquad D_0=\max(x,y,z)/G,\qquad u=(x,y)/G,\\
  D_{xy}&=(x n_y-y n_x)/(x,y),\qquad d=(D_{xy},D_{yz},D_{zx}),
\end{aligned}
```

where parentheses denote gcd. Write $`L=\log N`$.

**Theorem 1.** Fix $`A,\eta>0`$ and take any $`f_N\to\infty`$. With probability tending to one, every such ordered triple satisfying

```math
D_0\le N^A,\qquad d\ge L^{f_N}
```

has

```math
\log u\le L^\eta. \tag{1}
```

The same holds simultaneously for all permutations.

**Lemma on the speed ratio.** Even without the condition on $`D_0`$, for any two sequences $`J,R\to\infty`$ the probability of such a triple with $`d\ge J`$ and $`z>R\max(x,y)`$ tends to zero.

## 2. Progressions of growing rank

For each triple at distinct centers take the primitive integer normal $`(a,b,c)`$ to both $`(x,y,z)`$ and $`(n_x,n_y,n_z)`$, choosing sign so that $`c>0`$. It exists uniquely since the centers are distinct. Put $`h=\max(|a|,|b|,c)`$. Order the first pair with $`x\ge y`$, and put $`X=x/(x,y)`$.

Fix $`B>0`$ and exponents

```math
0\le\beta<\gamma\le1,\qquad
0<\xi<\min(\theta,\gamma-\beta),\qquad 0<\theta\le1.
```

For each pair $`x,y`$ and each dyadic range $`H/2<h\le H`$, prescribe at most $`\exp(L^\xi)`$ translated progressions

```math
\mathcal P=\left\{p_0+\sum_{i=1}^r m_i p_i:
m_i\in\mathbb Z,\ |m_i|\le L_i\right\},\qquad
V=\prod_{i=1}^r L_i,\qquad r\le L^\beta,
```

with real $`p_i`$ and real $`L_i\ge1`$. The lists are fixed independently of time.

**Theorem 2.** For any $`f_N\to\infty`$, the probability of a triple of hits at distinct centers satisfying

```math
\begin{aligned}
  &\exp(L^\theta)\le h\le N^B,\qquad d\ge L^{f_N},\\
  &z\in\mathcal P,\qquad X\ge h V\exp(L^\gamma)
\end{aligned} \tag{2}
```

for any corresponding listed progression is $`o(1)`$. One may replace $`d\ge L^{f_N}`$ by $`X\ge NhL^{f_N}`$. All three choices of pair can be tested simultaneously.

For example if $`h\ge N^\kappa`$ and $`X\ge N^\delta h\max(N,V)`$ for fixed positive $`\kappa,\delta`$, every fixed $`0\le\beta<1`$ is allowed and one may take any fixed $`0<\xi<1-\beta`$ by choosing $`\theta,\gamma`$ close enough to one from below. The result also handles gaps growing more slowly than powers of $`N`$ as specified in (2).

## 3. Excess in a score bound

Use three lists with at most $`CN`$ distinct speeds each, possibly overlapping. Prescribe radii $`r_v\in[0,T]`$ in each role, allowing dependence on the role. Give ordered triples measurable scores in $`[0,1]`$ supported on hits at distinct centers with $`|vt-n_v|\le r_v/N`$ for the three labels. Assume that the total score is uniformly integrable. Let $`\mu`$ be expected score on each triple and $`\pi=8r_xr_yr_z/N^3`$ its product mass.

For each triple let $`\lambda`$ be the shortest nonzero integral relation on its labels in maximum norm. Use the parameters and lists of progressions of §2 with dyadic ranges now referring to $`\lambda`$.

**Corollary 3.** The total positive excess $`(\mu-\pi)_+`$ on label triples with

```math
\lambda\ge\exp(L^\theta),\qquad z\in\mathcal P,\qquad
X\ge \lambda\max(N,V)\exp(L^\gamma)
```

for any corresponding listed progression is $`o(1)`$. This applies to [the residual family in Band scores](../band-scores/README.md#2-an-inverse-statement), with all choices of pair permitted.

## 4. A small doubling consequence

In either Theorem 2 or Corollary 3 use a fixed power lower bound $`N^\kappa`$ on $`h`$ or $`\lambda`$, respectively, and retain the polynomial upper bound $`h\le N^B`$ in Theorem 2. At each pair and dyadic range prescribe at most $`\exp(L^\alpha)`$ finite sets $`Z`$ of at most $`C N`$ integers satisfying

```math
|Z+Z|\le |Z|\exp(L^\alpha),
  \qquad 0<\alpha<1/12.
```

For any fixed $`\delta>0`$ the same negligible probability or positive excess conclusion holds on

```math
z\in Z,\qquad X\ge N^{1+\delta}h
  \quad\text{or respectively}\quad X\ge N^{1+\delta}\lambda.
```

Indeed apply [Sanders, Theorem 1.1](https://arxiv.org/pdf/1011.0107#page=1) as in [the first represented set](../local-coordinates/lifting.md#2-the-first-represented-set) to each nonempty $`Z`$. There is a proper symmetric progression $`P\subset 2Z-2Z`$ of rank at most $`O(L^{6\alpha})`$ and size at least $`|Z|\exp(-O(L^{6\alpha}\log L))`$. Plünnecke–Ruzsa gives $`|P|,|Z+P|\le |Z|\exp(O(L^\alpha))`$. Choose a maximal disjoint family of translates $`v+P`$ for $`v\in Z`$. It has at most $`|Z+P|/|P|`$ members, and $`Z`$ is covered by the corresponding translates of $`P-P`$. Doubling the original side bounds and dropping trivial axes gives volume parameter at most $`|P|`$. Take $`\beta,\xi`$ just above $`6\alpha`$ and $`\gamma,\theta`$ sufficiently close to one from below.

## 5. Guide

* [Prime replacement](prime.md) narrows the window after a very large common displacement.
* [Valuation levels](levels.md) proves Theorem 1. Rare changes use a slower window and a divisor estimate with a varying base.
* [One fast label](fast.md) proves the speed ratio lemma by the slower transfer.
* [Progressions](progressions.md) combines the arithmetic estimates with [the finite phase-collision inequality](../phase-collisions/collisions.md#1-a-finite-second-moment) and proves Theorem 2 and Corollary 3.
* [Checks](checks.md) lists finite examples.

These results restrict the returns that can account for a positive excess. The unrestricted single-grid question and the Lonely Runner Conjecture remain open.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
