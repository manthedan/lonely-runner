# Several disjoint observers predict one winning return

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Suppose a common-start Lonely Runner list almost covers the circle without a short grid containing a positive proportion of its speeds. By [sparse prediction](../sparse-prediction/README.md), a low-energy sublist can predict a winning hit from its own earlier returns. Here any prescribed finite number of observers, using **pairwise disjoint samples** from that sublist, can all predict the same winning hit outside their combined sample. Their total sample size can be an arbitrarily small fixed fraction of the budget.

The proof uses [predictable recovery from sampled histories](../forecast/strict-sparse.md) at rates decreasing with speed. This lets the observations exclude every ordinary return in a prescribed time range around the target. There are two protocols below. The second makes all decisions at a common early time and allows speed-dependent observation intervals.

## 1. Lists and observations

Let $`V`$ consist of at most $`N`$ distinct positive integer speeds, with $`N\to\infty`$. Assume

```math
\Pr_{t\in[0,1)}\{\|vt\|>1/N\text{ for every }v\in V\}\to0,\qquad
  \sup_{g\in\mathbb N}|V\cap g[CN]|=o_C(N)\quad(C>0\text{ fixed}).
```

Use the [notation of Sparse prediction](../sparse-prediction/README.md#1-the-lists), including the original winners, their fractions $`\omega_v`$, the winning mass $`M_V`$ and additive energy $`E_+`$.

Use the [finite histories](../sparse-prediction/README.md#2-the-experiment) there with the same scale $`B`$, compact positive rational speed interval $`J`$, modulus $`d`$ and draw $`T`$ uniform on $`[0,d)`$ for all observers. For each observer use **only** the assigned speeds for its history. At each rational $`u`$ with any entries, observations bin the entries

```math
s=NB(T-u),\qquad (x,r)=(v/B,-dvu\bmod d^2),\qquad
x\in J,\quad dvu\in\mathbb Z.
```

The history uses capped counts of the resulting marks on finitely many bounded rational time intervals strictly before the decision offset $`q`$. Each observer can issue one forecast at the first accepting offset in a fixed finite list of rational offsets, or abstain. No observer receives any other observer's data or decisions.

Call the experiment active if at least one issues. For success, **all** observers must issue, with offsets $`q_i`$, and there must be a single center $`u`$ and speed $`v`$ satisfying

```math
\begin{gathered}
v\in W\setminus\bigcup_i U_i,\qquad v\text{ wins at }u\text{ in }V,\qquad
\omega_v\ge\alpha,\qquad x=v/B\in J,\\
|s|\le1/x,\qquad 0<s-q_i<\delta/x\quad\text{for every }i.
\end{gathered}
```

Here $`W`$ is the low-energy list and $`U_i`$ are the observing sublists. The score tests the actual original winning interval with the original budget $`N`$. In a control with independent time for scoring, success conditional on activity has probability at most $`\delta`$, by applying the [single-offset bound](../sparse-prediction/README.md#2-the-experiment) to the first issuing observer.

## 2. The result

**Theorem.** Every subsequence admits a further subsequence with $`B/N\to\infty`$, a list $`W\subseteq V`$ and constants $`c,D>0`$ satisfying

```math
E_+(W)=o(N^3),\qquad M_V(W)>c.
```

For every integer $`m\ge1`$, $`0<t\le1`$, $`0<\epsilon<1`$, $`\delta>0`$, $`L>0`$ and integer $`d_0\ge1`$ one can choose a fixed experiment as above and deterministic sublists

```math
\boxed{\quad U_1,\ldots,U_m\subseteq W\text{ pairwise disjoint},\qquad
  \sum_i|U_i|\le tN .\quad}
```

For all sufficiently large indices on this extraction,

```math
\Pr(\text{active})>c,\qquad
\Pr(\text{success}\mid\text{active})>1-\epsilon.
```

The threshold $`\alpha>0`$ may be chosen depending on $`c,\epsilon`$ alone. The offsets satisfy $`|q_i|\le D`$ and the successful common center may be required to have $`|s|\le D`$. Choose $`d`$ divisible by $`d_0`$. Before any history is formed, delete all entries satisfying

```math
\boxed{\qquad |s|\le D+L,\qquad d_0 v u\in\mathbb Z .\qquad} \tag{A}
```

In particular no ordinary return in this range can be used for prediction. For conventional half-open interval tests, one can enlarge the time range to have rational endpoints and ignore deterministic endpoint null events.

All caps, bins, rational cuts and time intervals, the modulus, decision offsets and Boolean rules are fixed independently of $`N`$ once the parameters have been chosen. The sublists can depend on the parameters and the finite list $`V`$. The constant $`c`$ and the low-energy list $`W`$ are fixed **before** all the parameters, including the number of observers and the precision. Disjointness of the sublists makes no independence assertion about the observations at the common time $`T`$.

## 3. A version using only earlier ordinary centers

One can instead use ordinary centers $`k/v`$ with $`k\in\mathbb Z`$. In this version all observations are available before rescaled time $`-D-L`$, and all observers report by that time. With the same probability bounds, the success criterion can require that all report **exactly the same rational offset**.

There is an explicit change of observation intervals in this version. A detector of index $`0\le j<d`$ may record the ordinary return at $`s'=NB(T-k/v)`$ in a prescribed bounded rational interval $`I`$ of the shifted coordinate

```math
s'+\frac{N j}{d x}\in I,\qquad x=v/B,
  \qquad r=-dk+j\bmod d^2. \tag{B}
```

For each $`v`$ the detector intervals are fixed before $`T`$ is drawn. Only binned, capped aggregates are given to the observer, exactly as in §1 using the shifted coordinate. The number of detectors and their data $`j,d,I`$ stay bounded. The shifts in (B) depend on the speed and can grow linearly with $`N`$. Thus this version does **not** assert a fixed advance with all observations in uniformly bounded intervals of the original $`s'`$ coordinate. In §2, entries with $`d_0vu\notin\mathbb Z`$ can occur arbitrarily close to the forecast.

## 4. Proof and checks

* [Sampling](sampling.md) verifies predictable recovery for speed-dependent sampling and bounds the deleted observations in (A).
* [Agreement](agreement.md) takes disjoint samples of the roots. All the observers can announce the same certain hit of the full low-energy process. A finite list of decisions for each observer and a common choice of sublists transfer this to the original lists.
* [Ordinary centers](ordinary.md) gives (B), the simultaneous reporting time and the common output offset.

The following checks concern finite identities. Use Python 3.10 or later with assertions enabled.

```sh
for f in check_*.py
do
    echo "$f"
    python3 -IB "$f" || exit 1
done
```
