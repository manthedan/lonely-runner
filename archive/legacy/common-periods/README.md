# Approximate common periods of an almost cover

**AI-assisted preprint for independent review, 17 December 2026.** Suppose almost every time is bad at radius $`1/N`$. Consider a time at which many speeds are within $`1/(NX)`$ of a common return to zero. We show that all such times lie in small neighborhoods of a **single rational grid**, and one fixed sublist still almost covering has all those grid points as exact periods after the same small integer multiplication. The exceptional speeds at different times can be completely different.

[Transfer and sieve](transfer.md) · [Translated returns](returns.md) · [Gcd graphs](gcd.md)

## 1. Statement

Let $`N\to\infty`$, and let $`V=V_N`$ consist of at most $`N`$ distinct positive integers. For uniform $`t\in\mathbb R/\mathbb Z`$ put

```math
p_N(V)=\Pr(\|vt\|>1/N\text{ for all }v\in V).
```

Here the norm is distance to the nearest integer. An almost cover has $`p_N(V)\to0`$, and we keep $`N`$ unchanged on all sublists. There is no growth restriction on the speeds.

Let $`R=\log\log N`$. Take any $`1<X=X_N\le N`$ with

```math
\frac{\log X}{R^3\log R}\longrightarrow\infty. \tag{1}
```

For example $`X=\exp((\log\log N)^4)`$ suffices, as does $`X=N^\delta`$ for any fixed $`0<\delta\le1`$. Fix $`0<\epsilon\le1/2`$. The set of approximate returns is

```math
\mathcal A=\left\{\theta\in\mathbb R:
\#\{v\in V:\|v\theta\|>1/(NX)\}\le(1/2-\epsilon)N\right\}. \tag{2}
```

This bounds the **number of exceptions** even if $`|V|<N`$.

Write $`m=\lfloor0.51N\rfloor+1`$. For all sufficiently large $`N`$ an almost cover has at least $`m`$ speeds by [the common-start measure bound](../torus-lines/README.md#the-direction-that-almost-covers). Let $`B`$ be the $`m`$-th smallest speed and $`Q`$ the least common multiple of all integers dividing at least $`m`$ speeds. For every such list use the following multipliers, depending on $`X`$ alone. Set $`L_X=\log X,\ R_X=\log L_X`$, $`P_X=L_X e^{-\sqrt{R_X}}/R_X^3`$ and $`J_s=\lceil R_X^{3/2}\rceil`$, and put

```math
E_X=\prod_{p<P_X}p^{\lfloor 2R_X^3/(J_s\log p)\rfloor},\qquad
M_X=\prod_{p<P_X}p^{\lfloor 2R_X^3/\log p\rfloor}, \tag{3}
```

where $`p`$ runs over primes. In particular $`E_X^{J_s}\mid M_X`$ and $`\log M_X\le 2L_X e^{-\sqrt{R_X}}`$, so $`M_X=X^{o(1)}`$.

**Theorem 1.** Suppose $`V`$ is an almost cover. There is an explicit sublist

```math
U=\{v\in V:v\le B\log N,\quad Q/\gcd(Q,E_X^{J_s-1})\mid v\} \tag{4}
```

with $`p_N(U)\to0`$. One has

```math
Q E_X\le M_X B(\log N)/m. \tag{5}
```

For every $`\theta\in\mathcal A`$ take the nearest grid point $`r=r(\theta)`$ of $`(QE_X)^{-1}\mathbb Z`$. For all large $`N`$ it is unique and

```math
\begin{aligned}
  E_X B|\theta-r|&\le 1/(N X^{1-o(1)}),\\
  M_X v r&\in\mathbb Z,\qquad M_X v|\theta-r|\le 1/(N X^{1-o(1)})
  &&(v\in U).
\end{aligned} \tag{6}
```

Both estimates hold **simultaneously** for all the indicated $`\theta,v`$. In addition, for each such $`\theta`$,

```math
\#\{v\in V:vr\in\mathbb Z,\ |v(\theta-r)|\le1/(NX)\}
  >(0.01+\epsilon)N. \tag{7}
```

The sublist of $`V`$ satisfying $`v E_X r\in\mathbb Z`$ has more than $`0.51N`$ members and its avoidance tends to zero uniformly over $`\theta\in\mathcal A`$.

**Consequence for addition.** The rounding preserves all integer relations on these approximate returns with sum of absolute coefficients at most $`N^2`$. Indeed if $`\sum_i a_i\theta_i\in\mathbb Z`$ for $`\theta_i\in\mathcal A`$ then

```math
\sum_i a_i r(\theta_i)=\sum_i a_i\theta_i.
```

After multiplying by $`QE_X`$ the difference is an integer of magnitude at most $`N^2 Q/(NB X^{1-o(1)})=o(1)`$ by (5), (1) and $`M_X=X^{o(1)}`$.

The theorem does not give the same transfer for an arbitrary error $`o(1/N)`$, or force the full speed list into a short progression. In particular the prescribed multiplier in (6) can grow with $`N`$. It would be incorrect simply to keep a prescribed growing multiplier at every slowly shrinking tolerance. For example take $`V=\{1,\ldots,N\}`$, $`M=N^{o(1)}`$ with $`M\to\infty`$ and $`\theta=1/(N^2\sqrt M)`$. All speeds have distance at most $`1/(N\sqrt M)`$ at $`\theta`$, but only $`o(N)`$ have distance at most $`1/N`$ at $`M\theta`$. This list covers at the stated radius by the pigeonhole principle.

## 2. One return

We first work with any choice $`\theta=\theta_N`$ from (2). The main transfer is for a polynomially bounded almost cover.

**Lemma.** If $`V\subset[1,N^C]`$ for fixed $`C`$, then for every fixed $`0<\sigma<1`$ the sublist

```math
\{v\in V:\|v E_X\theta\|\le 1/(N X^{1-\sigma})\}
```

still almost covers.

[Transfer](transfer.md) proves this using [Translated returns](returns.md) and [Gcd graphs](gcd.md) for the distant phases. The proof averages over translates of the observation time. The small rational phases reduce to compatible residue tests, with a sieve at the centers carrying large conditional weight. A key detail is to use the already multiplied angle for the remaining phases. This lets the sieve handle external denominators beyond its own cutoff. For distant phases we analyze pairs in the second moment. The main arithmetic step forces exact agreement of rational approximations when many pairs have small reduced ratios and meet after a shift.

Now use [One polynomial height suffices, Theorem 1](../fixed-height/README.md) on the original almost cover. Take a sublist $`W`$ still almost covering with $`\max W/g\le N^C`$ for $`g=\gcd W`$. Apply the lemma to $`W/g`$ with angle $`g\theta`$. The exception bound passes to this list. We obtain a sublist of original speeds still almost covering with $`\|v E_X\theta\|\le1/(N X^{1-\sigma})`$. Write $`u_v`$ for the nearest integer to $`vE_X\theta`$ there.

Take independent uniform $`t,s\in[0,1)`$. At every row the hit at $`vt+s u_v`$ differs from that at $`v(t+sE_X\theta)`$ on a set of measure at most $`2/(N X^{1-\sigma})`$. The second time is uniform modulo one. Summing the errors shows that the integer rows $`(v,u_v)`$ almost cover the two-torus. By [the torus theorem for a common start](../torus-lines/README.md#the-direction-that-almost-covers), some line carries more than $`0.51N`$ rows and those rows still almost cover. Write its slope as $`E_X r`$. The speeds on this line have the same avoidance probability on the circle, since either evaluation of their common primitive row, on the torus or using just its nonzero first coordinate on the circle, is uniform in phase. We have

```math
v E_X r\in\mathbb Z,\qquad
v E_X|\theta-r|\le1/(N X^{1-\sigma}) \tag{8}
```

on the line. The denominator of $`E_X r`$ divides $`Q`$. Some speed on the line is at least $`B`$, giving the first bound of (6) with $`\sigma`$ in place of $`o(1)`$.

More than $`(0.01+\epsilon)N`$ speeds on this line satisfy the original tolerance in (2). For each of them $`u_v=E_X\operatorname{round}(v\theta)`$ since $`E_X/(NX)<1/2`$. Hence $`vr=\operatorname{round}(v\theta)`$, proving (7). In particular if a positive integer $`g_1`$ has at most $`(1/2-\epsilon)N`$ nonmultiples in $`V`$, apply this argument at $`\theta=1/g_1`$. There is an **actual multiple** of $`g_1`$ on the line. At this speed (8) forces $`r=1/g_1`$ exactly. Thus

```math
V\cap (g_1/\gcd(g_1,E_X))\mathbb Z
  \quad\text{still almost covers}. \tag{9}
```

This conclusion uses neither (4) nor (5). It applies to every almost-covering sublist with the same bound on its own exceptions.

## 3. One sublist for every return

Use the speed cutoff in [Fixed height, Scales](../fixed-height/scales.md) first to restrict to $`v\le B\log N`$, preserving almost coverage. Every prime power $`p^{k_p}`$ exactly dividing $`Q`$ divides at least $`m`$ of the original speeds, hence has at most $`0.49N`$ exceptions in any current list.

Apply the [simultaneous selection argument](../fixed-height/simultaneous.md) with (9) as the transfer and $`J_s-1`$ available levels. We spell it out to show that the smaller relaxation suffices. Put $`e_p=\nu_p(E_X)`$. The condition at level $`j`$ is $`\nu_p(v)\ge k_p-j e_p`$. Whenever some single condition at level one fails on more than $`2N/9`$ current speeds, apply (9) to $`p^{k_p}`$. This removes more than $`2N/9`$ speeds. After these steps no single condition at level one or above has more than $`2N/9`$ exceptions.

There is an order of the primes of $`Q`$ and $`1\le j\le J_s-2`$ for which on every prefix and every sublist the failure counts at levels $`j`$ and $`j+1`$ differ by $`o(N)`$. Indeed for each original speed give each prime a lifetime equal to the least nonnegative level at which its condition holds, with infinity if it never holds. Its first violating prime in a given order changes only when a finite strict record lifetime expires. Such a prime has $`e_p>0`$, so there are at most $`P_X`$ possible finite positive entries. In a random order of these entries the expected number of strict records is at most $`1+\log(1+P_X)`$ by summing the probabilities of being uniquely largest so far. Sum over speeds and average over the indicated levels. Since $`J_s/(1+\log(1+P_X))\to\infty`$, at most $`o(N)`$ speeds change their first violation at some common order and step. A discrepancy on any prefix requires such a change.

If the level $`j`$ conditions together have more than $`2N/9`$ exceptions, use the first prefix at which this happens, having at most $`4N/9`$ exceptions. Apply (9) to the product of $`p^{(k_p-j e_p)_+}`$ on this prefix. The survivors satisfy the level $`j+1`$ conditions there, so at least $`2N/9-o(N)`$ speeds are removed. Repeat until one final application to the whole product suffices. At most four steps removing $`2N/9-o(N)`$ or more speeds are possible in total. We can pad to a fixed number of steps by using the identity divisor. Hence almost coverage passes to the final list, which is contained in (4). This proves $`p_N(U)\to0`$.

In particular $`U`$ has at least $`m`$ distinct multiples of $`Q/\gcd(Q,E_X^{J_s-1})`$ in $`[1,B\log N]`$, giving (5) by $`E_X^{J_s}\mid M_X`$. By (5) the error in (8) using a speed at least $`B`$ is eventually less than half the grid spacing $`1/(QE_X)`$ for every fixed $`\sigma<1`$. Thus $`r`$ is the unique nearest grid point. Every $`v\in U`$ satisfies $`Q\mid v E_X^{J_s-1}`$, hence $`M_X v r\in\mathbb Z`$. Also

```math
M_X v|\theta-r|\le
  \frac{M_X\log N}{E_X N X^{1-\sigma}}.
```

By (1), $`\log N=X^{o(1)}`$. All conclusions for each fixed $`\sigma`$ hold uniformly over $`\theta`$, since a sequence of failing angles could have been used in §2. The nearest grid point is independent of $`\sigma`$. Letting $`\sigma`$ tend to zero sufficiently slowly proves (6), and the line in §2 proves the last assertion of Theorem 1.

## 4. Finite checks

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check.py
python3 -IB check_gcd.py
```

[Return checks](check.py) include 31,892 projected center laws, 10,262 direct comparisons with lifts, 7,003 projected congruences, 2,756 bounds for sieve patterns, 891 external prescriptions and 12,344 simultaneous divisibility tests. [Gcd checks](check_gcd.py) include 254,694 determinant classes, 30,000 rectangle edges, 3,328 truncations and 1,000 prime-power cases. These check finite identities used in the proof. Neither script establishes the asymptotic estimates.
