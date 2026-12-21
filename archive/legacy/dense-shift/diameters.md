# Ordered diameters on conjugate branches

[Main results and proof index](README.md)

We strengthen the [ten-position calculation](../dense-endpoint/conjugates.md#1-hypotheses-on-a-long-block). Keep its hypotheses on independent six-subsets, irreducible seven-slot equations with common ordered individual degrees, and common sets $`E_q`$ of leading exponents on each ten. **Replace** its determinant inequality by

```math
J=\sum_q |E_q|> (A+\eta) D n,\qquad A=0.8375, \tag{1}
```

where $`\eta>0`$ is fixed, $`D`$ is sufficiently large and even, and $`n`$ counts the ten-slot monomials of total degree $`5D`$ and individual degrees at most $`D`$. We again conclude that every seven-slot equation is multiaffine.

## 1. The order of the forced gaps

As in [the field degree argument](../dense-endpoint/conjugates.md#1-hypotheses-on-a-long-block), all individual degrees are equal to some $`a`$. Suppose $`a\ge2`$. Choose six free positions and many extra positions in each of the seven gaps. Use the [sign construction](../dense-endpoint/conjugates.md#2-sign-choices) with rapidly increasing rationally independent $`b_i`$. In each embedding over the six free values $`\epsilon^{b_i}(1+o(1))`$, divide the value $`U_i`$ of every extra position by $`\epsilon^{b_i}`$. The resulting magnitude tends to zero or infinity, called bit zero or one, respectively.

Retain in each gap either many positions with a common bit in all embeddings or many with both bits possible. Call the latter gaps variable, and the former forced. The last gap is forced with bit one. In fact the coefficient independent of $`U_i`$ in the seven-equation with the six free positions is nonzero by irreducibility. If $`i`$ is in the last gap and its normalized value stays bounded, the leading term of that coefficient dominates all terms involving $`U_i`$ by taking the growth ratio of the $`b_i`$ larger than the degree bound plus one. This contradicts the equation. We may increase this ratio before making any sign selections.

For each forced position $`i`$ consider the diameter over all embeddings of

```math
P_i=
\begin{cases}
  \epsilon^{-b_i}U_i & \text{for bit zero},\\
  \epsilon^{b_i}/U_i & \text{for bit one}.
\end{cases}
```

We claim that the diameter is comparable as $`\epsilon\downarrow0`$ to $`\epsilon^{\gamma_i-b_i}`$ for bit zero, and to $`\epsilon^{\gamma_i+b_i}`$ for bit one. Here the $`\gamma_i`$ range over a finite set of rational linear combinations of the **six free** weights, with cardinality bounded solely in terms of the seven-equation degree bound.

Indeed before rescaling take $`U_i`$ or its reciprocal as appropriate. These values range over all roots of the seven-equation or its reciprocal polynomial by separability and extension of embeddings. Make the polynomial monic and translate the roots by subtracting their mean. Its coefficients $`c_j`$ at degree $`a-j`$ are rational functions of bounded degrees in the six free values. At least one with $`1\le j\le a`$ is nonzero. The maximum absolute centered root is comparable to $`\max_j|c_j|^{1/j}`$. One inequality follows by expanding elementary symmetric functions, and a root of more than twice this maximum would have leading power dominating all lower powers combined. The diameter is between the maximum centered radius and twice that radius. Each nonzero $`c_j`$ has magnitude comparable to a power of $`\epsilon`$ by the unique least-weight monomials in its numerator and denominator. Their weights have the required finite list of possibilities. This proves the claim.

Thin each forced gap so $`\gamma_i`$ is constant there. The largest diameter within a selected subset of that gap occurs at its **first** position for bit one and its **last** for bit zero. We may also arrange the forced gaps in a single priority order with every diameter in an earlier gap larger than every diameter in a later gap. Indeed the exponents at distinct positions are distinct by rational independence. Scan in order of decreasing diameter until a gap has four positions. Keep those four and set this gap first. Delete the scanned positions in the other gaps, each losing at most three, then repeat. A large enough fixed number of initial positions suffices.

Use the cited sign construction in all variable gaps, choosing one reference embedding and at most one more for each variable gap by the equal frequencies of the roots. Thin to four positions in each variable gap with identical bit patterns across these embeddings, exhibiting both bits. The choices throughout can be fixed on a subsequence since only finitely many patterns arise. Thus each chosen embedding gives one seven-bit word, and each variable gap has both bits among these words.

## 2. The clipping inequality

Number slots and gaps from zero. Write $`I=(i_0<i_1<i_2<i_3)`$ for any placement of the four omitted positions in ten slots. These positions can be chosen in the gaps $`g_j=i_j-j`$ among our six free positions. Put

```math
d_j=|x_{i_j}-s_{g_j}|,\qquad c=\sum_{j=0}^3 d_j.
```

For each word $`s`$ obtained above and each $`e\in E_q`$, put $`x=e/D`$. By [the leading monomial and collision estimates](../dense-endpoint/conjugates.md#3-two-estimates-for-leading-exponents),

```math
q/D\le c,\qquad q/D\le c-d_h/2\quad\text{if only forced gaps are used}. \tag{2}
```

In the second estimate we may take $`h`$ to be the representative of the **highest priority occupied gap**. Its representative is the first occurrence for bit one and the last for bit zero. To see this, use the first required number of the four retained positions in each occupied gap. Take two embeddings giving the diameter at this representative. They agree in their bits on all four extras, both transformed points tend coordinatewise to zero and every other component of the difference is bounded by this diameter. These are precisely the hypotheses in the collision proof for choosing the direction with $`h`$th component one. The embeddings in this step may range over all embeddings, since we use only forced positions. In particular this choice of $`h`$ works simultaneously for every $`e,q`$.

Take the minimum $`F(x)`$ of the applicable right sides of (2) over placements and words. It is concave as the minimum of affine functions. Each exponent belongs to at most $`D F(e/D)`$ of the sets $`E_q`$. As in [central summation](../dense-endpoint/conjugates.md#4-the-central-slice),

```math
J/(Dn)\le\mathbb E F(X)+o_{D\to\infty}(1)
```

uniformly in the finite choices of $`F`$, where $`X`$ is uniform on the central section $`\sum X_i=5`$ of the unit cube. We prove $`\mathbb E F(X)<A`$, contradicting (1).

## 3. The finite calculation

The [driver](check_slices.py) uses the [order partitions](../three-omissions/clipping.md#2-orders-and-the-midpoint-split), feeding the rounded conditional means to an [integer calculation](priority.cpp). By concavity it suffices to bound the mean of $`F`$ at the conditional means. Rounding coordinates to units of $`10^{-5}`$ incurs at most $`0.00002`$, since every constituent has four coefficients of magnitude at most one. The plain partition uses all $`10!`$ permutations of the increasing ranks. The split partition adds the number $`n'`$ below $`1/2`$ with integer weights $`\binom{10}{n'} A_{10}(n')/10`$ as in the linked formula, summing to $`7996928`$.

Encode words as $`\sum_g2^g s_g`$ and placements as masks $`\sum_{i\in I}2^i`$. Compute each ordinary minimum $`\min_I c`$ by the [gap recurrence](../three-omissions/clipping.md#4-evaluation), optionally skipping a forbidden gap, taking the smallest mask on ties. With at least two variable gaps some pair of words differs in at least two bits. Indeed otherwise, relative to a reference word, every other word would change at most one bit, the same one for all changes. The last bit is one, so such a pair differs in at most six bits. We may bound by the smaller of the two ordinary minima alone.

Otherwise there is a single word or a pair differing in one gap. Write $`b`$ for the least ordinary cost over the available words and placements. Take a cheapest placement using only forced gaps, of cost $`c`$. If $`7c<8b`$ charge this cost and mark the mask, otherwise charge $`b`$. Group cells marked with the same mask. Subtract from their total half the smallest of the four weighted distance sums there. This is valid since $`h`$ is fixed per mask. The selection rule is only used to choose a valid bound in each cell.

Both these tests allow reversal and complementation, transporting the distance index for each mask. It suffices to test the least word in each orbit, and for pairs to make the first word the least in the union of the two orbits, applying the same transformation to both. With the plain partition this gives $`2096`$ ordinary pair tests and $`160`$ grouped tests after reserving the following exceptions up to symmetry.

* For word $`30`$ and pair $`(3,7)`$ use the same grouped test on the split partition.
* For word $`7`$ and pair $`(7,15)`$ use Section 4 on the split partition.

## 4. Using the priority order

In these last cases use the actual last bit one. The possible single words are $`120`$ and $`112`$, interchanged by simultaneous reversal and complementation, which preserves the representative rule with the gaps reversed. Use $`120`$. The pair is $`(120,112)`$ with gap $`3`$ variable, and the same symmetry exchanges the pair.

For each prefix of the priority order used below, select a placement separately in each cell, or charge $`b`$. Consider all placements avoiding the variable gap, if any. Score them by $`c-d/2`$ where $`d`$ is the distance at the representative of the first occupied gap of the prefix. If none of the prefix is used, take $`d`$ to be the average over the representatives of the distinct occupied gaps. Choose the least score if strictly below $`b`$, breaking ties by smallest mask. For this selection the replay can skip any placement for which even half the **largest** representative distance would fail to improve the ordinary minimum for word $`120`$. This minimum is at least $`b`$ in both cases.

The score only selects the masks. For each selection charge $`c`$, keep weighted totals of the four distances by mask, and for **every** full priority order extending the prefix subtract half the actual distance total at the representative dictated by that order. Thus this final bound uses (2) even for masks disjoint from the prefix.

* For the single word use prefixes of length one. This covers $`7!=5040`$ orders.
* For the pair order the six forced gaps. By reversal and complementation take the first gap to be $`0,1`$ or $`2`$. Use prefixes of length one for $`0,1`$, and of length two for $`2`$. This covers $`360`$ orders up to the symmetry.

The following are the largest bounds before rounding allowance. Divide plain numerators by $`725760000000`$ and split numerators by $`5803850465280000000`$.

| Partition | Test | Numerator |
| --- | --- | ---: |
| Plain | Ordinary pairs | $`604014967968`$ |
| Plain | Grouped singles | $`605547951120`$ |
| Plain | Grouped pairs | $`602547801819`$ |
| Split | Single $`30`$ | $`4828631242114755024`$ |
| Split | Pair $`(3,7)`$ | $`4844773409287200768`$ |
| Split | Ordered single | $`4853348729262041491`$ |
| Split | Ordered pair | $`4853939565280978216`$ |

All are below $`0.83745`$, so the rounding allowance gives the claim. For the integer arithmetic each distance is between zero and $`10^5`$, each mask below $`1024`$. The recurrence uses costs times $`1024`$ plus masks, with sentinel $`2^{29}`$ greater than any feasible cost with mask. All these operations and the scores scaled by $`24`$ fit signed 32-bit arithmetic. Before doubling, a total is at most $`4\cdot10^5\cdot10!\cdot7996928<2^{64}`$. Every actual doubling is checked before use.
