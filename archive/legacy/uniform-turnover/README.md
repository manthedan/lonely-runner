# Speed restrictions, simultaneous returns and the distribution of hits

**AI-assisted preprint for independent review, 17 December 2026.** [Repository index](../../../README.md)

Suppose the bad intervals of a Lonely Runner list cover almost all times. We prove that a speed or divisibility condition can fail on slightly more than half the list and still locate an almost cover. At fine tolerances we obtain the corresponding fixed rational grid for simultaneous returns. We impose no restriction on short arithmetic progressions or on the sizes of the speeds. We also prove that the number of occupied distinct centers has no gaps in any limiting distribution.

Let $`V=V_N`$ consist of at most $`N`$ distinct positive integers. Use uniform time on the circle and write

```math
p_N(V)=\Pr(\|vt\|>1/N\text{ for every }v\in V),
```

where the norm denotes distance to an integer. An almost cover has $`p_N(V)\to0`$ as $`N\to\infty`$. Use the original $`N`$ on every sublist.

There is a single absolute constant $`0<\kappa<.001`$ in Theorems A and B. Write $`b=1/2+\kappa`$. The proof does not specify a numerical value of $`\kappa`$.

## 1. Simultaneous restrictions

**Theorem A.** Suppose $`V`$ almost covers and at most $`bN`$ speeds exceed the given cutoff $`B`$. Let $`Q`$ be the least common multiple of any family of positive integers $`q`$ each having at most $`bN`$ nonmultiples in $`V`$. The exceptions may differ between every pair of conditions.

For every sequence $`R_N\to\infty`$ and every sequence of positive integers $`L_N`$ eventually divisible by each fixed positive integer, write $`Q:L_N=Q/\gcd(Q,L_N)`$. Then

```math
\boxed{\displaystyle p_N\big(\{v\in V:v\le R_N B,\
  (Q:L_N)\mid v\}\big)\longrightarrow0.}
```

For $`|V|=N`$, each condition needs to hold on only $`(1/2-\kappa)N`$ speeds. For shorter lists the number of permitted failures stays the same. For a single divisor whose least prime factor tends to infinity we can take $`L_N`$ coprime to it, so the exact multiples alone almost cover. The [uniform ratio bounds](simultaneous.md#2-uniform-ratios) also compare the resulting speed and divisor thresholds with those at rank $`\lfloor .51N\rfloor+1`$.

## 2. Simultaneous returns

Put $`m=\lfloor .51N\rfloor+1`$. Let $`B_*`$ be the $`m`$-th smallest speed and $`g_*`$ the largest integer dividing at least $`m`$ speeds. Define

```math
\begin{aligned}
  \mathcal M_\rho&=\{\theta:\#\{v\in V:\|v\theta\|\le\rho\}\ge m\},\\
  \mathcal R_\rho&=\{\theta:\#\{v\in V:\|v\theta\|>\rho\}\le bN\}.
\end{aligned}
```

Both sets are periodic modulo one. Write $`\mathcal N_\delta(S)`$ for the closed $`\delta`$-neighborhood of $`S`$.

**Theorem B.** There are positive integers $`K,D`$ and a positive constant $`\eta`$, all absolute, such that for sufficiently large $`N`$ with $`p_N(V)\le\eta`$, the integers $`B_*,g_*`$ exist. With $`h_*=g_*/\gcd(g_*,D)`$ and $`0\le\rho\le1/(N(\log N)^K)`$, we have

```math
\boxed{\displaystyle
  \mathcal N_{\rho/(DB_*)}(h_*^{-1}\mathbb Z)
  \subseteq\mathcal M_\rho\subseteq\mathcal R_\rho
  \subseteq\mathcal N_{K\rho/B_*}((K g_*)^{-1}\mathbb Z).}
```

The nearest grid point $`r`$ in the upper inclusion is unique and more than $`(.01-\kappa)N`$ speeds satisfy $`v r\in\mathbb Z`$ and $`|v(\theta-r)|\le\rho`$. For positive $`\rho`$ in this range the measures in one period satisfy

```math
|\mathcal M_\rho|\asymp|\mathcal R_\rho|
\asymp\frac{\rho g_*}{B_*}\ll\frac\rho N.
```

## 3. The number of occupied intervals

There is a separate consequence of the new pair estimate. At each real center $`j/v`$ retain the widest interval when several intervals share that center. Let $`X(t)`$ be the number of retained intervals containing $`t`$. Thus $`p_N(V)=\Pr(X=0)`$.

**Theorem C.** The support of every limiting law of $`X`$ consists of consecutive nonnegative integers, possibly unbounded above. For each integer $`k\ge1`$ and each $`a>0`$, if $`\Pr(X<k)`$ and $`\Pr(X>k)`$ are at least $`a`$, then $`\Pr(X=k)\gg_{k,a}1`$ for sufficiently large $`N`$.

Whenever $`\mathbb E X\ge m>0`$, some two consecutive counts both have probability bounded below in terms of $`m`$. In particular there is an absolute $`c>0`$ such that $`\Pr(X=0)+\Pr(X=2)\ge c`$ for all sufficiently large $`N`$. Every almost cover has both $`\Pr(X=1)`$ and $`\Pr(X=2)`$ bounded below by positive absolute constants.

If every speed lies in $`[B,CB]`$ for some $`B>0`$ and fixed $`C\ge1`$, or if $`\max v/\gcd(V)\le CN`$, we have the additional estimate for every nonnegative integer $`j`$

```math
\Pr(X\le j)\Pr(X>j)\ll_C(\Pr(X=j)+1/N)^{1/200000}.
```

**Theorem D.** Give each retained center a signed weight of absolute value between $`\lambda`$ and one for some fixed $`\lambda>0`$, depending only on the reduced denominator. The sum of the occupied weights has no gap longer than one between support points of any limiting law.

For example, partition an almost cover into two groups each missing a positive proportion of times on its own. Assign each retained interval to the group of its speed. On a positive proportion of times the two groups have equal positive numbers of retained hits.

Theorems C and D hold more generally when some intervals are discarded using [monotone masks](weighted.md), still retaining at most one interval per center. For conclusions involving almost coverage the retained intervals must themselves almost cover.

## 4. Proofs

The [earlier divisor result](../tight-divisor/README.md) and [fixed grid result](../period-grid/README.md) allowed every fixed failure fraction strictly below $`1/2`$. Under a sparsity condition on short progressions, [the explicit divisor theorem](../near-half/README.md) and [the corresponding grid theorem](../period-grid/sparse.md) allow $`.50023N`$ failures. Here the gain beyond half applies to arbitrary lists.

* [One departure and one arrival](departures.md) bounds the expected number of pairs of intervals where one stops covering and the other starts covering over a small displacement. For $`s=\sum_{v\in V}\min(vh,2/N)\le1`$, averaging the displacement in $`[h,2h]`$ gives a bound $`O(s(s^{1/1000}+N^{-1/1000}))`$. The main step counts pairs whose reduced speeds sum to nearly a multiple of $`N`$.
* [A comparison at several times](transfer.md) applies that estimate inside a hole in the retained list. It proves the speed cutoff and single-divisor assertions.
* [Simultaneous restrictions](simultaneous.md) proves Theorem A and the bounded ratios by prime ordering.
* [A fixed grid](grid.md) first transfers approximate returns to a single rational direction, then uses Theorem A to prove Theorem B.
* [Changes with retained centers](weighted.md) extends the pair estimate to all membership changes at distinct retained centers. This gives the two consecutive values in Theorem C.
* [The distribution under size assumptions](counts.md) proves the quantitative estimate of Theorem C under a slightly more general condition.
* [A product estimate](product.md) sharpens the change bound when very few centers are retained on many speeds.
* [The support of the limiting law](gap.md) completes Theorem C at arbitrary heights by passing a hypothetical gap to a shorter list.
* [Signed counts](signed.md) proves Theorem D and the assertion about ties.

The theorems are asymptotic. They leave open both the general fixed grid at tolerance $`c/N`$ and the Lonely Runner conjecture.

## 5. Finite checks

Run all three scripts from this directory with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_departures.py
python3 -IB check_weighted.py
python3 -IB check_gap.py
```

The [departure check](check_departures.py) compares center enumeration with the difference lattice in 29,160 cases, covering 43,912 nonempty displacement classes and 56,342 contributing interval pairs. It also checks exponent comparisons in the graph argument and the elementary recurrence inequality on 1,001 counts. The [weighted check](check_weighted.py) covers 2,373 displacement residues, 1,365 Möbius coefficients, 15,516 same-side boundary tests and 420 comparisons of counts and changes. The [product and averaging check](check_gap.py) tests 383,955 displacement residues, 202,752 dyadic averaging cases and 100 random sublist calculations. These examples illustrate finite identities in the proofs.
