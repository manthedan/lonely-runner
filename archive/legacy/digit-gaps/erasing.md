# Optimizing the erased sublist

[Statement and proof index](README.md)

Let $`A,B`$ be disjoint sets of positive integer speeds with $`|A|+|B|\le N`$. Write $`F`$ for the times missed by $`A`$ at radius $`1/N`$. Assume

```math
|F|\ge\gamma>0,\qquad
p_N(A\cup B)=o(1).
\tag{1}
```

Use $`N\ge3`$. Elect the least speed from the full list $`A\cup B`$ at each center $`m/v`$, retaining the election in every subset of $`B`$. Write $`\chi_v(t)`$ for the indicator of an elected hit at $`v`$, and $`\omega_v`$ for the fraction of numerators $`m\bmod v`$ elected. For $`S\subseteq B`$ put

```math
X_S=\sum_{v\in S}\chi_v,\qquad
\mu_S=\mathbb E X_S=\sum_{v\in S}\frac{2\omega_v}{N},
  \qquad
g_S=\mathbf1_F\mathbf1_{\{X_{B\setminus S}=0\}},
  \qquad
f(S)=\int g_S.
```

All averages here are on the full time circle. Put $`X=X_B`$. On $`F`$, the condition $`X=0`$ means no hit from $`B`$. Indeed any shorter interval at a common center is contained in the elected one, and the winner cannot be in $`A`$ at these times. Thus

```math
f(\varnothing)=p_N(A\cup B),\qquad
f(B)=|F|,\qquad
f(S)\le f(\varnothing)+\mu_S.
```

## 1. An exponential penalty

Fix any $`a>1`$. Use either $`w(S)=\mu_S`$ or $`w(S)=2|S|/N`$. Choose a maximizer of

```math
f(S)e^{-a w(S)},\qquad S\subseteq B.
```

Then $`f(S)\ge\gamma e^{-2a}`$ and $`|S|/N\ge\gamma e^{-2a}/4`$ for large $`N`$ by comparison with $`B`$. For every $`T\subseteq S`$,

```math
\Pr(X_T=0\mid g_S=1)
  =\frac{f(S\setminus T)}{f(S)}\le e^{-a w(T)}.
```

This follows immediately from additivity of $`w`$ and the common election. Conversely for $`T\subseteq B\setminus S`$ one has $`f(S\cup T)\le e^{a w(T)}f(S)`$.

The first inequality even gives a bound for nonuniform tests. For any $`0\le q_v\le1`$,

```math
\mathbb E\left[\prod_{v\in S}q_v^{\chi_v}\ \middle|\ g_S=1\right]
  \le\prod_{v\in S}\big(q_v+(1-q_v)e^{-a w(\{v\})}\big).
```

Use $`0^0=1`$ and average over an independent $`T`$ including $`v`$ with probability $`1-q_v`$.

For the elected-mass penalty every $`v\in S`$ has

```math
\Pr(\chi_v=1\mid g_S=1)\ge 1-e^{-2a\omega_v/N}
  \ge(a-a^2/N)\Pr(\chi_v=1).
```

For the cardinality penalty the same lower bound holds with $`\omega_v`$ replaced by $`1`$ and the rightmost probability replaced by $`2/N`$. Thus an arbitrarily large fixed factor works simultaneously for each selected speed. The lower bound on the gap measure can become small as the factor grows. The test $`g_S`$ checks the winners in $`B\setminus S`$ with the original election, so it can ignore ordinary hits of these labels suppressed by erased winners.

## 2. A centered score

Use the cardinality penalty. Write $`g=g_S`$ and, for each $`v\in S`$,

```math
d_v=\frac N2\int \chi_v(t)\left(g(t)-\int g\right)\,dt.
```

For large $`N`$ all $`v\in S`$ obey $`d_v\ge (a-1)\gamma e^{-2a}/2`$ by §1. Consequently

```math
\int_{\mathbb T}g_S(X_S-\mu_S)
  =\frac2N\sum_{v\in S}d_v\ge c,
  \qquad c=(a-1)\gamma^2 e^{-4a}/4.
\tag{2}
```

More generally, whenever (2) holds for a deterministic $`S`$ and some fixed $`c>0`$, at least $`cN/4`$ labels in $`S`$ have $`d_v\ge c/4`$ since $`d_v\le\omega_v\le1`$ and $`\sum_{v\in S}d_v\ge cN/2`$. For each of them $`\omega_v\ge c/4`$ and the fraction of its elected hit length lying in $`F`$ with no hit among the retained winners is at least $`\int g+c/4`$. This implication uses only (2).

## 3. Uniform assignment on nearly all the selected times

For every $`\varepsilon>0`$ we may select another $`S`$ with $`|S|\gg N`$ and $`f(S)\gg1`$ such that

```math
\Pr(X_T=0\mid g_S=1)\le
  e^{-2a|T|/N}\left(1-\frac{|T|}{|S|+\delta N}\right)
  \quad(T\subseteq S),\qquad
0<\delta N\le\varepsilon |S|.
```

Here $`\delta`$ is fixed on a subsequence. In particular the cardinality bounds of §1 on individual labels and all $`T`$ hold with a possibly smaller fixed lower bound on $`f(S)`$. On the conditional time circle $`g_S=1`$ one can assign at most one active label of $`S`$ to each time, leaving at most an $`\varepsilon`$ fraction of times unassigned, so that each label gets exactly the same measure.

Indeed, optimize

```math
M_N(\delta)=\max_{S\subseteq B}
  \frac{f(S)e^{-2a|S|/N}}{|S|/N+\delta}.
```

Every maximizer satisfies the displayed probability estimate by comparison with $`S\setminus T`$. For each fixed $`\delta>0`$,

```math
\frac{\gamma e^{-2a}}{1+\delta}
  \le M_N(\delta)
  \le 2+f(\varnothing)/\delta.
```

Take limits simultaneously at $`\delta=2^{-j}`$ for integers $`j\ge0`$ on a subsequence. The positive limits are nondecreasing in $`j`$ and bounded. For $`j`$ sufficiently large and fixed we therefore have

```math
\frac{M_N(\delta/2)}{M_N(\delta)}
  < 1+\frac{\varepsilon}{2+\varepsilon}
```

for large $`N`$ on that subsequence. Evaluating the first maximum at the old maximizer shows that $`(|S|/N+\delta)/(|S|/N+\delta/2)`$ is bounded by the left side. Thus $`\delta N<\varepsilon |S|`$, and $`f(S)\ge \delta\gamma e^{-2a}/(1+\delta)`$.

Partition the conditional circle into its finitely many incidence patterns of the elected labels in $`S`$. Every set $`T`$ of labels meets patterns of conditional measure at least $`|T|/(|S|+\delta N)`$. By the fractional Hall condition we may assign to each speed $`1/(|S|+\delta N)`$ of conditional measure in incident patterns. Explicitly join a source to each label with this capacity, each label to all its incident patterns with capacity $`2`$, and each pattern to the sink with its conditional measure. For any cut putting $`T`$ of the labels on the source side, either a capacity-$`2`$ edge crosses or all the incident patterns are on that side. In the latter case the bound just proved supplies the missing cut capacity for $`T`$. Thus max-flow min-cut gives the assignment, and each pattern can be split by nonatomicity of time. The unused fraction $`\delta N/(|S|+\delta N)`$ is below $`\varepsilon`$ as required.

## 4. An inverse-size scale with polynomial gap measure

The arbitrary amplification also works on sublists of relative size comparable to its reciprocal, for an unbounded sequence of amplification factors. The selected times can have measure at least an inverse power of that factor. More precisely fix $`0<\varepsilon\le1`$ and $`K=\lceil4/\gamma\rceil`$. On a subsequence, for arbitrarily large **fixed** $`a`$ there are $`S`$ satisfying the uniform assignment conclusion of §3 and

```math
\frac{\varepsilon}{16a}\le\frac{|S|}{N}\le\frac1a,
  \qquad f(S)\gg_{\varepsilon,\gamma}a^{-K}.
```

They satisfy the probability estimate in §3, hence also the cardinality amplification for all selected speeds. The limit $`N\to\infty`$ comes after fixing $`a`$.

Put $`\delta_a=\varepsilon^2/(16a)`$ and optimize

```math
M_N(a)=\max_{S\subseteq B,\ s=|S|/N\le 1/a}
  \frac{f(S)e^{-2as}}{s+\delta_a}.
```

All subsets of a maximizer remain eligible, giving the claimed probability estimate with $`\delta=\delta_a`$. For each dyadic $`a=2^j\ge2`$ take limits $`M(a)`$ on a common subsequence. They exist after extraction since $`M_N(a)\le 2+f(\varnothing)/\delta_a`$. Also

```math
M(a)\gg_\gamma a^{1-K}.
```

Indeed erase each speed of $`B`$ independently with probability $`1/(2a)`$. Then $`\mathbb E_S f(S)=\int_F (2a)^{-X}\ge(\gamma/2)(2a)^{-K}`$ since $`\mathbb E X\le2`$. The probability of $`s>1/a`$ tends to zero by the variance bound on the number of erasures. Restricting to eligible $`S`$ loses $`o(1)`$ in the mean and the weight on this range is at least $`e^{-2}a/2`$.

The positive sequence $`M(a)`$ is bounded, so $`M(2a)\le(1+\varepsilon/16)M(a)`$ infinitely often. Fix such $`a`$. If a maximizer for $`M_N(a)`$ had $`s\le\delta_a/\varepsilon`$ it would remain eligible for $`M_N(2a)`$, giving

```math
\frac{M_N(2a)}{M_N(a)}
  \ge e^{-2as}\frac{s+\delta_a}{s+\delta_a/2}
  \ge (1-\varepsilon/8)(1+\varepsilon/3)
  \ge 1+\varepsilon/6.
```

This is impossible for large $`N`$. Thus $`s>\delta_a/\varepsilon=\varepsilon/(16a)`$. The lower bound on $`M(a)`$ and $`s+\delta_a\ge\delta_a`$ give the desired measure bound. The assignment proof in §3 applies unchanged.
