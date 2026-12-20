# A graph at minimal scales

[Main results and proof index](README.md)

[Statements](README.md) · [Rational candidates](branches.md)

## 1. The two exponents

Suppose [Lemma 3](README.md#2-graph-form) fails. As in
[the choice of a shortest counterexample](../dense-completion/entropy.md#1-two-minimal-exponents),
fix $`[h]`$, $`c>0`$ and a positive lower bound for $`[\ell]`$,
then minimize $`[P]`$ and at that exponent $`[\lambda]`$ for
$`\lambda=P/\ell`$. Both minima exist by diagonal selection,
using the subpower convention also in (1). Keep
$`\asymp_*\ell`$ labels at each row.

By [the completion theorem](../dense-completion/README.md#1-a-graph-lemma),
$`[P]>1/3`$. Thus

```math
K\lesssim P^m,\qquad K/X\lesssim P^{-2+\sigma},
  \qquad K/Y\lesssim P^{-1+\sigma}. \tag{2}
```

Moreover, for each fixed $`\rho>0`$, edges with a divisor
$`r_x\ge P^\rho`$ of the label $`p`$ prescribed at their row $`x`$
are fewer than $`K\ell`$ by a fixed power, uniformly in the choice
of the divisors. Indeed, otherwise a common range $`r_x\asymp R`$
occurs on $`\gtrsim K`$ rows with $`\gtrsim\ell`$ labels each. The
[row compression](../dense-completion/entropy.md#2-products-at-most-rows)
applies since $`K/Y\lesssim1`$, and
[the assignment comparison](../dense-completion/assignments.md#2-compression)
retains (1) at the same $`c`$. This contradicts minimality of $`[P]`$.

In particular, at all but an $`o(1)`$ proportion of ordered choices
of a row and two labels $`(p,q)`$ there, $`\gcd(p,q)\lesssim1`$.
This follows as in the cited compression argument by choosing a
first label with many such second labels and using the divisor bound.

We claim

```math
1\lesssim\lambda\lesssim P^\sigma. \tag{3}
```

Otherwise $`[\lambda]>\sigma[P]`$, so $`KP/(\lambda Y)`$ saves a
fixed power. Thus [the completion lemma](../dense-completion/completion.md#2-two-labels-at-a-row)
applies. Now the proof of
[the typical cell estimate (7)](../dense-completion/entropy.md#2-products-at-most-rows)
from that lemma uses just this comparison, the gcd estimate,
minimality of $`[\lambda]`$ and stability of (1) on restriction.
Its [conditional entropy argument](../dense-completion/entropy.md#3-conditional-entropy)
then gives $`[\lambda]=0`$, a contradiction.

## 2. Multiplicities

An edge $`(x,p,y)`$ means we use label $`p`$ at row $`x`$ to reach
bin $`y`$, which also denotes its midpoint. We take representatives
in $`[0,1)`$ and define the integer branch $`I`$ by

```math
p x-y=I+O(N^{o(1)}/Y).
```

By [the second moment estimate (2)](../dense-completion/completion.md#1-a-centered-estimate)
at scale $`X`$ the sum of squares of the edge counts per $`(p,y)`$
is $`\lesssim KP`$, since $`KP/X=K/Y\lesssim1`$.

Discard the edges with multiplicity at $`(p,y)`$ exceeding a
sufficiently large subpower times $`\lambda`$. The cost is less than
half the edges by this bound. Drop rows with too few remaining
edges and continue to use $`\asymp_*K`$ rows each with
$`\asymp_*\ell`$ labels, now with

```math
\#\{\text{edges at }(p,y)\}\lesssim\lambda,\qquad
\#\{\text{edges at }y\}\lesssim P\lambda. \tag{4}
```

The conclusion excluding common divisors still applies.
