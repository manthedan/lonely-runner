# How many primed candidates can reach the same time?

[Main results and proof index](README.md)

## 1. Candidates and a fixed edge

Fix a current output $`m,t'`$. Consider either of the following families of paths from [Restoring the residues](release.md#3-the-corresponding-inputs).

* Use the paths retained after all changes, passing all the tests.
* At fixed $`r`$, use the paths through the first failure at $`r`$ of the lower-level test. In particular all these paths have just activated one of their slots at $`r`$, and both count bounds have held so far.

Fix further the current ordered anchor centers. Their labels have at most $`K^2`$ choices by the anchor rank bound. Now fix the labels $`x,y`$. Call any pair of extensions realized together on a path in this family an edge, and call each participating extension a candidate. Fix one realization whenever using an edge. Each candidate label has a unique numerator at the current time after fixing a common lift, hence a unique normal and assigned prime as in [the recovery for (17)](release.md#1-the-initial-output). This prime divides $`J'`$ just once.

Take a fixed edge with primes $`p_i,p_j`$. A candidate $`w`$ assigned a prime smaller than $`p_j`$ has

```math
p_j\nmid c_w. \tag{19}
```

Here its extension coefficient is $`c_w=u_w f_w`$. Indeed $`p_j\nmid f_w`$ by maximality of the candidate's prime through $`L^2`$. Hence $`p_j`$ divides the common displacement of this candidate triangle. If $`p_j\mid u_w`$, both anchor levels at $`p_j`$ would exceed that of $`w`$, forcing both anchor numerators divisible by agreement. This is impossible since they have equal levels and unit numerators there whenever that level is positive, by [Last Prime, Reversal §2](../last-prime/reversal.md#2-using-the-largest-prime) or the comparison with input $`j`$. None of the changes on the fixed edge involve $`p_j`$.

Also (19) holds for any candidate paired with that prime in some edge. Its own input paired deletions give $`p_j\nmid u_w`$ and its factor $`f_w`$ divides the input anchor displacement, which does not contain the partner prime by square exclusion and the form $`J=S U`$.

By the proof of [reversal there](../last-prime/reversal.md#2-using-the-largest-prime), every candidate satisfying (19) transfers to the current input copy of slot $`i`$, with the same normal and with hit radius $`C_1 s/N`$. Indeed $`R_i\nmid c_w`$ by the size and factor restrictions on $`u_w,f_w`$, so the multiplier changes by a unit at every prime of $`c_w`$. The congruence of residues persists by the definition of the current copies. The absolute error scales by $`|U_i|/(p_i p_j)`$ and thus is at most $`4s/(\lambda N)`$. This reasoning applies also to the original output before shifts, for any candidate whose hits translate back with the edge.

We use two consequences.

* Among candidates satisfying (19) there are at most $`K`$ at the current center of $`z_i`$. Indeed (11) holds for all candidates. At this center it implies $`w\le(4/\lambda^2)z_i`$. Equality of centers persists on transfer to the current copy of $`i`$ because both normals are preserved, and follows also by signed displacement scaling with the common anchors. These labels are counted by $`C_{z_i}`$ at that copy.
* Among candidates satisfying (19) there are at most $`K`$ **outside both extension centers of this edge**. Each such candidate stays high at every actual change along this edge so far, in the sense that its level at that prime is at least the required $`e_r`$. If there were a last change where it was lower, it already hit immediately after that change by translating back through the later high steps. It had a center different from the activated one since the later steps preserve equality of the centers. This would have failed the lower-level test. In the family failing at the current step, no candidate is lower at this step since each is itself a slot of a path activating here. Thus these outside candidates transfer back to the original output and then to the original input of slot $`i`$, where $`R_{C_1s}\le K`$.

The same statements hold with $`i,j`$ exchanged. In particular at most $`3K`$ candidates have coefficients avoiding **both** primes of a fixed edge.

## 2. Counting prime choices

Assume the family is nonempty.

1. Choose an edge maximizing the smaller of its two primes. Every candidate at a prime below this maximum avoids both primes in its coefficient, by (19). Thus the smaller prime of any edge has at most $`3K+1`$ possible values.
2. Fix one such smaller prime $`p`$ and take an edge with this smaller prime and with largest possible partner $`q`$. Every other partner at a prime below $`q`$ avoids $`p`$ by pairing with it and avoids $`q`$ by (19). There are thus at most $`3K+1`$ possible partner primes.
3. At two fixed ordered primes consider the possible candidate labels of the first slot. All avoid the other prime in their coefficient. Comparing with any one edge at these primes, at most $`K`$ such labels lie outside its two extension centers. At each of these centers carrying any such label, use an edge with its first slot there. Then at most $`K`$ labels in the first slot at that center are possible by the first consequence above. This gives at most $`3K`$ choices for the label. Likewise for the second slot.

Hence there are only $`O_K(1)`$ choices of the four ordered labels per distinguished pair of anchor centers. This use of both original and changed input copies avoids assuming any particular rank at the **output** extension centers. A new prime in the multiplier can reduce an extension denominator.

## 3. A preliminary count cutoff

We use a fixed small $`\delta_1>0`$ with $`2\theta+2\delta_1<\sigma/4`$, decreasing $`\theta`$ from the start if necessary. The constant $`D`$ in the lower threshold of [Inputs §2](inputs.md#2-orbits-and-a-conditional-count) is fixed with $`1/D<\delta_1`$. Put $`P=U,U^2,U^4,\ldots`$ and process the block $`[P,P^2)`$, taking

```math
A=(\log P)^{\delta_1}.
```

When an actual activation is to take place at $`r`$ in this block, first require at most $`A`$ hits at the current output time, **before** that change. Discard otherwise. For this discard we may use (18) with $`r`$ still unprocessed and the same multiplicity proof as in §§1–2. Indeed the paths considered before this attempted change have no earlier failure. The current candidate labels therefore need not be high at $`r`$ in this application. The extra weight of attempting a change is at most $`2/r`$. By Cauchy with (6) and [Last Prime (8)](../last-prime/average.md#1-uniform-moments) the total cost of this discard in the block is

```math
\ll (\log P)^{2\theta}
\sum_{P\le r<P^2}\frac1r\,\mathcal L_2(\mathcal W1_{\{R_{s'}>A\}})
  \ll (\log P)^{2\theta-\delta_1/20}. \tag{20}
```

Use $`\theta`$ sufficiently small that $`2\theta<\delta_1/40`$. At a subsequent first failure at this same change, at most $`A`$ hits have level at least $`e_r`$, as these all persist under the change.

## 4. Summing different failure primes

Consider first failures of the lower-level test in this block. At the current time after such activation, take its slot to be $`i`$ by relabeling. There is a lower hit at a different center from $`z_i`$, and it cannot share the center of $`x`$, since $`x`$ has unit numerator at $`r`$ and level at least $`e_r`$. Also $`r\nmid D'_{xz_i}`$. Thus $`E(P)`$ of [the width bound (5)](rate.md#2-averaged-width-bounds) occurs.

We must allow the activated label to vary with $`r`$. At a fixed current time and width, for each hit $`v`$ write $`b(v)`$ for the number of primes of the block dividing $`(v,n_v)`$. For each hit center $`C`$ put

```math
M_C=\sum_{v\text{ at }C}b(v).
```

Take one center $`C_*`$ maximizing $`M_C`$. Only configurations with at least four centers are used. Write $`X_*`$ for the number of centers.

First suppose the activated label lies away from $`C_*`$. Choose the activated label, prime and the center of $`x`$, at cost at most $`X_*\sum_{C\ne C_*}M_C`$. There are at most $`K`$ choices for $`x`$ by its rank. For $`y`$ there are at most $`A`$ choices since $`y`$ is high at this $`r`$, meaning $`v_r(y)\ge e_r`$. Here $`e_r`$ is known from the activated label. With $`r`$ and both anchors thus fixed, §2 bounds all choices left by a constant depending on $`K`$. The pointwise inequality

```math
\left(\sum_{C\ne C_*}M_C\right)^2
  \le \sum_{C\ne C'}M_C M_{C'}
```

holds since $`M_{C_*}\ge M_C`$.

The right side has bounded integral against $`(s')^{-2}dt'`$ at every width, by the individual-pair bound on the second moments of $`b(v)`$ in [the proof of (6)](rate.md#2-averaged-width-bounds). Consequently (18) and Cauchy bound the total contribution in this case by

```math
\ll A(\log P)^{2\theta}
\mathcal L_2(\mathcal W^2 1_{E(P)})^{1/2}
  \ll A(\log P)^{2\theta-\sigma/4}. \tag{21}
```

Indeed $`X_*^2\le 2 X_*(X_*-1)`$ and the weights $`1/(Bm)`$ have bounded sum.

Now let the activated label be at $`C_*`$. Fix the ordered anchor centers and labels, the latter at cost at most $`K^2`$. Among these activations at $`C_*`$ across all $`r`$ in the block, first consider edges on which the other prime $`p_j`$ is larger than $`p_i`$. Choose one with maximal such $`p_j`$. Then every activated label under consideration has chosen prime below this maximum. By (19) and the first consequence in §1 there are at most $`K`$ such labels. This consequence uses only equality of centers at the current time and the comparison with one current input copy. It applies unchanged when the different labels come from different failure primes.

On every remaining edge we have

```math
\log\log p_j\le\log\log p_i\le (2\log P)^{1/D},
```

since $`r`$ was in $`\mathcal D_i`$. Thus there are at most $`\mathcal J_P`$ choices for the other prime $`p_j`$, where $`\mathcal J_P`$ is the maximum, over hit pairs at different centers, of the number of prime factors of their displacement through this log-log cutoff. For each fixed $`p_j`$ there are at most $`K`$ possibilities for the activated label, by using one edge with this partner, the paired-prime part of (19), and the same first consequence of §1.

For each such label there are at most $`\mathcal H_P`$ possible $`r`$ by its activation. Apply §2 at each fixed $`r`$ to count remaining choices. The moments of $`\mathcal J_P/(\log P)^{1/D}`$ of any fixed positive order are bounded under $`\mathcal L_2`$. Indeed in the proof of (6) apply the displacement estimate to the exponential of the prime count divided by $`(\log P)^{1/D}`$, obtaining a bounded product since the prime reciprocal sum is $`O((\log P)^{1/D})`$. Hence by Hölder, (5), (6) and (18) the cost in this case is

```math
\ll (\log P)^{2\theta}
\mathcal L_2\big(\mathcal W\mathcal H_P
(1+\mathcal J_P)1_{E(P)}\big)
  \ll (\log P)^{2\theta+1/D-\sigma/2}. \tag{22}
```

The two cases together with (20) cost $`O((\log U)^{-c_2})`$ for fixed $`c_2>0`$, after summing the geometric bounds over the blocks.
