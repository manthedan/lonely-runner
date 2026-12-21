# Two prime tests and one change of interval

[Statement and proof index](README.md)

Keep the [count laws and no-sole hypothesis](counts.md#3-the-limiting-law). Put $`\ell=1-g>0`$.

## 1. Averaging outside the structural classes

We claim

```math
a+r/2\ge1,\qquad
(1-a)(a+r+g)\le r^2. \tag{5}
```

We use [the prime averaging argument](../mixed-subcover/setup.md#4-the-sparse-mean) with [its polynomial-height version](../free-colors/README.md#4-prime-averaging). In particular $`\sigma<1`$ by the progression argument there. For each fixed $`k`$ choose the $`k`$ primes with sparse common-center covariances bounded by $`1/k`$ in that proof. Use subscripts $`p`$ to denote counts or indicators at the corresponding dilations. Condition on the ordinary and structured observations and the one-dimensional colors, including all $`e_p`$. In the resulting joint limit, with $`(B_p,b)`$ either $`(X_p,a)`$ or $`(Y_p,r)`$,

```math
\mathbb E\left[\left|\frac1k\sum_p(1-e_p)(B_p-b)\right|
  \ \middle|\ \text{observations}\right]\ll k^{-1/2}.
```

Indeed both restricted counts keep the same masks, and their covariances between primes are bounded by those of the full sparse lists. Also $`\mathbb E[(Y_p)_2\mid\text{observations}]=r^2`$.

For every fixed $`\epsilon>0`$ use [the horizontal test](../dilation-mean/mean.md#3-a-common-absence-event-in-the-structural-list) on $`P`$, with density measurable in the conditioning observations. Write $`D`$ for the event that **all** these prime dilations miss $`P`$. The weighted estimate is

```math
\mathbb E_{\mathrm{test}}\frac1k\sum_p (1-e_p)1_D
\ \ge\ \ell(1-\sigma-\epsilon).
```

This is (8) of the cited prime averaging argument with the arbitrary error parameter in the horizontal test. Every first-moment cost there is multiplied by $`\ell`$ and the test preserves $`\mathbb E_{\mathrm{test}}(1-e_p)=\ell`$ by independence of the ordinary data on $`P`$ from the one-dimensional observations.

At each $`p`$ the one-time no-sole condition holds almost surely, also after the change of law. On $`D`$ and $`e_p=0`$ it gives both

```math
X_p+Y_p/2\ge1,\qquad 2(1-X_p)\le(Y_p)_2.
```

Average the first inequality against $`(1-e_p)1_D`$. If $`1-a-r/2>0`$ its product with $`\ell(1-\sigma-\epsilon)`$ is $`O(k^{-1/2})`$. With the second inequality, when $`a<1`$ we get

```math
2(1-a)\ell(1-\sigma-\epsilon)
  \le \ell r^2 + O(k^{-1/2}),
```

dropping $`1_D`$ on the nonnegative pair count. Let $`k`$ increase and then $`\epsilon`$ decrease. Since $`2(1-\sigma)\ge a+r+g`$, these prove (5).

## 2. A test on the graph of counts

For nonnegative integer triples, join two vectors when exactly one coordinate changes by one unit. If $`r\ge3/8`$, every set $`I`$ of pairwise nonadjacent **allowed** states at $`e=0`$ satisfies

```math
\Pr\big(e=0,\ (X,Y,T)\notin I\big)
  \ge \frac{1-2g}{8}. \tag{6}
```

Allowed means $`X+T\ge1`$ or $`Y\ge2`$.

First $`a+r>5/4`$. This follows from (5) for $`r>1/2`$. On $`3/8\le r\le1/2`$ write $`b=a+r\ge1`$. If $`b\le5/4`$ then

```math
(1-a)b=(1+r-b)b\ge \tfrac54(r-\tfrac14)>r^2,
```

by monotonicity in $`b`$ and the two endpoint comparisons in $`r`$. This contradicts (5).

Choose a displacement $`\tau`$ losing expected winning mass $`1/4`$ from $`W,P`$ combined. At finite size the loss is the sum of $`\min(v\tau,2/N)`$ times the respective winning fractions. It is continuous on $`[0,2/N]`$ and reaches at least the sparse mean at $`2/N`$. In the countable presentation procedure use the actual finite classes with an increasing number of parts and fresh internal elections. The contribution of omitted parts to either endpoint and to the common counts is bounded by their omitted raw mean. At any center a longer elected interval can only add a common hit, requiring an added hit. Hence these displacement choices yield the claimed limiting loss.

Tightness follows by [the prefix test](counts.md#4-displacements). The raw fast mass in $`W,P`$ is at most their lost winning mass $`1/4`$ plus their entire raw minus winning discrepancy. Adding the full raw bound for $`G`$ gives a total at most $`1/4+2-a-r-t+o(1)`$, strictly below one in the limit.

Let $`D,A`$ count the departures and arrivals of elected intervals in $`W,P`$ combined. Conditional on the two $`G`$ indicators the [pair laws](counts.md#4-displacements) yield

```math
\mathbb E[D+A\mid e,e']=1/2,\qquad
\mathbb E[(D+A)_2\mid e,e']=1/4.
```

Here $`e'`$ is the later indicator. The two categories on an interval are disjoint. The inequality $`1_{\{n=1\}}\ge n-(n)_2`$ therefore gives probability at least $`1/4`$ of exactly one change, conditionally. On $`e=e'=0`$ this forces at least one endpoint outside $`I`$. Those two zero indicators have joint probability at least $`1-2g`$. The two endpoint laws coincide, proving (6).

We will use

```math
I=\{x+y+z\in\{1,4\}\}\cup\{(0,2,0)\}
```

intersected with the allowed states. The only neighbor of $`(0,2,0)`$ of total one is forbidden. This test addresses, for example, the pattern

```math
(1,0,0),\quad(0,0,1),\quad(0,2,0),\quad(2,1,1),\quad(4,0,0),
```

in which no state can be reached from another by a single arrival or departure.
