# Shifted counts and shared tuples

[Main results and proof index](README.md)

We remove the height hypotheses of [Conditional covariances for rationally shifted sparse winners](../affine-gram/README.md). We also give a version with the arbitrary colors in [Corollary 2](README.md#1-statement).

## 1. Statement

Take finitely many counts as in [Theorem 1](README.md#1-statement), each with its own sparse list, retention functions and intervals. Use the same $`\mathcal Z`$ as there. In count $`i`$ evaluate the hits at

```math
t_i=j_i t+\sigma_i,\qquad j_i\in\mathbb N,\quad j_i>0,
```

with $`j_i`$ fixed. The rational shifts may have fixed bounded denominators. More generally they may vary with $`N`$ with denominators supported on a fixed finite set of primes $`E`$, provided some fixed positive integer $`h`$ makes

```math
h v\sigma_i\in\mathbb Z
```

for all tested $`i,v`$. A hit at $`(v,n)`$ uses the interval $`N(vt_i-n)\in I_{i,v}`$ and may additionally prescribe membership of $`n`$ in any set of residues modulo a fixed positive integer $`b`$, depending on $`i,v,N`$. Its center in the original time is $`(n/v-\sigma_i)/j_i`$. Use the real lift near $`t`$.

Write $`X_i`$ for each count. For two counts split the product into pairs at distinct and equal centers, written $`Y_{ij}`$ and $`S_{ij}`$ respectively. Also let $`S`$ count tuples at a common center in any fixed number of copies, with any deterministic weight in $`[0,1]`$ depending on the participating labels and their numerators modulo $`b`$. Take convergent means $`m_i=\lim\mathbb E X_i`$ and $`s=\lim\mathbb E S`$ on joint extractions.

**Theorem 3.** In the limiting laws,

```math
\mathbb E[X_i\mid\mathcal Z]=m_i,\qquad
\mathbb E[S\mid\mathcal Z]=s,\qquad
\mathbb E[Y_{ij}\mid\mathcal Z]=m_i m_j. \tag{1}
```

The same holds with the arbitrary horizontal colors of [Corollary 2](README.md#1-statement) included in the conditioning. All displayed counts and products $`X_iX_j`$ are uniformly integrable.

For instance the conditional covariance is the ordinary limiting mean of $`S_{ij}`$, without conditions on which rational ratios can give common centers. A common change of time clearing fixed denominators gives the analogous statement for positive rational $`j_i`$. The observation at the original time is then readable at finer levels of the new source time, including the colors. In fact a candidate frame at the integer dilation uses rational source columns with the same original horizontal and layer indices by [the frame change](../colored-factors/merge.md#3-reading-the-target-bits). On compact charts the finitely many needed choices are read on these levels. The same holds for the nilpotent coefficients by [column evaluation](../ray-colors/colors.md#4-reading-coefficient-tests-as-column-colors). One can use source time uniform on a period $`N!`$ since both $`N!`$ and $`N!`$ divided by any fixed integer are eventually multiples of every fixed period involved.

## 2. Integer labels

Use the variables of [the integer scale calculation](../affine-gram/README.md#1-the-common-integer-scale),

```math
a=h j_i v,\quad d=h v\sigma_i,\quad l=hn-d,\quad
c=l/a,\quad N(at-l)\in hI_{i,v}.
```

At first require $`\nu_\ell(n)<A`$ at each $`\ell\in E`$, with $`A`$ fixed. Enlarge $`b`$ by taking a common multiple with the $`\ell^A`$. Use a principal level $`m`$ divisible by $`hb`$, with all comparison primes $`p`$ congruent to $`1`$ modulo $`m`$ and outside $`E`$ and the prime divisors of the $`j_i`$. For a source numerator $`l`$ and target numerator $`p l-mua`$ with any integer $`u`$, the corresponding integers are

```math
n,\qquad n'=pn+(1-p)d/h-mu j_i v. \tag{2}
```

The compatibility $`l\equiv-d\bmod h`$ holds in both directions. We have $`n'\equiv n\bmod b`$. At primes away from $`E`$ we have $`n'\equiv pn`$ modulo the full prime part of $`v`$, and at primes of $`E`$ the valuations agree under truncation. In particular a target retained hit comes from a retained source hit on each such preimage. The underlying retention functions are decreasing in divisibility of the gcd by unit invariance and monotonicity.

Let $`R_{i,v}(l)`$ be the zero-one test including compatibility, retention, truncation and residues. It has period dividing $`ma`$, and (2) gives $`R_{i,v}(pl)\le R_{i,v}(l)`$. If $`p\mid a`$, then $`p\mid v`$ and $`p\mid d`$. Thus $`p\mid n`$ iff $`p\mid l`$ on compatible inputs in this case. Replacing the $`p`$ part of the retention gcd by one relaxes the test and can add a hit only at $`p\mid l`$. A translation by $`m u/p^r`$ for $`p^r\mid a`$ changes $`l`$ by $`mua/p^r`$ and $`n`$ by $`mu j_i v/p^r`$. Hence all compatibilities, residue conditions and prime parts of the gcd off $`p`$ are preserved. These are the properties of the shifted tests needed for the lifts.

The scaled lists have energy $`o(N^3)`$ since they are fixed integer dilates, also in any fixed finite union by the Fourier triangle inequality. Within each copy at most one retained label can occur at a given center, by applying $`t\mapsto j_i t+\sigma_i`$ to the center. Consequently [the enclosing count bound](pairs.md#1-enclosing-count-and-reduction) holds for the scaled lists at radius multiplier $`hK`$. In particular uniform integrability follows for every count under consideration, since $`S`$ is bounded by any one of its single counts and products are dominated by the square of the enclosing count.

## 3. The moment formulas with structured observations

Apply the [common center calculation](centers.md#1-prime-averaging) to $`S`$, with $`l,a`$ in place of the original numerator and speed. This is also the argument in [Affine Gram §3](../affine-gram/README.md#3-shared-centers). For clarity, record the change of the retention tests using

```math
D_{i,p,N}=\frac1{Np}\sum_{v\in W_i}
\mathbb E_{l\bmod Ta}\big(R_{i,v}(l)-R_{i,v}(pl)\big),\qquad T=N!.
```

For fixed finite sets of comparison primes and sufficiently large $`N`$,

```math
\sum_p pD_{i,p,N}^2\le1. \tag{3}
```

Indeed the summand averaged over $`l`$ after dividing by $`p`$ is $`\mathbb E_l R_{i,v}(l)(1/p-1_{p\mid l})`$. These centered indicators are orthogonal with squared norms at most $`1/p`$ by CRT. Apply Bessel's inequality at each label and average with zero padding, as in [retention changes](../dilation-events/record.md#2-changes-of-retention).

Each source hit has at most one completion at its center. The failure at a prime of a tuple with all intervals divided by $`p`$ thus costs at most $`2hK\sum_i D_{i,p,N}`$ in mass. The surviving tuple retains its weight by (2). For the first participating copy each target label and numerator have at most $`p1_{p\mid l}`$ preimages and the same CRT discrepancy applies. Since the integral scales exactly by $`1/p`$ also for the weighted tuples, the averaging identity follows. The bound for the centered remainders uses the enclosing count of the first copy and the interval of admissible primes obtained by intersecting all tuple error conditions. The prime means use the ordinary majorant and the same enclosing count. Thus [the observation calculation](centers.md#2-observation-tests) proves both single and tuple formulas.

For pairs at distinct centers first make the negligible [sparse deletions](pairs.md#1-enclosing-count-and-reduction) on each original list before the affine changes. The deleted mass stays negligible at fixed radius since time at each $`t_i`$ is uniform modulo one before imposing residues. The cross height condition there persists after the fixed dilations $`h j_i`$. We have, with both interval families divided by a fixed $`q>0`$,

```math
\mathbb E Y_{ij,q}=q^{-2}\mathbb E X_i\mathbb E X_j+o(1).
\tag{4}
```

Indeed apply [the arithmetic comparison with fixed residues](../sparse-pairs/mixed.md#arithmetic-in-a-pair-integral) to the integral speeds $`a`$ and numerators $`l`$. The remaining input to check is the retention condition on $`n`$. For primes outside $`E`$ and the divisors of $`h`$ the gcd data of $`n`$ with $`v`$ are determined by those of $`l`$ with $`a`$ since $`d`$ is divisible by the full prime part of $`v`$. At the finitely many other primes the needed valuations of $`(l+d)/h`$ are either fixed by the truncation residues or can first be truncated at precision $`B`$. They use only fixed residues of $`l`$ with a shift $`d`$ which may depend on the label. For compatible inputs the exceptional event at $`\ell`$ implies $`l\equiv-d\bmod \ell^{B+\nu_\ell(h)}`$, costing $`O(\ell^{-B})`$ under the single and pair comparisons in upper limit. Send $`B`$ to infinity. The independent numerator laws in the comparison are exactly the two laws in the single means. This proves (4), also on every pair of sublists with unchanged tests.

Now use [the distinct-center proof](pairs.md#2-shifts-and-a-common-restriction). Its lift and shift steps hold by §2. In particular on an inverse lift with common $`p`$ valuation zero the target test implies the source test. With positive common valuation the tests relaxed at $`p`$ agree between target and source. To see the latter, first perform the translation by $`mu/p^r`$, $`p^r\mid a`$, then use (2) on the compatible inverse under multiplication by $`p`$. At either end an extra term requires $`p\mid l`$, with the same distinct-center bounds after changing $`K`$ to $`hK`$. The complement step uses (4). The centered remainders, the narrow tail and the prime means use only the enclosing count and the interval property for the primes, both unchanged. This proves (1) at fixed truncation.

## 4. Including the arbitrary colors

We verify the extension of [the outside-count argument](../relative-colors/README.md#2-proof-of-theorem-1) to the shared tuples $`S`$. They include the single counts. This gives the assertion for $`Y_{ij}`$ by subtraction from the product $`X_iX_j`$. We still use the fixed truncation and the scaled variables of §2. Adjoin any fixed finite family of these tuple counts to the observations. It suffices to take weights from a fixed finite alphabet by rounding, since all unweighted counts have bounded means.

Use the [blocks and cuts](../dilation-events/record.md#3-the-family-of-dilations) with all primes restricted as in §2. These primes have divergent reciprocal sum. Discarding dyadic intervals $`[2^j,2^{j+1})`$ with fewer than $`2^{j/2}`$ such primes still leaves divergent sum. All multipliers $`q`$ are squarefree with prime factors from the selected blocks, each factor at least $`R`$, and

```math
L/3\le\sum_{p\mid q}1/p\ll L+1
```

with a fixed number $`L`$ of extra blocks. The ordinary cut at $`q`$ on the chart patches has probability factor $`c_q\ge c(L)>0`$ as there. The target conditional bits and all other chart records are unchanged.

For a tuple at multiplier $`q`$ call a prime $`p\mid q`$ usable if it divides **every** scaled numerator $`l_i`$ of the tuple. When a usable prime exists, assign the tuple to the least such prime. We show that tuples for which no usable prime exists have negligible cost, first as $`R\to\infty`$ and then as $`L\to\infty`$.

Take the first participating label and numerator $`l_1`$. Tuples with $`(l_1,q)=1`$ have expected count on the cut at most

```math
2hK c_q e^{-L/3} \tag{5}
```

in the limiting law. Indeed the additional coprimality is a fixed residue test for fixed $`q`$ before taking $`N\to\infty`$, so the ordinary single formula in §3 applies, even on the ordinary cut. Its mean is at most $`2hK\prod_{p\mid q}(1-1/p)`$ by dropping all other restrictions. Multiplication of time by $`q`$ preserves the uniform law modulo $`T`$.

For fixed $`L`$ we claim that the expected number of tuples for which some $`p\mid q`$ divides $`l_1`$ but is not usable is $`o_R(1)`$ uniformly in these $`q`$, without any cut. To prove it take all weights one, and write $`M_N=\mathbb E S`$. Put

```math
B_{p,N}=\mathbb E\!\sum_{\text{tuples at }t}
(1_{p\mid l_1}-1/p).
```

Then $`\sum_p p B_{p,N}^2\le (2hK)^2`$ at every fixed finite set of comparison primes for large $`N`$. Indeed for each first label and $`l_1\bmod Ta_1`$, the intersection length of the tuple interval is at most $`2hK/(Na_1)`$, with zero used when no tuple exists. This length relative to its bound is a deterministic weight in $`[0,1]`$ on those residues. Apply exactly the orthogonality argument of (3).

The expected number of tuples with $`p`$ usable is at least

```math
M_N/p - 2hK\sum_i D_{i,p,N}.
```

In fact push the tuples at radius reduced by $`p`$ forward by time multiplication by $`p`$ modulo $`T`$, charging failures as in §3. Every success gives only tuples with $`p`$ usable, and the pushed density per target tuple is at most one by the first label preimage bound. Consequently the expected count with $`p\mid l_1`$ and $`p`$ not usable is at most

```math
|B_{p,N}|+2hK\sum_i D_{i,p,N}.
```

Take limits at all fixed primes by extraction. The limiting sequences have finite sums of the squares weighted by $`p`$. The sum of their absolute values over $`p\mid q`$ is $`o_R(1)`$ for fixed $`L`$ by Cauchy–Schwarz and the bound on the reciprocal sum, proving the claim.

For the [extra record](../dilation-events/record.md#4-the-extra-record), at multiplier $`b'=q/p`$ in bucket $`[2^j,2^{j+1})`$ list all shared tuples with

```math
x_i=N(a_i b't-l_i),\qquad |x_i|\le hK/2^j
```

in every copy. The expected length is at most $`2hK/2^j`$ by the first copy. Per tuple record its finite weight and the interval of candidate primes $`p`$ of this bucket outside $`b'`$ satisfying all $`p x_i\in hI_{i,v_i}`$ and such that no smaller prime of $`b'`$ divides every $`l_i`$. The last test gives an initial interval. This record still costs $`O(1+j)`$ per entry. A tuple at $`qt`$ assigned to $`p`$ is recovered from this record since all $`l_i`$ there can be divided by $`p`$, preserving the tests backwards by (2). The scaled errors divide by $`p`$ too. This uses real lifts at $`qt`$ and $`b't`$, permitted since $`T`$ contains all fixed levels eventually. Conversely only changes of retention on multiplication by $`p`$ can give spurious tuples. The expected number is at most $`2hK\sum_i D_{i,p,N}`$ per prime as in §3. The designation of the least prime prevents repetitions. Thus (5) and $`o_R(1)`$ bound the decoding errors, and the entropy bound of the cited record calculation is unchanged.

Apply [the conditional information inequality and limit order](../dilation-events/record.md#5-conditioning-on-the-record) as in [the relative color theorem](../relative-colors/README.md#2-proof-of-theorem-1). In detail the target bits are independent given their single restriction data before reading the records, and the joint record has entropy $`o_R(|\mathcal Q|)`$ for the multiplier family $`\mathcal Q`$ with $`L`$ fixed. Therefore the average absolute bias of the selected target bits tends to zero. The coprime error in (5) carries the factor $`c_q`$, while $`c_q\ge c(L)`$ absorbs the other errors on first sending $`R`$ to infinity and the chart approximation error to zero. Then send $`L`$ to infinity. This proves conditional independence of the distinguished colors and the tuple counts given the extended structured data. The formulas follow by §3, including on forgetting any extra structured data.

## 5. Removing the truncation

The expected number of omitted single hits is at most $`2K\sum_{\ell\in E}\ell^{-A}`$ per copy for all sufficiently large $`N`$, by integrating with uniform numerators at each fixed precision. For a shared tuple use the same estimate summed over the copies. For a product use the probability of a change and uniform integrability from the enclosing count in §2, independent of $`A`$. Take $`A\to\infty`$ last in the mixed integrals at every fixed finite system. Passing to countable observations and levels gives Theorem 3.
