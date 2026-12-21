# Combining the two limits

[Main results and proof index](README.md)

Use the possible failing rows of [Exterior §1](exterior.md#1-the-rows-of-a-possible-failure). We combine the exterior bounds of that chapter with [the internal estimates](planes.md#1-assumptions-and-conclusions). The fixed-exponent argument we modify is [Aggregation](../near-linear-grid/aggregation.md). All occurrences of subpower bounds prior to the choice of a diagonal are within individual rows of fixed J and $`\kappa_J`$.

## 1. A bounded number of parts in each row

Fix a small number $`\eta>0`$ independent of J. In each row apply [Aggregation §2](../near-linear-grid/aggregation.md#2-taking-the-large-planar-parts) to W, stopping when the largest remaining planar proportion has limiting size at most $`\eta`$. Thus

```math
W=A_1\sqcup\dots\sqcup A_K\sqcup V_K
```

with $`K\le C/\eta`$, $`\beta_K\le\eta`$ in that notation. There may be no parts at all other than the tail $`V_K`$. Each $`A_i`$ has size at least $`\eta N`$ eventually, on an assigned box $`G_i`$ with volume $`\le N^{1+o_N(1)}`$, subpower norm and individual denominator. Omit long-axis rows as in the cited proof, adding these negligible sets back to the remainder. The maximality and finite-tolerance bounds (4)–(5) there persist, and on passing to the plane data of [the internal estimates](planes.md) we have $`H\ge N^{\kappa_J/2}`$, with fixed upper polynomial bounds independent of the row.

The mean comparison between each local election and the election in W also holds within each row. None of these steps requires a sparse list. For example the omitted long-axis rows cost at most $`N^{1-\kappa_J+o_N(1)}`$ by the grid exclusion. The competitor comparison uses only the divisor bound for polynomial labels and maximality of the retained parts.

Fix a tolerance $`\alpha>0`$, small after $`\eta`$ is fixed. We may take J sufficiently large given $`C,\eta,\alpha`$. The following estimates apply with the short central contribution removed. For (1) and (2) in the proposition split all three roles among the K parts and tail. For (3) split only the two winning roles. We call a product internal if all these split roles are in a single $`A_i`$. The products meeting at least two different parts and the product with all split roles in the tail are exterior. A small prescribed additional error in the bounds below can be taken at most $`\alpha`$ per product by taking all individual tolerances sufficiently small first. The total number of products is at most $`(1+C/\eta)^3`$.

## 2. Exterior products

Each exterior product has the upper bound by the product of its actual single means, with the additional error just stated and $`o_N(1)`$. For the product with all split roles in the tail there is an additional $`O_C(\eta)`$ term.

Indeed repeat [Aggregation §3](../near-linear-grid/aggregation.md#3-products-meeting-different-parts) with the row estimate of [Exterior §3](exterior.md#3-using-this-estimate). With one earlier part $`A_i`$ and a later part, use the first bound of Aggregation (5) at sufficiently small tolerance. For two tail roles use its second bound. The compatible pairs omitted have total probability with completions at most a constant depending only on C times the respective proportions in those bounds, by the distinct-center estimate and the fixed pair caps. Thus the dependence on $`\eta`$ for the all-tail product is as stated. The applications of the row exterior result can use arbitrarily small fixed size exponents within each row.

For the observed role use [the two slice types](../near-linear-grid/aggregation.md#5-the-three-conclusions) at fixed exponents within the row. A grid-excluded selection is an ordinary role. For P or its complement case $`P\setminus S`$, split all slices according to whether a grid with sufficiently small fixed length exponent catches enough of the enlarged slice. The filling argument uses only the enlargement mentioned in Exterior, as established there. S has negligible size on the slices placed in these grids. The other slices together have a grid exclusion, allowing the ordinary estimates. Thus the observed case with two different parts requires only the formulation of the row estimates for observed roles already in grids. One can take arbitrarily small fixed error in the product at the outset since the only losses requiring large J concern the observation cutoff. They are uniform over the choices of slices.

## 3. Internal products

For the mixed bound of (3) we first make a choice within each row, fixing i. If the enlarged window has $`\alpha N`$ labels with rational representations of subpower norm and denominator in $`G_i`$ along any subsequence, pass to it. We have assertion 3 of [the internal estimates](planes.md#1-assumptions-and-conclusions), to be used on a diagonal. Otherwise along the current subsequence some fixed $`\rho>0`$ has fewer than $`2\alpha N`$ labels of the enlarged window in $`G_i[N^{2\rho}]`$ eventually, by diagonalization. For this test use the set of nonzero absolute values, as in that internal statement.

In the latter case use [Aggregation §4](../near-linear-grid/aggregation.md#4-an-observed-layer-against-a-planar-part) with the row exterior bounds. In the ordinary case place the observed labels in greedy boxes and charge compatible partners to $`G_i[N^{2\rho}]`$. In the full and complement cases use the two types of slices of §2. Charge to the same set also all slices on grids which lift with tolerance $`N^\rho`$ into $`G_i`$. The total error from these charges is $`O_C(\alpha)`$ by the pair cap. The remaining exterior bounds give the required product up to the prescribed $`\alpha`$ and $`o_N(1)`$. The finite-tolerance version used here needs just the single bound by $`2\alpha N`$, since the exterior size exponents may be taken sufficiently small after $`\rho`$.

We have made only finitely many subsequence choices in a row. Take a subsequence of J on which K and the pattern of internal alternatives are fixed. Choose a diagonal sufficiently far along each row for [the internal estimates](planes.md) and all bounds within the row, so their $`o_N(1)`$ terms become $`o(1)`$ along the diagonal. In particular all the internal mixed alternatives requiring those estimates now hold. The short central contribution originally removed is also $`o(1)`$ by Exterior §1.

For (1) and (2) write $`m_i`$ for the mean from labels in $`A_i`$ with the original election at the radius under consideration and $`w_i=2|A_i|/N`$. In (1) the product with all three labels in $`A_i`$ costs at most $`w_i^3/q^3+o(1)`$ by assertion 1 of the internal estimates. In (2) its cost is at most $`U(m_i,w_i)+o(1)`$. Indeed the total score with all three in the part is bounded pointwise by $`F_k`$ at its local count, as in Aggregation §5. Use assertion 2 and the local mean comparison. Both statements apply to the restrictions used here.

## 4. Contradiction

Combining all products has total additional error

```math
O_C(\eta)+O_{C,\eta}(\alpha)+o(1).
```

Here the coefficient of $`\eta`$ comes only from the one all-tail product. The cutoff errors can be made at most $`\alpha`$ per product by fixing their tolerances and requiring large J as above. All constants in these costs are independent of the grid exponents.

For (3) the products of means add to the required product. For (1) replace the exterior winner means by the corresponding raw bounds, giving $`w^3/q^3`$ in total. This also suffices in (2) when $`m\le1`$. Otherwise in (2) use actual winner means in the exterior products. This gives

```math
m^3+\sum_{i=1}^K (U(m_i,w_i)-m_i^3)\le U(m,w)
```

by the numerical inequality of [Aggregation §5](../near-linear-grid/aggregation.md#5-the-three-conclusions). In detail, for $`r_i=w_i-m_i`$, $`r=w-m`$, one has $`\sum_i r_i\le r`$, $`m_i\le m`$, and

```math
U(m_i,w_i)-m_i^3
  \le r_i\left(3+3(m-1)^2+3mr+r^2\right).
```

Multiplying the parenthesis by r gives $`U(m,w)-m^3`$.

Taking $`\eta`$ sufficiently small and then $`\alpha`$ sufficiently small makes the total additional error strictly less than the fixed $`\varepsilon`$ on this diagonal for all sufficiently large J. Thus none of the three inequalities can fail as supposed. This proves the proposition and completes [the uniform theorem](README.md).
