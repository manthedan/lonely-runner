# A low-energy remainder at the principal speed scale

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Suppose the bad intervals of a Lonely Runner list cover almost the whole circle. In the absence of a short grid containing a positive fraction of the labels, [the progression theorem](../progressions/README.md) forces a positive-density sublist of low additive energy. We locate such a sublist **among the comparable speeds that finish covering the circle**. Even if much slower speeds already leave a set of small positive measure, the comparable speeds cannot be approximated entirely by bounded-rank generalized arithmetic progressions of volume $`O(N)`$.

The main step is a conditional first moment on the lattice attached to a progression. The conditioning event can depend on all of the slower intervals. A translation of the progression can be arbitrarily large compared with the span of its increasing side lengths.

## 1. Definitions

Let $`N\to\infty`$ and let $`V`$ be a set of at most $`N`$ distinct positive integers. Use uniform time $`t`$ on the circle, writing $`\|\cdot\|`$ for distance to the nearest integer. For $`W\subseteq V`$ put

```math
p_N(W)=\Pr(\|wt\|>1/N\ \text{for every }w\in W),\qquad
E_+(W)=\#\{(a,b,c,d)\in W^4:a+b=c+d\}.
```

Use the same $`N`$ for every sublist. At each center $`n/v`$ of the intervals, the smallest label giving the center wins, retaining its interval of radius $`1/(Nv)`$. Write $`\omega_v`$ for the fraction of winning numerators modulo $`v`$, and

```math
M_V(W)=\frac2N\sum_{v\in W}\omega_v.
```

Election is always in the original list $`V`$. A selected hit means a hit of a winning interval. A raw hit can use any numerator.

For $`x>0`$ put $`[x]=\{1,\ldots,\lfloor x\rfloor\}`$. The two hypotheses on the original list are

```math
p_N(V)\longrightarrow0,\qquad
  \sup_{g\ge1}|V\cap g[CN]|=o_C(N)
  \quad\text{for every fixed }C>0. \tag{1}
```

## 2. Locating the remainder

**Theorem A.** Under (1) there is a scale $`B=B_N`$ with $`B/N\to\infty`$ such that every subsequence admits a further subsequence with disjoint sublists $`L,H\subseteq V`$ as follows.

* $`\max(L\cup\{0\})/B\to0`$,
* $`H`$ is tight at scale $`B`$, meaning

```math
\lim_{C\to\infty}\limsup_N
  \frac{|H\setminus[B/C,CB]|}{N}=0, \tag{2}
```

* $`\liminf_N M_V(H)>1`$, the selected hits of $`L`$ alone miss a set of measure bounded below, and the selected hits of $`L\cup H`$ leave measure $`o(1)`$ uncovered.

On this extraction there are constants $`C<\infty,\alpha>0`$ and sets

```math
\boxed{\quad
  W\subseteq H\cap[B/C,CB],\qquad |W|\ge\alpha N,\qquad
  \omega_v\ge\alpha\quad(v\in W),\qquad E_+(W)=o(N^3).
  \quad} \tag{3}
```

One may enlarge $`C`$ to have $`M_V(V\cap[B/C,CB])`$ bounded above one by a fixed positive margin on the extraction.

A low-energy set in (3) has $`o(N)`$ labels in every generalized arithmetic progression of fixed rank and volume $`O(N)`$, uniformly at each fixed complexity. Equivalently one can use this intersection property instead of the energy condition, by [the usual progression equivalence](../progressions/README.md#1-separating-the-speeds).

In particular a sparse-grid almost cover cannot have the following property. For every fixed $`C,\epsilon>0`$, every sublist of size at least $`\epsilon N`$ in some $`[B/C,CB]`$ has $`E_+\gg_{C,\epsilon} N^3`$ uniformly in the scale $`B`$. The conclusions do not exclude energy $`N^{3-o(1)}`$ on the sublist in (3).

## 3. A more general inequality

A sequence of lists is tight in progressions if for every $`\epsilon>0`$, all but $`\epsilon N`$ labels lie in a union of at most $`K_\epsilon`$ generalized arithmetic progressions of rank at most $`K_\epsilon`$ and volume at most $`K_\epsilon N`$ each. The constants are fixed independently of $`N`$. A progression has the form

```math
\{a_0+\textstyle\sum_{i=1}^d a_i j_i:0\le j_i<L_i,\ j_i\in\mathbb Z\},
```

with integer data and volume $`\prod_i L_i`$. We call a list sparse in progressions when its additive energy is $`o(N^3)`$.

**Theorem B.** Assume (1). Let $`B\ge1`$, and let $`L,H\subseteq V`$ be disjoint sublists with $`\max(L\cup\{0\})=o(B)`$ and (2), whose selected hits together leave measure $`o(1)`$ uncovered. Require

```math
\#\left\{(v,w)\in H^2:\frac{\max(v,w)}{\gcd(v,w)}\le J N\right\}
  =o_J(N^2) \quad(J>0\text{ fixed}). \tag{4}
```

Suppose $`|H|/N\to h>1/2`$ and $`|L|/N\to l`$. After further extraction partition each of $`L,H`$ into a part tight in progressions and a remainder $`R_L,R_H`$, respectively, sparse in progressions. Such partitions always exist. Write

```math
r_L=\lim |R_L|/N,\qquad r_H=\lim |R_H|/N,\qquad
m_L=\lim M_V(R_L),\qquad m_H=\lim M_V(R_H).
```

For every such partition with these limits,

```math
\boxed{\qquad
  (1-m_L)(1-h+r_H)\le l-r_L+m_H.
  \qquad} \tag{5}
```

In particular

```math
m_H\ge 1-h-l+(2h-1)r_L+(1-2r_L)r_H>0. \tag{6}
```

Indeed $`m_L\le2r_L`$ and $`r_L\le1-h<1/2`$. Both remainder densities cannot vanish since $`L\cup H`$ itself almost covers and would be tight in progressions, contradicting [the progression theorem](../progressions/README.md). These deductions of (6) use no quantitative lower bound on either remainder density.

For example, when $`|L\cup H|\le(1-\epsilon)N`$, (6) forces at least $`\epsilon`$ in original winning mass on the sparse remainder of $`H`$. At full budget it still places positive winning mass there even if a separate sparse remainder occurs among the slow speeds.

## 4. Proof guide

* [Selecting the band and the parts](bands.md) gives Theorem A from Theorem B, sets up the lattice presentations and spells out the dependencies on [Progressions](../progressions/README.md) and [Speed scale](../scale-mass/README.md).
* [The local flow](flow.md) states the conditional incidence result used for Theorem B. At the scale $`1/(NB)`$ slow events hardly change. In some lattice factors the horizontal directions produce a nontrivial unipotent flow. In the others only the offsets may move.
* [Position and residue](marginal.md) controls a marked point after forgetting the moving data. The large reduced ratios in (4) allow smoothing with congruences. A cap at each center is removed by uniform integrability.
* [Averages at a marked point](averaging.md) gives the prime identity and the calculation for the moving horizontal directions. We use the [prime correspondence on an incidence fiber](../progressions/incidence.md#3-mixing-a-prime-step-on-the-incidence-fiber).
* [Free offset columns](offsets.md) treats the remaining terms and finishes the conditional result. Two different prime contributions can pair only if one lattice frequency annihilates both extra prime lines.
* [The two coverage costs](pressure.md) proves (5). If the structured fast labels would leave a hole, the slow labels need to cover the corresponding part of the lattice model. We apply horizontal tests to both costs at once.

This is a necessary condition for almost coverage. Neither the unrestricted grid alternative nor the Lonely Runner conjecture follows here.

## 5. Finite checks

Run with Python 3.10 or later and assertions enabled.

```sh
for f in check_*.py
do
    echo "$f"
    python3 -IB "$f" || exit 1
done
```

These checks concern finite identities only.
