# A grid of sole winners with arbitrary structural classes

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Take at most $`N`$ distinct positive integer speeds in $`V`$. Put

```math
\begin{aligned}
  p_N(U)&=\Pr_{s\bmod1}(\|vs\|>1/N\text{ for every }v\in U),\\
  H(v,w)&=\max(v,w)/\gcd(v,w),\\
  d_\xi(v)&=\#\{w\in V\setminus\{v\}:H(v,w)\le N^{1+\xi}\},\\
  a_V(v)&=\#\{(x,y,z)\in V^3:x+y=z+v\}.
\end{aligned}
```

Time is uniform, $`\|\cdot\|`$ is distance to the nearest integer, and $`b[L]`$ is the set of positive multiples $`bi`$ with $`i\le L`$ for a positive integer step $`b`$. In a list $`U`$ elect at each center $`n/v`$ the smallest speed giving that center. Its interval $`|vs-n|\le1/N`$ contains all the other intervals at that center. Write

```math
q_U(v)=\frac N2\Pr(\text{the only active elected interval in }U
\text{ has label }v).
```

This allows other speeds to hit at the same center.

## 1. The theorem

Suppose $`p_N(V)\to0`$, with no height restriction. Suppose for some $`H_N\to\infty`$ that

```math
\min_{b\ge1} p_N(V\cap b[N H_N])
```

does not tend to zero. Fix the exponent $`2.70<B_*<2.702`$ of [Residual grid](../residual-grid/README.md#1-statements). Then on a subsequence there are constants $`c,\xi>0`$, an almost-covering sublist $`U\subseteq V`$ on a grid of fixed polynomial length, and a set $`R_*\subseteq U`$ on a **single** grid $`d[N^{B_*}]`$, such that

```math
\begin{aligned}
  |R_*|&\ge cN,\qquad \max_{v\in R_*}a_V(v)=o(N^2),\\
  d_\xi(v)&<N^{1-\xi},\qquad q_U(v)\ge c\qquad(v\in R_*).
\end{aligned} \tag{1}
```

The small-height degrees and additive tests use the original list. Sole wins are tested against all speeds in $`U`$. We can in addition require that each label in $`R_*`$ wins at least a fraction $`c`$ of its centers in the original election of $`V`$, and that any deletion of $`\delta N`$ labels from $`U`$ costs a miss probability bounded below for every fixed $`\delta>0`$. We do not assert sole wins in the original list at unrestricted heights.

In particular take any nonempty $`S\subseteq R_*`$, write $`u=|S|/N`$, and use the election of $`U`$ throughout. At the times when **none** of the elected intervals from $`U\setminus S`$ is active, each $`v\in S`$ has conditional hit rate at least

```math
\frac2N\,\frac{c}{2u+p_N(U)}.
```

Those times have measure at least $`2cu`$ and, except on a set of unconditional measure at most $`p_N(U)+2u^2`$, exactly one active elected interval from $`S`$. These bounds hold simultaneously for all $`S`$ by [the disjoint-event argument](../sole-winners/extract.md#3-simultaneous-amplification). Re-electing after deletion could change the selected times.

This extends [the sole-winner argument](../sole-winners/README.md) to arbitrary structural classes after reduction. It leaves open whether a failure of concentration actually exists.

## 2. How the proof works

* [Lists and counts](counts.md) reduces failure of (1) to integer counts $`X,Y,T`$ and an indicator $`e`$. Here $`X`$ is the part of a sparse list with good cubic bounds, $`Y`$ is the rest, $`T`$ counts hits in higher-dimensional classes, and $`e`$ records one-dimensional coverage. On $`e=X=T=0`$ one would need at least two $`Y`$ hits. We prove that these laws cannot occur.
* [Prime averages and an interval change](change.md) forces two bounds on the means. It also uses the graph whose vertices are count vectors and whose edges change one count by one. At a displacement losing a quarter unit of expected winning mass, at least a quarter of the times have exactly one arrival or departure. This rules out concentrating on isolated count vectors.
* [Small remaining mean](small.md) uses shortened intervals to cover the lower end of the range of $`\mathbb E Y`$. It also bounds the one-dimensional probability.
* [Conditional comparison](comparison.md) handles the rest by testing the counts given the line probabilities of the structural classes. We use the sum of these probabilities to choose an inequality, with an extra term for the count vectors outside an independent set of the graph.
* [Exact verification](checks.md) describes the finite comparisons and their arithmetic. No upper bound on the unconditional third moment of $`T`$ or of $`Y`$ is used.

Run the two checks with Python 3.10 or later and assertions enabled, from this directory. The second uses the existing [shortened-interval checker](../raw-common/check.py).

~~~sh
python3 -IB check.py
python3 -IB check_small.py
~~~

The [coefficients](certificate.txt) are included.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
