# Removing translates from an almost cover

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Let $`V=V_N`$ contain at most $`N`$ distinct positive integers. At uniform time $`t`$ modulo one put

```math
p_N(E)=\Pr(\|vt\|>1/N\ \text{for every }v\in E)
  \qquad(E\subseteq V).
```

Call a sequence an almost cover if its miss probability tends to zero. We show that when a fixed number of translated arithmetic progressions account for sufficiently many labels of an almost cover, one can find an almost cover on a single grid of multiples starting at zero. At a separate explicit threshold we obtain a positive fraction on a grid.

## 1. Translated progressions

Let $`[x]=\{1,\ldots,\lfloor x\rfloor\}`$. Fix $`k\ge1`$ and $`C>0`$. For arbitrary positive integer steps $`g_i`$ and arbitrary integer translates $`h_i`$, possibly depending on $`N`$, put

```math
G=\bigcup_{i=1}^k (h_i+g_i[CN]),\qquad
D_i(T)=\{v\in\mathbb N:v\le T N g_i,\quad g_i/\gcd(g_i,v)\le T\}.
```

**Theorem A.** Suppose $`V`$ almost covers.

1. If $`|V\cap G|\ge(1/2-10^{-13}-o(1))N`$, then for **every** $`T_N\to\infty`$,

```math
\min_i p_N(V\cap D_i(T_N))\to0.
```

In particular for each $`H_N\to\infty`$ a grid of length at most $`N H_N`$ contains an almost-covering sublist. Its step divides one of the $`g_i`$ with quotient at most $`H_N`$.
2. If $`|V\cap G|\ge .482001N`$, then for a constant $`T`$ depending only on $`k,C`$ there is eventually an $`i`$ with

```math
\begin{aligned}
  |V\cap D_i(T)|&\ge .24175N,\qquad
    |V\cap(h_i+g_i[CN])|\ge .0095N/k ,\\
  Q_i:=\max\left(\frac{g_i}{\gcd(g_i,h_i)},
  \frac{|h_i|}{N\gcd(g_i,h_i)}\right)&\le T.
\end{aligned}
```

Here $`D_i(T)`$ is contained in one grid of length at most $`T\,T!N`$, taking $`T`$ integral.

If $`Q_i\to\infty`$ for every $`i`$, the upper limiting fraction captured by $`G`$ is at most $`1-y_*`$ with $`2y_*=1+y_*^4/2`$ and $`0<y_*<1`$. This includes $`h_i=g_i K_i`$ with $`K_i/N\to\infty`$. See [the general thresholds and finite formulations](applications.md#3-given-translated-arithmetic-progressions).

The first assertion removes the translates from the almost-covering sublist in the [averaged family result](../averaged-shifts/application.md#3-given-translated-arithmetic-progressions) and gives an explicit gain below half. The second assertion gives a separate threshold for a positive fraction on a grid.

## 2. Transverse labels

For the general result take a disjoint union $`V=S\sqcup W`$. Use the [tight family assumptions](costs.md#1-tight-families-and-winning-centers) on $`S`$. Thus $`S`$ consists of finitely or countably many parts with the [colored progression hypotheses](../colored-factors/README.md#1-presentations) on every fixed finite subsystem. At any tolerance one can omit a further number of labels below that tolerance times $`N`$ to use finitely many bounded windows

```math
v=(a_i B_i j+h_i^T k)/s,\qquad
|B_i j|+|k|\le C,\quad 1\le s\le C,
```

with integer indices and denominators. Use any fixed tight assignment as defined there. In a one-dimensional horizontal factor the labels of its zero layer $`k=0`$ are called linear. Write $`L`$ for all linear labels and $`A=S\setminus L`$ for all transverse labels, including those from higher-dimensional factors.

At every center $`n/v`$ elect the smallest speed there in $`V`$. Write $`M_V(E)=2\sum_{v\in E}\omega_v/N`$ with $`\omega_v`$ the fraction of centers won by $`v`$. For $`0\le x\le1`$ and $`u\ge0`$ put

```math
\Psi(x,u)=
\begin{cases}
  x(1-u),&u\le1-x,\\
  (1+x-u)_+^2/4,&u\ge1-x.
\end{cases}
```

**Theorem B.** For all such families,

```math
p_N(S)\ge\Psi(p_N(L),2|A|/N)-o(1).
```

If $`W`$ meets every fixed rational window of these presentations in $`o(N)`$ labels, then

```math
p_N(S)\ge\Psi(p_N(L),M_V(A))-o(1).
```

In either case if $`S`$ almost covers, then eventually one factor contributes more than $`.51N`$ linear labels and these linear labels alone almost cover. The factor may depend on $`N`$.

## 3. Proof and checks

* [The torus estimate](torus.md) gives an inequality for arbitrary integral forms transverse to a given event, by reduction to [the prime plane](../line-blocking/finite.md).
* [The phase comparison](phases.md) replaces the step and offset phases in fixed windows by independent uniform variables, with the original arbitrary index selections.
* [The election argument](costs.md) computes the total width in the independent model using the winning mass in the original list. We test first at a smaller radius and let the radius factor tend to zero.
* [The remainder estimate](pressure.md) extends [the averaged lower bound](../averaged-shifts/pressure.md#1-statement) to remainders containing further grids, unless one such part almost covers.
* [The applications](applications.md) use the [common-start torus theorem](../torus-lines/README.md#the-direction-that-almost-covers) for the final assertion of Theorem B. The explicit constants use the [two percent measure bound](../../../README.md#a-two-percent-gain-in-the-lonely-runner-problem) and the [5.5 percent measure bound](../../../gain55-preprint/README.md).

Run the [finite checks](check_reduction.py) with Python 3.10 or later.

```sh
python3 -IB check_reduction.py
```

The script tests 10,725 transverse pairs after substitution and integrates 360 two-dimensional examples by exact rational sections, including 47 equalities in the width bound. It checks 1,143 elections at three radii and the rational inequalities giving the displayed decimal thresholds. The asymptotic statements use the proofs above.
