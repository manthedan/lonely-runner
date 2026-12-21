# The limiting rows and angles outside rational arcs

[Main statements](README.md)

We finish [the local estimates](local.md), using their notation.

## 1. Counting entries at the projected exponent zero

At [local (15)](local.md#5-selecting-an-operator-and-eliminating-positive-exponents), the original and shortened lengths have common exponent $`\ell=l+f`$, and

```math
\sigma=t-\xi_0-l,\qquad [d]=j-z,\qquad T=h/k.
```

The lower bound (12) and the first norm bound give $`|G_{B_0}|\gtrsim1`$ on projected sample measure of exponent $`\sigma`$ at each retained index. Here $`B_0`$ is subpower. Since $`\mu_k\gtrsim1`$ we have subpower many choices for $`k`$. For fixed $`k,r`$ there are at most $`H^{j-z+o(1)}`$ indices. Fix one $`k`$ and $`H^{\xi_0+z+o(1)}`$ distinct conductors $`r`$, one retained index per conductor.

Follow [projected rows §2](../filtered-winners/projected-rows.md#2-counting-rows) at these indices, with no prime test. We give details to keep track of the number of samples and denominators. For each $`r`$ take $`H^{\max(0,\sigma)+o(1)}`$ samples of the projected residue and real coordinate, separated within a residue by a fixed constant in $`u'`$. In each sample the residue is now $`c_i=B_0 c\bar a\bmod r`$, and we remember one original lift $`\theta`$. At positive length exponent, the Poisson kernel at a point $`(w_*,x_*)`$ of the physical space with $`w_*`$ a unit and $`x_*\asymp1`$ can be nonnegligible only if

```math
n_i\equiv w_* c_i\bmod r,\qquad
|L' n_i+r u'_i x_*|\lesssim r
\tag{1}
```

for some integer $`n_i`$.

Here one uses an arbitrarily small fixed power margin in Poisson decay and then decreases it sufficiently slowly. Each such sample needs $`\gtrsim1`$ mass of the absolute input on the indicated windows. Thus one physical point works for a subpower fraction of the samples, by the first norm upper bound. The integer $`n_i`$ is nonzero since $`r>1`$ gives a unit and $`r=1`$ requires $`|u'_i|>H^\eta`$. It has polynomial size in $`H`$ and subpower multiplicity by (1) and separation.

Every retained sample has $`\gtrsim L'`$ terms with $`(n,r)=1`$ and $`\left|\mathcal F(n c_i,n u'_i/L')\right|\gtrsim1`$. For $`\ell>0`$ bin them by $`n c_i\bmod r`$ and unit intervals of $`n u'_i/L'`$. A bin determines $`n n_i\bmod r`$ and confines $`n n_i`$ to an interval of length $`\lesssim r`$ by (1). Divisor counting gives subpower multiplicity. For $`\ell=0`$ the same multiplicity follows without (1) by enumerating $`n`$ and using unit inversion and separation.

Put

```math
s_0=B_0 c\bar a/r+u'/(L'NT).
```

It follows that the entries $`n s_0`$ have multiplicity $`\lesssim1`$ in intervals of length $`1/(NT)`$. This holds also across all selected conductors since the fractions have reduced denominator $`r`$, their pairwise spacing when distinct is at least $`H^{-20}`$ and all added offsets are $`O(U/(NT))=o(H^{-20})`$. A common unit permutation of the residues at each $`r`$ gives the same statement.

Expand the exact projection into unit permutations and the physical restriction $`(v/k,dr)=1`$ into divisors as in projected rows §2. The total absolute weight of the permutations is subpower, irrespective of their number. Equivalently, use the [exact conductor identity (4)](../filtered-winners/projected-rows.md#3-the-short-actual-angle-witness) there and ordinary lifting. By averaging over the expansion, for a subpower fraction of the entries we have

```math
\left|\Phi_{k,e}(ns)\right|\gtrsim1,\qquad
\Phi_{k,e}(x)=N^{-1}\sum_{ke\mid v} f(v)e((v/k)x)
```

for a common permutation per $`r`$, with $`s`$ obtained from $`s_0`$ by this permutation on its rational residue. The smoothing adds a bounded scalar Fourier factor at each term. We can retain a common $`e`$ since $`\mu_{ke}\gtrsim1`$ is necessary and $`\sum_e\mu_{ke}\lesssim1`$ with the finite cutoffs. By the preceding multiplicity and separated sampling, the number of surviving entries is at most $`T H^{o(1)}`$, using degree $`O(NT)`$ and $`\int|\Phi_{k,e}|^2\lesssim1/N`$. But it is at least

```math
H^{\xi_0+z+\max(0,\sigma)+\ell-o(1)}
  =T H^{f+z+\max(0,-\sigma)-o(1)}.
```

This proves $`f=z=0`$, $`\sigma\ge0`$ and $`\ell=l=1-p_B`$. In the scalar case $`t\le0`$, hence necessarily $`\ell=0`$.

## 2. Recovering original multipliers and centered boxes

For the small-value assertion use the **whole** projected sum [local (9)](local.md#4-other-conductors) at an original sample, before the choice of $`B_0`$. Its modulus is $`\gtrsim1`$ since $`[Qd]=p_B`$. Some contributing multiplier therefore has projected Fourier value of modulus $`\gtrsim1`$. Keep the unit restriction on $`n`$ there. Use [projected rows §3](../filtered-winners/projected-rows.md#3-the-short-actual-angle-witness) with $`m=(d/a)n`$. The removed divisor $`s_1\mid r`$ in its identity (4) has size $`H^{o(1)}`$ since its coefficient is at most $`1/\varphi(s_1)`$. Here and below a witnessing term is taken after the divisor expansion of the physical restriction. Thus $`|F_{k,e,\lambda}(m\theta)|\gtrsim1`$ with $`\mu_{ke}\gtrsim1`$ and $`\operatorname{den}(\lambda)\mid a s_1`$. The letter $`\lambda`$ here denotes the twist, independently of the slack in local (6). Since $`f=0`$, this contradicts the small-value test. No upper bound of subpower size on $`n`$ is needed. The actual coefficient $`\psi(m/M)c_\theta(m)`$ was nonzero before any expansion of the multiplier condition.

Consider $`\ell>0`$ for an ordinary role. For existence of a centered box use [projected rows §4](../filtered-winners/projected-rows.md#4-centered-version) with the row estimate of [peaks §2](peaks.md#2-two-versions-of-the-row-estimate). More explicitly, instead of selecting individual terms for $`\Phi_{k,e}`$ in §1, expand the full shortened sum after removing nonunits by exact conductor. Choose one permutation and physical divisor per $`r`$ preserving the lower bound for a subpower fraction of the samples, then fix $`e`$ across the conductors as before.

The normalized complete sum has subpower lower bound, so each such sample has $`\gtrsim L'`$ entries of subpower magnitude, hence the required multiplicity bound for those entries by (1). Rows with identical directions can be merged after thinning to one of them, losing only subpowers since each has $`\gtrsim L'`$ entries and there are $`O(L')`$ possible multipliers. We have $`\gtrsim T/L'`$ directions and $`T\gtrsim L'`$ by $`\sigma,\xi_0\ge0`$.

For each direction $`s`$ the large sum also implies

```math
\|q_1 s(v/k)\|\lesssim1/L_*,\qquad L_*=H^\ell
\tag{2}
```

for $`\gtrsim N`$ labels $`v`$ and some common $`q_1\lesssim1`$ at that sample. Indeed the smoothing factor in the multiplier variable has bounded variation since $`\Delta |u'|\ll1`$. Expand $`(n,r)=1`$ by divisors. At each label the sum over multiples of $`q_1\mid r`$ has magnitude at most $`\lesssim L'/q_1`$ when nonempty and at most $`\lesssim1/\|q_1 s(v/k)\|`$ by summation by parts. A term witnessing the full lower bound therefore has $`q_1\lesssim1`$ and satisfies (2). Pigeonhole $`q_1`$ first over labels at each angle, then across the angles. Multiplying all directions by this fixed $`q_1`$ costs at most subpower multiplicity by inverse branches. Apply the centered row estimate with weights on the divided labels, $`Y\asymp NT`$ and a common row length $`H^{\ell+o(1)}`$ large enough to contain all the multipliers. Multiplying the progression back by $`k`$ proves the assertion.

## 3. Witness inside a specified box

Still at $`\ell>0`$, suppose the labels all lie in a specified centered rank-two box of volume $`\lesssim N`$. It is occupied by the first norm lower bound. Use the original $`s_0`$ directions and entries of §1, with one original angle $`\theta`$ per sampled row. For each such row expand the complete shortened sum by the exact conductor identity (4) of projected rows, first restricting $`n`$ to units. As in [residual §3](../near-linear-grid/residual.md#3-the-projected-exponent-zero) a contributing term has removed divisor $`s_1\lesssim1`$, $`s_1\mid r`$, $`(s_1,r/s_1)=1`$, and effective phase $`n s(v/k)`$ with

```math
s=B_0 c\bar a\,\bar s_1/(r/s_1)+u'/(L'NT),\qquad
a s_1 s\equiv a s_1 s_0\equiv B_0 d s_1 k\theta \pmod1.
\tag{3}
```

Here $`\bar s_1`$ denotes the inverse modulo $`r/s_1`$. The real identity follows from $`L'=Ha/(QdB_0)`$, $`u'=hu/(QH)`$ and $`T=h/k`$. The subpower bound on $`s_1`$ again follows from the factor $`1/\varphi(s_1)`$. Apply (2) at this $`s`$ to obtain $`\|q_1 B_0 d s_1\theta v\|\lesssim1/L_*`$ on $`\gtrsim N`$ labels.

For use also below, if $`\gtrsim N`$ labels in this box satisfy $`\|x v-y\|\lesssim1/L_*`$ for fixed $`y`$, then for each axis with $`M_i`$ at least a fixed positive power of $`H`$ some positive $`q_i\lesssim1`$ gives

```math
\|q_i x u_i\|\lesssim1/(L_* M_i).
```

Indeed one fiber has $`\gtrsim M_i`$ indices, so by the [filling lemma](../paired-peaks/README.md#5-comparable-steps-and-near-rational-centers) on their differences, $`\|j q_i x u_i\|\lesssim1/L_*`$ for $`1\le j\le M_i`$. Use consecutive nearest integers. If $`y=0`$, the bound holds simultaneously on both axes with one common subpower multiplier. For a subpower axis take a label with nonzero index there, available by grid exclusion, and include its absolute index in the product of the $`q_i`$. Use the long-axis bound on that label.

Taking $`x=q_1B_0d s_1\theta`$ gives the approximation bounds of [rows (2)](rows.md#3-simultaneous-witnesses) at
$`b=q_1 q_2 B_0 d s_1=H^{p_B+o(1)}`$, using $`q_2`$ for the extra common multiplier. If the determinant vanishes, then by [rows (1)](rows.md#2-occupied-boxes)

```math
b\theta=i/g+O(H^{o(1)}/(NhL_*))\pmod1,\qquad g=(u_1,u_2),
```

for some integer $`i`$. Consequently (3) sends every entry $`n s_0`$ of this sample to

```math
q_1q_2 a s_1 n s_0=nki/g+O(H^{o(1)}/(NT))\pmod1.
```

Since $`\mu_k\gtrsim1`$ and all labels are multiples of $`g`$, ordinary grid exclusion gives $`[k,g]<h H^{-\kappa}`$, with two brackets denoting least common multiple. Thus $`g/(g,k)<T H^{-\kappa}`$. The rational values on the right occupy at most this many points. All choices of the multiplying integers and inverse branches together cost subpowers, so the original entries at determinant-zero samples occupy at most $`T H^{-\kappa+o(1)}`$ bins of length $`1/(NT)`$. By the multiplicity and count of §1 some sample must have nonzero determinant. This completes the local argument in the enlarged arcs.

## 4. The graph outside the enlarged arcs

It remains to treat [local (6)](local.md#2-squares-levels-and-central-arcs) outside the enlarged arcs there. Here $`R=B`$ and

```math
z\le p_0\le1-z-3\lambda
```

by the first bound of local (5). Use $`Y=Nh`$, $`M=H/Q`$, $`\varrho=[H/h]\ge-.001`$. Choose separated representatives at scale $`1/(YM)`$ from the given angular set, in number $`K`$ satisfying

```math
K=H^{k+o(1)},\qquad k=\max(0,k_0+3\lambda),\qquad
k_0=3p_0-z-\varrho.
```

Indeed a ball has normalized measure $`O(QH/h)`$ and the set in (6) has measure at least $`H^{3\lambda}\delta_0^{-3}`$ up to subpowers. Take a maximal separated set and thin when necessary. No bound polynomial in $`H`$ on the number of cells of the whole circle is required.

Run the incidence selection of [ordinary rows §§1–4](../filtered-winners/ordinary-rows.md#1-using-actual-values) with bounding mass one and fourth-moment gain zero. As there, it also works if a subset of the multipliers retains amplitude $`\gtrsim\delta_0`$ at each representative. Use the **actual** magnitudes $`|F(m\theta)|`$ on available multipliers with nonzero coefficient, discarding those below $`H^{-4}`$. At a common dyadic inner level $`H^{-a+o(1)}`$ we have at least $`K H^{1-p_0+a-o(1)}`$ incidences and at most $`h H^{2a+o(1)}`$ occupied frequency bins of length comparable to $`1/Y`$ by separated sampling and Parseval. All counts are polynomial in $`H`$. The multiplier bound $`\lesssim1`$ for $`c_\theta(m)`$ follows by divisor counting, so arbitrary angle dependence does not change these estimates.

Use the step and path estimates of [two passes §§2–3](../below-four/paths.md#2-paths-in-a-selected-set-of-cells), as in [single §2](../prime-window/single.md#2-local-arcs-and-graph-parameters). In their notation the left divisor exponent $`b`$ and step exponent $`w`$ satisfy

```math
0\le b\le p_0-a-z,\qquad 0\le w\le1-z-b.
```

For a fixed path length $`j\ge3`$ the slope requirement is

```math
S=jw-E_j+z+\varrho+(j-1)(k-k_0),
  \qquad E_j=(3-j)(p_0-b)+b.
```

If $`w>0`$ take the least $`j\ge3`$ with $`jw>b+.01`$. Then $`S>0`$, $`jw\le3`$ and
$`d=b+2jw-S\le b+jw+E_j-\varrho<6`$.
If $`w=0`$ and either $`p_0>b`$ or $`k>k_0`$, take $`j`$ sufficiently large and fixed to get $`S>0`$, again $`d<6`$.

For clarity, the only later restrictions on this choice of $`j`$ in the indicated rank and assignment counts compare the scale $`X=(RD)^j=H^{jw+o(1)}`$ there to $`Z=YM/H^{b+o(1)}`$. Here $`X^3=o(Z)`$ for every fixed length because $`\log N/\log H\to\infty`$. The rank-three bound $`O_j(X^3/Z)`$ is therefore negligible, and $`X^2/Z=o(1)`$ gives the same subpower multiplicity of a slope among the integer triples on a pair of copies. Their per-triple estimate (6) gives a pair with at least $`H^{S-o(1)}`$ slopes, as in their §3. This is impossible for $`w=0`$. For $`w>0`$ their rank-two identity (8) gives

```math
q\max(1,YM\|\theta-c/q\|)\lesssim H^d
```

at a representative. This is an enlarged arc since $`YM\|\theta-c/q\|=|u'|`$. Hence the calculation at positive $`S`$ always gives a contradiction. All operations up to this conclusion use only divisors of products of bounded powers of $`H`$ and the displayed graph counts. There is no need for a second assignment to restrict the rational denominator.

The only possible endpoint is now

```math
\lambda=0,\qquad b=p_0=p_B,\qquad w=z=a=0.
```

This proves in particular that a power excess in the ordinary cubic is impossible. At the endpoint each incidence has $`|F(m\theta)|\gtrsim1`$, ruling out the small-value condition by (1) of local, since $`\mu_1\gtrsim1`$ and the untwisted test is available.

## 5. Conclusions at the graph endpoint

Assume $`p_B<1`$ and put $`B_*=H^{p_B}`$, $`L_*=H^{1-p_B}`$. The cell count of [ordinary rows §§2–3](../filtered-winners/ordinary-rows.md#2-the-endpoint) holds with every subpower factor measured in $`H`$. It uses the counts of §4 and inverse branches, with at most $`B_*^2 H^{o(1)}`$ left copies in any cell of length comparable to $`1/(YL_*)`$ for the image $`b_0\theta`$ at a left divisor $`b_0=B_*H^{o(1)}`$. In particular at least $`K H^{-o(1)}`$ representatives have a left copy with $`\gtrsim L_*`$ distinct integers $`n\ll L_* H^{o(1)}`$ for which $`|F(n b_0\theta)|\gtrsim1`$. One such copy forces $`h\gtrsim L_*`$ by the subpower multiplicity of possible $`n`$ through a right bin, impossible on the scalar list.

For a specified occupied box, use just one such copy. Fejér averaging as in [spectral rows §1](../spectral-rows/README.md#1-statement) gives $`\gtrsim N^2`$ pairs with $`\|b_0\theta(v-v')\|\lesssim1/L_*`$. Fix a suitable $`v'`$ and use the filling step of §3 at $`x=b_0\theta`$, $`y=x v'`$. It gives the approximation bounds at $`b=b_0H^{o(1)}`$ on every long axis. If both axes are long but the determinant is zero, then $`\theta`$ is within $`\lesssim1/(NhH)`$ of a rational of denominator dividing $`bg`$, by (1) of rows. If there is a subpower axis, the long one has length $`NH^{o(1)}`$ and step $`u`$ with $`|u|\lesssim h`$. In that case $`\theta`$ is within $`\lesssim1/(NH|u|)`$ of a rational of denominator dividing $`b|u|`$. Both conclusions contradict the excluded enlarged arcs, since the respective products $`q\max(1,|u'|)`$ are $`\lesssim H^{p_B}h`$. Thus both axes are long and the witness has nonzero determinant.

For the centered-box conclusion without any specified box, suppose on some subsequence there is a fixed gap against the assertion at powers of $`H`$. Apply [ordinary rows §5](../filtered-winners/ordinary-rows.md#5-returning-to-complete-multiplier-sums), with its centering step adjusted as follows. Keep one chosen copy with left divisor $`b_0`$ per retained original representative. The corresponding images $`s=b_0\theta`$ are covered by $`\lesssim h/L_*`$ cells of length $`1/(YL_*)`$ up to subpower factors, by the right-bin multiplicity argument there. One may take one row per occupied cell, obtaining multiplicity $`\lesssim1`$ for $`ns`$ in arcs of length $`1/Y`$ as in that argument. There are $`\gtrsim K\gtrsim h B_*^2/L_*`$ original representatives before this last selection.

Suppose at $`\gtrsim K`$ of the retained representatives the original multiplier sum restricted by $`b_0/(b_0,m)\le T_*`$ for a common subpower $`T_*`$ still reaches half its lower bound. Use one representative per occupied cell as above, retaining $`\gtrsim h/L_*`$ of them. By Möbius inversion on $`b_0`$ there is at each representative a restriction $`A\mid m`$, $`A\mid b_0`$ with $`b_0/A\lesssim1`$, giving the same lower bound up to subpowers. The unnormalized multiplier sum averaged on labels at this angle therefore has magnitude $`\gtrsim L_*`$. Put $`m=An`$. At any label, for each $`E`$ let $`J=E/(E,A)`$, imposing $`J\mid n`$. Each $`J`$ occurs for subpower many $`E`$ since $`E\mid AJ`$. The kernels at $`J\asymp J_0`$ have individual magnitude $`\lesssim L_*/J_0`$, so Cauchy with $`\vartheta`$ gives combined magnitude $`\lesssim L_* J_0^{-1/2}`$. Thus $`\gtrsim N`$ labels have an individual contributing kernel of size $`\gtrsim L_*`$ at some $`J\lesssim1`$. Summation by parts gives

```math
\|A J\theta v\|\lesssim1/L_*,
  \qquad\text{hence}\qquad
\|Jb_0\theta v\|\lesssim1/L_*.
```

Fix a common $`J`$ by pigeonholing over labels and representatives, losing subpowers. Apply [peaks §2](peaks.md#2-two-versions-of-the-row-estimate) at the directions $`Js`$, retaining multiplicity by inverse branches. This gives the forbidden centered box.

Consequently, for some fixed $`\zeta'>0`$ the complementary multipliers with $`b_0/(b_0,m)>H^{\zeta'}`$ give at least half the lower bound on at least half the retained representatives, eventually. Otherwise let $`\zeta'`$ decrease sufficiently slowly to obtain the preceding case. Repeat the graph on these representatives using only the complementary multipliers. The scale exponents and lower bound in §4 are unchanged. A positive $`S`$ is impossible there, so another family of rows is obtained with $`b'_0=B_* H^{o(1)}`$. The new left copy at each retained angle has an available $`m`$ divisible by $`b'_0`$. Hence $`\max(b_0,b'_0)/(b_0,b'_0)>H^{\zeta'}`$. On these separated angles use [alignment](rows.md#1-alignment) with the original cells for the first family and new row representatives for the second, both at $`Y`$. These give the required approximations within $`H^{o(1)}/(YL_*)`$, with common row length $`L_* H^{o(1)}`$ taken large enough to cover all entries. The second family has the required size since each cell contains at most $`B_*^2 H^{o(1)}`$ copies and the same right-bin multiplicity bound applies in the new graph. We obtain a translated progression of rank one capturing $`\gtrsim N`$ labels. Adding its translation as a step of length one gives a forbidden centered box. This completes the proof of the structural conclusions.

## 6. Finishing the estimates

In the scalar case every dyadic level contributing at least $`H^{-o(1)}`$ to a cubic has $`p_0\ge1-8\eta`$ by the small-strip constant calculation, (15) of local and §§1,5 here. By local (5) each such level contributes at most $`H^{9\eta+o(1)}`$. There are $`O(\log H)`$ relevant levels, proving the claimed rough bound. A failure of every fixed saving on small values outside (4) of local gives a level obeying local (6) with $`\lambda=0`$ and those restrictions. The constant projection forces (4), and the other possibilities contradict the small-value test as proved above. In the ordinary case the constant projection was excluded by the grid hypothesis, so the same argument gives the saving on all small-value levels.

These savings are uniform for sufficiently small strip exponents. Indeed if not, first choose fixed exponents decreasing to zero and at each exponent a sequence of failures with powers tending to zero. Choose scales on a diagonal where all subpower factors have exponents tending to zero and every fixed comparison already invoked holds, including the first successively many fixed graph lengths. On the high offset band at conductor one take enough derivatives for all needed power errors at **each fixed positive** strip exponent before passing to this diagonal. In particular in (1) the Poisson cutoff there can first use a loss exponent below half that fixed strip exponent. The same adjustment works in the scalar pointwise and smooth operator estimates, as in [scalar grid §4](../scalar-grid/README.md#4-global-levels). All limiting comparisons then apply with $`\eta`$ tending to zero, including the fixed margins of the grid exclusion, the Fourier threshold and the return window. This again gives a contradiction, proving [the local assertions](local.md#1-notation-and-conclusions).
