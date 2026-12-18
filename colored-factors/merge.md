# Combining the factors by dilations

[Main results and proof index](README.md)

We prove [Theorem 1](README.md#2-joint-observations). We use [conditional independence in a single restriction](one.md#5-conditional-bits) together with a finite information estimate. In the [argument for linear grids](../grid-independence/entropy-shifts.md), rational translations let a distinguished bit vary while the other bits repeat. For general offsets, the reduced step can be divisible by many primes at which the offsets are units. Instead we use integer dilations related by exchanges of comparable prime factors. The cut that gives repetition will involve the original **vertical integer**, regardless of the divisibility of the speed.

## 1. A single residual

Choose compactly supported continuous weights in ordinary frame charts at level $`m`$, with one chart per factor. Use local sections with original residues recorded modulo $`m`$, so the real frame is unique on its patch. At each of finitely many primitive columns in each chart, observe a bit of the original horizontal index, independent of the vertical integer. Take at most one position per line within each factor. These tests allow finite patterns on rational multiples, increasing $`m`$ for any original integrality conditions. The positions are fixed, with arbitrary bounded horizontal functions varying with $`N`$.

Work on a subsequence carrying the [single-factor extractions](one.md#5-conditional-bits) simultaneously, for every fixed restriction, including the ordinary information at every level, the bits and their horizontal approximations. These restricted readings are available on the full factor. Indeed, use a fixed unimodular change of layer basis taking a given primitive layer direction to the first one. Drop all other offset columns, recharting the result on compact patches. For the linear restriction drop all offset columns. In a single chart test take the product of all the weights and all the bits, but at one position $`*`$ use $`X_*-G_*`$ instead, with $`X_*`$ the bit and $`G_*`$ the limit of its horizontal approximation. This is the conditional mean at that column in its own restriction, before using full-factor data to locate the column. We detail this point in §3. Denote the resulting product by $`V`$. Take all weights bounded by one and extend by zero off the patches. We claim

```math
\mathbb E V=0. \tag{1}
```

The other positions may equally use arbitrary bounded horizontal marks, by uniform simple approximation. Extra structured marks on the target line are allowed, since they will be known under the conditioning there. The structured data can include any prescribed countable family at all rational columns.

## 2. A family of multipliers

Take $`R\to\infty`$. Use dyadic intervals $`[2^j,2^{j+1})`$ above $`R`$ containing at least $`2^{j/2}`$ primes. The primes in the omitted intervals have finite total reciprocal sum by summation of $`2^{-j/2}`$. Hence the available primes still have divergent reciprocal sum. Give each nontarget position a disjoint finite block of such intervals with reciprocal sum of the primes between two and three. Each single interval contributes at most one. If there are no nontarget positions, take one such block.

Write $`P`$ for the product of all the primes in these blocks. Let $`\mathcal Q`$ consist of the divisors of $`P`$ using exactly $`\lfloor n_j/2\rfloor`$ of the $`n_j`$ primes in each interval. Each $`q\in\mathcal Q`$ uses a set of primes of reciprocal sum at least $`1/3`$ in every block, by comparability inside each interval. Also

```math
\log P=o(|\mathcal Q|). \tag{2}
```

Indeed for $`J`$ the last interval index, $`\log P=O(J2^J)`$, whereas the central binomial coefficient for $`n_J\ge2^{J/2}`$ is at least $`2^{n_J}/(n_J+1)`$. Each finite family of multipliers is held fixed in taking the limit in $`N`$.

On our chart tuple write $`(j_e,n_e,k_e)`$ for the original coordinates of the primitive column at position $`e`$, reading any needed residue by a fine enough ordinary level. For each $`q\in\mathcal Q`$ impose an event $`E_q`$ as follows.

* At the target require $`(n_*,q)=1`$ and $`(j_{*,1},P/q)=1`$, where $`j_{*,1}`$ is the first horizontal index coordinate.
* At every other position $`e`$, require $`p\mid n_e`$ for some $`p\mid q`$ in the block assigned to $`e`$.

These tests have probability $`c_q`$ bounded below by a positive constant independent of $`R,q`$ on the real patches. They are also independent of any fixed ordinary level once $`R`$ is sufficiently large relative to that level.

Indeed the [joint ordinary law](../progressions/bases.md) is product Haar, with independent prime orientations given the real frames and any levels coprime to $`P`$. In a factor of horizontal dimension $`d`$ with $`D=d+1`$, any specified one of the first $`D`$ rows of the original orientation matrix modulo $`p`$ is a uniform vector conditional on its first $`D`$ entries not all vanishing. This follows from the transitive special linear action and the uniform affine block. The row law differs from uniform in total variation by $`p^{-D}\le p^{-2}`$. Hence the target unit test at a prime has probability $`1-1/p+O(p^{-2})`$. At $`p\mid q`$, conditional on the target unit test, a nontarget divisibility has probability $`1/p+O(p^{-2})`$. In the same factor use the vertical row for both tests and the nonproportionality modulo every sufficiently large prime of the two fixed columns. Independence over the primes and the block bounds give the claimed lower bound.

Consequently

```math
\mathbb E[V 1_{E_q}]=c_q\mathbb E V+o(1)
  \qquad\text{uniformly in }q\in\mathcal Q. \tag{3}
```

Indeed project the fixed $`V`$ onto all ordinary data and approximate in $`L^1`$ by a function of the real frames and finitely many levels. This uses no independence of the colors from the high-prime data.

## 3. Reading the target bits

Evaluate $`V1_{E_q}`$ at time $`qt`$. This preserves its expectation since multiplication by the integer $`q`$ preserves uniform time modulo $`N!`$. In a given factor write

```math
J_q=\operatorname{diag}(I_d,q,I_r),\qquad
M_N(qt)=J_q M_N(t) J_q^{-1}.
```

Choose a source frame $`Y=M_N(t)\Gamma`$ with $`\Gamma`$ an integral frame change. In particular $`\Gamma`$ has determinant-one linear block and fixes layer coordinates. A candidate target frame has the form

```math
J_q Y C,\qquad qC\ \text{integral},\quad
\det C=1/q
```

with $`C`$ preserving the layer coordinates. It is feasible precisely when $`\Gamma'=J_q\Gamma C`$ is an integral frame change. In fact $`C=\Gamma^{-1}J_q^{-1}\Gamma'`$ in that case. Feasibility and the target original residues modulo $`mP`$ are known from $`\Gamma\bmod mP^2`$. At a target column $`c`$ the rational source column $`C c`$ has original coordinates

```math
(j,n/q,k)\quad\text{if }\Gamma' c=(j,n,k).
```

Thus its horizontal input and layer are exactly those used at the target.

These readings are valid in the limiting law. For each fixed $`P`$ use compact source and target charts first. Only finitely many $`C`$ are needed by the denominator bound and bounded frame ranges. Use charts with null boundaries, then exhaust the ordinary law. Every needed coincidence of rational source columns or lines is a fixed equality on such refined charts. All dilated readings of approximating functions use their original horizontal arguments, so the limits of the approximations at those inputs are the ones in [the conditional bit statement](one.md#5-conditional-bits).

Use the restriction in the target factor selected as follows. If the original layer $`k_*`$ of $`*`$ is zero, take the horizontal restriction. Otherwise write $`k_*=l k_0`$ with $`l>0`$, $`k_0`$ primitive, and use the restriction to $`k_0`$. In this restriction the layer is $`l`$. A column of this layer is primitive in the full system exactly when it is primitive in the restriction, by the unimodular change of layer coordinates.

Condition on the single-restriction information $`\mathcal Z`$ of [the conditional bit statement](one.md#5-conditional-bits) for this restriction alone. At each $`q`$ list **all** primitive columns at the specified layer inside a fixed bounded window satisfying both target unit conditions of §2. Use a window large enough to contain every candidate on a compact neighborhood of the target chart support and with ordinary null boundary. The lists are known from $`\mathcal Z`$ by the same dilation readings. Group the two signs together on the zero layer if both occur.

The candidates from different entries of all these lists lie on pairwise distinct rational lines in the source. Indeed

```math
q C c=\Gamma^{-1}(q j,n,q k)
```

is a primitive integer vector since $`(j,n,k)`$ is primitive and $`(n,q)=1`$. Within a list this already follows from primitivity and grouping the signs. If positions at distinct $`q,q'`$ were on the same line these primitive vectors would agree up to sign. Choose a prime of $`q'`$ outside $`q`$, which exists for $`q'\ne q`$ since every multiplier uses a fixed number of primes in each interval. The first horizontal coordinate of $`(qj,n,qk)`$ cannot be divisible by that prime by the second unit test. This is a contradiction. The same exclusion holds in the limit by the finite-level readings above.

Thus the finite vectors $`X_{q,j}`$ of target bits, indexed by all entries $`j`$ at all $`q`$, are mutually independent conditional on $`\mathcal Z`$. Each vector contains one bit or a pair for opposite signs. The bit at a given sign is the original target function on its horizontal index with the support convention of [§1 of the single-factor calculation](one.md#1-splitting-a-horizontal-test). Its conditional mean $`G_{q,j,\pm}`$ is the limiting horizontal approximation there. Include these readings at all rational columns before extraction, using the horizontal integrality convention. The lists are almost surely finite for each fixed $`P`$, by discreteness in the bounded window.

For the dilated test at $`q`$, a nonzero contribution selects one entry and sign from this list. Write the dilated integrand as

```math
(X_{q,j,\pm}-G_{q,j,\pm})B_q,\qquad |B_q|\le1,
```

with $`B_q`$ including the weights, all cuts and the other positions. Allow a dummy zero contribution when none is selected. The location in the full target chart need not be known under the conditioning. We record this selection below. Extra fixed-complexity marks on the selected line are known once the entry and sign are specified, by including them in $`\mathcal Z`$.

## 4. A short record of the remaining positions

For fixed $`\epsilon>0`$ we construct a discrete record $`D'`$ specifying, together with $`\mathcal Z`$, approximations to the dilated tests. Each uses one selected centered bit from the corresponding list or is zero. Its multiplier is a function $`\widetilde B_q`$ of $`(D',\mathcal Z)`$. Use the true location on the joint support of the true and approximated multipliers. We have

```math
\frac1{|\mathcal Q|}\sum_q \mathbb E |B_q-\widetilde B_q|\le\epsilon,
  \qquad |\widetilde B_q|\le1,\qquad
H(D'\mid\mathcal Z)\ll_\epsilon
1+\log P+|\mathcal Q|/\sqrt R. \tag{4}
```

We use entropy in natural units. Constants may depend on the fixed tests.

**Locating positions.** Outside a set of arbitrarily small probability choose source frames in compact ranges in a finite atlas, using zero outputs on failure. In every factor record the chosen charts, a $`c_\epsilon/P`$ net approximation of each frame $`Y`$, and $`\Gamma\bmod mP^2`$. The cost is $`O_\epsilon(1+\log P)`$ by fixed dimension.

We know the feasibility and cuts on every candidate by §3. It suffices to test $`C`$ in a fixed bounded range, since $`C=Y^{-1}J_q^{-1}Y'`$ for source and contributing target frames $`Y,Y'`$ in compact ranges and $`\|J_q^{-1}\|\le1`$. An error $`c_\epsilon/P`$ in the source thus gives error $`O(c_\epsilon)`$ in the candidate frame, since $`\|J_q\|\le P`$. Use net points in the frame group. Approximate continuous chart weights extended by zero. Choose $`c_\epsilon`$ sufficiently small that any candidate contributing at either the true or the approximate point lies inside the open patch at both points. This is possible by compact support, and there is at most one such candidate by chart uniqueness. All columns read using the approximated weights therefore have true physical locations in fixed bounded windows.

For the target factor we may also record the bounded integral recharting matrix connecting the restriction of the source frame to a chart used for that restriction in $`\mathcal Z`$. Indeed the restricted frames obtained by the fixed layer change and projection range over a compact set. A finite atlas and bounded changes suffice. Thus each selected rational source vector $`C c_*`$ located by the approximate weights identifies an exact entry and sign in the candidate list in §3. No rounding of the candidate positions is used for matching. If only one of the true and approximate weights is nonzero, that weight is uniformly small.

**Repetitions.** For each nontarget position list its rational source vectors $`C c`$ used by the approximate weights at multipliers passing the cuts. Identify repeated vectors and use a fixed deterministic ordering. Record the corresponding bit once per distinct vector. The list is determined by the ordinary data above. Repeated vectors at that position use the same original horizontal argument and layer, so their bits agree. The same reasoning applies to finite alphabets.

Each listed vector occurs as an integral column in an enlarged bounded window at $`\gg\sqrt R`$ different multipliers. Indeed take a prime $`p\mid q`$ in its assigned block with $`p\mid n`$. For any unused prime $`p'`$ of the same dyadic interval form

```math
q'=q p'/p.
```

Then $`q'\in\mathcal Q`$, the same source vector has integral original coordinates $`(j,p'n/p,k)`$ at this dilation, and the physical vertical coordinate has changed by a factor $`p'/p<2`$. The other physical coordinates are unchanged. There are at least $`2^{j_0/2}/2`$ such unused primes in a chosen interval $`[2^{j_0},2^{j_0+1})`$.

Count **all** nonzero integral columns in the enlarged window at every multiplier, with no cut, patch or primitivity requirements. Distinct rational source vectors at any one multiplier give distinct physical columns there. The expected total count over multipliers is $`O_\epsilon(|\mathcal Q|)`$ by the ordinary first moment, or by [the elementary column bound](one.md#1-splitting-a-horizontal-test) and Fatou in a slightly larger window. Therefore each list of distinct vectors has expected length $`O_\epsilon(|\mathcal Q|/\sqrt R)`$. Its alphabet entries cost at most a constant times that expected length in conditional entropy given the ordinary record and $`\mathcal Z`$. This proves (4) by taking sufficiently accurate weights.

## 5. Conclusion

By conditional independence and the [entropy inequality](../grid-independence/entropy-shifts.md#5-the-information-inequality),

```math
\begin{aligned}
  \sum_{q,j,\pm}\mathbb E\left|
    \mathbb E[X_{q,j,\pm}\mid D',\mathcal Z]-G_{q,j,\pm}
    \right|^2
  &\le\sum_{q,j} I(X_{q,j};D'\mid\mathcal Z)\\
  &\le H(D'\mid\mathcal Z).
\end{aligned}
```

Indeed each bit costs at most half the conditional mutual information of its vector by projection to the bit and the second derivative bound for binary entropy. There are at most two signs per vector. The second inequality uses subadditivity after disclosure. Lists of random length cause no change since they are known given $`\mathcal Z`$. One may pad with constants and take increasing finite initial segments.

Condition on $`(D',\mathcal Z)`$ in the approximated tests. The squared bias of the bit selected at a given $`q`$ is at most the sum of all the squared biases there. Therefore by (4) and Cauchy–Schwarz,

```math
\left|\frac1{|\mathcal Q|}\sum_q \mathbb E[V1_{E_q}]\right|
  \le\epsilon+\sqrt{H(D'\mid\mathcal Z)/|\mathcal Q|}.
```

Use (2), (3) and the uniform positive lower bound for $`c_q`$. Letting $`R\to\infty`$ and then $`\epsilon\downarrow0`$ gives (1).

Apply (1) successively to replace each pattern indicator by its own limiting horizontal approximation. Already replaced indicators may be handled by arbitrarily accurate fixed horizontal approximations, by [§1 of the single-factor argument](one.md#1-splitting-a-horizontal-test). Keep arbitrary products of fixed structured tests, treating the ones on the target line by the conditioning in §3. This proves conditional independence on all the indicated lines jointly given the structured data, with the same conditional laws as in each factor alone. Density on compact charts followed by exhaustion suffices. Countably many charts and test families are allowed by diagonal extraction.

The structured systems have product laws across the noncomparable factors by [collecting marks](../nil-marks/reduction.md) and [the joint coefficient law](../nil-marks/coefficients.md). This uses the absence of bounded relations within each factor. Hence all the colored observations have product laws across factors. Every starting subsequence allows the extractions made above, proving Theorem 1.

We also use the following formulation. In an unweighted integral with arbitrary bounded horizontal marks at fixed rational columns, a single residual satisfying [one factor (1)](one.md#1-splitting-a-horizontal-test), on an isolated line of its factor, makes the limit zero. Adjoin bounded simple approximations of that horizontal function to the bits before extraction. On its own restriction the limiting conditional expectation is zero by isolated-line cancellation there, even against the enlarged structured family. Thus the corresponding combinations of approximating means are uniformly small in the limit at each restricted position, bounded by the uniform simple approximation error. This is true simultaneously on the countably many restricted charts and columns, so remains true for the position chosen using the full chart. Apply the joint assertion and let the error tend to zero. Congruence restrictions and changes of chart at fixed rational denominators are allowed by compact exhaustion as in §3.
