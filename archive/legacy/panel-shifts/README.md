# Arbitrary translates and quotient avoidance for divisibility panels

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

At any fixed number of translates of a uniform time, the limiting counts of hits with interior divisibility frequencies have a joint law built from Poisson variables. Their intensities can be random, while the individual marginals have deterministic means. We obtain uniformity on additive cubes, a criterion for independence from a product of observations, and a lower bound on conditional miss probabilities given an integer multiple of time. There is no bound on the sizes of the speeds or on the translations.

## 1. Several observations

Use $`N\to\infty`$, a fixed positive integer $`M`$, and uniform time $`t`$ modulo $`M`$. For each $`N`$ take a law on finitely many positive integers $`D`$ such that

```math
\sup_{D\text{ in its support}}\sum_{p\mid D,\ p\text{ prime}}1/p=o(1).
```

Write $`d(S)`$ for the probability that $`D`$ divides every speed in $`S`$ and $`a_v=d(\{v\})`$.

Take $`b`$ observations, with $`b`$ fixed. Observation $`j`$ uses a set of at most $`N`$ distinct positive integer speeds and a translate $`t+u_j`$. The sets may overlap and all data, including the real numbers $`u_j`$, may vary with $`N`$. Elect the least speed of the set representing each rational center. Count elected hits

```math
|N(v(t+u_j)-n)|\le R
```

for fixed $`R>0`$, with consistent real lifts. One may elect against an enlarged set of speeds and keep only hits from the indicated set. Each observation may use a fixed finite set of colors, including the option of dropping a hit. Decide using

```math
v,\quad g=\gcd(n,v),\quad n/g\bmod M
```

and the position of the scaled error in a partition of $`[-R,R]`$ into a bounded number of intervals chosen from those data. Write $`\beta_{j,v}`$ for $`N`$ times the probability that a hit at speed $`v`$ is counted in observation $`j`$, in any of its kept colors. The weight lies in $`[0,2R]`$.

Require for **each observation separately** that

```math
\begin{aligned}
  \sum_{v,w}\beta_{j,v}\beta_{j,w}
  |d(\{v,w\})-a_v a_w|&=o(N^2),\\
  \lim_{\epsilon\downarrow0}\limsup_N
  \frac1N\sum_{v:\ \min(a_v,1-a_v)<\epsilon}\beta_{j,v}&=0.
\end{aligned} \tag{1}
```

One can replace the weights by one for sufficient conditions. For example one may take sublists of a list with [one interior frequency](../panel-geometry/README.md#1-the-theorem).

**Theorem 1.** In any subsequential limit of the count vectors, index their entries by observation and color, writing $`m_i`$ for their limiting means. Let $`\mathcal T`$ consist of all nonempty sets of indices containing at most one from each observation. There are nonnegative random numbers $`\Lambda_T`$, $`T\in\mathcal T`$, with

```math
\sum_{T\ni i}\Lambda_T=m_i\quad\text{almost surely}.
```

Conditionally on these numbers take independent Poisson variables $`N_T`$ of means $`\Lambda_T`$. The count vector has the law of

```math
\left(\sum_{T\ni i} N_T\right)_i. \tag{2}
```

In particular within each observation the color counts are independent Poisson. The proof identifies $`N_T`$ as counts of classes in a limiting record. Two hits belong to the same class precisely when the limiting auxiliary events that express divisibility by $`D`$ agree up to null sets. Distinct observations may have a common class even for two different speeds. For example identical observations with the same shift give identical counts.

* [The extension rule](extension.md) allows these parallel elements in the argument for divisibility profiles.
* [Mixed circuits and the law of the classes](mixture.md) uses the absence of circuits separately at each translate to exclude all circuits of size at least three. An exponential tilt then gives (2).

## 2. Correlations and additive cubes

For one observation let $`X`$ be the sum of its color counts, $`m=\mathbb E X`$ and $`F=\mathbf1_{\{X=0\}}`$, at finite $`N`$. For a probability law $`\sigma`$ of a real shift, write $`P_\sigma f(t)=\int f(t+u)\,d\sigma(u)`$. Then uniformly over these laws

```math
e^{-2m}\operatorname{Var}(P_\sigma X)-o(1)
\ \le\ \operatorname{Var}(P_\sigma F)
\ \le\ e^{-2m}\frac{e^m-1}{m}\operatorname{Var}(P_\sigma X)+o(1),
```

using the continuous value at zero. In particular this comparison applies to conditioning on $`Gt\bmod M`$ for arbitrary positive integers $`G`$, using uniform shifts by $`Mj/G`$.

Every bounded function of the color counts, centered by its mean, tends to zero in every fixed Gowers uniformity norm on the time circle. More generally the [averaging theorem](averages.md) gives independence from a product of bounded factors, each nearly invariant under its own shifts, provided each shift average of $`X`$ concentrates. This gives miss factorizations with actual sublists, including ones above the panel in speed.

## 3. A lower bound without count concentration

Take $`M=1`$. For an arbitrary positive integer $`G=G_N`$ put $`d_v=G/\gcd(G,v)`$. Assume in addition to (1) for one observation that for each fixed $`C`$,

```math
\sum_{v:d_v\le C}\beta_v=o_C(N).
```

Let $`F`$ again indicate a miss. Then for every fixed $`L>0`$,

```math
\limsup_N\Pr\left(\mathbb E[F\mid Gt\bmod1]
  <\tfrac1{16}\exp(-2L-2R)\right)\le 2R/L.
```

Thus the conditional miss probability is bounded away from zero in probability. The proof in [quotient avoidance](quotient.md) uses the class counts in (2) on a large fixed sample of shifts. At the projected centers carrying substantial conditional weight, an elementary positive association estimate ensures that a positive fraction of the shifts avoid every one of them.

For example, write $`p_N(W)`$ for the probability that $`\|vt\|>1/N`$ for every $`v\in W`$, keeping the same $`N`$ on sublists. Take $`V=H\sqcup Y`$, with $`|V|\le N`$, and assume every member of $`Y`$ is a multiple of $`G`$. Use (1) and the last denominator assumption on $`H`$ with weights equal to one. Then

```math
p_N(V)\to0\quad\Longrightarrow\quad p_N(Y)\to0,
```

since the miss of $`Y`$ is measurable in $`Gt\bmod1`$. The conditional bound applies also to arbitrary measurable subsets of that quotient. [Two examples](quotient.md#5-limitations) show that the denominator growth matters and that count and miss concentration can both fail even when it holds. The unrestricted deletion problem with an arbitrary complementary list remains open.

## 4. Finite checks

Run [the finite tests](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

The tests check 16,088 spectral identities including 120 cases of distinct parallel points, 8,403 moment recurrences, 8,748 tilt identities, 25 flag replacements, 256 avoidance inequalities, 3,412 projected centers and 7,200 displacement estimates. The arguments on limiting laws require separate mathematical review.

OpenAI Codex and collaborating AI agents developed the argument and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
