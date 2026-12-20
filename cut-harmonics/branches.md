# The branch average for two residue classes

[Main theorem](README.md#1-the-result) · [Projection](projection.md)

Use (17) and suppose

```math
V_i\subset b_i+g\mathbb Z,\quad 0\le b_i<g,\qquad i=1,2.
```

We prove (11), again treating each $`\ell`$ separately.

## 1. Small linear relations

If some list has at most $`N H^{-\chi}`$ labels for any fixed $`\chi>0`$, its contribution has a fixed power saving. Indeed use (9) on $`R_1R_2G_3`$ with $`\beta<\chi/4`$, then on lower levels use (8) on the small list and one more. This estimate is uniform for every fixed $`\gamma,\eta`$ in range. We may therefore argue on sequences of terms with

```math
|V_i|\gtrsim N\qquad(i=1,2,3).
```

In detail, failure of a uniform power saving for a fixed choice of parameters gives a sequence where the normalized integrals are $`\gtrsim1`$, forcing these size comparisons. We will specify all parameter choices independently of the size losses.

There exists a fixed $`0<\sigma<\min(\kappa,1)/1000`$, depending only on the fixed parameters of the theorem, such that there is no congruence

```math
d_0(\lambda_1 b_1+\lambda_2 b_2)\equiv0\bmod g,\qquad
1\le d_0\le H^{10\sigma},\quad
0<\max(|\lambda_1|,|\lambda_2|)\le H^{10\sigma} \tag{20}
```

in integers for large $`N`$.

To verify this take $`\lambda_2\ne0`$ by exchange and put $`B=d_0|\lambda_2|`$. The relation expresses $`B b_2`$ as an integral combination of $`g,b_1`$ with coefficients $`O(H^{20\sigma})`$, since $`|b_i|\le g`$. All labels in the three lists are of the forms $`b_1+g x,b_2+g x,g x`$ with $`|x|\lesssim N`$. Hence each is of the form $`(g x'+b_1 y')/B`$ with $`|x'|\lesssim N H^{20\sigma}`$ and $`|y'|\lesssim H^{20\sigma}`$. The basis argument of [Expansion §1](expansion.md#1-the-scales) bounds the new lengths by $`\lesssim N H^{60\sigma}`$ and $`\lesssim H^{40\sigma}`$. This contradicts the common progression exclusion.

The separate grid exclusions also give

```math
(g,b_i)\le H^{1-\kappa/2}\qquad(i=1,2) \tag{21}
```

for large $`N`$, by using all labels in that list. Here we can decrease $`\kappa`$ to be less than $`1/4`$. Thus for the scaled lists $`w_i=e_i v_i`$, on the arcs (5),

```math
q\nu_{i,q}\lesssim e_i(g,b_i)+q/N
  \lesssim H^{1-\kappa/2}.
```

This is the count on a translated progression used in [Individual cutoffs §3](cutoffs.md#3-the-partition). It gives $`\|Z_i\|_2^2\lesssim H^{-\kappa/2}D/N`$ by (8) and its proof.

Choose $`\gamma`$ smaller than $`\sigma/10`$. When $`D\le H^\sigma`$, replace $`R_1,R_2`$ by $`G_1,G_2`$ in the integral at cost $`\lesssim H^{\sigma-\kappa/4}D/N`$ by the preceding square bounds, (8) and $`|G_3|\lesssim H^\sigma`$. But the average of $`G_1G_2`$ on the shifts $`u+j/g`$ vanishes identically. Each multiplier pair would require $`g\mid e_1 k_1 b_1+e_2 k_2 b_2`$, impossible by (20). The third sum is invariant on these shifts. This proves the required bound at the shorter lengths.

## 2. The invariant exclusions

Henceforth $`D>H^\sigma`$. Use one smooth cutoff on the whole of each of the first two lists. By [Slice Peaks Theorem 1](../slice-peaks/README.md#2-results), for any sufficiently small fixed $`\xi>0`$ there is $`c>0`$ such that

```math
\Pr\{|R_i-P_i|\ge H^{-c}\}\ll H^{-c} D/N,\qquad i=1,2, \tag{22}
```

where

```math
P_i(u)=\sum_k \psi_i(k/M_i) F_{i}^+(e_i k u),\qquad
F_{i}^+=F_{V_i}-T_\xi(F_{V_i}).
```

Indeed $`e_i V_i`$ satisfies (1) of that theorem with step $`e_i g`$, any member as origin, and tolerance $`\kappa/3`$ by (21). Use $`H'`$ and lower multiplier exponent $`\sigma/2`$ as in [Individual cutoffs §2](cutoffs.md#2-dependence-on-the-lower-multiplier-exponent). The central part is already small in measure by §1 above.

For a given $`u`$ consider all multipliers $`k`$ contributing nonzero terms in $`P_1`$ or $`P_2`$, retaining the identification of their list. This collection is unchanged when $`u`$ is replaced by $`u+j/g`$ by the single residue in each list and the equivariance of $`T_\xi`$. We can remove an invariant set of measure $`\ll H^{-c}D/N`$ after decreasing $`c>0`$, so that

* $`(k,g)\le H^\sigma`$ for every contributing $`k`$,
* $`\max(|k|,|k'|)/(|k|,|k'|)\le H^\sigma`$ for every two contributing multipliers, including within one list.

For the first exclusion, $`\lesssim D H^{-\sigma}`$ multipliers in the range have a larger gcd, by divisors. The event at each requires an individual Fourier value of magnitude above $`H^{-\xi}/2`$ and costs $`\lesssim H^{2\xi}/N`$ by Parseval. For the second use [Paired Peaks](../paired-peaks/README.md#1-event-theorem) on the two scaled lists, including each list against itself. Use a common multiplier upper bound $`\asymp_*D`$ and a fixed small exponent $`\omega`$ with $`N^\omega\le H^{\sigma/2}`$. Choose $`\xi`$ small enough for both exclusions and (22). These choices depend only on the fixed parameters.

## 3. Orthogonality at the retained points

Take $`0<\beta<c/10`$, decreasing $`c`$ so all preceding measure estimates hold with it. Let $`S`$ be the invariant set remaining in §2 with the further invariant requirement $`|G_3|\le H^\beta`$. Outside it the integral of $`|R_1R_2G_3|`$ saves a power against $`D/N`$, by (9) above level $`H^\beta`$ and by the measure estimate below that level.

On $`S`$ each contributing pair $`k,l`$ in $`P_1P_2`$ has character on the shifts $`j\bmod g`$ with frequency

```math
e_1 k b_1+e_2 l b_2\bmod g.
```

All these frequencies are nonzero and distinct. Indeed choose the two or four multipliers entering a claim of a zero frequency or of a collision of two different pairs. Their positive gcd $`p`$ satisfies $`|k|/p\le H^{3\sigma}`$ for each chosen multiplier $`k`$, by taking the least common multiple of its ratios to the pair gcds. The asserted equality would have the form

```math
g\mid p(\lambda_1 b_1+\lambda_2 b_2)
```

with integer coefficients not both zero, of size $`\lesssim H^{3\sigma}`$, obtained from the two coefficients or their differences by division by $`p`$. This contradicts (20) with $`d_0=(g,p)\le H^\sigma`$.

In particular

```math
\int_S P_1P_2 G_3=0,\qquad
\int_S |P_1P_2|^2\lesssim D/N. \tag{23}
```

For the first identity average over the shifts. For the second average the square over the same shifts. By orthogonality and $`|F_i^+|\le |F_i|`$ it is enough to bound

```math
\sum_{k,l}\int_{\mathbb T}
|F_{V_1}(e_1 k u)F_{V_2}(e_2 l u)|^2\,du,
```

over the supported nonzero multipliers. With normalization $`N^{-4}`$ the zero differences in the expansion cost $`\lesssim D^2/N^2`$. Otherwise, fixing $`k`$ and a pair of first labels leaves subpower many $`l`$ by divisors and then at most $`N`$ choices of the second label pair. This gives (23).

On $`S`$ outside the two exceptions in (22), replace $`R_1R_2`$ by $`P_1P_2`$. The integrated error against $`G_3`$ is $`\lesssim H^{-c}D/N`$ by (8) and the single-part bound of [Individual cutoffs §4](cutoffs.md#4-two-different-square-costs). On the omitted exceptions the original product again saves a power by (9) and the measure bound. The replacement costs at most

```math
\lesssim H^\beta (D/N)^{1/2}(H^{-c}D/N)^{1/2}
```

there by Cauchy and (23). Thus we can use the first identity in (23), proving a power saving for the integral of $`R_1R_2G_3`$. This proves (11) after summation, by (3).
