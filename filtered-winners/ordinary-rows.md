# Ordinary incidence graphs at the zero-gain endpoint

[Main results and proof index](README.md)

The graph construction uses the divisor choices and step pruning from [Short paths §§1–2](../energy-height/nonrational.md#1-two-amplitude-levels), [Sparse families §§1–2](../sparse-paths/paths.md#1-keeping-a-positive-share-of-the-level) and [Single §2](../prime-window/single.md#2-local-arcs-and-graph-parameters). Here we allow zero gain from the fourth moment in the counting estimates. Throughout $`H`$ and $`N`$ are bounded above and below by fixed positive powers of one another. Losses $`H^{o(1)}`$ and $`N^{o(1)}`$ are interchangeable.

## 1. Using actual values

For a role $`Y=Nh`$, $`M=H/Q`$, write $`F(t)=N^{-1}\sum_{v\in V} f(v)e(vt)`$ with $`|V|\le N\mu`$, $`V\subset[1,Y]`$, $`|f(v)|\le N^{o(1)}`$. Use a level $`\delta`$ on which the original multiplier sum has size comparable to $`\delta`$ and the multiplier sum currently used at that angle has size at least $`\delta N^{-o(1)}`$, with normalization $`1/H`$. Either pass can be used. The current sum can have any prescribed subset of the original multipliers $`m\asymp M`$ and coefficients bounded by $`N^{o(1)}`$. In the selection of the graph, dyadically bin the actual magnitudes $`|F(m\theta)|`$ before assigning their frequency bins of size comparable to $`1/Y`$. Discard the actual magnitudes below $`H^{-4}`$ as in the original argument. For a common dyadic level $`\lambda`$ the degree lower bound is unchanged up to subpowers. Each right bin then contains a point where $`|F|\ge\lambda`$ and each selected incidence has actual magnitude at least $`\lambda`$. The sum of squares over a separated color of representative points costs $`O(Y)\int|F|^2`$ by the degree bound, so the count of bins is at most $`\mu h\lambda^{-2}N^{o(1)}`$. This change requires no fourth-moment hypothesis.

Use exponents to base $`H`$ as in the cited chapters,

```math
\delta=H^{-p+o(1)},\quad\lambda=H^{-a+o(1)},\quad
Q=H^{z+o(1)},\quad \mu=H^{-y+o(1)},\quad H/h=H^{\rho+o(1)}.
```

We have $`y,z\ge0`$, $`a\ge y`$, $`y+z\le p\le1-z`$. The number $`K`$ of separated left angles and the incidence count $`I`$ satisfy, writing $`J`$ for the number of right bins,

```math
K\ge\frac{\mu h}{QH\delta^3} N^{-o(1)},\qquad
I\ge K H\delta\lambda^{-1}N^{-o(1)},\qquad
J\le \mu h\lambda^{-2}N^{o(1)}. \tag{1}
```

Left angles are separated at scale $`1/(YM)`$ and the right bins have bounded overlap with any arc of length $`1/Y`$. The graph has one incidence per selected angle and multiplier before splitting into copies.

## 2. The endpoint

After the divisor prunings use the left divisor size $`B=H^{b+o(1)}`$, the right factor size $`C`$, residual multiplier scale $`R=M/(BC)`$ and translation denominator size $`D`$. Write $`RD=H^{w+o(1)}`$. Then

```math
0\le b\le p-a-z,\qquad 0\le w\le1-z-b.
```

The conclusion below concerns

```math
b=p,\qquad w=0. \tag{2}
```

In particular $`a=y=z=0`$. Define $`L=\lceil C_1 M/B\rceil`$ with a fixed $`C_1`$ large enough to include every selected $`m/b_0`$ for an exact left divisor $`b_0\asymp B`$. Thus $`L=H^{1-p+o(1)}`$, $`C=L N^{o(1)}`$, $`R,D\le N^{o(1)}`$, and by (1)

```math
I\ge h B^2 N^{-o(1)},\qquad
I/J\ge B^2 N^{-o(1)}. \tag{3}
```

At a left copy $`(\theta,b_0)`$ put $`s=b_0\theta\bmod1`$. Every retained incidence has

```math
m=b_0 c x,\qquad n=m/b_0=c x\le L,\qquad |F(ns)|\ge N^{-o(1)}.
```

The exact $`c\asymp C`$ is specified by its right copy and $`x\asymp R`$. Each original right bin has at most $`N^{o(1)}`$ copies after the slow choice of the divisor tolerances. In particular at most $`N^{o(1)}`$ different $`n`$ can occur through any one right bin.

There are at least $`I(I/J)N^{-o(1)}`$ retained ordered pairs of incidences through a common right copy with the chosen translation denominator size $`D`$. Indeed the step selection in the cited prunings gives at least $`I D_B H^{-3\tau_0-o(1)}`$ such steps before the final outdegree deletion, with $`D_B\ge(I/J)N^{-o(1)}`$ and $`\tau_0\to0`$ the divisor tolerance. The deletion is unnecessary for the argument below. In each such ordered pair with endpoints $`s,s'`$,

```math
xs-x's'=a'/d+O(1/(C Y))\pmod1,\qquad d\asymp D. \tag{4}
```

Here $`x,x',d`$ are positive integers at most $`N^{o(1)}`$ and $`a'`$ may be reduced modulo $`d`$.

## 3. Obtaining low multiplicity

Partition the circle of $`s`$ into cells of length comparable to $`1/(YL)`$. Each cell contains the images of at most $`O(B^2)`$ left copies. Indeed there are $`O(B)`$ choices of $`b_0`$ with $`O(B)`$ inverse branches each, and the interval at each inverse branch has length $`O(1/(YM))`$. Left separation gives the assertion. Since the number of possible $`n`$ at a right bin is subpower, a pair consisting of a cell and a right bin supports at most $`B^2 N^{o(1)}`$ retained incidences.

At a given first incidence, (4) confines the second endpoint to at most $`N^{o(1)}`$ cells, simply by enumerating $`x,x',d,a'`$ and the inverse branches. Each such next cell is paired with the same right bin. The number of possible second incidences is thus at most $`B^2N^{o(1)}`$, and the same holds in reverse. In view of (3) and the lower bound for ordered pairs, there are at least $`I N^{-o(1)}`$ incidences on cell and right-bin combinations of multiplicity at least $`B^2 N^{-o(1)}`$. Explicitly, choose the subpower factor in this threshold small enough that steps whose second incidence fails the threshold account for less than half of all steps, by the bound on possible next cells per first incidence. Then use the reverse upper bound on steps per retained second incidence.

The total incidence count per right bin after the original degree selection is $`O(D_B)`$. The step lower bound and the upper bound $`I B^2 N^{o(1)}`$ give $`D_B\le B^2N^{o(1)}`$. Thus each right bin meets at most $`N^{o(1)}`$ of the selected cells of multiplicity at least the threshold. Keep just the incidences on these combinations.

Since the left copies number at most $`K N^{o(1)}`$ and $`I\ge K L N^{-o(1)}`$ by (1)–(2), at least $`I N^{-o(1)}`$ kept incidences belong to left copies with at least $`L N^{-o(1)}`$ kept incidences each. Here again one chooses the new subpower threshold sufficiently small. There are at most $`L`$ incidences per left copy. Selecting one such copy per cell gives a family $`S`$ of images $`s`$ with

```math
|S|\ge (I/(L B^2))N^{-o(1)}
  \ge (h/L)N^{-o(1)}.
```

For each selected image use the distinct $`n=m/b_0`$ on its kept incidences for $`E_s`$. Each arc of length $`1/Y`$ meets boundedly many right bins. Each right bin has only $`N^{o(1)}`$ selected cells and $`N^{o(1)}`$ possible $`n`$ values. Therefore $`ns`$ has the required multiplicity at this resolution. In particular if $`p<1`$, a single copy already forces $`h\ge L N^{-o(1)}`$ by the upper bound on $`J`$ and the distinct values of $`n`$ at that copy. The condition $`Y\ge N`$ then holds.

**Conclusion.** Under (2), if $`p<1`$ the Fourier corollary in [row inverse §1](../spectral-rows/README.md#1-statement) gives a translate of a rank at most two integer generalized arithmetic progression of volume $`N^{1+o(1)}`$ containing $`N^{1-o(1)}`$ labels of this role. If $`p=1`$, the graph instead witnesses at least one multiplier with $`|F(m\theta)|\ge N^{-o(1)}`$ at $`K N^{-o(1)}`$ of the original representative angles.

## 4. Where this changes the original paths

In the absence of an energy bound take $`\sigma=0`$ in the cited graph formulas. The length choices in Single §2 require $`p-b+\sigma>0`$ only when $`w=0`$. In fact for positive $`w`$ the chosen lengths satisfy $`2w>p+\tau`$ or $`3w>b+\tau`$ or $`jw>b+\tau`$ respectively. Thus $`S=jw-E_j+y+z+\rho+(j-1)(k-k_0)>0`$ since $`\rho\ge-\tau`$, $`E_2=p`$, and $`E_j\le b`$ for $`j\ge3`$. When $`w=0`$ and $`p>b`$, choose the large fixed length there as before. All remaining exponent comparisons through the rational assignments are unchanged by setting $`\sigma=0`$. This applies to either pass and to the modifications with $`\tau=0`$ in [Decomposition §4](../prime-window/decomposition.md#4-rational-assignment-on-ordinary-levels) in the stated range $`1-p\ge\sigma_{\mathrm{prime}}^2`$. In the surviving case $`w=0`$, $`p=b`$, apply §§2–3 above.

In the $`p=1`$ case it is sometimes important to have the large inner value at a positive fraction up to subpowers of the actual angular measure, not just at representative angles. The graph can be run on the subset where no such large inner value exists, since the selection uses only comparability of the measures within the selected cells. More precisely if every angle in the working subset has $`|F(m\theta)|\le H^{-\zeta}`$ at all the available multipliers, with fixed $`\zeta>0`$, the actual value selection gives $`a\ge\zeta`$. The case $`p=b`$ then cannot occur. Where this restriction concerns an earlier state of the sum before the second pass, it persists on any subset of the available multipliers.

These conclusions isolate the graph obstruction. The local rational and projected estimates, the passage from a cubic to signed trilinear integrals and the treatment of primitive coefficients below all fixed powers require separate arguments.

## 5. Returning to complete multiplier sums

Here we strengthen the $`p<1`$ conclusion for the tests in [centered kernel §3](../spectral-rows/kernel.md#3-the-smooth-kernel-with-optional-prime-tests). In each pass suppose the current sum at each representative, before selecting a dyadic inner level, has the form

```math
H^{-1}\sum_m\psi(m/M)c(m) F(m\theta),\qquad
|\text{current sum}|\ge\delta N^{-o(1)}. \tag{5}
```

The smooth functions have subpower size and total variation on fixed support. The prime tests and the exact gcd restriction in that note are allowed. The latter can depend on the cell, as in Single §4. Use the allowable prime tests of the kernel assertion there. Also assume $`H\le N^{1-\tau_1}`$ for fixed $`\tau_1>0`$.

**Conclusion of either pass when $`p<1`$.** Either a centered symmetric integer progression of rank at most two and volume $`N^{1+o(1)}`$ contains $`N^{1-o(1)}`$ labels, on a subsequence, or one can complete the rational assignment of that pass as in §4. More precisely, under a fixed exponent gap against the centered progression conclusion the graph construction producing the usual assignments can be run on a subpower fraction of the original representative angles with the original level exponents. Only the incidence choices within a representative may be further restricted. All conclusions conditioning on the full sum or on the current gcd restriction remain valid at those representatives.

**Proof.** Assume the fixed structural gap. It also rules out translated progressions of rank one since the translation is one extra step with coefficient bound one. If the graph is already in the ordinary assignment case there is nothing to prove. Otherwise (2) holds and $`L=H^{1-p+o(1)}`$ is polynomial. Use §§2–3 to keep $`K N^{-o(1)}`$ angles and at each select a left divisor $`b_0\asymp B`$ from a copy with $`L N^{-o(1)}`$ incidences. We record all these angles, using as the first family in [alignment §2](../spectral-rows/alignment.md#2-two-simultaneous-rows) the cell representatives from §3. Indeed each image can be rounded to a representative within its cell with error $`O(1/(YL))`$. The number of selected cells is at most $`(h/L)N^{o(1)}`$ since each chosen representative has $`L N^{-o(1)}`$ incidences, with subpower right-bin multiplicity, and $`J\le hN^{o(1)}`$. Taking one left copy per angle keeps at least $`K N^{-o(1)}`$ angles since the number of copies at one angle is subpower. By (1) and (2), $`K\ge (hB^2/L)N^{-o(1)}`$. This verifies the cardinality and separation hypotheses of alignment for the first family.

We also retain the following information. Each selected angle individually has $`L N^{-o(1)}`$ distinct $`n\le L`$ on its chosen copy. Among its cell and right-bin combinations only the heavy combinations of §3 are used.

For a threshold $`T`$ split the current multiplier sum of (5) at this representative into two parts according to

```math
b_0/(b_0,m)\le T \tag{6}
```

and its complement. Use the same split at all selected representatives. If, for some $`T=N^{o(1)}`$, at least $`K N^{-o(1)}`$ representatives have the first part of size at least half the current magnitude, choose one such representative per occupied cell. This gives at least $`K N^{-o(1)}/B^2\ge (h/L)N^{-o(1)}`$ cells. Each representative gives its own $`s=b_0\theta`$ and $`E_s`$ of size $`L N^{-o(1)}`$, with subpower multiplicity at scale $`1/Y`$ as in §3. Apply [centered kernel §4](../spectral-rows/kernel.md#4-centered-progression-conclusion) with $`b=b_0`$. The lower bound on the unnormalized sum there follows from $`H\delta=L N^{o(1)}`$. This contradicts the centered progression gap.

Consequently there is a fixed $`\zeta>0`$ such that, on the sequence under consideration, at least half the selected representatives have complementary part of size at least half the current magnitude at $`T=N^\zeta`$, for all sufficiently large $`N`$. Otherwise take $`\zeta\downarrow0`$ and a diagonal subsequence on which more than half have the first part reaching that threshold. The latter possibility was excluded above.

Repeat the incidence graph selection on these representatives with only the complementary multipliers available. The numerical conditions (1), the exponents $`p,y,z,\rho,k`$ and the step arguments still apply. If the new graph is in the ordinary assignment case use those assignments. If again (2) holds, §3 gives a second family with the same scales up to subpowers. Indeed the new left divisor $`b'_0`$ has exponent $`p`$, so the new $`L`$ also has the old exponent. One can increase both upper bounds on the row lengths to their maximum, losing only subpowers in the densities and the angular error. Both families are present on at least $`K N^{-o(1)}`$ of the original separated representatives. The multiplier at the new copy is divisible by $`b'_0`$, and so

```math
\frac{\max(b_0,b'_0)}{(b_0,b'_0)}
  \ge \frac{b_0}{(b_0,m)}>N^\zeta.
```

Alignment §2 with $`Y_1=Y_2=Y`$ forces a translated progression of rank one, another contradiction. This proves the assertion.

In the last paragraph the complementary mask is used only to force assignments by paths. In the first pass the original full level still holds in the selected portions of all the retained cells. In a second pass the original exact gcd level is still available on the preselected portions, and all edges used for assignments still have that exact gcd. One must use those original levels in the projected estimates, without putting the complementary mask on any projected operator. The incidence graph has no need of a global square bound for the masked sum, since the range of $`p`$ and all the cell counts are retained from the original selections.
