# Comparing two angle resolutions

[Main results and proof index](README.md)

We record a continuous form of [the assignment condition](../dense-completion/assignments.md#1-an-assignment-ratio). Let $`S\subset\mathbb T`$ be measurable with $`|S|\lesssim K/X`$ and $`K/X`$ saving a fixed power, for polynomial scales $`X,K\ge1`$. Use

```math
\begin{aligned}
  \mathcal C_{\mathcal D}(X)&=\bigcup_{(d,U)\in\mathcal D}\
    \bigcup_{a\bmod d} \{t:\|t-a/d\|\le U/X\},\\
  \mathcal A(S;X,K)&=\sup_{\mathcal D}
    \frac{X |S\cap\mathcal C_{\mathcal D}(X)|}
    {K+\sum_{(d,U)\in\mathcal D}dU}
\end{aligned}
```

over finite families of pairs of a positive integer $`d`$ and real $`U\ge1`$. We say the assignment bound holds if $`\mathcal A(S;X,K)`$ saves a fixed power.

As in [the discrete equivalence](../dense-completion/assignments.md#1-an-assignment-ratio), its failure is equivalent on a subsequence to assignments on measure $`\gtrsim K/X`$ of $`S`$ to reduced fractions with a common dyadic denominator range $`[Q,2Q)`$ and at most $`\lesssim K/(QU)`$ distinct denominators. Here $`QU\lesssim K`$, and at uniform scale $`U\ge1`$ the actual distances to those fractions multiplied by $`X`$ are $`\asymp_* U`$ or $`\lesssim1`$ at $`U=1`$. The proof is unchanged, replacing each point count by $`X`$ times measure. All choices may be made measurably by a fixed order.

## 1. Transfer

Suppose the assignment bound and measure upper bound at $`X,K`$ hold for a measurable set $`S^+`$ containing the $`\eta/X`$-neighborhood of $`S`$, where $`0<\eta\le1`$ and $`\eta\asymp_*1`$. Then the assignment bound for $`S`$ holds at any polynomial scales $`X',K'\ge1`$ with $`X'/X=K'/K`$.

Indeed for $`X'\le X`$ convert the assigned arcs to resolution $`X`$ by multiplying $`U`$ by $`X/X'`$. The same works when $`X'\ge X`$ for $`U\ge X'/X`$ in the new assignments.

Otherwise write $`r=X'/X>1`$ and take a hypothetical assignment on a set $`S_0`$ of measure $`\gtrsim K/X`$ at scale $`X',K'`$ with $`1\le U<r`$. Restrict to denominators of scale $`Q`$ each used on measure $`\gtrsim Q U/X'`$. This is possible by the count above. For each such denominator $`q`$, at least $`\gtrsim q`$ of its reduced numerators are used since the original arcs have radius $`\lesssim U/X'`$. Let $`E_q`$ be the intersection of $`S^+`$ with the arcs at these reduced fractions of radius $`C/X`$, with $`C\lesssim1`$ sufficiently large.

We have $`|E_q|\gtrsim\min(q/X,1)`$. Indeed each used numerator gives a point of $`S`$ within $`(C-1)/X`$, so its interval of radius $`\eta/(2X)`$ belongs to $`E_q`$ and these intervals have multiplicity $`\lesssim 1+q/X`$ by spacing. Since $`|S^+|\lesssim K/X`$ saves a power, this proves $`|E_q|\gtrsim q/X`$.

For distinct $`q,q'`$ we have $`|E_q\cap E_{q'}|\lesssim q q'/X^2`$. This is the [unequal-fraction count](../branch-paths/closure.md#1-overlap-of-rational-approximants). The differences are nonzero elements of the subgroup of order $`\operatorname{lcm}(q,q')`$, each of multiplicity at most $`\gcd(q,q')`$, so at most $`\lesssim q q'/X`$ pairs can intersect. Writing $`J=\sum_q |E_q|`$, Cauchy now gives

```math
J^2\lesssim(K/X)(J+J^2),\qquad
\sum_q q\lesssim X J\lesssim K
```

by absorption. The enlarged arcs therefore cover the retained subset of $`S_0`$ at resolution $`X`$ and cost $`\lesssim K`$, contradicting the original assignment bound on $`S^+`$.

## 2. Sources of the assignment condition

Let $`V_0\subset (Y_0/2,Y_0]`$ consist of at most $`N`$ positive integers, $`[Y_0]>1`$. Assume no translated progression of length $`\lesssim N`$ contains $`\gtrsim N`$ of them on any subsequence. Use $`0<[P]<1/2`$, and $`P_0\asymp_*P`$. Put $`X_0=Y_0 P_0`$ and $`K_0=X_0 P_0/N`$.

We use both parts of [the assignment lemma](../power-heights/projection.md#1-statement) with the [scale verification](../relative-heights/inputs.md#2-available-range). For a set $`S`$ as below and any polynomial $`X\ge1`$ with $`K=XP/N\ge1`$, the assignment bound holds at $`X,K`$, allowing passage to a large subset as specified. In applying §1 the ratio $`K/X`$ may always differ from $`K_0/X_0`$ by subpower factors, since this only changes the assignment bound up to such factors.

**Many hits.** Use radius $`1/P_0`$, and suppose after deleting one most populated center, the remaining count divided by $`N/P_0`$ tends uniformly to infinity on $`S`$. Then its whole $`1/X_0`$-neighborhood has the same property for radius $`2/P_0`$. Indeed in common real lifts all hits persist and a deletion in the enlarged set removes at most one of the original centers. This neighborhood has measure $`\lesssim P_0/N`$ by [the raw tail bound](../raw-center-tail/tail.md#1-statement), using arbitrarily small fixed losses since all scales are polynomial. It satisfies the assignment bound at $`X_0,K_0`$ by the hit test in the assignment lemma. Apply §1.

**A large residual.** Use $`G,Z,R`$ at multiplier scale $`P_0`$ in [the one-list setup](../relative-heights/inputs.md#1-one-list). Thus $`G`$ is a smooth sum of nonzero harmonics and $`R`$ minimizes its absolute value after optionally omitting a group of labels divisible by the denominator of a nearby rational. Suppose $`|R|\gtrsim1`$ on $`S`$ of measure $`\gtrsim P/N`$. We may retain a subset of measure at least $`|S|/2`$ satisfying the assignment bound.

Indeed let $`G_q`$ be the part of $`G`$ on labels divisible by $`q`$, so $`G_1=G`$. Then

```math
\sum_q\int |G_q|^2\lesssim P/N,\qquad
\sum_q\int\ \sup_{\|u-t\|\le1/X_0}
|G_q'(u)/X_0|^2\,dt\lesssim P/N.
```

For the first estimate apply Parseval, using the subpower multiplicity of nonzero products of a multiplier and a label, then sum over divisors of each label. The second follows from the same estimate for the first two derivatives divided by the respective powers of $`X_0`$, since all frequencies are $`O(X_0)`$. Apply the scaled Sobolev inequality on intervals of length comparable to $`1/X_0`$.

Retain half the set on which all the normalized derivative suprema are bounded by a common subpower. For sufficiently small $`\eta\asymp_*1`$ the entire $`\eta/X_0`$-neighborhood of this restriction has $`|G|\gtrsim1`$, so has measure $`\lesssim P/N`$. At any hypothetical assignment there at $`X_0,K_0`$, the additional ordinary-test requirement is $`|G-G_q|\gtrsim1`$ at subpower scaled distances from the assigned fractions of denominator $`q`$. This lower bound holds already at the nearby retained point. For $`q\le (Y_0/N)P_0 N^\theta`$ it is part of the minimum defining $`R`$, since the scaled distance is still subpower. For larger $`q`$ the omitted part is $`O(P_0 Y_0/(N q))=O(N^{-\theta})`$ by distinctness. Thus the derivative bound preserves both lower bounds in the neighborhood, choosing $`\eta`$ after the original lower bound on $`|R|`$. The assignment lemma excludes these assignments, and §1 finishes the transfer.
