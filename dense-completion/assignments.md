# Passing rational assignments to finer scales

[Main results and proof index](README.md)

[Statements](README.md) · [The two minima](entropy.md)

## 1. An assignment ratio

For a set of rows $`\mathcal T`$ and scales $`X,K`$, consider any
finite collection $`\mathcal D`$ of pairs $`(d,U)`$ with $`d\ge1`$ an
integer and $`U\ge1`$ real. Set

```math
\begin{aligned}
  \mathcal C_{\mathcal D}
  &=\bigcup_{(d,U)\in\mathcal D}\ \bigcup_{a\bmod d}
    \{t:\|t-a/d\|\le U/X\},\\
  \mathcal A(\mathcal T;X,K)
  &=\sup_{\mathcal D}
    \frac{\#(\mathcal T\cap\mathcal C_{\mathcal D})}
    {K+\sum_{(d,U)\in\mathcal D}d U}.
\end{aligned}
```

The cost of a family counts all numerators. We allow unreduced
fractions. We say the rows satisfy the assignment bound at $`c>0`$
if $`\mathcal A\lesssim N^{-c}`$.

We use the following equivalence on sequences with
$`\#\mathcal T\asymp_*K`$, for polynomial scales $`X,K`$. The
assignment bound holds for some $`c>0`$ precisely when no
subsequence admits the following data. There are $`\gtrsim K`$
rows with assignments to reduced fractions in a family

```math
t=a/q+u/X\bmod 1,\qquad q\in\mathcal Q\subset[Q,2Q],
  \qquad Q,U\ge1,\qquad
Q U\lesssim K,\qquad \#\mathcal Q\lesssim K/(Q U),
```

with $`|u|\asymp_*U`$ or $`|u|\lesssim1`$ when $`U=1`$.

Such data immediately violate the bound, using sufficient
subpower slack in $`U`$. Conversely failure gives on a subsequence
$`\gtrsim K`$ covered rows with $`\sum dU\lesssim K`$. Pick one
cover per such row and reduce the fractions. The resulting
denominators for each $`d`$ are among its divisors, so the total
cost after these changes remains $`\lesssim K`$. Now pigeonhole
dyadic ranges of $`q`$ and $`\max(1,|u|)`$, where $`|u|/X`$ is the
actual distance. The family for the chosen ranges has the stated
cardinality by its cost.

## 2. Compression

Suppose there are new rows $`\tau`$, separated by $`\gtrsim R/X`$,
each equipped with $`\gtrsim R^2`$ original rows $`t`$ from disjoint
groups. At each such $`t`$ suppose there is an integer $`r_t\asymp_* R`$
with $`\|\tau-r_t t\|\lesssim R/X`$. Then

```math
\mathcal A(\{\tau\};X/R,K/R^2)
  \lesssim\mathcal A(\mathcal T;X,K), \tag{8}
```

where $`\{\tau\}`$ denotes the set of new rows.

Indeed take an arbitrary family for the left side. For each
$`(d,U)`$ use at the original rows all $`(rd,C U)`$ as $`r`$ runs
over the $`\lesssim R`$ possible multipliers, with $`C\lesssim1`$
sufficiently large. Each covered new row gives $`\gtrsim R^2`$
covered original rows by lifting the approximant through $`r_t`$.
The total family cost increases by at most $`\lesssim R^2`$.
This proves (8) by including the constant terms in the denominators.

## 3. The dense case

Assume the [hypotheses of Lemma 1](README.md#1-a-graph-lemma)
with $`\ell\asymp_*P`$ and $`[P]>0`$. As in
[the dense graph lift](../odd-paths/dense.md), we can replace

```math
(N,Y,X,K,P)\longmapsto (NP,PY,PX,K,P).
```

Here are the verifications for the assignment condition.
The [lifting proof through (20)](../threshold-cubics/lift.md#3-lifting-and-new-occupancy)
uses no occupancy. Its two size bounds are $`KP/X=P^2/N\lesssim1`$
and $`KP/Y=P^3/N\lesssim1`$, valid at every subsequent step.
It gives $`\asymp_* K`$ new rows $`u`$ of spacing
$`\gtrsim1/(PX)`$ with $`\gtrsim P`$ multipliers each taking
them to $`\lesssim K`$ bins of width $`\asymp1/X`$.
At this selection, with fixed integers $`r_0\asymp_*P`$,
$`i`$ and $`1\le g\lesssim1`$, we have

```math
t=r_0 u+i/g\bmod 1
```

an original row of multiplicity $`\lesssim1`$. A cover of $`u`$ at
$`(d,U)`$ therefore gives one at $`t`$ with $`(gd,C U)`$, for a common
$`C\lesssim1`$ sufficiently large. Both multiplicity and cost
change by at most subpower factors. Thus

```math
\mathcal A(\{u\};PX,K)
  \lesssim\mathcal A(\mathcal T;X,K).
```

A power saving persists under the change of base.

Iterate a sufficiently large fixed number of times to have
$`K^2/X`$ saving a fixed power in the final notation.
For some fixed $`c>0`$ we still have the assignment bound
at $`c`$, and may require $`K^2N^{2c}=o(X)`$. For dyadic
$`Q,U\ge1`$ with $`QU\le K N^c`$, let $`n_q`$ count rows
within $`U/X`$ of a reduced fraction of denominator
$`q\in[Q,2Q]`$. There is at most one such fraction per row
by spacing of distinct fractions. Hence $`\sum_q n_q\lesssim K`$,
and $`n_q\lesssim QU`$ by row spacing.

On the denominators with $`n_q\ge QU N^{-c/2}`$, let the sum of
$`n_q`$ be $`M`$. The family of pairs $`(q,U)`$ at these denominators
has cost at most $`2M N^{c/2}`$ and covers $`M`$ rows. Thus
$`M\lesssim N^{-c}(K+2M N^{c/2})`$, giving $`M\lesssim K N^{-c}`$.
On the remaining denominators use the threshold itself. Together

```math
\sum_q n_q^2\lesssim K Q U N^{-c/2}.
```

We can pass from dyadic to arbitrary scales by boundedly many
bands, doubling the offset bound and decreasing $`c`$.
This is [the occupancy hypothesis](../odd-paths/setup.md#1-graph-data)
by its reduced denominator form. Now [the dense case](../odd-paths/dense.md)
applies at these final scales, a contradiction.
