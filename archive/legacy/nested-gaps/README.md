# Nested gaps in a stationary return process

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

A retained return process may have product intensity on pairs while its support has to cover the whole real line. A nested copy of the process then constrains the distribution of neighboring gaps. For one dyadic copy this gives a lower bound above $`1.54`$ on the winning mass at a single limiting speed. With both dyadic residue classes it gives a bound above $`1.60`$. We solve the relaxed problem for the gap density exactly and prove a **uniform strict improvement** in the process problem. We also give an inequality on arbitrary speed sublists, allowing a range of lengths and a positive uncovered portion.

## 1. A finite conclusion

Use at most $`CN`$ distinct positive integer speeds, for fixed $`C`$, and an almost cover

```math
V=H\sqcup Y,\qquad
\Pr\{\|vt\|>1/N\text{ for all }v\in V\}=o(1)
```

at uniform time modulo one. Use the [hypotheses of simultaneous occupancy](../joint-occupancy/README.md#1-the-hypotheses) on the two lists. Thus $`H`$ may be empty. In full, there are scales $`B,A`$ with $`A/B\to\infty`$, and positive integers $`G\le N^{C'}`$ for fixed $`C'`$, such that

* $`h/B`$ on $`H`$ and $`v/A`$ on $`Y`$ are tight in $`(0,\infty)`$, meaning that the counts outside a sufficiently large fixed compact range are at most $`\epsilon N`$ eventually for any prescribed $`\epsilon>0`$,
* $`d_h=G/\gcd(G,h)\le N^{o(1)}`$ uniformly on $`H`$ and $`\#\{h\in H:d_h\mid L_N\}=o(N)`$ for every integer sequence $`1\le L_N=N^{o(1)}`$,
* $`\#\{(v,w)\in Y^2:\max(v,w)/\gcd(v,w)\le JN\}=o_J(N^2)`$ for each fixed $`J>0`$.

Write $`\alpha_v(S)`$ for the fraction of numerators at speed $`v`$ for which $`v`$ is the least speed of $`S`$ at the rational center. Set

```math
m_N(S)=\frac2N\sum_{v\in S}\alpha_v(S).
```

Throughout, $`N`$ is the **original** parameter, including on sublists.

**Theorem 1.** Suppose for every fixed $`\epsilon>0`$ the number of fast labels with $`|v/A-1|>\epsilon`$ is $`o(N)`$. Use $`\beta=1/4`$ unconditionally. One may use $`\beta=1/2`$ if there are integers $`b_N`$ with

```math
\#\{v\in Y:\nu_2(v)\ne b_N\}=o(N). \tag{1}
```

There is $`\delta_C>0`$ with

```math
\liminf_N\frac{2|Y|}{N}
\ \ge\ \liminf_N m_N(Y)
\ =\ \liminf_N\frac2N\sum_{v\in Y}\alpha_v(V)
\ \ge\ m_\beta+\delta_C, \tag{2}
```

where

```math
1.5415257773<m_{1/4}<1.5415257774,\qquad
1.6008284187<m_{1/2}<1.6008284188.
```

In particular (1) requires more than four fifths of the budget on the faster list. The constants here come from a single dilation by $`2`$, with further dilations used for strictness. They are not asserted optimal for speed lists.

## 2. Arbitrary lengths

Keep the three bullet hypotheses, dropping the concentration at one speed. Let $`S\subseteq Y`$ with all $`v/A`$ on $`S`$ in a fixed compact subset of $`(0,\infty)`$. Pass to a subsequence on which the following limits exist,

```math
m=\lim_N m_N(Y),\qquad
\alpha=\lim_N\frac1N\sum_{v\in S}(v/A)\alpha_v(S)\,\delta_{v/A},
  \qquad \lambda=\int d\alpha>0.
```

For $`x`$ of probability law $`\alpha/\lambda`$ write $`L=2\lambda/x`$. In particular $`\mathbb E L=\lim_N m_N(S)`$. Use $`\beta=1/4`$, or use $`\beta=1/2`$ if (1) holds on $`S`$ and $`(b_N-\nu_2(v))_+`$ is tight on $`Y`$.

**Theorem 2.** At every $`0<Q<R`$ and $`0<c<1`$,

```math
m-\mathbb E\min(L,Q)\ \ge\
\min\!\left(1,\frac{R-Q}{(1-c)R}\right)\big(1-cR-C_\beta(c)R^2\big). \tag{3}
```

Here $`C_\beta(c)`$ is the [explicit finite sum](dual.md#1-a-density-inequality) below. In particular the right side can be made positive for every $`Q<m_\beta`$. If $`S`$ accounts for all the winning mass in the limit and $`L\le Q`$ almost surely, then $`Q\ge m_\beta`$.

The cost on the left includes both the mass lost by moving to the sublist and the length above $`Q`$ in its normalized process. The same inequality works on a countable collection of such sublists by taking their assertions separately.

## 3. Proof index

* [One or two dyadic copies](process.md) constructs the gap density $`f`$, proves the linear inequality $`f(s)\le 1-\beta+\beta f(s/2)`$ and relates the tail of gaps to the omitted length.
* [A sharp density bound](dual.md) proves (3), derives the constants in (2) and constructs optimizers for the relaxed inequality.
* [Strictness](strict.md) shows why a process cannot even approach the optimizing density. In every fixed short window there is a uniform positive frequency of short neighboring gaps.
* [Checks](checks.md) describes the exact finite tests.
