# Predicting a winning return from a low-energy sublist alone

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Suppose a list of integer speeds at a common start almost covers the circle by its bad intervals, and every short grid contains only a vanishing fraction of the list. [The principal-scale theorem](../principal-sparse/README.md) locates a sublist of low additive energy at the speed scale that finishes covering. [The forecast theorem](../forecast/README.md) shows that an ordinary hit can be predicted from earlier returns.

Here the **observations and the predicted hit both use the low-energy sublist alone**. The prediction succeeds on a winning interval in the original list, with confidence arbitrarily close to one and error arbitrarily small compared with that interval's radius. Its frequency stays bounded below along the extracted sequence as the confidence and accuracy improve.

## 1. The lists

Let $`N\to\infty`$, and let $`V`$ consist of at most $`N`$ distinct positive integers. Write $`\|\cdot\|`$ for distance to the nearest integer. Assume

```math
\Pr_{t\in[0,1)}\{\|vt\|>1/N\text{ for every }v\in V\}\to0,
  \qquad \sup_{g\in\mathbb N}|V\cap g[CN]|=o_C(N)
  \quad(C>0\text{ fixed}),
```

where $`[y]=\{1,\ldots,\lfloor y\rfloor\}`$. Every sublist uses the original $`N`$ and the same common starting point.

At a rational center $`u`$ the winner is the smallest $`v\in V`$ with $`vu\in\mathbb Z`$, when one exists. Let $`\omega_v`$ be the fraction of numerators $`j\bmod v`$ for which $`v`$ wins at $`j/v`$. Put

```math
M_V(W)=\frac2N\sum_{v\in W}\omega_v,\qquad
E_+(W)=\#\{(a,b,c,d)\in W^4:a+b=c+d\}.
```

## 2. The experiment

Use a fixed sublist $`W\subseteq V`$, scale $`B>0`$, positive integer $`d`$, and compact interval $`J\subset(0,\infty)`$ with rational endpoints. With $`T`$ uniform on $`[0,d)`$, at each rational center $`u`$ record a point at $`s=NB(T-u)`$ if it has any entries

```math
(x,r)=(v/B,-dvu\bmod d^2),\qquad
v\in W,\quad x\in J,\quad dvu\in\mathbb Z.
```

As in [Return history](../return-history/README.md), bin $`x`$ at rational cuts, keep $`r`$ separate and cap each multiplicity at a fixed positive integer. A history at offset $`q`$ consists of capped counts of points of each resulting mark in finitely many bounded half-open rational intervals with right endpoints strictly below $`q`$.

At each of finitely many increasing rational offsets $`q`$ a Boolean function of this history can issue a forecast if none has yet been issued. For $`\delta>0`$ and a minimum winning fraction $`\alpha>0`$, a forecast succeeds if some point has an entry satisfying

```math
\boxed{\quad
  v\text{ wins at }u\text{ in }V,\qquad \omega_v\ge\alpha,\qquad
  |s|\le1/x,\qquad 0<s-q<\delta/x.
  \quad}
```

In particular the witnessing return is ordinary, with $`d\mid r`$. The original-list test is used only for scoring. No candidate point, prospective mark, lattice data or slower-list information is supplied to the rule. The observation order is increasing $`s`$, as in [Forecast](../forecast/forecast.md#1-the-experiment).

With an independent time sample for scoring, the success probability conditional on issue is at most $`\delta |W|/N\le\delta`$. At fixed $`q`$, each speed's ordinary centers have expected density $`x/N`$ in the $`s`$ coordinate and the tested interval has length at most $`\delta/x`$.

## 3. The conclusion

**Theorem.** Every subsequence admits a further subsequence with scales $`B=B_N`$ satisfying $`B/N\to\infty`$, sublists $`W=W_N\subseteq V`$ and a constant $`c>0`$ such that

```math
\boxed{\qquad E_+(W)=o(N^3),\qquad M_V(W)>c .\qquad}
```

For every $`0<\epsilon<1`$ and $`\delta>0`$ there is a fixed finite experiment of §2, using these $`W,B`$, with $`\alpha>0`$ such that eventually on this subsequence

```math
\Pr(\text{issue})>c,\qquad
\Pr(\text{success}\mid\text{issue})>1-\epsilon.
```

The sublists and $`c`$ are chosen before $`\epsilon,\delta`$. The modulus, bins, time intervals, caps, offsets and rules can depend on both parameters. The minimum winning fraction $`\alpha`$ can be chosen depending on $`c,\epsilon`$ alone. In particular the observations can be confined to a compact speed ratio interval for each fixed experiment.

Equivalently the low-energy conclusion about $`W`$ can be expressed as $`o(N)`$ intersection with every generalized arithmetic progression of fixed rank and volume $`O(N)`$, uniformly at each fixed complexity, by [the progression equivalence](../progressions/README.md#1-separating-the-speeds).

**Finite corollary.** For $`0<\epsilon<1`$, $`\delta,\eta,H_0>0`$ there is an integer $`K\ge2`$ such that the following holds for $`N\ge K`$ when the missed measure is below $`1/K`$ and $`|V|\le N`$. Either some $`g[KN]`$ contains at least $`N/K`$ speeds, or there is an experiment with

```math
B\ge H_0 N,\quad E_+(W)\le\eta N^3,\quad M_V(W)>1/K,\quad
\alpha=1/K,\quad
\Pr(\text{issue})>1/K,\quad
\Pr(\text{success}\mid\text{issue})>1-\epsilon.
```

The modulus, count caps, numbers of bins, intervals and offsets, and absolute numerators and positive denominators of rational endpoints, cuts and offsets are at most $`K`$. The corollary follows by applying the theorem to any counterexamples with $`K\to\infty`$. This does not give an effective uniform bound on the complexity.

## 4. Proof guide

* [Extra observations](history.md) proves that a stationary auxiliary observation with zero entropy adds no predictive information to the strict past. This applies to the lattice data used to count structured hits.
* [Two processes](crossing.md) gives an orthogonality identity with observed process $`R`$ and a second process $`S`$ invisible to the observer. The [prime calculation](switch.md) works for either time order.
* [Candidate times](support.md) constructs the joint limit and shows that the structured pieces have countable possible time sets, avoided by the sparse process.
* [The covering argument](cover.md) suppresses sparse hits except those already certain in the sparse filtration. If no such hit were possible on the slow miss set, the conditional cost of the other pieces would exceed the original label budget.
* [Finite forecasts](transfer.md) announces a certain hit and checks the original winner test when returning to finite lists.

This is a necessary condition for an almost cover with no dense short grid. It does not exclude every such cover.

## 5. Checks

Run the following finite checks with Python 3.10 or later and assertions enabled.

```sh
for f in check_*.py
do
    echo "$f"
    python3 -IB "$f" || exit 1
done
```

The checks concern finite identities used in the proofs.
