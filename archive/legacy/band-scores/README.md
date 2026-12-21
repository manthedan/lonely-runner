# A triple score bound outside the intermediate band

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

We combine two estimates for three simultaneous interval hits. Which estimate is needed can vary with the triple. All speeds may be arbitrarily large, and we charge the product of the three single masses just once.

## 1. Main theorem

Take three sets $`V_i`$ of at most $`N`$ distinct positive integers each, possibly overlapping. Assume that in at least one set the number of ordered solutions to $`a+b=c+d`$ is $`o(N^3)`$. Use uniform $`t\bmod1`$ and the hits

```math
|v t-n_v|\le r_v/N,\quad n_v\in\mathbb Z,\qquad
0\le r_v\le R
```

with $`R>0`$ fixed, allowing radii to depend on the role. On ordered triples, one label per role, take measurable periodic scores in $`[0,1]`$ supported on hits with three distinct centers $`n_v/v`$ in a common lift. Require a fixed upper bound at every time on the sum of scores through each fixed pair of labels in specified roles. Suppose the total score is uniformly integrable. For example, this holds if the score requires a common election of winners at centers in two positions, by [Cluster Pairs](../cluster-pairs/README.md#1-the-theorems).

Write $`H(v,w)=\max(v,w)/(v,w)`$ for the pair height, with parentheses denoting gcd, and use $`H_{\min},H_{\max}`$ for the smallest and largest of the three pair heights.

**Theorem 1.** There are absolute constants $`s>37/27`$ and $`b<2.702`$ with the following property. For fixed $`\epsilon>0`$, suppose every positive score requires

```math
H_{\min}>N^{1+\epsilon},\qquad
H_{\min}\le N^s\quad\text{or}\quad H_{\max}\ge N^b, \tag{1}
```

where the first inequality is required in both cases. Then

```math
\mathbb E_t\sum_{v_i\in V_i}\operatorname{score}(v_1,v_2,v_3;t)
  \le\prod_{i=1}^3\left(\frac2N\sum_{v\in V_i}r_v\right)+o(1). \tag{2}
```

This also holds with $`O(N)`$ labels per role by splitting into boundedly many sublists. No bound is assumed on the height of any list divided by its gcd.

The two alternatives in (1) may overlap. Bounding the contributions for the two alternatives separately by the full product would lose a factor of two. We instead [restrict any excess](reduction.md) first. For the remaining scores, all three pair heights and the height after dividing by the triple gcd agree up to subpower factors. We can then separate the two ranges on entire blocks of triples. We make the separation at different stages for the different configurations of speeds.

## 2. An inverse statement

Write $`\mu`$ for expected scores on label triples and $`\pi`$ for the product measure on the right of (2). Use $`x=(x_1,x_2,x_3)`$ for a label triple, with

```math
G=(x_1,x_2,x_3),\quad D_0=\max_i x_i/G,\quad
u_i=(x_j,x_k)/G\quad(\{i,j,k\}=\{1,2,3\}).
```

Let $`\lambda(x)`$ be the smallest sup norm of a nonzero integral vector orthogonal to $`x`$.

**Theorem 2.** Retain only $`H_{\min}>N^{1+\epsilon}`$ from (1), keeping all other hypotheses. Suppose (2) fails. On a subsequence there are fixed $`\eta,\kappa,\nu,C>0`$ and a family $`\mathcal T`$ of label triples with

```math
\mu(x)>\pi(x)\quad(x\in\mathcal T),\qquad
\mu(\mathcal T)>\pi(\mathcal T)+\eta. \tag{3}
```

On this family, uniformly,

```math
\begin{gathered}
N^s<H_{\min}\le H_{\max}<N^b,\qquad D_0/H_{\min}=N^{o(1)},\\
N^\nu\le\lambda(x)\le CN.
\end{gathered} \tag{4}
```

The largest two speeds have ratio $`N^{o(1)}`$, each $`u_i=N^{o(1)}`$, and there are only $`N^{o(1)}`$ possible pair gcds. All labels have polynomially bounded reduced ratios to one reference label.

The family has two further properties.

* It lies inside $`N^{o(1)}`$ disjoint products, each satisfying the two [exclusions in Exterior Scores](../exterior-scores/README.md#1-the-estimate). In each product, two positions have fewer than $`N^{1-\kappa}`$ labels on every grid $`d[1,N^{1+\kappa}]`$. No centered integral progression $`\{a i+b' j:|i|\le I,|j|\le J\}`$ of volume $`(2I+1)(2J+1)\le N^{1+\kappa}`$ contains at least $`N^{1-\kappa}`$ labels of each of the three positions.
* For every family of $`N^{o(1)}`$ positive integers $`c`$ and every fixed $`\gamma>0`$, the total **excess** $`\mu-\pi`$ in (3) on the triples satisfying
  $`c\mid x_i,\ c/(c,G)\ge N^{1+\gamma}`$
  for some such $`c`$ and some position $`i`$ is $`o(1)`$. This permits arbitrarily large divisors.

Theorem 1 follows at once, since (3)–(4) require positive scores outside both alternatives in (1).

## 3. Proof and checks

1. [Reduction to one reference](reduction.md) gives an excess on disjoint products with controlled relative gcds. It also deals with very large reduced heights.
2. [One large divisor](divisor.md) proves a bound on the positive excess for an arbitrary family of triples within this reduction.
3. [Two positions on grids](grids.md) treats pairs of short grids without any bound on their steps.
4. [One plane](planes.md) deals with a common rational progression.
5. [The exterior terms](exterior.md) finish the proof by an integral comparison after division by each exact gcd.

Run [the checks](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

The finite tests address the divisibility, congruence and change of scale arguments. Theorems 1 and 2 use the mathematical estimates in the proof.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
