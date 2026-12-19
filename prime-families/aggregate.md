# Adding the row estimates

[Theorem](README.md) · [Transfer](transfer.md#2-the-exact-transfer) · [Rows](rows.md)

## 1. Replacing the residue conditions

Take any fixed signs $`e_p`$ and sum (5) with these signs, after the pruning of [Rows §1](rows.md#1-pruning-the-columns). We claim that we may replace $`1_{\{u_{px}=c_{pi}\}}`$ by $`1/p`$ at cost

```math
O(P^{1/2+5\tau} k^{-3/4}). \tag{9}
```

Write $`G^*,X^*`$ for the numbers of hits in the first and second enclosing counts on the target side. They satisfy

```math
\mathbb E G^*\ll 1/k,\qquad
\mathbb E[G^* X^*]\ll P/k,\qquad
\|G^*\|_{5/2}\ll1,\quad\|X^*\|_{5/2}\ll P. \tag{10}
```

Indeed the product at unequal centers has the product mean. At equal centers there is at most one second partner by election. The last two bounds follow from [the distinct-center tail](../ratio-root/unequal.md#1-statement), using its parameter $`\epsilon=1/4`$ and summing on dyadic levels above a sufficiently large constant times $`1`$ or $`P`$ respectively. They apply under interval and label deletions. In particular on the exceptional event of (8) the cost of both the old and the new expressions is smaller than any fixed negative power of $`P`$. Use Hölder with (10) and the deterministic bound $`T^*\le P^{1+\tau}`$ when any term remains.

For each first hit $`a`$ take $`A=\{p:a\sim p\}`$, belonging to the family in (1). This use of (1) also holds in the limiting laws. Indeed it is a support condition on finitely many membership bits read at each hit in a bounded window. Equivalently one may pass to the limiting law with hit counts split by those finitely many bit patterns, which vanish identically on the forbidden patterns.
The change for this hit inside the expectation is

```math
\frac1P\sum_i(r_i-\mathbb E[r_i\mid\mathcal Z])
\sum_{x:\ a\ne_* x} a_x(A)_i.
```

On the good event of (8) its absolute value is at most

```math
\frac{P^{(1+\tau)/2}}{P}
  \left(P^{(1+9\tau)/2}\sqrt{X^*}
  +k^{1/4} P^{4\tau} X^*\right).
```

Indeed apply Cauchy–Schwarz on columns and use (8) on all pairs in the squared norm. The estimate applies to **every** subset of second hits at the same time. In particular we can remove the common centers even though the removed set depends on $`a`$. Summing over $`G^*`$, using (10) and $`\mathbb E[G^*\sqrt{X^*}]\ll\sqrt P/k`$ by Cauchy–Schwarz gives (9). This saves a power since $`k\ge P^{2/3+\epsilon}`$ and $`\tau=\epsilon/100`$.

## 2. The remaining broad count

For each $`p`$ separately, the expression after the replacement is

```math
\frac1{p^2}\mathbb E[U_p R_p],\qquad
U_p=\sum_{\substack{a\sim p,\ x\sim p\\a\ne_* x}}1,\qquad
R_p=\sum_i M_{pi}(r_i-\mathbb E[r_i\mid\mathcal Z]).
```

Now $`U_p/P`$ has conditional mean $`O(1/k)`$ constant given $`\mathcal Z`$ by the sparse pair identity. It has bounded $`L^{5/4}`$ norm by (10). Hence [the broad interval bound (3)](../marked-profiles/broad.md#1-statement), allowing the ordinary column restrictions $`M_{pi}`$, bounds the last expression by

```math
O(k^{-1}P^{-1/(32D^2)})+O(P^{-3}).
```

Summing and combining with the pruning cost, (9) and (3) of [the transfer](transfer.md#1-initial-cuts) proves (2), for instance with $`c=\min(\tau,1/(32D^2))`$. The individual signs may be taken to match the original discrepancies since (8) holds for every fixed sign choice with the same bound on exceptional probability.
