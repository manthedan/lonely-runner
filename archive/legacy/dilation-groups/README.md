# Conditional pair moments averaged over dilations

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

A sparse list can be tested at many integer multiples of the same random time. We prove concentration of both its winning count and its ordered pair count after averaging over suitable dilations. The test probability may depend on the entire set of dilations through ordinary unmarked lattice observations. In particular it can give high weight to events of very small original probability.

The proof uses a condition on shared rational centers. It includes the case where the total loss of winning length from shared centers tends to zero, and allows larger losses within groups of bounded rational ratios.

## 1. Theorem

Let $`N\to\infty`$ and let $`W\subset[1,N^C]`$ consist of at most $`N`$ distinct positive integers for fixed $`C`$. Suppose

```math
\begin{aligned}
  E_+(W)&=\#\{(a,b,c,d)\in W^4:a+b=c+d\}=o(N^3),\\
  \#\{(v,w)\in W^2:H(v,w)<N^{b-\eta_N}\}&=o(N^2),
    \qquad H(v,w)=\max(v,w)/\gcd(v,w)
\end{aligned}
```

for some $`\eta_N\to0`$. Here $`b=2.704189443\ldots`$ is the [five-prime exponent](../three-omissions/README.md#1-weighted-triples).

At a rational center $`n/v`$ the least speed in $`W`$ having that center wins. Write $`\omega_v`$ for the fraction of numerators modulo $`v`$ won by $`v`$. Take finitely many families of intervals $`I=(I_v)_{v\in W}`$ in a fixed $`[-K,K]`$, possibly empty, varying arbitrarily with the labels and with $`N`$. Define

```math
\begin{aligned}
  X_I(s)&=\#\{(v,n):v\in W,\ n\in\mathbb Z,\
    N(vs-n)\in I_v,\ v\text{ wins at }n/v\},\\
  Y_{I,L}(s)&=X_I(s)X_L(s)-X_{I\cap L}(s),\\
  m_I&=\lim_{N\to\infty}\frac1N\sum_{v\in W}\omega_v|I_v|,
\end{aligned}
```

taking subsequences for the means. Thus $`Y_{I,L}`$ counts ordered pairs of distinct winners.

**Condition on shared centers.** Partition $`W`$ into groups $`c`$. For a fixed finite set $`A\subset\mathbb N`$, each group must be of the form $`b_c A_c`$ with a positive integer $`b_c`$ and $`A_c\subseteq A`$. Assume

```math
\frac1N\sum_{v\in W}
  \frac1v\#\{0\le n<v:\ \exists\,w<v\text{ in a different group with }v\mid nw\}
  \longrightarrow0.
```

It suffices that for each $`\epsilon>0`$ this description holds on a sublist omitting at most $`\epsilon N`$ labels, with $`A`$ depending on $`\epsilon`$, on a further subsequence of every subsequence. The counts and winners still use the original list.

In particular take singleton groups if the losing mass

```math
\frac2N\sum_{v\in W}(1-\omega_v)
```

tends to zero. We do not assume almost coverage.

**Dilations and limiting laws.** Take any finite nonempty sets $`J_l\subset\mathbb N`$ satisfying

```math
|qJ_l\triangle J_l|/|J_l|\longrightarrow0
  \quad\text{for each fixed }q\in\mathbb N.
```

Here $`\mathbb N`$ consists of positive integers. For example one may take all products of the first $`l`$ primes with each exponent between zero and $`l`$. Each fixed multiplier translates finitely many exponents by fixed amounts, losing a vanishing fraction at the boundaries.

At each fixed $`l`$ first take any joint weak limit as $`N\to\infty`$ of the counts at the times $`jt`$, $`j\in J_l`$, and any ordinary unmarked lattice observations $`Z`$ allowed by [Conditional second moments](../joint-moments/README.md#1-statement). This includes offsets and all fixed congruence levels. Use uniform time modulo $`N!`$ for the observations. Change the limiting probability by any nonnegative density of integral one measurable in $`Z`$ alone. Write $`\mathbb E_l`$ for expectation under this test probability. The observations and density may depend on $`l`$.

**Theorem.** In these limiting laws, as $`l\to\infty`$,

```math
\begin{aligned}
  \mathbb E_l\left|\frac1{|J_l|}\sum_{j\in J_l} X_I(jt)-m_I\right|
  &\longrightarrow0,\\
  \mathbb E_l\left|\frac1{|J_l|}\sum_{j\in J_l} Y_{I,L}(jt)-m_I m_L\right|
  &\longrightarrow0.
\end{aligned}
```

Thus the error in either moment identity still tends to zero when integrated over any event in the joint law, including an event depending on arbitrary additional marks. This last conclusion uses one common event for the whole average.

## 2. Proof map

* [Cross moments](groups.md#2-the-cross-moment-at-two-dilations) identifies the covariance of counts at times $`jt,kt`$ after conditioning on $`Z`$. Assigning each group randomly to one of the two dilations treats the pairs from different groups. Common centers within one group give the remaining term.
* [The radial model](groups.md#3-realizing-the-covariance-by-radial-functions) represents these covariances by inner products on a real coordinate and the finite adeles. The real coordinate records the error, while the finite coordinate records divisibility of the numerators.
* [Separating the real dilation](spectral.md) is a spectral lemma. In this model every bounded operator commuting with positive rational dilations also commutes with real dilations in the error coordinate alone. We prove this by recovering the real frequency from a sequence of random phases at the primes.
* [Averaging with an event](groups.md#4-averaging-with-an-event) produces just such an operator. Shrinking both error windows multiplies a second factorial moment by the square of the scale in the unweighted formula. Any discrepancy on the event would scale by just the first power. Nonnegativity then forces the discrepancy to vanish. A final [deletion argument](groups.md#5-deletions) permits the approximation condition in §1.

## 3. Exact checks

Run with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_groups.py
python3 -IB check_spectral.py
```

The [group check](check_groups.py) verifies 4,725 radial identities and their common dilations, enumerating 170,268 common centers. It also checks 6,144 pairs from different groups, 35,968 pullbacks and 16,320 assignments. The [spectral check](check_spectral.py) includes 54 prime moment calculations, 486 geometric shifts and 15 rational translations of exponent boxes. These exact checks illustrate the finite calculations. The spectral identification and the limits in the theorem are proved in the two chapters.
