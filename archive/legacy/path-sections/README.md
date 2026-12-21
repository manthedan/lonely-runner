# Projected sections and an upper bound on path repetitions

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

In the high-degree case of [Path Repetitions](../path-repetitions/README.md), repeated prime labels are necessary. We bound their number using the distribution of images at the right vertices. In the other direction we strengthen the lattice estimate by projecting from a point and applying a two-dimensional sieve. Together the bounds restrict the number of original rows and their degrees.

## 1. A counting theorem

Write $`\lesssim,\gtrsim,\asymp_*`$ to allow uniform factors $`P^{o(1)}`$ on a sequence with $`P\to\infty`$. Fix exponents

```math
0<s\le u,\qquad
u-s<1,\qquad 0\le m-s<\min(1,5s/2).
```

Let $`\Lambda`$ be a rank-three lattice and $`K`$ a centered parallelepiped with $`\operatorname{vol}(K)/\det\Lambda\lesssim P^{1+u}`$. Take a set $`Y\subset K\cap\Lambda`$ of at most $`\lesssim P^m`$ primitive vectors, no two proportional. Take distinct sublattices $`L`$ of prime indices $`p_L\asymp_* P`$, allowing repetitions of a prime. Each has a distinguished set $`Y_L\subseteq Y\cap L`$ of size $`\asymp_* P^s`$, with at most $`10^{-3}|Y_L|`$ elements in any real linear plane.

**Theorem 1.** The number $`D`$ of sublattices satisfies

```math
D\lesssim P^{2m+\max(1,u)-3s}. \tag{1}
```

In particular take $`u=s=g`$ and $`m=g+2/3`$ with $`1/3<g\le4/3`$. Then

```math
D\lesssim P^{2-\min(2/3,g-1/3)}.
```

At $`g=1/3`$ one still has the power saving in [Path Repetitions, Theorem 1](../path-repetitions/README.md#1-a-lattice-consequence) by a different argument.

## 2. The high-degree case

Take exactly [the normalized graph data of Path Repetitions](../path-repetitions/README.md#2-the-graph). In particular use prime labels, the prescribed bound on multiplicities for fixed label and bin, the assignment ratio for $`t=0`$ and the pair exclusion for $`t>0`$. Assume

```math
1/4\le\beta\le .34,\qquad 2\le k\le 3+.34-\beta,
  \qquad 0\le t\le\beta/2.
```

Thus the number of rows is $`\asymp_* K=P^{k+o(1)}`$, each with $`\asymp_*\ell=P^{1-t+o(1)}`$ labels leading to $`\lesssim R=K(\ell/P)^2`$ bins. The resolutions of the bins, rows and lifted rows are respectively

```math
Y\asymp_*P^{k+1-\beta},\qquad X=PY,\qquad T=PX.
```

The letters $`Y,K`$ now refer to this graph.

**Theorem 2.** Necessarily

```math
\boxed{\displaystyle
  \beta\ge1/3,\qquad
  t\le\frac{6\beta-1}{8},\qquad
  k\ge6-10\beta+\left(2t-\frac{3\beta-1}{2}\right)_+.} \tag{2}
```

For example, in the diagonal limit $`\beta\to1/3`$ with $`k\le3+o(1)`$ we need

```math
0\le t\le1/8,\qquad k\ge8/3+2t.
```

This is a restriction on the high-degree case only. It leaves open the endpoint $`k=3`$, $`t=0`$ and does not resolve the mixed case.

## 3. Proofs and checks

* [Projecting from a point](projection.md) proves (1).
* [The right vertices](right.md) bounds the number of possible auxiliary labels at one end of a leg.
* [Counting the sections](count.md) proves (2).

Run with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

The [script](check.py) uses 49 projective points and 340 retained lines. It removes 504 ordered pairs, counts 4,476 independent matches and 288 dependent reductions, and obtains a squared weight sum of 5,352. On cyclic grids totalling 5,064 cells it counts 582 label occurrences, 1,214 ordered pairs including repeats, nine exceptional cells and 456 frequency collisions. The Fourier comparisons use floating point. Exact arithmetic checks 20,421 exponent settings, of which 14,364 pass the degree cut. Of 18,045 subsequent section tests, 8,796 meet the final count comparison. These diagnostics illustrate finite steps and do not verify the limiting arguments.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
