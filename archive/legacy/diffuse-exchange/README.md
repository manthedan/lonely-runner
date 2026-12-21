# More than three quarters in finitely many speed ranges

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

An almost cover without a positive fraction on a linear grid must concentrate more than three quarters of its labels in a bounded number of intervals $`[B,2B]`$. Even the original winning intervals in those ranges must carry more than three quarters of the total available length budget. No restriction on the prime factors or on the height is needed.

## 1. Concentration

Use distinct positive integer speeds with $`N\to\infty`$, and uniform time $`t`$ modulo one. Write

```math
F_H(t)=1_{\{\|ht\|>1/N\ (h\in H)\}},\qquad p_N(H)=\mathbb E F_H.
```

Call $`V`$ an almost cover if $`p_N(V)\to0`$. The parameter $`N`$ stays the same on every sublist. At each rational center $`n/v`$ of $`V`$ the smallest speed giving that center wins. Write $`\alpha_v(V)`$ for the fraction of numerators modulo $`v`$ won by $`v`$. Put

```math
M_V(W)=\frac2N\sum_{v\in W}\alpha_v(V),\qquad m(V)=M_V(V).
```

Thus $`m`$ adds the winning lengths $`2/(Nv)`$, and $`M_V`$ uses the original winners even on sublists. Say that $`H`$ is **diffuse** if

```math
\sup_{B>0}|H\cap[B,2B]|=o(N).
```

**Theorem 1.** There are absolute $`\eta>0`$ and an integer $`l\ge1`$ with the following property. Suppose $`|V|\le N`$, $`V`$ almost covers and

```math
\sup_{g\in\mathbb N}|V\cap g[1,LN]|=o_L(N)
  \quad\text{for each fixed } L>0. \tag{1}
```

Here the grid uses integer indices starting at one. For all sufficiently large $`N`$ there is a union $`W`$ of at most $`l`$ dyadic speed ranges intersected with $`V`$ such that

```math
M_V(W)\ge3/2+\eta,\qquad |W|\ge(3/4+\eta/2)N. \tag{2}
```

A stronger form permits further exclusions. Consider a list $`S`$ which is the union of a diffuse part and a fixed finite number of parts $`T_i`$. Require $`h/B_i`$ tight in $`(0,\infty)`$ on $`T_i`$ for some $`B_i=B_{i,N}>0`$, and $`B_{i+1}/B_i\to\infty`$. Tightness here means that for each $`\epsilon>0`$ a compact interval contains these ratios except on at most $`\epsilon N`$ labels for all sufficiently large $`N`$. On each such part require the [denominator condition](../poisson-rows/README.md#1-the-law) for its own integer $`1\le G_i\le N^{C_i}`$ with $`C_i`$ fixed,

```math
\max_{h\in T_i} d_h\le N^{o(1)},\qquad
d_h=G_i/\gcd(G_i,h),\qquad
\#\{h\in T_i:d_h\mid D\}=o(N)\quad(1\le D=N^{o(1)}). \tag{3}
```

The last bound must hold for every such sequence of integers. Empty parts are allowed. We also allow approximation of $`S`$ by such sublists to within $`\epsilon N`$ deletions for each fixed $`\epsilon>0`$, with constants and parts depending on the tolerance.

**Theorem 2.** Under the same hypotheses on $`V`$, every such $`S\subseteq V`$ satisfies

```math
\liminf_N M_V(V\setminus S)\ge3/2+2\eta. \tag{4}
```

In particular any diffuse part has at most $`(1/4-\eta+o(1))N`$ labels. This improves [the earlier bound](../diffuse-speeds/README.md#3-the-general-condition) and removes its additional arithmetic hypothesis on the diffuse part.

## 2. Conditional pairs

Take two lists $`H,Y`$, each of size at most $`CN`$ for fixed $`C`$, with

```math
\#\{(v,w)\in Y^2:\max(v,w)/\gcd(v,w)\le LN\}=o_L(N^2)
  \qquad(L>0\text{ fixed}). \tag{5}
```

Use any fixed integer period $`D\ge1`$ for $`t`$, and two assignments as in [Pair amplification](../pair-amplification/README.md#1-the-lists). Each retains at most one label per center modulo $`D`$. The decision at $`n/v`$ may use $`v,\gcd(n,v)`$ and $`n/\gcd(n,v)\bmod D`$. Write $`\alpha_v,\beta_v`$ for the two fractions retained at $`v`$ over $`n\bmod Dv`$. Sum over ordered pairs using the first and second assignments at **different centers**, with real lifts,

```math
P(t)=\sum{}^* \Phi_{vw}(N(vt-n),N(wt-n')).
```

The tests are bounded between zero and one, supported in $`[-R,R]^2`$ for fixed $`R`$. They may be arbitrary rectangle indicators times coefficients, or a uniformly equicontinuous family. Both types allow dependence on $`N`$ and the ordered labels.

**Theorem 3.** Suppose either

* $`H`$ is diffuse, with no ordering requirement on $`H,Y`$, or
* $`H`$ is as for $`S`$ in Theorem 2 and $`\max H=o(\min Y)`$.

Use the evident conventions for empty lists. Then

```math
\begin{aligned}
  \mathbb E[F_H P]&\le p_N(H)\mathbb E P+o(1),\\
  p_N(H)&=e^{-m(H)}+o(1),\\
  \mathbb E P&=N^{-2}\sum_{v,w\in Y}\alpha_v\beta_w
    \int_{\mathbb R^2}\Phi_{vw}+o(1).
\end{aligned} \tag{6}
```

These statements persist when $`H`$ is replaced by a finite union of fixed positive integral dilates of its sublists. The first and second lists may intersect in the diffuse case. When the two roles are confined to speed ranges separated by a factor tending to infinity, the first comparison is an equality up to $`o(1)`$ if $`H`$ is the union of three parts respectively below, between and above those ranges, each separated from both ranges by factors tending to infinity.

## 3. Proof map

1. [Void probabilities and translations](shifts.md) treats several shifted copies, with a slow event allowed in the integral.
2. [A finite representation](model.md) replaces joint miss tests at integral dilations by observations of one Poisson process, with a window determined by the actual finite list. This permits the use of [prime exchange](../prime-exchange/README.md) without a common real scale.
3. [Pairs on opposite sides](between.md) handles the exceptional events when just one of the two labels is fast. It proves the unrestricted ordering assertion of Theorem 3.
4. [The mass outside the list](mass.md) proves Theorems 1 and 2 using the conditional estimates.

The proofs do not give an effective value of $`l`$ or $`\eta`$ and do not prove the conjectured clearance.

## 4. Finite checks

The [finite checks](check.py) use Python 3.10 or later with assertions enabled.

~~~sh
python3 -IB check.py
~~~

They test the rational-center volume identities, the shifted overlap estimate and the handling of two assignments in a lift. The limit arguments are separate.
