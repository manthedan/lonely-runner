# The dense triple estimate

[Main results and proof index](README.md)

Use [the weighted hypotheses](../fourth-stage/README.md#1-weighted-triples). In a large dyadic family of weight $`N^{2-o(1)}`$ write $`\alpha=[h]`$ for the coefficient exponent and $`\mu=[D]`$ for the triple height exponent. Here brackets denote limiting logarithms to base $`N`$ along subsequences. We prove that

```math
\alpha=1,\qquad \mu\ge 2.7
```

are incompatible. Use the [five-prime estimate](../three-omissions/README.md#1-weighted-triples) to assume $`\mu\le2.70419`$.

Take the [dense preparation](../dense-endpoint/triples.md#1-preparation) in both orientations. It only needs $`\mu>5/2`$ in the weighted reductions. With $`x`$ a largest speed and $`G=\gcd(x,y,z)`$, the anchor is $`(x,G)`$, row label $`y`$, column $`z`$ and slope $`R=B/C`$ from $`Ax+By=Cz`$. Keep the same fixed-margin exclusions as there. At $`\alpha=1`$ there are $`N^{3-o(1)}`$ entries with scaled weights between $`N^{-o(1)}`$ and $`1`$. An incidence on $`m`$ positions specifies the anchor, the $`m`$ ordered row labels and a common column, where $`m`$ is any fixed constant. We call $`N^{m+2-o(1)}`$ incidences a full count.

We use the [weighted comparison](../branches/main.md#5-comparison). On a full count of incidences one cannot recover the slope of a missing row relative to another row modulo an auxiliary modulus $`Q`$ with

```math
[Q]>3-\mu,\qquad S<1, \tag{1}
```

where there are $`N^{S+o(1)}`$ possible records made without the missing row. Recovery may use all the labels and give a bounded list. We use the unit tests and fixed choices of positions from the linked proof. There is no cost depending on $`m`$ in (1).

## 1. Local equations

For $`k=7,8,9,10`$ put

```math
b_k=\frac{\sum_{i=0}^k(-1)^i\binom ki(k/2-i)_+^{k-1}}{(k-1)!},
  \qquad W_k=\frac{k-1/b_k}{2},
  \qquad F(k,\delta)=\frac{k-(2+\delta)M_k}{W_k-M_k},
```

with $`M_k`$ from [the central sections](slices.md#1-three-bounds) for $`7\le k\le9`$ and $`M_{10}=0.8375`$. Write $`P`$ for the earlier modulus, initially $`1`$, and $`x_*=\mu+[P]`$. Here are the local thresholds.

| $`k`$ | Omissions $`\ell`$ | Support bound $`d=k-\ell`$ | Required lower bound on $`x_*`$ |
| --- | --- | --- | --- |
| 9 | 2 | 7 | $`x_*>F(9,1/2)`$ |
| 8 | 3 | 5 | $`x_*>f_7=F(8,1/3)`$ |
| 7 | 3 | 4 | $`x_*>f_6=F(7,1/3)`$ |

After the fixed packing exclusions, on every sufficiently long fixed block of labels a bounded list supplies a vanishing homogeneous equation supported on at most $`d`$ slopes. It is active, meaning each participating partial is nonzero at the incidence. The lists depend on the anchor and block labels and on $`P`$ and the projective class of these slopes modulo $`P`$. They are of bounded degree and polynomial height. In particular for the first row of the table at $`P=1`$ the lists require **no modular class data**.

Indeed use the [transformed gradients](../branches/normals.md#2-good-columns-and-short-vectors) with a common large even width $`D`$ and cutoff $`\delta<1/\ell`$ close enough to $`1/\ell`$. This $`D`$ denotes width, independent of the triple height. A nonempty good collection gives

```math
x_* w\le kDn+(x_*-2-\delta)J,\qquad
w/(Dn)\longrightarrow W_k.
```

Here $`n`$ is the central monomial count and $`J`$ the sum of the dimensions of the positive-order vanishing spaces. The width limit follows by inclusion-exclusion. The thresholds force $`J/(Dn)>M_k+\eta`$ for some $`\eta>0`$ since $`W_k>M_k`$ and $`x_*-2-\delta>0`$.

Use the [long-block proof](../three-omissions/modular.md#1-the-local-equations) with these widths and omissions. On a homogeneous good block take simultaneous equations on $`d`$ free positions with any $`\ell`$ extras, having $`2\ell-1`$ positions in each gap. Unless specialization gives a projected equation on the free positions, choose $`\ell`$ extras of a common bit in each gap. The leading monomial estimate with this one word gives $`J/(Dn)\le M_k+o_{D\to\infty}(1)`$ by Riemann summation. On a homogeneous removed block take a spaced core as in [the short-vector argument](../modular-lifts/determinant.md#5-removed-columns-on-a-long-block). Its common diagonal here is $`\operatorname{diag}((B_i,C_i)/C_i^2)`$ and the product labels are $`B_i C_i/(B_i,C_i)`$. Either there is a gradient combination on at most $`d`$ positions, giving the desired projection, or its proof gives a packing obstruction with rank $`r'\ge d`$ and short-vector support size $`s\le k`$. This is excluded since $`(s-r')\delta\le\ell\delta<1`$. The [packing hypotheses](../branches/packing.md) hold by the dense preparation and the height bound on the kernel basis from that short-vector argument.

These deductions are local, using finite Ramsey within the chosen fixed block. Use [active reduction](../jet-height/nested.md#2-preparing-a-list-of-equations) on all the projected equations. Every resulting support has at least two slots since slopes are nonzero. We may also factor over the rationals and take an irreducible equation, since a nonzero gradient at a zero implies that just one factor vanishes, simply, and its gradient is proportional there.

## 2. Six-slot nonconcentration

The [exact comparisons](check_constants.py) use

```math
\begin{aligned}
  F(9,1/2)&<2.7,\\
  f_7&=\frac{2481544970831731}{879752233213599},\qquad
    f_6=\frac{1843278661}{619634649},\\
  \sigma&=0.00448,\qquad
    6+f_6+f_7-4\mu+\sigma<0.999995.
\end{aligned} \tag{2}
```

In particular $`\mu+\sigma<f_7<f_6<3`$.

The [six-slot nonconcentration assertion](../dense-endpoint/triples.md#2-no-concentration-on-six-slots) holds in both orientations. Namely, at any fixed degree bound, for some $`\eta>0`$ outside at most $`N^{7-\eta}`$ choices of anchor and six rows, every nonzero homogeneous rational equation of that degree bound holds at at most $`N^{1-\eta}`$ common columns.

To check the change of thresholds, suppose there is concentration. Use the cited repetition proof to obtain a full count on six parts of arbitrarily large fixed equal size. Every choice of one slot per part has an active equation with the same support pattern, from bounded lists depending only on those labels and the anchor. Use four, three and two recorded residues at nominal cumulative exponents

```math
f_7-\mu,\quad f_6-\mu,\quad 3-\mu.
```

Throughout the proof we add $`j\zeta`$ to nominal cumulative exponents at step $`j`$, for a sufficiently small fixed $`\zeta>0`$. The first prime recovers all the slopes in the participating parts projectively. Then use the last two rows of Section 1 at successive primes within recovered blocks. The storage before margins is $`2(3-\mu)+(f_6-\mu)+(f_7-\mu)<1`$. This contradicts (1).

We recall the recording conventions in that proof. A pattern on every fixed-size subset is made constant on an arbitrarily long fixed subblock by starting with sufficiently many positions. By [sliding](../tangent-rank/sliding.md#4-recording-and-recovering-residues), the supports are connected by single replacements and their union is arbitrarily long. For support size $`s`$ we can thus recover the whole union with $`s-2`$ ratios at this prime. Take the missing and reference positions from the last recovered block, and start each previous recovery with a support containing the missing position. Normalize at another slot, record the other $`s-2`$ ratios, and solve for the missing slot. Each active partial is a unit, so among nonzero univariate specializations a bounded list of roots contains the true value. Successive replacements require at most one new root each. Change normalization to the reference position after each recovery.

Use the [preparation of primes and lists](../branches/main.md#3-incidences-and-lists) throughout. Choose fixed block sizes first, imposing the packing exclusions at every needed subtuple size before choosing primes. At each stage prepare every required list with the actual earlier class on its prescribed slots, including all bounded choices at earlier stages. Require the new prime to avoid the anchor modulus and all nonzero numerators and denominators tested, including active partials and slope entries. Each incidence excludes only boundedly many primes at the specified new positive exponent. By averaging we can retain a full count. Finite choices of positions and support patterns can then be made common by pigeonholing. The record uses only fixed ratios among positions other than the missing one. In reconstruction, lists can use all the original row labels, but any needed earlier projective classes must have been recovered. We keep the whole original fixed tuple as labels throughout.

## 3. One small prime before the ten-slot determinant

Take $`K`$ ordered row positions with $`K`$ sufficiently large and fixed. We start with a full count by the power mean. As in [the dense selection](../dense-endpoint/triples.md#3-equations-on-seven-coordinates), we may assume that for the anchor the number of exceptional six-tuples in each orientation is at most $`N^{6-\eta/2}`$, and each six of the chosen positions is nonexceptional. At each degree bound the cost of the anchor exclusions is at most $`N^{K+2-\eta/2}`$ and that of the row exclusions at most $`O_K(N^{K+2-\eta})`$. Use a sufficiently slow diagonal to impose this eventually for every fixed degree bound.

Use the first row of Section 1 at $`P=1`$ on each subset of the requisite fixed size. No support of size at most six need be kept here. Indeed for each fixed choice of the $`K`$ labels and anchor the candidate lists are bounded and independent of the column. Each such shorter equation, padded to six positions, excludes at most $`N^{1-\eta}`$ columns by Section 2. Thus every subset offers a seven-slot active irreducible equation.

Pass by finite Ramsey to a long block with common ordered support pattern. Take a spaced core with at least the subset size left unused in every gap of the block, including both ends. Each seven of this core extends to one such subset with exactly that support. Select one equation per seven. Their degrees and coefficient height exponents are bounded independently of $`K`$ since the local size in Section 1 is fixed. At the first prime of nominal exponent $`\sigma`$, five ratios recover the entire core projectively, by the sliding argument. Indeed any seven is available and any chosen missing slot in the core may be omitted in the record. Denote this prime by $`P`$. In particular

```math
x_*=\mu+[P]>2.70448.
```

On each ten slots of the core use the good-column and removal systems of the transformed gradients at this $`P`$, with $`\delta=0.249999`$. Since

```math
2.70448\,W_{10}>10+(2.70448-2-\delta)A,\qquad A=0.8375,
```

the good-column inequality in Section 1 now implies $`J>(A+\eta')Dn`$ with some fixed $`\eta'>0`$ for sufficiently large fixed width.

### Testing for a shorter projection

Consider each subset of a sufficiently large fixed size $`K'`$ in the core. Combine the seven equations on it with the ten-slot systems at the actual column and earlier class. Include the following projections in the candidate lists.

* If a nonzero gradient combination is supported on at most six positions, include the [projected equation](../branches/normals.md#1-a-criterion-for-a-projected-equation) on these positions. The diagonal can be used throughout, since it is common at the column.
* For each subblock with all tens good impose its seven equations and all the vanishing equations of the good systems on its tens. If [specialization](../tangent-rank/local.md#3-a-specialization-fact) onto six slots gives an equation there, include that equation. It suffices to test subblocks of size at least ten.

Include all bounded choices of systems and active reductions. The only information from $`P`$ needed in these lists is on the $`K'`$ slots. The seven equations may involve additional row labels in **constructing** their lists, but never an earlier modular class on those additional positions. Call a subset successful if an active equation with at most six positions is available. Color by a selected support pattern, or failure. The lengths are fixed independently of $`K`$.

On a sufficiently long homogeneous success block use the following records, with the same margins as before.

| Step | Residues | Nominal cumulative exponent |
| --- | ---: | --- |
| Initial sevens | 5 | $`\sigma`$ |
| Shorter projection | 4 | $`f_7-\mu`$ |
| Section 1 on eight | 3 | $`f_6-\mu`$ |
| Section 1 on seven | 2 | $`3-\mu`$ |

The shorter projection uses the earlier class on the recovered core. The last two steps use only the class on the preceding recovered union. These unions can be arbitrarily long fixed blocks by sliding, so every slot needed later can be recovered. The pre-margin cost is

```math
S_0=2(3-\mu)+(f_6-\mu)+(f_7-\mu)+\sigma<0.999995
```

by (2). Thus a full count admitting this choice is impossible by (1). By finite Ramsey and pigeonholing we are left with a full count admitting a failure on $`K'`$ slots. All prime and list preparations for the success alternative can be restricted to that alternative after the prime $`P`$ has been chosen.

## 4. Keeping the original seven equations

At a failure combine the transformed gradients on these $`K'`$ positions. The common orthogonal kernel contains the vector of product labels. It projects onto every six since otherwise there is a nonzero gradient combination supported on those six. Its dimension is exactly six, since the first six positions together with any additional one carry a full-support seven-equation with nonzero partials. Its basis with identity on the first six has entries of polynomial height with exponent independent of $`K'`$. Solve for each new coordinate using one of these seven-equation gradients.

Apply finite Ramsey inside the failure, coloring tens by removal or goodness with the leading exponent sets, and sevens by the ordered list of individual degrees. A sufficiently long homogeneous block with every ten removed is excluded by [packing](../branches/packing.md). Indeed the kernel basis gives independence on every six and the short vectors give a dependence on every ten, with $`4\delta<1`$. The height bound just proved allows the packing length to be chosen before $`K'`$. Thus a sufficiently long block survives with every ten good and both colorings constant.

The simultaneous system on this block extends algebraically independent values at its first six positions, since otherwise specialization would give success. Every six of its values are independent by the [single replacement argument](../dense-endpoint/triples.md#3-equations-on-seven-coordinates). Indeed in a seven-equation adjoining one new position to six independent ones, work over the rational function field of any five. The equation remains irreducible in the last two arguments. If the new value were algebraic over the five, the old sixth being transcendental forces its coefficients in that old argument to vanish at the new value, yielding a proper factor. Thus replacement preserves independence. By [ordered diameters](diameters.md) and the strict lower bound on $`J`$, the chosen seven-equations on the block are multiaffine.

The ten-slot systems used in proving this fact depend on the earlier class. **The seven-equations do not require that class to list.** Fix an anchor giving $`N^{K+1-o(1)}`$ surviving incidences. For $`N^{K-o(1)}`$ choices of the $`K`$ rows there are $`N^{1-o(1)}`$ surviving common columns. On each such tuple we may fix eight of the final positions and their seven-equations on still $`N^{1-o(1)}`$ columns by bounded pigeonholing, without specifying any residue modulo $`P`$. Hence there are $`N^{8-o(1)}`$ distinct eight-tuples with the multiaffine equations, by the trivial extension count.

This is exactly the input at [the common rational family](../dense-endpoint/triples.md#4-a-common-rational-family), with the nonconcentration from Section 2. Sections 4 and 5 there apply unchanged. In particular the two ranks sum to seven, their entrywise product has full product rank on a common block, and the modular minor bound forces $`\mu\le8/3`$. This is a contradiction.
