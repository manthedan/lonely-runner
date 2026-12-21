# Affine correlations on multiplier graphs

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

A multiplier $`m`$ sending a point $`x`$ of the circle close to a bin $`y`$ induces an affine map on the digits of a lift through a prime $`p`$. We show that where the standard projection bound is saturated and $`m`$ has many choices at each row, the induced maps cannot carry large correlations between mean-zero functions for many primes. There is an exception if the rows admit an inexpensive cover by rational arcs.

## 1. The result

Use positive polynomial scales as $`N\to\infty`$, with $`[a]=\lim\log_N a`$ on subsequences and $`\lesssim,\gtrsim,\asymp_*`$ allowing uniform factors $`N^{o(1)}`$. Take

```math
P\ge\ell\ge N^\epsilon,\quad
R=K\ell^2/P^2,\quad X=YP,\quad K/Y\le N^{-\epsilon},\quad
D\ge N^\epsilon
```

for some fixed $`\epsilon>0`$. Take sets of rows $`x`$ and bins $`y`$ on the circle with representatives in $`[0,1)`$, of sizes $`\lesssim K,\lesssim R`$ and respective spacings $`\gtrsim1/X,\gtrsim1/Y`$. A graph has edges $`(x,m,y)`$, with positive integer $`m\asymp_*P`$ and branch $`I\in\mathbb Z`$ satisfying

```math
|m x-y-I|\lesssim 1/Y. \tag{1}
```

Allow at most $`\lesssim\ell`$ edges per row. For each prime $`p\asymp_*D`$ in a common range take on $`\mathbb F_p`$ functions $`f_{p,x},g_{p,y}`$, each mean zero and of norm at most one for normalized counting measure. Write $`\pi_p(H)f=f\circ H^{-1}`$. For $`p\nmid m`$ set

```math
H_e(j)=m j+I
```

on the edge $`e`$. This sends digits $`j`$ of $`(x+j)/p`$ to digits of the image over $`y`$.

**Theorem 1.** Require the [assignment bound](../dense-completion/assignments.md#1-an-assignment-ratio) on the row set $`\mathcal T`$, namely $`\mathcal A(\mathcal T;X,K)\lesssim N^{-c}`$ for some fixed $`c>0`$. Then for some fixed $`\xi>0`$

```math
\sum_{p}\ \sum_{e=(x,m,y),\ p\nmid m}
|\langle\pi_p(H_e) f_{p,x},g_{p,y}\rangle|
  \le N^{-\xi} D K\ell. \tag{2}
```

Recall that $`\mathcal A`$ is the supremum of the number of rows covered divided by $`K+\sum qU`$, over finite families of pairs $`(q,U)`$ with $`q\ge1`$ integral and $`U\ge1`$. Such a pair covers all points at distance at most $`U/X`$ from some fraction of denominator $`q`$, possibly unreduced.

In particular this permits $`K=hP^2,Y=Nh`$ with any bounded positive power $`h`$ of $`N`$ and $`P\le N^{1/2-\epsilon}`$. The two function families may depend on the prime. The branch in (1) is essential to the conclusion. With that branch omitted, nonprincipal multiplicative characters give correlations of modulus one after normalization. The theorem concerns angular tests with an auxiliary lift. It does not resolve the unrestricted angular problem or the Lonely Runner conjecture.

## 2. Proof index

* [A local inverse](inverse.md) gives a rational pencil of affine transformations from the simultaneous finite-field correlations.
* [Walks](walks.md) compress common divisors and transport rational digits between endpoints.
* [Assignment](assignment.md) controls conditional distributions both along and against the walks to obtain an inexpensive rational cover.

## 3. Checks

Run [the checker](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

The script tests finite affine group identities, the matrix norm bound, small product encoding and the ratio-set argument for growth. It also checks 57,960 branch permutations, 9,072 denominator updates, 6,885 four-step walks and 5,108 loop maps. These are checks of finite parts of the argument. The asymptotic exclusion uses the proof above.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
