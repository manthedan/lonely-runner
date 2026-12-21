# Predicting a return time from earlier returns

[Main results and proof index](README.md)

This finite consequence uses [Return history](../return-history/README.md) and [Cluster pairs](../cluster-pairs/README.md) and the process theorems in [Predictable](predictable.md) and [Suppression](suppress.md). All speeds have a common start.

## 1. The experiment

For a list $`V`$ of at most $`N`$ distinct positive integer speeds, put

```math
p_N(V)=\Pr_{u\in[0,1)}\{\|vu\|>1/N\text{ for every }v\in V\}.
```

Fix $`B>0`$, an integer $`d\ge1`$ and a compact interval $`J\subset(0,\infty)`$ with rational endpoints. Use the finite experiment of [Return history](../return-history/README.md) §1. Take $`T`$ uniform on $`[0,d)`$. At each rational center $`u`$ that has an entry, record a point at

```math
s=NB(T-u).
```

The mark consists of all entries

```math
(x,r)=(v/B,-dvu\bmod d^2),\qquad
v\in V,\quad x\in J,\quad dvu\in\mathbb Z.
```

The observable mark bins $`x`$ at rational cuts, keeps $`r`$ separate and caps the resulting multiplicities. A history at offset $`q`$ uses capped counts of points of each observable mark on finitely many bounded rational time intervals strictly before $`q`$. Use the half-open boundary convention in that paper. Every such interval has right endpoint strictly below $`q`$.

Choose a finite ordered set of rational offsets $`q_1<\cdots<q_l`$. At $`q_i`$, a Boolean function of the history there may issue a forecast if none has been issued earlier. There is at most one forecast. The decision uses no observation of the prospective point or its mark. For a given accuracy parameter $`\delta>0`$, a forecast at $`q`$ succeeds if some later point has an entry $`(x,r)`$ satisfying

```math
d\mid r,\qquad |s|\le 1/x,\qquad
0<s-q<\delta/x. \tag{1}
```

Thus it predicts an ordinary return giving a hit at time zero. The prediction in the original time coordinate is within $`\delta/(Nv)`$ on the stated side. The experiment runs in the orientation of $`s`$ in [Return history](../return-history/README.md).

If the test for success is made on an independent copy, the conditional probability of success given that a forecast was issued is at most $`\delta |V|/N\le\delta`$. In fact, given any particular $`q`$, each speed has ordinary centers of expected density $`v/(NB)=x/N`$ in the $`s`$ coordinate, and the tested interval has length at most $`\delta/x`$. This gives the claim by summation. The estimate is uniform over all real values of $`B`$ and all histories.

## 2. Finite theorem

Let $`0<\epsilon<1`$, $`\delta>0`$ and $`H_0>0`$. Put

```math
r_\epsilon=1-\epsilon/4,\qquad
c_\epsilon=\frac1{25}(1-r_\epsilon)^{(2-r_\epsilon)/r_\epsilon}.
```

There exists an integer $`K\ge2`$ such that, if $`N\ge K`$, $`|V|\le N`$ and $`p_N(V)<1/K`$, at least one of the following holds.

* Some $`g\{1,\ldots,KN\}`$, with $`g`$ a positive integer, contains at least $`N/K`$ members of $`V`$.
* There is an experiment at $`B\ge H_0N`$ issuing a forecast with probability greater than $`c_\epsilon`$, and succeeding with conditional probability greater than $`1-\epsilon`$ given issue.

All count caps, numbers of speed bins, history intervals and decision offsets, the modulus $`d`$ and absolute numerators and positive denominators of all rational endpoints, cuts and decision offsets are bounded by $`K`$.

If $`|V|\le(1-\kappa)N`$ with $`0<\kappa\le1`$ fixed, the same theorem holds with $`c_\epsilon`$ replaced by $`\kappa/16`$. In that case $`K`$ may also depend on $`\kappa`$.

The accuracy can be arbitrarily small relative to the confidence and frequency. The bound on the history size and offset list is ineffective and can depend on the accuracy.

## 3. A predictable stopping time

Suppose a sequence violates the theorem with $`K\to\infty`$. Then it has no positive-density sublist in $`g[CN]`$ at any fixed $`C`$. By [Return history](../return-history/README.md) §§2–4 pass to the subsequence, retained sublists satisfying that paper's (A), and scales $`B_N`$ with $`B_N/N\to\infty`$ constructed there. The limiting speed measure has no positive rational atoms. We have the marked process $`X`$ of that paper with the hypotheses of [Predictable](predictable.md). The exact factorial moment measure used here is supplied by [Cluster pairs](../cluster-pairs/README.md) Theorem 2 on these retained sublists.

Use the ordinary hit window

```math
B_*=\{(s,C):R(C)>0,\ |s|\le R(C)\},\qquad
R(C)=\sup\big(\{1/x:(x,a)\in C,\ a\in\widehat{\mathbb Z}\}\cup\{0\}\big).
```

We have $`\eta(B_*)\le2`$, or at most $`2(1-\kappa)`$ under the stronger size assumption, by the raw root intensity bound. There is a real-shift invariant event $`E`$ of probability at least $`1/2-\log(3/2)>1/12`$ on which $`X(B_*)\ge1`$ almost surely, by §4 of [Return history](../return-history/README.md). This use requires no invariance of $`E`$ under dilation.

Let $`a_t=A(\{t\}\times (B_*)_t)`$ be the predictable mass of a hit at time $`t`$, where $`(B_*)_t`$ is the mark section. By [Suppression](suppress.md), on the law conditional on $`E`$, with probability at least $`(1-r_\epsilon)^{(2-r_\epsilon)/r_\epsilon}`$ there is some $`t`$ with $`a_t>r_\epsilon`$. Under the stronger size bound use instead $`a_t=1`$, whose probability of occurrence on this law is at least $`2\kappa`$.

Let $`c`$ be the required issue probability from §2 in the corresponding case. After multiplying by $`\Pr(E)`$, the probability in the original law of the stated occurrence exceeds $`2c`$ in either case. Choose a sufficiently large positive integer $`D`$ such that occurrence in $`[-D,D]`$ still has probability greater than $`2c`$. Take $`S`$ to be the first qualifying time in that interval, or $`D+1`$ if none exists. The number of qualifying times is finite almost surely, since $`A(B_*)`$ is finite. This selection does not use $`E`$.

The process $`\mathbf1_{\{S\le t\}}`$ is predictable on the time interval starting at $`-D-1`$. Indeed, the cumulative count of qualifying times is the integral against the predictable restriction of $`A`$ to $`B_*`$ of the qualification indicator divided by $`a_t`$, using zero if it does not qualify. This count is predictable, and one can add the deterministic fallback. Thus $`S`$ is a predictable stopping time. By compensation on its predictable graph,

```math
\Pr\{S\le D,\ X\text{ has a point in }B_* \text{ at }S\}
\ \ge\ r_\epsilon\Pr(S\le D). \tag{2}
```

In the stronger case the bound holds with one in place of $`r_\epsilon`$.

## 4. Finite decisions and transfer

Choose a compact rational speed interval $`J_0`$ large enough that the probability in (2) decreases by an arbitrarily small amount when requiring a witnessing ordinary root with $`x\in J_0`$. Indeed the restricted radii increase to $`R(C)`$ and $`\eta(B_*)`$ is finite. Any discrepancy due only to taking the supremum at the boundary has zero intensity by the Lebesgue time factor. Fix a positive number $`h<\delta/\max J_0`$.

Use the announcing theorem for predictable stopping times, for example [Siorpaes, Corollary 2.1](https://emis.de/ft/42109#page=3), with time shifted by $`D+1`$. It gives stopping times $`S_n<S`$ increasing almost surely to $`S`$. Choose a fixed $`n`$ large enough that up to arbitrarily small probability on $`S\le D`$ we have $`S-S_n<h`$. Also on $`S=D+1`$ we can require $`S_n>D+1/2`$ up to arbitrarily small probability. For this fixed $`n`$, round $`S_n`$ strictly upward to a rational grid of sufficiently small mesh, ignoring outputs beyond $`D+1/2`$. The probability of rounding up to $`S`$ or beyond on $`S\le D`$ is arbitrarily small since $`S_n<S`$ almost surely. Thus with arbitrarily small total error, the scheme issues exactly on $`S\le D`$ and then its output $`q`$ satisfies $`0<S-q<h`$. A witnessing root of (2) in $`J_0`$ satisfies (1).

For clarity, use the first grid time $`q`$ strictly exceeding $`S_n`$, so the decision at $`q`$ can use the event $`\{S_n<q\}`$. This belongs to the sigma field generated by the original process strictly before $`q`$, modulo null sets. Indeed take the union of $`\{S_n\le r\}`$ over rational $`r<q`$ and use the definition of the augmented filtration at each such $`r`$. Each of the finitely many decisions can therefore be approximated in probability by a finite history of the specified type. Use rational observation intervals wholly before $`q`$, increasing finite moduli by divisibility, speed bins with rational cuts, and increasing count caps, as in [Return history](../return-history/README.md) §5. Refine all decisions to common speed bins, modulus and caps. Enlarge the observed compact speed interval $`J`$ to contain $`J_0`$ and all speeds used by these tests. Ordinary root witnesses in $`J_0`$ remain ordinary in the refined system. Make the sum of the errors over the finitely many decisions arbitrarily small. Equations (1)–(2) and the original margin above $`2c`$ allow strict slack in both probability conclusions.

Pass this fixed finite experiment to the original lists using [Return history](../return-history/README.md) §§3.3 and 5. Only bounded time windows are needed, including the window for (1) since $`J`$ is compact in $`(0,\infty)`$. The binned observations converge with their grouped times. Rational speed boundaries are continuity cuts. All deterministic decision-time boundaries and the scoring boundaries $`|s|=1/x`$, $`s=q`$ and $`s=q+\delta/x`$ have zero intensity by the Lebesgue time factor. Therefore the probabilities of issue and issue with success converge. The removed labels do not affect any of these bounded windows with probability tending to one by the deletion estimate in that paper. Since $`B_N\ge H_0N`$ eventually and the experiment has fixed finite complexity, this contradicts the choice of sequence.

The conclusion concerns almost covers subject to the stated grid alternative. No prediction conclusion is asserted for an arbitrary sequence of lists.
