# Two simultaneous preimages and a third moment below the exponent 19/14

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

## 1. Results

Fix $`0<s<1/5`$ and $`C>3`$. Let $`H\to\infty`$ with

```math
H^{3-s}\le N\le H^C.
```

Use sets $`V`$ of at most $`N`$ distinct positive integers. At a uniform time $`t`$ modulo one, using any real lift, a hit at radius $`r`$ is $`(v,n)`$ with $`v\in V`$, $`n\in\mathbb Z`$ and $`|v t-n|\le r`$. Its center is $`n/v`$.

**Theorem 1.** Suppose $`V\subseteq[1,N H]`$ with

```math
E(V)=\#\{(u,v,w,z)\in V^4:u+v=w+z\}
  \le N^3 H^{-\kappa}
```

for fixed $`0<\kappa<1/10`$. At radius $`1/N`$ the expected number of ordered triples of hits at three distinct centers equals

```math
(2|V|/N)^3+o(1).
```

In particular the probability of no hits is bounded below by a positive constant for all sufficiently large $`H`$, with the constant and rate allowed to depend on $`s,C,\kappa`$.

Thus for every fixed $`\alpha<5/14`$ with $`\alpha>0`$ this applies to speeds at most $`N^{1+\alpha}`$ under any fixed power saving in additive energy. No bound on common divisors is imposed. These results leave open the general almost-covering question and the exact Lonely Runner problem.

**Theorem 2.** Fix $`0<\epsilon<1/10`$ and $`\kappa>0`$. Suppose $`1\le h\le H`$ and $`V\subseteq[N h/2,N h]`$. Assume no set

```math
\{a i+b j:i,j\in\mathbb Z,\ |i|\le I,\ |j|\le J\},
  \qquad (2I+1)(2J+1)\le N H^\kappa
```

contains at least $`N H^{-\kappa}`$ labels of $`V`$, for integers $`a,b`$ and nonnegative integers $`I,J`$. For $`H^\epsilon\le A\le M\le H`$ let $`T(t)`$ count hits at radius $`1/M`$ after deleting all hits at one most populated center. Then for some $`\delta>0`$ depending only on $`s,C,\epsilon,\kappa`$, and all sufficiently large $`H`$,

```math
\Pr\{T(t)\ge H^{-\delta} N A/M\}
  \le H^{-\delta} M/(N A^3).
```

Both theorems extend [the fixed-margin bounds](../fixed-margin/README.md#1-result). Their shared input is a result about integer multiples of points on the circle.

## 2. A graph lemma

Write $`\lesssim`$ for upper bounds up to $`H^{o(1)}`$ and $`\asymp_*`$ for comparisons in both directions up to that loss. All scale parameters are polynomially bounded in $`H`$. Use

```math
1\le h\le H,\quad 1\le P\le H,\qquad
Y=N h,\qquad X=Y P,\qquad K=h P^2. \tag{1}
```

Call $`\asymp_* K`$ points $`x`$ on the circle, spaced by $`\gtrsim1/X`$, the rows. Let $`n_q(U)`$ count rows within distance $`U/X`$ of a reduced fraction of denominator $`q`$.

For some fixed $`c>0`$ require the occupancy bound

```math
\sum_{Q\le q<2Q} n_q(U)^2\ll K Q U H^{-c}
  \qquad (Q,U\ge1,\quad Q U\le K H^c). \tag{2}
```

Take $`\lesssim K\ell^2/P^2`$ bins $`y`$ from an equal partition into intervals of width comparable to $`1/Y`$, with $`1\le\ell\lesssim P`$. Join row $`x`$ to bin $`y`$ by an edge with positive integer label $`a\asymp_*P`$ only if $`a x\bmod1`$ belongs to $`y`$. Use at most one edge at each row and label. Suppose each row has $`\gtrsim\ell`$ such edges.

**Lemma 3.** On these hypotheses $`\ell\lesssim1`$.

## 3. Proof guide

1. [Compress common divisors](compression.md) at either end of the graph. Averaged projection bounds exclude large divisors common at a bin with matching branches. At a row they force a compression that preserves (2). Three-edge paths then give a lower bound for the degree in a shortest counterexample.
2. [Factor the labels](factors.md) in a second minimization in which the row resolution is fixed. We show that one may assume the parts supported on primes at most $`H^\theta`$ are subpower for some $`\theta>2s`$.
3. [Lift two rows](lift.md) that share a bin and have another common label. Their joint preimage has finer resolution. We count [paths of length four](paths.md), apply a [planar sieve at the middle vertex](planes.md) and recover [exact values from shared residues](digits.md). This puts many preimages close to fractions with one denominator.
4. [Project the fractions](classes.md) to the two original rows. A spacing argument restricts each row to a short list of such fractions. We obtain a common rational class for the two edges, then use the entropy and path argument from the fixed-margin proof.
5. [Transfer to hits](transfer.md) by the existing distinct-center argument.

The cutoff $`s<1/5`$ comes from the full-rank volume bound for paths on the lifted rows. We also need the cutoff on prime factors in step 2 to exceed twice the possible loss in row degree.

## 4. Checks

Use Python 3.10 or later with assertions enabled.

~~~sh
python3 -IB check.py
~~~

The [finite check](check.py) exercises 6,720 divisor preimages and 20,160 bin compressions, 3,839 paired lifts, 106,582 four-step records, 44 primitive or lower-conductor components, and 28,613 common residue tests including 19,373 nonunit determinants. It also compares 360 exact samples of the exponents, including equality in the full-rank comparison at $`s=1/5`$. These checks cover finite identities and sample comparisons. The analytic estimates and limiting arguments rely on the proofs.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
