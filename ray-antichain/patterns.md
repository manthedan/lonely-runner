# Conditional laws on the index box and at hits

[Main results and proof index](README.md)

## 1. The index measure

Use the [notation of the theorem](README.md#1-index-windows). For every finite $`R\subset\mathcal R`$, the map

```math
(j,r)\longmapsto r v_j,\qquad j\in J_N,\quad r\in R
```

is eventually injective. Indeed equality gives equality of the rational horizontal and layer vectors $`r(j,k)=r'(j',k)`$ by clearing denominators and using the absence of bounded relations. For $`k\ne0`$ read off $`r=r'`$ from the layer. When $`k=0`$ use primitivity and positivity of the multipliers. Thus

```math
\frac1N\sum_{j\in J_N}|Y_N(j)\cap R|\le 1 \tag{1}
```

eventually for each fixed $`R`$.

The deterministic restrictions in $`J_N`$ are structured. Positivity is a half-space condition in the scaled index box. Partition it into cubes of side $`\delta`$ and observe that those meeting the boundary hyperplane have total volume $`O_C(\delta)`$ uniformly in the hyperplane, by working along a largest component of its normal. Use Riemann sums for the fixed mesh. In the primitive case indices with a zero coordinate cost $`o(N)`$. On the others, the number of indices all of whose coordinates are divisible by a prime $`p`$ is $`O_C(Np^{-d})`$ by counting each nonzero coordinate. Hence primitivity is approximable by fixed congruences. We may also include the individual integrality conditions $`r v_j\in\mathbb Z`$ for fixed $`r`$, which are fixed-modulus congruences. All dimensions and basis bounds are held fixed.

For every cylinder $`D`$ use its indicator at $`Y_N(j)`$ as a horizontal bit. Simultaneously take [the horizontal decompositions](../colored-factors/one.md#1-splitting-a-horizontal-test) on the whole box, writing these bits as $`g_{D,N}`$ plus residuals. The $`g_{D,N}`$ are structured and take values in $`[0,1]`$. The residuals have vanishing normalized sum against every bounded-complexity test. Include bounded fixed-complexity approximations to every $`g_{D,N}`$ at countably many accuracies tending to zero.

With mass $`1/N`$ at each $`j\in J_N`$ take a subsequential joint limit of $`Y_N`$ in $`\{0,1\}^{\mathcal R}`$ and these bounded variables, including all the approximations and the deterministic restrictions. Use compactness in countable products, after taking the limit of $`|J_N|/N`$. Denote the finite measure by $`\mu`$. Use the information $`\mathcal S`$ of all the retained test variables except the pattern $`Y`$ itself. Taking limits in (1) and exhausting $`\mathcal R`$ gives

```math
\int |Y|\,d\mu\le1.
```

In particular $`Y`$ is finite almost everywhere. The limit $`g_D`$ of $`g_{D,N}`$ is $`\Pr(Y\in D\mid\mathcal S)`$. Indeed the integrals against finite products of the test variables agree with those of the corresponding cylinder indicator by residual cancellation, approximation and closure of bounded-complexity sequences under fixed products. Continuous functions are obtained by density and the identity follows.

For finite $`A`$ choose decreasing cylinders $`D_m`$ specifying exact agreement with $`A`$ on increasing finite sets exhausting $`\mathcal R`$. Then $`g_{D_m}\downarrow p_A`$ almost surely. In particular $`p_A>0`$ implies the integrality conditions for all $`r\in A`$, since the corresponding deterministic tests are included in $`\mathcal S`$.

## 2. All labels close to the presentation

For an integer $`l\ge1`$ let

```math
V_l=V\cap
  \left\{(aBj'+h^T k')/s:
|B j'|+|k'|\le l,\quad
j'\in\mathbb Z^d,\ k'\in\mathbb Z^r,\quad
s\in\mathbb Z,\ 1\le s\le l\right\}.
```

Here $`r`$ in the dimension of the layer lattice denotes the number of offsets. Take limits of $`|V_l|/N`$ for all $`l`$, then choose $`l_N\to\infty`$ so slowly that $`|V_{l_N}|/N`$ tends to the supremum of those limits. Put $`W=V\setminus V_{l_N}`$. It meets the local sparsity hypothesis in [Conditioning on outside hits](../dilation-events/README.md#1-observations) because its intersection with each fixed window is eventually empty.

Observe the ordinary lattice and levels with the horizontal color of membership in $`V`$ at each rational index, requiring the speed to be a positive integer. At each fixed $`l`$ this reads the hits in $`V_l`$ as follows. Use the rational columns with horizontal and layer indices $`(j'/s,k'/s)`$ in the displayed window and **integral** original vertical input, and impose absolute scaled vertical height at most one. The original integrality conditions are read at fixed levels.

Work in a joint limit with all these observations, the raw hit count on $`W`$, the horizontal tests from §1 and the structured extensions in the cited theorem. Each fixed window is justified by local charts and exhaustion. Indeed all rational columns have bounded denominators there and the window bounds have null boundaries by the ordinary point intensities. The zero column is excluded. Different fixed rational representations of a speed have the same horizontal and layer inputs eventually by the absence of bounded relations, and we count each hit only once. In particular the expected number of distinct hitting columns in the limiting law at cutoff $`l`$ is at most $`2\lim |V_l|/N`$ by truncation. Their increasing union has almost surely finitely many hits. The ignored tail up to $`l_N`$ has hit probability at most $`2|V_{l_N}\setminus V_l|/N`$, arbitrarily small in upper limit as $`l\to\infty`$. Thus the union of the limiting selected columns and the outside hits covers almost surely.

Write $`\mathcal Z`$ for all ordinary and structured observations, and $`\mathcal D`$ for the outside count. Conditional on $`\mathcal Z,\mathcal D`$ the events of selected hits on distinct rational lines among the observed columns are independent by [the outside-count theorem](../dilation-events/README.md#1-observations). Their conditional probabilities have finite sum almost surely by the expectation bound above. On outside avoidance the product of their miss probabilities vanishes. Thus some line has conditional hit probability one, since a countable product $`\prod_i(1-b_i)`$ for $`0\le b_i<1`$ and $`\sum_i b_i<\infty`$ is positive. These lines are enumerated using only ordinary data on a countable atlas.

## 3. A replacement

Fix $`A,B`$ as in [the local operation](README.md#2-the-pattern-theorem), so in particular $`|A|<|B|`$. To avoid ambiguity here $`B`$ denotes a pattern, leaving the name of the horizontal basis implicit. Choose a continuity point $`\eta>0`$ of the law of $`p_A`$ with

```math
\mu(Y\supseteq B,\ p_A>\eta)>0.
```

At finite $`N`$ choose precisely those $`j\in J_N`$ for which

```math
Y_N(j)\supseteq B,\qquad r v_j\in\mathbb Z\ \ (r\in A),\qquad
g_{D_{m_N},N}(j)>\eta, \tag{2}
```

where $`m_N\to\infty`$ sufficiently slowly and the cylinders are from §1. The limiting fraction divided by $`N`$ is the positive quantity above. In fact for fixed $`m`$, joint convergence on the index measure gives the assertion with $`g_{D_m}`$ in place of $`p_A`$, taking $`\eta`$ a continuity point also for all those laws. Now let $`m\to\infty`$ and diagonalize. Replace the selected $`B`$ labels by $`A`$ at every such $`j`$, keeping any already present labels of $`A`$. Injectivity in §1 ensures that the net saving per operation is at least $`|B|-|A|`$. In particular no operation at another index removes a label of $`A`$ here. The outside list $`W`$ is unchanged since the affected ratios are fixed.

Consider a candidate hit from a ratio $`r_0\in B`$ at an index of $`J_N`$. Divide its extended column by $`r_0`$, obtaining a rational column with original input $`(j,n_0,k)`$, where $`n_0`$ may be rational. Call this the root column. Positions of this kind are specified from ordinary data at bounded denominators. Its horizontal argument is the same one used in (2).

At each such root reading, conditional on $`\mathcal Z,\mathcal D`$, the cylinder probabilities of the pattern at this index are the corresponding $`g_D`$ evaluated there. In fact the residual has conditional mean zero by [the residual assertion of Colored factors](../colored-factors/merge.md#5-conclusion) and [the outside-count theorem](../dilation-events/README.md#1-observations). As in [the conditional pattern argument](../dilation-events/replacement.md#3-conditional-patterns), all these assertions can be made simultaneously at rational columns by using local charts, and the limiting evaluations are compatible with those in §1.

To detail this compatibility, for a set of $`b`$ indices the expected number of candidates from those indices at the fixed ratio $`r_0`$ is at most $`2b/N`$. This follows by integrating over time for each index, requiring $`r_0v_j`$ integral. Consequently the distributions of the index variables in candidate readings are dominated by twice the index measure, first against nonnegative continuous functions and then on all measurable sets. In particular the primitivity tests in §1 can use fixed prime cutoffs followed by exhaustion. The limit of $`g_{D_m}`$ at a candidate is $`p_A`$ there, the conditional probability of exactly the pattern $`A`$.

The threshold at (2) can use the same limiting test $`p_A>\eta`$ on the candidates. For each fixed $`m`$ the limiting density of disagreement of the moving threshold with the threshold at $`g_{D_m}`$ is bounded by the corresponding index disagreement between the limiting tests, by taking the diagonal sufficiently slowly. These disagreements tend to zero as $`m\to\infty`$. The same is true at the candidate readings by the preceding expectation bound. Thus the changes of all the hits tested at fixed ratios pass to the joint law. One can use the same ordinary charts to determine the effect on any fixed window of §2, since equalities of two representations there reduce to equality of their rational index columns. The modified list is tested in precisely the same limiting law, with the operations just specified and the old outside count. Indeed all the operations involve labels in a single fixed window. Relations, box tests and congruence conditions use only countably many fixed tests in total.

Now take a line with conditional probability one of a hit before the operations. If an actual hit is deleted, its root reading has $`p_A>\eta`$. Given $`\mathcal Z,\mathcal D`$, the event that the pattern there is exactly $`A`$ has positive probability. All the labels on this line that can supply a positive hit are rational multiples of the root speed. More explicitly, for each fixed positive rational $`r`$ the multiple of the root column by $`r`$ is eligible when its vertical input is integral, its speed is a positive integer, and its scaled height is at most one in absolute value. These are ordinary tests. It belongs to some fixed window of §2 since the root horizontal and layer indices are bounded in scaled coordinates. Negative ratios give negative speeds. Among eligible positions membership in $`V`$ is exactly the membership of $`r`$ in the pattern.

It follows that some $`r\in A`$ is eligible, since otherwise the event of that exact pattern would make this line miss with positive conditional probability. This conclusion uses only the ordinary and structured information and the outside count. We never condition on the fact that a hit was deleted. The new list contains all the $`A`$ labels at this index, so still hits on the line. If no hit on the line is deleted the original hit persists. Apply this to the countably many readings simultaneously. Section 2 shows that the modified lists still almost cover. This proves the local operation.

## 4. Consequences for minimal lists

If patterns $`A,B`$ with $`A\subsetneq B`$ both have positive conditional probability on a positive-measure set, the event $`Y\supseteq B,\ p_A>0`$ has positive measure. The operation in §3 uses only deletions, contradicting minimality under deletion. There are only countably many pairs of finite patterns, proving the antichain assertion. If $`|A|<|B|`$ the same argument contradicts minimality in size. This proves both assertions of [Theorem 1](README.md#2-the-pattern-theorem).

Under minimality by deletion the indicator $`1_{\{Y\ne\varnothing\}}`$ is $`\mathcal S`$-measurable since the empty set is comparable to every pattern. Under minimality in size $`|Y|`$ is $`\mathcal S`$-measurable as well. To transfer the conclusions to the index box, approximate either variable in $`L^1(d\mu)`$ by continuous functions of finitely many of the bounded structured variables, using integrability from (1). Such a function evaluated at the corresponding finite-$`N`$ inputs is structured by polynomial approximation.

The two variables are also approximated in $`L^1`$ by using $`Y\cap R_m`$, by monotone convergence. At each fixed $`m`$ the distances to the continuous approximations pass to the limit by joint convergence. Diagonalize so the same limiting distances to the chosen countable approximations hold for sufficiently slowly growing $`m_N`$. Equivalently one can first diagonalize only the integrals of $`|Y_N\cap R_{m_N}|`$ and control the errors at every fixed smaller cutoff by subtraction. For indicators use approximations in $`[0,1]`$ and then squared error is bounded by absolute error. Finally when every fixed ratio except $`1`$ has vanishing population, $`Y\subseteq\{1\}`$ almost everywhere. Thus the indicator at ratio $`1`$ itself has the asserted approximation.
