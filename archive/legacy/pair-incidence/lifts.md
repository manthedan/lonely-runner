# Rational shifts and simultaneous prime lifts

[Main results and proof index](README.md)

For both parts of the [joint weight theorem](README.md#3-an-arbitrary-joint-weight) use deterministic horizontal pair weights bounded by one. Let $`m'`$ be the fixed auxiliary level of [the fiber calculation](fiber.md#3-the-linear-fiber). We may increase its fixed multiple for further congruences. Work on each fixed linear type and, where needed, fixed extended type. Use sufficiently large primes $`p\equiv1\bmod m'`$ avoiding all their determinants and the nonzero Smith entries. The reciprocal sum diverges on this progression.

## 1. When some other variable is needed for a unit

Use induction on the total number of nonprimary factors and free offsets. For a fixed prime $`p`$ write $`e_p`$ for the minimum valuation of all observed speed coefficients and $`r_p`$ for the minimum over the primary horizontal rows and required offsets. Extract so that for each fixed $`p`$ the comparison $`r_p>e_p`$ and all residues of the observed rows divided by $`p^{e_p}`$ modulo $`p`$ stabilize. The valuations themselves may vary with $`N`$.

If infinitely many of these primes have $`r_p>e_p`$, use

```math
t\longmapsto t+s m'/p^{e_p+1},
  \qquad 0\le s<p.
```

These shifts preserve each primary linear observation and its required offsets at level $`m'`$, the columns, their real positions, horizontal indices, residues, types and distinct-center condition. Indeed the change of vertical integer on these variables is an integral linear combination with coefficients divisible by $`m'`$. With polynomial coefficients the restrictions to these variables also survive. On the whole observation these are the rational transvections of the [shift lemma](../marked-pairs/shifts.md#2-statement) with the divided rows modulo $`p`$.

Along a subsequence of these primes the average in $`s`$ of a bounded continuous observation test converges in reference $`L^2`$ to its projection onto a strictly smaller observation by that lemma, including its product assertion. At least one nonprimary factor or one free offset is removed since some divided entry is a unit. In each primary factor the surviving offset submodule contains the required directions. Its basis can keep them first since they already span an integral direct summand. Coefficients, when present, are restricted to the surviving variables. The smaller system still satisfies the hypotheses.

For a fixed $`p`$ the shifted average is read at a finer fixed level, so its norm comparison passes to the reference law as $`N\to\infty`$. To apply it beside the pair weights, first truncate the number of distinct-center pairs in the bounded windows at a fixed large constant. This truncation is invariant under the shifts, and the error is uniformly small by [uniform integrability](positions.md#1-uniform-integrability). Under truncation the $`L^2`$ error costs at most the truncation bound times the norm. Local pair tests can first be taken to be products of incidence tests on the preserved ordinary variables and bounded continuous observation tests. On compact charts these generate the required tests by approximation, since the columns are discrete there. Thus we may project the observation test, taking $`N`$ to infinity first, then $`p`$, then the truncation bound.

Apply induction to the smaller observation, with the same empirical horizontal prediction. The density predicted by the theorem uses only the preserved variables at all levels. Conditional on the full retained variables, the law of the omitted observations at the old level agrees with the projection used there. For offsets check this by extending a fixed reduced frame by uniform torus columns. For coefficients restrict the homogeneous logarithms to the surviving variables. This restriction is surjective on the prescribed period groups by extending with zero extra monomials. Its kernel acts transitively on each quotient fiber, so conditional Haar measures at higher levels project to conditional Haar measures at old levels. This proves the assertion in the shift case.

## 2. Common factors of the speed rows

In the remaining case $`e_p=r_p`$ eventually for each sufficiently large fixed prime of the progression. For a finite cutoff $`P`$ divide all speed coefficients simultaneously by the product of the common powers $`p^{e_p}`$ for the primes used up to $`P`$. This preserves the joint law with the marked incidences at every fixed level by the integral covering of the time circle. The horizontal indices are unchanged, as is distinctness of the centers. The polynomial coefficients in physical variables are unchanged. These divisions are made for the fixed cutoff before taking $`N\to\infty`$.

At each of these primes some primary horizontal row has a unit or some required offset has a unit and the horizontal row of that factor has none. In the first case the count in its fixed box of labels divisible by $`p`$, in units of $`N`$, has upper limit $`O(1/p)`$ by the shrinking mesh on each residue class. In the second case one of the affine columns after the Smith change has a unit label since $`p`$ avoids the corresponding Smith entry. Thus the original labels cannot all vanish modulo $`p`$. In either case the number of pairs with both labels divisible by $`p`$, in units of $`N^2`$, has upper limit $`O(1/p)`$.

## 3. A simultaneous lift

Let $`F`$ be a bounded continuous observation test on incidence, initially in compact frame charts with bounded positions. Write $`I_N(F)`$ for its integral summed over distinct-center pairs with their horizontal weights. Let $`I_{p,N}(F)`$ be the corresponding integral at source time $`t`$ with the test evaluated on the target at $`pt`$, carrying each chosen position by $`J=\operatorname{diag}(I_d,p)`$ and preserving its layer. See the [prime step](../progressions/bases.md#3-qualitative-mixing-of-one-prime-step) and its [coefficient extension](../nil-marks/prime.md#2-changing-time-by-a-prime). Let $`H_P=\sum_{p\le P}1/p`$ over the chosen primes. Then

```math
\limsup_N\left|I_N(F)-\frac1{H_P}\sum_{p\le P}p I_{p,N}(F)\right|
  \ll_F H_P^{-1/2}+H_P^{-1}. \tag{6}
```

Use §2 at fixed $`P`$ and time modulo $`m'`$. A target pair at $`t'`$ lifts at $`t=(t'+s m')/p`$ precisely when its two vertical integers satisfy

```math
n_i-s m' v_i=0\bmod p\qquad (i=1,2).
```

Indeed the source integer is $`(n_i-s m' v_i)/p`$, whose scaled error is the target error divided by $`p`$. These congruences account for changing the representative of the target time by a period. The centers stay distinct under the lift. The target columns have exactly the given observations, also for coefficient tests. If at least one label is a unit, there is one such $`s`$ when $`p\mid\Delta`$ and none otherwise, with $`\Delta`$ as in [the numerator calculation](positions.md#2-the-two-numerators). Here $`p\nmid\gcd(v_1,v_2)`$. The Jacobian cancels the multiplier $`p`$.

Omitting pairs with both labels divisible by $`p`$ costs $`O_F(p^{-2})`$ in upper limit at this prime, both for the target with multiplier $`1/p`$ and at source with multiplier $`p`$ and two windows narrower by $`p`$. This follows from §2 and the distinct-center upper bound.

For all remaining terms replace $`1_{p\mid\Delta}`$ by $`1/p`$ in the sum over primes. At fixed labels and cutoff the centered sum of these indicators has mean square at most $`H_P`$ over a full period in $`\Delta`$, by the Chinese remainder theorem, including any omissions determined by the labels. In a bounded target window $`0<|\Delta|\ll_F H/N`$ and each $`\Delta`$ contributes at most $`O_F(1/(NH))`$ before the centered sum, by the overlap calculation in [Positions §2](positions.md#2-the-two-numerators). Hence Cauchy–Schwarz over complete periods bounds the absolute discrepancy by $`O_F(\sqrt{H_P}/N^2)`$ per pair of labels up to $`o_P(1/N^2)`$ as $`H/N\to\infty`$. The incomplete period has bounded cost in the discrepancy sum for fixed $`P`$. By [the height estimate (2)](positions.md#1-uniform-integrability) the aggregate error vanishes, first discarding $`H/N`$ bounded by a large fixed constant using the distinct-center estimate. This proves (6).

## 4. Centered terms on prime blocks

At a fixed prime condition in the reference law on the old level $`m'`$ and the chosen columns. Let $`T_p F`$ be the mean of the transformed test over the extra lifts. The ordinary extra choices are uniform lines modulo $`p`$ in the linear lattices. With coefficients include the lifts to level $`m'p^A`$ for a common degree bound $`A\ge1`$, as in the [lifted operation](../nil-marks/prime.md#2-changing-time-by-a-prime). The extra choices for distinct primes are independent given the old observations and pair. They are also independent across factors. Each operation is continuous on local charts of the corresponding finite covers.

After subtracting $`T_p F`$ from the actual transformed test, the total contribution on a block $`Q\le p<2Q`$ to the sum in (6) before normalization has upper absolute limit $`O_F(Q^{-1/2})`$, also on partial blocks. At each source pair sum the differences times $`p`$ before taking the absolute value and dropping the common horizontal weight. The distinct-center condition is common to the block. At fixed block this unweighted expression passes to the reference pair law by uniform integrability. There the conditional expected absolute sum is $`O_F(Q^{3/2})`$ by the second moment of the centered independent terms. Both source points must have bounded horizontal positions and vertical errors of size $`O_F(1/Q)`$. Their unweighted incidence is $`O_F(1/Q^2)`$, proving the bound. The dyadic costs are summable.
