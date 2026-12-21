# Fourth moments under a divisibility frequency

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We study counts of simultaneous returns of integer speeds when divisibility by a sampled integer has a common limiting frequency. No coverage or height bound is assumed. Away from the reciprocals of prime powers we prove that **the first four falling factorial moments of the limiting winner count agree with the Poisson values**. This concerns moments of limiting laws. It makes no claim about convergence of the fourth moments of the original counts.

## 1. Statement

Let $`V=V_N`$ consist of at most $`N`$ distinct positive integer speeds. For each $`N`$ take a probability law on finitely many positive integers $`D`$, writing

```math
d(S)=\Pr(D\mid v\text{ for all }v\in S).
```

Use the [divisibility frequency conditions](../divisibility-panels/README.md#1-the-theorem) at a fixed $`a\in(0,1)`$, namely

```math
\sup_{D\text{ in the support}}\sum_{p\mid D,\ p\text{ prime}}1/p=o(1),
  \qquad
\sum_{v\in V}|d(\{v\})-a|=o(N),\qquad
\sum_{v,w\in V}|d(\{v,w\})-a^2|=o(N^2).
```

At a rational center $`n/v`$ elect the smallest speed giving that center. For a uniform time $`t`$ modulo one, count elected hits $`|N(vt-n)|\le R`$ at fixed $`R>0`$, writing $`X_{N,R}`$ for the resulting count.

**Theorem.** Suppose $`1/a`$ is not a prime power. Then with probability tending to one, no four different elected hits have

```math
d(\{v_1,v_2,v_3,v_4\})>(a^3+a^4)/2. \tag{1}
```

In every subsequential limiting law $`X_{N,R}\Rightarrow X_R`$, putting $`m=\mathbb E X_R`$, we have

```math
\mathbb E(X_R)_j=m^j\qquad (1\le j\le4),
```

where $`(X)_j=X(X-1)\cdots(X-j+1)`$. In particular

```math
\mathbb E(X_R-m)^4=3m^2+m.
```

The [triangle theorem](../panel-completion/README.md#1-the-theorem) already supplies the first three factorial moments, also at reciprocal prime powers. We leave open whether the fourth moment conclusion holds at those frequencies and whether the whole law must be Poisson.

## 2. Proof guide

As in [the earlier argument](../divisibility-panels/README.md#3-deducing-the-theorem), delete labels of negligible winning mass to arrange

```math
\#\{(v,w)\in V^2:H(v,w)\le JN\}=o_J(N^2)
  \quad(J>0\text{ fixed}),\qquad
H(v,w)=\max(v,w)/\gcd(v,w).
```

The frequency hypotheses persist, and at fixed radius only a negligible probability of original winners is lost. Every surviving winner remains elected. Thus it suffices to rule out (1) on the resulting lists.

Suppose (1) occurs with probability bounded below by a positive constant along a subsequence. Use [a countable family of cells](windows.md), including the original window. Each records elected hits at a translated and rationally rescaled time. We take joint subsequential limits. Equal centers, with the translations taken into account, are identified. The points carry a simple matroid rank law

```math
d(S)=a^{r(S)}
```

with these numbers realized as intersection probabilities of a family of events. The test (1) passes to the limit since the threshold is strictly between successive rank values. Almost surely every three distinct original points are independent, and no other point, even from another cell, lies on the line through two original points. Therefore a quadruple satisfying (1) gives two disjoint coplanar lines in the countable matroid.

* [A random order](levels.md) marks the points by limiting comparisons of their prime valuations. Tied levels lie in a distinguished set of frequent levels, and every circuit has a tied minimum.
* [The finite-list lemma](transport.md) shows that a pair with frequent smaller level cannot be assigned a nonempty finite list of independent third points by a measurable rule invariant under matroid isomorphisms. A change of time with ratio $`k/p`$ between comparable primes preserves the two points with a suitable weight. The weight has bounded averages in both directions.
* [Comparing representatives](middle.md) excludes survival of an independent third point in bounded collections of cells under the same change. Even allowing a change of representative, we can compare the two elected speeds at a common intermediate dilation.
* [The geometric argument](geometry.md) takes six extensions through the line residuals of [Panel completion](../panel-completion/stars.md). The finite-list lemma makes certain incidences exact. Two disjoint coplanar lines would force at least cubic growth in the rank of finite restrictions, contrary to the [quadratic bound](../divisibility-panels/growth.md#1-a-minor-closed-class) at the stated parameters.

This contradiction proves the first assertion. For the moment statement use the original lists without pruning and pass to any further limit recording the panel probabilities. By the [rank and moment identities](../divisibility-panels/rank.md#2-the-rank-and-its-moments), the expected number of ordered independent $`j`$-tuples there is $`m^j`$. The absence of triangles and of quadruples in (1) makes all tuples of distinct points through length four independent. Expanding the fourth central moment gives the last formula.

## 3. Finite checks

Run the [exact checks](check.py) with standard Python and assertions enabled.

~~~sh
python3 -IB check.py
~~~

These are finite illustrations of the geometric construction, changes of coordinates and prime weights. The limiting estimates and the growth theorem enter separately.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
