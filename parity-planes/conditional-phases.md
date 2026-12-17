# Phases with one exact field equation

[Main results and proof index](README.md)

We give the compactness details for selecting an exact scalar sum while controlling the limiting phases of other coordinates. In particular, small normalized phase does not substitute for exact equality in the distinguished coordinate.

Work with lists of length $`\asymp p`$ along odd primes tending to infinity, with scalar $`h_i\in\mathbb F_p`$ and vectors $`y_i\in\mathbb F_p^b`$ of bounded dimension. Mark or other bounded integer labels may be included. A list of scalars is tight if its signed representatives are bounded in probability. All subsequences and coordinate choices below may be made successively.

## 1. The two alternatives

First either scale $`h_i`$ by a nonzero common scalar to make it tight, or assume no such scaling exists on any subsequence. In the tight case take the integer values on its occupied types and divide by their gcd in the field. We assume a positive fraction have $`h_i\ne0`$, so the resulting occupied integer values have gcd one. Discarding a vanishing fraction if needed gives tight integer representatives with these types.

Among fixed independent integer rows on $`y`$ choose a maximal number that can be made tight simultaneously on some subsequence, by adding a possibly different scalar multiple of $`h`$ to each row. The multiplier can vary with $`p`$. As in [the phase tools](phases.md), pass to a basis of the saturated row span and extend to a unimodular change of coordinates. After adding multiples of $`h`$, fixed integer multiples of the first rows are tight. We refer to the resulting coordinates as rational and the remaining ones as free. Any fixed nonzero integer combination of the free rows, plus any varying scalar multiple of $`h`$, is non-tight even on a subsequence. We may retain any preexisting bounded integer rows among the rational coordinates.

The rational coordinates have countably many occupied rational types of common denominator, with limiting masses $`\lambda_i`$ relative to $`p`$ summing to the total limiting length divided by $`p`$. In the tight case include the integer $`h_i`$ in the types. For any prescribed even multiple $`M`$ of the denominators take $`p`$ in one residue class modulo $`M`$. For finitely many occupied types choose count fractions $`0<\theta_i<\lambda_i`$ and count residues $`n_i\bmod M`$. One may include $`o(p)`$ auxiliary positions with rational phase contributions tending to zero. Each rational coordinate of label $`u_i`$ has limiting phase

```math
\sum_i \theta_i u_i+\sum_i n_i\alpha(u_i)\pmod 1,\qquad
\alpha(u)=-p^{-1}u\quad\text{in the }M\text{-torsion group.}
```

The inverse is taken modulo $`M`$. A bounded mark total modulo two is given by the chosen count residues.

**Selection lemma.** The selection can have $`h`$ sum exactly zero, and all normalized phases of sums in the free coordinates can be prescribed independently. In the non-tight case there are no additional restrictions. In the tight case include finitely many type witnesses for gcd one, and require

```math
\sum_i h_i\theta_i=N\in\mathbb Z,\qquad
\sum_i h_i n_i\equiv pN\pmod M.
```

The statements about residues allow auxiliary counts divisible by $`M`$ on each type. If no free coordinates occur the corresponding prescription is empty.

The following details prove the lemma. They use the basic torus facts and diagonal conventions of the phase tools. An occurrence of a fixed type below always means a position with exactly the indicated field coordinates on the rational rows.

## 2. A device for the free torus

A finite collection of optional exchanges on disjoint positions is useful if their changes in free phases have subset sums dense to the required tolerance in the free torus. An exchange has two arms, and replaces one by the other. A positive selector can be viewed as an exchange from the empty arm. A family on $`o(p)`$ positions is negligible here when all allowed changes have rational phases tending to zero, zero change in marks, and, in the tight case, the sum of absolute values of the integer $`h`$ labels used is $`o(p)`$. In this case we may also require the ordinary sum of absolute values of the rational labels to be $`o(p)`$, coordinate by coordinate. Each fixed tolerance uses only finitely many fixed types, so this is preserved by choosing the diagonal sequence sufficiently slowly. We will use only counts divisible by $`M`$ on each type in each arm.

It suffices for every fixed nonzero character of the free torus to find a negligible exchange with zero $`h`$ sum change and character phase at circle distance at least $`1/100`$ from zero, even after discarding any $`o(p)`$ positions. A further subsequence at each request suffices. Indeed, for a fixed tolerance it is enough to make a finite set of nonzero Fourier coefficients of the law of independent optional exchanges arbitrarily small. For a proof, choose a nonnegative continuous bump of positive integral supported in a ball of half the tolerance, and approximate it uniformly by a trigonometric polynomial to within less than a fourth of its integral. Test every translate against the law. For each relevant nonzero frequency take sufficiently many exchanges of the indicated kind. Independent fair choices multiply its coefficient in absolute value by at most $`\cos(\pi/100)<1`$ at each designated exchange, with all other factors at most one. This makes every translated bump have positive integral. A diagonal choice of successively better tolerances preserves negligibility, since only finitely many exchanges are needed at each fixed tolerance.

We record an elementary extraction. If for a fixed pattern of boundedly many type slots the signed representative of a scalar sum on a uniform random choice is not tight on a subsequence, we may pass farther so that a positive proportion of choices have magnitude tending uniformly to infinity. We can realize $`o(p)`$ disjoint choices whose sum has circle distance at least $`1/8`$ after normalization. Indeed choose a common sign on a positive fraction. If one increment has magnitude at least $`p/8`$, use it alone. Otherwise add increments of the chosen sign until the first crossing of $`p/8`$, using $`o(p)`$ increments by the growing lower bound. At every step deleting $`o(p)`$ positions removes only a vanishing fraction of the possible choices because each fixed occupied type has linear size. This gives a negligible exchange whenever the pattern has fixed rational labels and the specified divisibility.

## 3. Tight distinguished coordinate

Fix a nonzero character, giving a scalar field row $`z_i`$ on the free coordinates. Fix an occupied type with $`h=h_0\ne0`$ as reference. Use the following signed patterns of exchanges.

* On a fixed type, exchange $`M`$ terms for $`M`$ other terms of that same type.
* For a fixed type with label $`h`$, use $`M h_0`$ copies of this type and $`-M h`$ copies of the reference type in the signed difference. Negative counts go in the opposite arm.

Every pattern preserves the distinguished coordinate, and its counts on each arm have the required residues. Some such pattern has non-tight $`z`$ difference. Otherwise draw independently within each fixed type. Repetitions of a position have vanishing probability, so tightness is equivalent to that for distinct slots. Tightness of the first differences implies the $`z`$ values on each type are tight after subtracting a type-dependent center $`b_i`$. To see this, condition on all but one draw. Tightness of the independent sum implies that for each tolerance all but that fraction of the values lie in a translate of a fixed bounded interval. Choose one center with more than half the mass in a fixed interval. All tighter high-probability intervals meet this one, yielding the assertion for the same center. The second pattern then implies

```math
M h_0 b_i-M h_i b_0
```

has bounded signed representative on each fixed type. Indeed its difference from the tight random sum is tight, and it is deterministic. Thus $`M h_0 z_i-M b_0 h_i`$ is tight on the entire list by truncation to finitely many types. This contradicts maximality of the rational rows. Section 2 therefore constructs the required pool for the free torus. The argument persists after any $`o(p)`$ deletions.

Start with the first arms of these exchanges selected. Round the main counts with their residues on the fixed types outside the reserved pool. The integer $`h`$ sum differs from $`pN`$ by $`o(p)`$ divisible by $`M`$. Adjust the counts on the gcd witnesses by multiples of $`M`$ using a fixed Bézout combination. This costs $`o(p)`$ counts and preserves the limiting rational phases. Interior fractions guarantee availability. Now switch exchanges to realize the prescribed free phases.

## 4. Non-tight distinguished coordinate

We first show that $`o(p)`$ positions can supply optional sums covering the whole scalar field in $`h`$, preserving count residues and with negligible rational phases. This remains true after any $`o(p)`$ deletions, with passage to a subsequence allowed.

Order the $`h`$ values by decreasing frequency and diagonalize their masses. Suppose there is a positive diffuse remainder after these atoms. By taking a slowly growing initial list out, a positive fraction of the positions then have maximal $`h`$ multiplicity $`o(p)`$. Some fixed occupied rational type supplies a positive fraction of these positions. Form disjoint packets of $`M`$ positions of that type. For any fixed large integer $`K`$, we may make successive groups of $`K`$ packets with pairwise distinct packet sums inside each group, using any sufficiently small fixed fraction of the positions. Indeed choose the last slot of each packet avoiding at most $`K-1`$ values, of total multiplicity $`o(p)`$. Each group supplies at least $`\lfloor K^2/4\rfloor+1`$ subset sums for large $`p`$, by the restricted sumset theorem of Dias da Silva and Hamidoune applied at count $`\lfloor K/2\rfloor`$. Cauchy–Davenport therefore gives the entire field using $`O(Mp/K+MK)`$ positions. Let $`K`$ increase diagonally. The contributions of the fixed rational type are negligible because each packet count is divisible by $`M`$.

For completeness, let $`k=\lfloor K/2\rfloor`$, $`d=k(K-k)<p`$ and let $`A`$ be the $`K`$ distinct residues in one group. If a set $`S`$ of $`d`$ residues covers the sums of $`k`$ distinct elements of $`A`$, then

```math
\prod_{s\in S}\left(\sum_{j=1}^k X_j-s\right)\prod_{i<j}(X_j-X_i)
```

vanishes on $`A^k`$. Write $`m_j=K-k+j-1`$. The coefficient at $`\prod_j X_j^{m_j}`$ is $`d!\det(1/(m_j-i+1)!)_{i,j=1}^k`$ by expanding the Vandermonde. This is nonzero since multiplying column $`j`$ by $`m_j!`$ gives a falling-factorial Vandermonde at distinct arguments. The monomial has full total degree, so interpolation on any product of subsets of $`A`$ of sizes $`m_j+1`$ contradicts vanishing.

Otherwise the atoms have total limiting mass equal to the length constant. Each positive-mass atom has a fixed rational type of positive joint mass on a subsequence. Take packets of $`M`$ identical $`h`$ values on this type. At least one atom is nonzero, as otherwise every scaling is tight. Scale its packet sum to one. Consider the other packet values in this scale. A value with no fixed rational representation modulo $`p`$ even on a subsequence supplies arbitrarily fine nets of the circle by $`o(p)`$ nonnegative multiples. Indeed for a fixed mesh take a weak limit of its individual phase. If that point has infinite order its multiples suffice. If it has order $`b`$, the $`b`$-fold field value has signed magnitude tending to infinity but $`o(p)`$, and $`o(p)`$ multiples of it cover the circle to error $`o(1)`$. This last case uses a growing bound on the multiples. In either case append $`o(p)`$ packets of value one to fill all gaps in the forward direction. The diagonal choices can make all rational contributions negligible.

We can therefore assume each atom has a fixed rational value in the normalized field. If their denominators are unbounded collectively, the limiting centers from any fixed finite subset generate the grid of order the least common multiple of those denominators. Indeed the common scaling to packet value one is fixed at the given prime and we may pass to a residue class for each finite denominator list. Every point of the grid is realized asymptotically by bounded nonnegative counts on those atoms. Arbitrarily fine grids and then the value-one packets again give full coverage with $`o(p)`$ positions. Finally, bounded common denominator would give a tight scaling of $`h`$ by clearing it and truncating to finitely many atoms of high total mass. This is excluded. The scalar covering assertion follows.

### Combining the scalar pools with free phases

Fix a nonzero character on the free coordinates, giving a field scalar $`z`$. We claim that an $`h`$-zero negligible selector with character phase at distance at least $`1/100`$ is possible as in Section 2. Otherwise pass to a subsequence on which every such negligible selector has limiting distance at most $`1/100`$, after the given $`o(p)`$ deletions. In particular this bound holds uniformly up to $`o(1)`$ over sets of choices from any fixed finite number of the negligible pools above, whenever the $`h`$ sum is zero.

Take three disjoint scalar covering pools. For each choose one selector representing each $`u\in\mathbb F_p`$ in $`h`$, using the empty selector at zero. Let $`f_j(u)`$ denote the normalized $`z`$ phase in pool $`j`$. Set $`\delta=1/100+o(1)`$. On the circle we have

```math
\|f_i(u)+f_j(-u)\|\le\delta\quad(i\ne j),\qquad
\|f_1(u)+f_2(v)+f_3(-u-v)\|\le\delta.
```

Thus the three representatives differ pairwise by at most $`2\delta`$ using the third pool, and $`f=f_1`$ has additive defect at most $`4\delta`$. This defect is below $`1/4`$. Its small real lift satisfies the cocycle identity as an equality of real numbers since the sum of four errors has absolute value below one. Averaging that identity in the third argument gives a real function of sup norm at most $`4\delta`$ whose additive defect is this lift. Subtracting the function leaves a circle homomorphism $`u\mapsto c_p u/p`$ with $`c_p\in\mathbb F_p`$.

Every negligible selector outside the pools may now be completed to $`h`$ sum zero by the first pool. Its phase in the field coordinate $`z-c_p h`$ must have circle distance at most $`5\delta`$. But this row is non-tight by maximality even on the remainder. If the sums on uniform packets of $`M`$ positions within each fixed occupied type were tight, the conditioning argument of Section 3 would give a type-dependent center $`b`$ for individual values with tight deviations and $`M b`$ bounded as a signed representative for that type. By truncating to finitely many types of high total mass the row $`M(z-c_p h)`$ would be tight on the full list, again impossible by maximality. Thus take a type with a non-tight packet sum. Section 2 gives a negligible selector with phase at distance at least $`1/8`$, impossible. This proves the claim.

Section 2 supplies the free-phase pool with zero $`h`$ changes. Reserve also a disjoint negligible scalar covering pool. Round the prescribed main counts, correct their $`h`$ sum with the latter pool, and append optional exchanges from the former to achieve the prescribed free phases. This completes the proof of the selection lemma.
