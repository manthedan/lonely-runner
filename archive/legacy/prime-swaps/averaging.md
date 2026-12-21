# Removing the congruence and completing the prime family

[Theorem](README.md) · [Transport](transport.md#5-jacobian-and-passage-to-the-limit)

## 1. Simultaneous comparison

We will add the contributions of [the target incidences (9)](transport.md#5-jacobian-and-passage-to-the-limit) before removing the test $`C_p`$. A label $`u`$ can occur with different first masks in many of these incidences. Count each occurrence of $`(u,a)`$ as an individual labelled hit and extend each first mask by zero to the union $`U`$ from the statement. Retain all the first mask bits on a hit.

For any nonnegative weight read from the first and second labels, these bits, scaled errors, the finite residue tests in use and the unmarked column coordinates, suppose the weight vanishes when all first masks are zero. Then the comparison measure of [Transport §1](transport.md#1-the-comparison-measure) applies for its expected sum over first hits and retained second hits at distinct centers against the unmarked columns. Use one copy of each first label of $`U`$ with its uniform numerator and the indicated bits. In particular there is no factor for the multiplicity of representations of $`u`$. We use this only for finitely many tests with additional bounded label weights at fixed prime collections.

To see this expand any Boolean function of the first bits vanishing on the zero pattern as a linear combination of nonempty products by inclusion and exclusion. Each product is a monotone mask of period $`u`$ retaining at most one label per center. Its support is contained in one of the dilated lists $`q B_{jp}`$ from [Transport §3](transport.md#3-the-first-mask), sparse of size at most $`N`$. Thus the separate conditional identities apply. The finite expansion gives the assertion, including when a weight is formed by taking the absolute value of a sum of terms. In the raw product calculation the union of all the bits still counts only one copy per label. This reasoning does not require the union mask to be an election.

## 2. Bounding the combined error

We can replace $`C_p`$ by $`1/p`$ everywhere in (9) at cost $`o(1)`$. First set aside the terms allowed in (6), if any, for each of the two expressions. By separate comparison their total cost is $`o(1)`$ since the conditional probability of $`C_p`$ under a uniform second numerator is $`1/p`$. Work with the remaining terms.

Use $`|R|\le1`$ and bound at each first hit, second hit and column by the absolute value of the sum of changed weights including all the tests. Apply §1. After this comparison discard the second mask for an upper bound. Given all data of the product measure except the uniform second numerator, the inner expression is now, apart from the outside $`1/H`$, of the form

```math
\left|\sum_{j,p\in S_j}
b_{jp}(C_p-1/p)\right|,
  \qquad   |b_{jp}|\le2\lambda_{jp}(u). \tag{10}
```

Indeed $`u=q b`$ determines $`b`$ given $`q\in D_j(u)`$, the indicator and mask factors have magnitude at most one, and $`q/p\le2`$. In particular the new congruence depends on $`p`$ alone given the second label, numerator and the column. All the centered indicators in (10) are independent under the remaining uniform second numerator, by disjointness of the prime sets. The expectation in (10) is at most

```math
2\left(\sum_{j,p\in S_j}
  \frac{\lambda_{jp}(u)^2}p\right)^{1/2}.
```

The two scaled enlargements are by factors at most two, so all window volumes are bounded uniformly. Summing over $`u`$ with mass $`1/N`$ and restoring $`1/H`$ proves the claim by (5). Include all the terms from (6) again in the expression with $`1/p`$.

## 3. The complete prime family

We now have (9) with $`C_p`$ replaced by $`1/p`$. Drop the marker unit conditions at cost $`o(1)`$ by the unmarked column probabilities and comparison. The sum of the remaining positive weights against the full unmarked column count, with enlarged errors on both varying intervals, is $`O_\theta(1)`$ by

```math
\frac1H\sum_{j,p\in S_j} a_{jp}
\sum_{q\in S_j}\frac q{p^2}\ll_\theta 1.
```

Here the factor $`q/p^2`$ includes the Jacobian. Replace the two varying intervals $`(p/q) I_2,(p/q) J`$ by fixed intervals on each of finitely many cells in $`p/q\in[1/2,2]`$ of diameter at most $`\eta`$. The cost is $`O_\theta(\eta)`$, since one can bound the difference by endpoint strips of that width up to a fixed constant.

Fix $`j,p`$ and such a cell. We have a first list $`q B_{jp}`$ with masks $`\widetilde f_b`$, label weights $`\alpha_{jp}(p b)`$ and interval $`I_1`$, independent of $`q`$. The second list and its tests are also fixed. Individual integrals with the factor $`R`$ are exactly discrepancies from product means, by [the comparison calculation](transport.md#1-the-comparison-measure). We can bound the sum of their absolute values over the cell by using all $`q\in S_j`$ with the same fixed tests. This avoids any lower bound on the number of primes in a cell.

For an unweighted sublist of $`B_{jp}`$ of size at most $`N/k_j`$, the [prime-family theorem](../prime-families/README.md#1-statement) bounds this sum by $`O(P_j^{-c})`$ for some fixed $`c>0`$, taking $`\epsilon=1/12`$ there. Its mask argument applies to our monotone masks as well. In [the transfer](../prime-families/transfer.md) periodicity preserves the first mask, and the second uses only monotonicity for shifts and gcd invariance for unit multipliers. In [the row estimate](../prime-families/rows.md) the residues at primes outside the second label are uniform by periodicity, and distinct second hits have distinct centers. Finally [aggregation](../prime-families/aggregate.md) uses only the conditional moments, the single partner bound at equal centers and domination by the enclosing numbers of distinct centers. These hold for either mask as stated.

Order $`B_{jp}`$ by decreasing weight and split at intervals of $`\lfloor N/k_j\rfloor`$ entries. The sum of the maximum weights in these parts is at most

```math
1/\theta+2 k_j a_{jp}
```

in the limit, by bounding each maximum after the first by the preceding part's average. On each part apply the unweighted estimate on level sets of the weights and integrate. The weights here take finitely many values at a fixed collection, by (4). Restoring $`q/p^2\le2/P_j`$ and summing, the bound at a fixed mesh is

```math
\ll_{\theta,\eta}
  \frac1H\sum_j\frac{P_j^{-c}}{P_j}
\sum_{p\in S_j}\left(1+k_j a_{jp}\right)
  \ll_{\theta,\eta}
  \frac1H\sum_j H_j P_j^{-c}=o(1).
```

Sending $`\eta`$ to zero proves (3).
