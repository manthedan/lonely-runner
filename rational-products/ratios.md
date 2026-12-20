# Two very short multipliers

[Statements](README.md) · [The square estimate](square.md)

We complete the contradiction to (5). Keep the set $`E`$, functions (12) and the assignment $`a/q`$ retained in [On the arcs](ordinary.md). Take $`\epsilon=1/1000`$ in [Lemma 2](square.md).

## 1. Two arrays indexed by divisors

Let $`b`$ range over distinct subproducts, including one. After replacing rows in $`\mathcal S`$ by (12), group by $`b`$ to obtain

```math
\sum_b \mu(b) C_b(t) D_b(t).
```

Here $`C_b`$ uses (12) in role 1 with the condition $`l\mid m`$ replaced by the coefficient $`\sum_{d\mid m,\ b\mid d}\zeta_d`$. The row $`D_b`$ uses role 2 with the condition $`b\mid m`$. We use the same assigned denominator for both. Each multiplier thus carries a vector of coefficients with norm $`\lesssim_D1`$, by the divisor bound.

The two arrays have squared norms integrated over $`E`$ bounded by $`\lesssim_D P/N`$.

The all-multiplier arrays on the full circle have squared norms at most $`\lesssim_D P/N`$ by Parseval, using at most $`D^{o(1)}`$ representations $`m v`$ of each nonzero frequency. On $`E`$ we also have the errors from (12) and (10) for replacing the original full rows by (12) bounded by $`O(D^{-90})`$ per $`l`$. The errors before (10) for exceptional rows were removed in the construction of $`E`$. Grouping those errors costs at most $`D^{2+o(1)}`$, which is negligible. This proves the bound for the two arrays.

The portions with $`L=P_i/f\ge D^\epsilon`$ have squared norm integrals $`\lesssim_D (P/N)D^{-\epsilon/2}`$, by the dyadic sum of Lemma 2 with both signs. Cauchy–Schwarz therefore allows us to remove these portions in the array product at cost $`o(|E|D^{-o(1)})`$, with a fixed power saving in $`D`$ relative to $`P/N`$. We obtain

```math
\int_E\left|
\sum_{m_1,m_2}\prod_{i=1,2}\psi_i(m_i/P_i) F_i(m_i t)
\sum_{\substack{d\mid m_1\\(d,m_2)=1}}\zeta_d
\right|dt\gtrsim_D P/N,
\tag{19}
```

where in each row we retain the small portions with $`P_i/(|m_i|,q)\le L_*`$ and $`P_i/(|m_i|,q)<D^\epsilon`$. Indeed the coefficient in (19) follows by recombining the $`\mu(b)`$, since the multiplier restrictions do not depend on $`b,d`$.

## 2. Ratios and branches

There are $`\lesssim_D D^\epsilon`$ remaining choices of each $`m_i`$ for any one $`q`$, by counting $`f\mid q`$ and the possibilities for $`n_i=|m_i|/f`$. Each $`n_i\ll D^\epsilon`$. The coefficient from the sum over $`d`$ is bounded by $`D^{o(1)}`$. By (5) and (19), for a set of measure at least $`D^{-3\epsilon}P/N`$ there is a pair of multipliers with nonzero coefficient and

```math
|F_1(m_1t)|,\ |F_2(m_2t)|\ge D^{-3\epsilon}.
\tag{20}
```

Here the omitted pairs where one factor is too small would contribute at most $`\lesssim_D D^{-\epsilon}P/N`$.

Write $`m_2/m_1=k/l`$ in lowest terms with $`l>0`$. Then $`l\gtrsim_D D`$ since some $`d`$ of that size divides $`m_1`$ and is coprime to $`m_2`$. For fixed $`m_1`$ put $`s=m_1 t\bmod1`$. On the event in (20), $`s`$ is within $`\lesssim1/N`$ of a reduced fraction with denominator

```math
r=q/(q,m_1)\lesssim N^{3/8}.
```

Indeed the fraction is $`m_1a/q`$ and the assertions follow by (7)–(8) and $`n_1\ll D^\epsilon`$. Such a fraction is unique by spacing, using the weaker subpower bounds in these two comparisons. Thus $`r`$ is specified by $`s`$. Moreover $`|k|\mid n_2 r`$, since $`|m_2|\mid n_2 q`$ and $`q=r(q,m_1)`$. Consequently for fixed $`m_1,s`$ there are $`\lesssim_D D^\epsilon`$ possible $`k`$ by the divisor bound. There are $`\lesssim_D1`$ choices for $`l`$ since $`l\mid m_1`$.

At fixed $`m_1,s`$ the original $`t`$ ranges uniformly over $`|m_1|`$ inverse images, without any restrictions yet. For fixed $`k,l`$, the second angle is then uniform on a coset of the subgroup of order $`l`$. On such a coset the average of $`|F_2|^2`$ is at most

```math
D^{o(1)} W_l,\qquad
W_l=N^{-2}\#\{v,w\in V_2:l\mid v-w\}.
```

This follows by expansion. For $`l\le C P_1`$ we have $`\sum_l W_l\lesssim_D1`$ by the divisor bound away from $`v=w`$ and $`P_1/N=o(1)`$ on the diagonal.

Thus at most $`D^{20\epsilon+o(1)}`$ denominators have $`W_l>D^{-20\epsilon}`$. Each such $`l\gtrsim_D D`$ divides $`O(P_1/l)`$ candidate first multipliers.
 Since the first condition of (20) has measure $`\lesssim_D D^{6\epsilon}/N`$ per multiplier, these denominators cost $`\lesssim_D D^{26\epsilon-1}P/N`$.

For all remaining $`l`$, given $`m_1,s`$, at most a proportion $`\lesssim_D D^{-14\epsilon}`$ of all inverse images meet the second condition of (20) for a fixed $`k,l`$. Sum over the indicated choices, integrate over $`s`$ meeting the first condition and sum over the $`O(P_1)`$ first multipliers. This costs at most

```math
\lesssim_D D^{-14\epsilon+\epsilon+6\epsilon}P/N.
```

Both costs contradict the lower measure bound in (20). This proves (4) of [Small amplitudes](diagonal.md) and hence Theorem 1.
