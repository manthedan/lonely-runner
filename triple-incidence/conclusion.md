# Narrow windows and elections

[Main results and proof index](README.md)

Keep the conventions of [Relation heights](height.md) on the two families $`\mathcal D,\mathcal M`$. Use the ordinary compact calculation of [Independent columns §1](independent.md#1-ordinary-intensity). In particular, even without any label restrictions, we only count independent columns in that calculation.

## 1. Short relations miss the nominal mass

For each fixed $`C>0`$ we claim

```math
\#\{(j_1,j_2,j_3)\in\mathcal M:H_0\le CN\}=o(N^3). \tag{15}
```

Here $`\mathcal M`$ can be all triples for a single factor. In the general case use the same sufficiently slow decrease of the cut exponent for each of a countable set of fixed tests. The choices can include all centered intervals of positive rational radii.

We first give two individual estimates for a common box $`[-r,r]^3`$, $`r>0`$ fixed. The first applies with no compact cutoff and even without any independence condition. If $`H_0\le LN`$ for fixed $`L`$, the hit probability off the central level is at most

```math
(2r)^3/N^3+O_{L,r}(1/(ND_*)) \tag{16}
```

by [the slice estimate](../triple-heights/central.md#1-a-slice-estimate) at parameter $`N/r`$, reflecting signs as necessary. After deleting the exceptional pairs the error sums to $`o(1)`$ by (2).

For larger $`H_0`$, we record a uniform Fourier estimate, also without any restrictions on columns. Given fixed residues $`n_i=r_i\bmod q`$ and any three bounded intervals $`I_i\subset[-r,r]`$, the unrestricted probability is

```math
\frac1{N^3}\left(\frac1{q^3}\prod_i |I_i|+o(1)\right)
  \qquad(H_0/N\to\infty). \tag{17}
```

Indeed for a smooth compactly supported test $`F`$ of the scaled errors, put $`t=q\tau`$ and periodize. The probability integral with this test multiplied by $`N^3`$ is

```math
\frac1{q^3}\sum_{\substack{\mathbf u\in\mathbb Z^3\\
\mathbf u\cdot\mathbf v=0}}
e^{-2\pi i\mathbf u\cdot\mathbf r/q}
\widehat F(\mathbf u/(qN)),
```

with the negative sign convention in the Fourier transform. Nonzero terms have norm of the frequency vector $`\mathbf u`$ at least $`H_0`$ and are separated in $`\mathbf u`$ by that amount. Packing and rapid decay give $`o(1)`$ in total for $`H_0/N\to\infty`$. The zero term is $`q^{-3}\int F`$. Use a fixed finite mesh and smooth upper and lower approximations, sending the mesh size to zero, to get uniformity for intervals. In particular at $`q=1`$ the common-box upper bound for all $`H_0>LN`$ has error at most $`\delta N^{-3}`$ if $`L`$ is sufficiently large in terms of $`r,\delta`$.

Now choose $`3Cr<1`$. At $`H_0\le CN`$ only the central level can meet this common box, since

```math
|\mathbf a\cdot\mathbf n|
  =|\mathbf a\cdot\mathbf z|/N\le3Cr.
```

On the full family $`\mathcal M`$ up through $`H_0\le LN`$ all central hits have negligible incidence on compact cutoffs by the [central level claim](height.md). Thus for $`L>C`$ sufficiently large we have the following charges on a fixed compact cutoff, up to aggregate $`o(1)`$.

* Charge the early family $`\mathcal D`$ at $`(2r)^3/N^3`$ per triple by [(7)](independent.md#3-the-two-early-cuts).
* Within $`\mathcal M`$ charge zero if $`H_0\le CN`$, then $`(2r)^3/N^3`$ up to $`LN`$ by (16), and $`((2r)^3+\delta)/N^3`$ above $`LN`$ by (17).

The sum without the zero charge or extra $`\delta`$ would tend to the full product intensity by the horizontal Riemann sums. This is exactly the answer obtained on exhausting the compact cutoffs, by [the ordinary intensity calculation](independent.md#1-ordinary-intensity). Consequently the upper limiting fraction in (15) is $`O_r(\delta)`$. This comparison is made along a subsequence realizing the upper limit, first at fixed cutoff and then exhausting. Letting $`\delta`$ tend to zero proves (15).

## 2. Product formulas

First take separate tests as in (3). Use (7) on $`\mathcal D`$. On $`\mathcal M`$ the triples with $`H_0\le CN`$ for any fixed $`C`$ have negligible compact contribution even for the full centered window $`[-R,R]^3`$, by (15), (16) and the central level claim. For $`H_0>CN`$ use (17) with $`C`$ sufficiently large for any prescribed tolerance. Its main term summed over the allowed residue triples gives the desired nominal product on this part of $`\mathcal M`$. Summing the bounds, exhausting and sending the tolerance to zero gives at most $`m_1m_2m_3`$.

In the one-factor case, (15) holds on all triples. Thus the same upper bound with the nominal expression in (4) works for any weight in $`[0,1]`$, since the only surviving estimate (17) holds individually. This proves both upper bounds.

For the opposite inequalities take complements in the full centered windows without residue restrictions. Partition each individual test and its complement into a bounded number of products of an interval and a residue set. Apply the upper bound to every other combination of these tests. Where necessary include the complementary weight $`1-F_N`$ on the desired combination. The nominal sums add to the full answer by §1, so all upper bounds must be equalities after exhaustion. Further subsequences may be taken to secure all limits involved. Linearity gives (4) for signed or complex weights. This proves the theorem.

## 3. Elections

Use the assumptions of [the corollary](README.md#2-winners). With fixed common denominator $`b_0`$ in the structural indices, replace all speeds by $`b_0v`$. An index $`(j,k)`$ becomes the integral index $`(b_0j,b_0k)`$ in the same presentation. At time $`t/b_0`$ the errors and numerators are unchanged, and the rank of extended columns is unchanged by scaling their horizontal and layer coordinates. Equivalently use time $`t`$ for the new list and $`b_0t`$ for the old one, preserving the uniform law on the original circle. Independence and all winner tests are invariant under shifting the old time by one, since it adds the speed to each numerator, a linear change on the extended columns. The extra principal levels may be taken for the integral realization. Heights and ratios are unchanged.

Take a subsequence with converging densities of each of the finitely many assigned layers. Layers of density zero disappear in probability by the union bound on hits in the full centered window. The same bound applies to their influence on elections, since a smaller speed at the same center as a hit is also in this window. Thus they have no effect on the limiting law. The [layer test](independent.md#2-layers-and-high-pairs) verifies (2) on all remaining full layers. Sublists and tests on positive speeds can be imposed by empty tests on all other positions.

As in [the finite election argument](../level-pairs/two.md#7-structural-elections), first test smaller speeds at ratios $`p/q<1`$ in lowest terms, $`q\le J`$ fixed. At a hit of $`v`$, the rejection at this ratio is exactly the conjunction

```math
(p/q)v\in S,\qquad q\mid n_v.
```

The first condition is on the label alone. Thus the truncated election is a test modulo a fixed common multiple of $`1,\ldots,J`$. With this truncation the theorem gives (3) over each ordered triple of layers. The individual means are the indicated nominal means, by uniform time on the auxiliary period. The first moments agree with those in the limiting law by the ordinary single-column intensity and the matching finite Riemann sums for the unmarked counts.

On each compact cutoff equal centers among independent pairs of columns cost $`o(1)`$, by [the pair argument](../pair-incidence/positions.md#1-uniform-integrability). Its dimension condition follows from (1), or directly for pairs since no layer zero in dimension one can contribute positive density. At the same center on proportional columns the ratio of the speeds equals the ratio of the columns. Only finitely many such ratios are possible on the cutoff by bounded local coordinates. Thus on that cutoff the two election rules agree in the limit once $`J`$ is large enough. To exhaust, the error in the limiting independent triple counts is bounded by the tail of the unmarked independent count, integrable by §1. Similarly the single counts have integrable unmarked bounds. Let $`J\to\infty`$ and sum over the finitely many choices of layers. This proves the claimed product of means.

In the case of a single winning count, different winners always have different centers. Two proportional columns within one factor would give the same center, since both the speed and the numerator are linear in the original coordinates. This exclusion persists on all compact charts. Thus a triple of distinct winners failing independence must use three columns of one factor, with each pair independent and the triple spanning a plane. This proves the last assertion.
