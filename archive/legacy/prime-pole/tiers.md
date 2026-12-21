# A covering selection in the zero entropy factor

[Results](README.md) · [Conditional locations](locations.md) · [Minimizing processes](minimum.md)

## 1. A minimal sublist

We use the [single-prime setting](README.md#1-setting-and-activity). An equivariant sublist means a measurable selection of points, keeping their original data, which commutes almost surely with each fixed translation of $`G`$, with multiplication by $`p`$ and with each projection (1). If the process is also stationary in $`K`$ require equivariance for those translations too. We require coverage in the ordinary gate $`\mathbb Z_p`$. For such a sublist every projected cover still holds by the same argument as for $`X`$.

There exists an inclusion-minimal equivariant covering sublist $`Y`$ up to null sets. Start at $`X`$ and choose decreasing equivariant covering sublists, at step $`j`$ attaining intensity within $`2^{-j}`$ of the infimum attainable inside the preceding sublist. Take their intersection. This still covers because around every bounded interval just finitely many points can contribute. Its intensity is the limit by monotone convergence of the deleted intensity. Every further equivariant covering sublist has at least this intensity, proving equality almost surely by stationarity and tiling. Here and below the admissible sublists may use the entire original process.

## 2. Tiers of witnesses

In every projected cover of $`Y`$ observe the points contributing at a time $`s`$. All interval tests here include the endpoints. Define the following disjoint tiers successively at $`k=1,2,\ldots`$.

* If the contributing set has exactly $`k`$ points and none has been put into an earlier tier, assign all these points to tier $`k`$.
* Use all times in all projected covers simultaneously at each step, always testing the **full** contributing set of $`Y`$. Points already assigned within step $`k`$ cause no change to this rule.

At a witness for step $`k`$ there is an open interval with precisely that contributing set. Indeed by local finiteness the original set of $`k`$ points contains all contributors throughout some neighborhood. Having fewer than $`k`$ at any nearby time would give a nonempty set with no earlier tier yet of size below $`k`$, contradicting its own step. Thus rational times suffice and all tests are measurable.

Each tier is equivariant. To see this, proceed by induction, working in the Palm law for $`Y`$ with already assigned tiers as additional marks. Its intensity is positive by coverage. Use [Scales §1](scales.md#1-projecting-around-a-point), replacing the test $`f_t`$ by the test that the root covers $`t`$, exactly $`k`$ points cover and none of these is in an earlier tier. Require strict interiors for all contributors and no other closed intervals there, using the ordinary gate. The open-interval observation justifies this choice. As before the root belongs to this tier if this test succeeds at some rational offset after some $`T_d U^h`$. Equivalence (3) and transport of membership follow identically. Translation in $`G`$ and any required translation in $`K`$ also preserve the rule.

The union of all tiers covers in every gate. Otherwise at an uncovered time the full nonempty set of contributors in $`Y`$ there would have triggered its own step. Minimality now shows that **every point of $`Y`$ has a finite tier** almost surely.

## 3. Reconstruction and entropy at each tier

For this proof use $`Y`$ with all its tier marks rather than $`X`$. It has the required symmetries by equivariance. Its first intensity is bounded by the original one, as is its second factorial intensity when the tier marks are ignored. These bounds suffice in [Scales](scales.md) and [Quantized disclosure](counts.md). In particular the exceptional-pair estimate still holds, and the boundary probability is at most $`4c^2\gamma/c_Y`$ at tolerance $`\gamma`$, where $`c_Y>0`$ is the intensity of $`Y`$. The exact Palm transformation laws follow from the symmetries alone.

Disclose independently with the tier included in the observation of each disclosed point. For each $`k`$ we claim recovery of the times and $`K`$ labels of all points in tier $`k`$, and the entropy bound (2) for this tier. The proof makes the following changes.

1. At step $`k`$ in [(8)](counts.md#1-rounded-tests) count the points after removal in two categories, earlier tiers and all other points. For the two resulting counts $`N=(N_1,N_2)`$ and their disclosed counts $`D=(D_1,D_2)`$, use

```math
v_1^{D_1}v_2^{D_2},
  \qquad w_1^{N_1}w_2^{N_2},\qquad
w_i=1-\theta+\theta v_i.
```

   Here $`v_i\in(0,1)`$ are rational. In the concentration proof truncate at total count $`M`$, giving expectation error at most $`\max(w_1,w_2)^M`$. The same finite inversion comparison applies at the coefficient $`(0,k-1)`$ by uniqueness of power series in each variable in turn.

2. For the candidate at an actual point of tier $`k`$ with conditional success probability $`>\xi`$ as in §2 above, the analogue of [(10)](counts.md#2-a-positive-fraction-of-empty-tests) has mass $`>\xi/2`$ at $`(0,k-1)`$. Indeed success gives exactly these counts after removing the point before the widening of the test. Widening only costs the same boundary error as in (10).

3. Suppose this point is undisclosed. If a second realization with the same finite observations including the category bit had no exceptional match, then it would have positive mass at $`(0,k-1)`$ by the finite comparison. But the true contributors before rounding at $`u_n+r_St`$ form a nonempty subset of the counted points. Such a set of size at most $`k-1`$ without earlier tiers is impossible. Thus the adjacent-scale comparison gives the same conclusion as in [Quantized disclosure §3](counts.md#3-comparing-at-one-scale).

These changes suffice for the entropy bound on tier $`k`$ by [the information cost proof](entropy.md), since one category bit per disclosed point adds only $`\theta c_Y\log 2`$ to the record cost per tile. The same proof applies to any stationary sublist of the tier.

For exact recovery induct on $`k`$, comparing two completions with the same complete disclosed observations. At any point $`x`$ of tier $`k`$ the exceptional match $`y`$ at all sufficiently large scales has the same time and $`K`$ label by [Scales §3](scales.md#3-a-simultaneous-exception-bound). In the disclosed case simply use the disclosed match. The match cannot have an earlier tier by inductive recovery and simplicity of times.
As in [the exact comparison](counts.md#4-exact-recovery), removing $`x,y`$ respectively still leaves identical disclosed counts at the candidate. In the second realization some retained term therefore has counts $`(0,k-1)`$ after removal of $`y`$. All true contributors belong to these $`k-1`$ points and $`y`$. They must include all $`k`$ since none is of earlier tier. Thus $`y`$ has tier $`k`$, proving the induction. In this exact recovery assertion the observer may in fact omit the tier marks. At step $`k`$ the one category bit required for every disclosed point is known from the earlier recovered sets.

## 4. Certainty of locations

The entropy bound (2) holds for the whole sublist $`Y`$ by summing over finitely many tiers and then letting their remaining intensity go to zero as in [Entropy cost §3](entropy.md#3-vanishing-logarithmic-growth). Apply [Conditional locations](locations.md) with $`Y`$ in place of $`A`$, keeping the tier as an additional mark. This proves a conditionally independent marked Bernoulli law given $`\Pi`$, the Pinsker factor of the original $`X`$. The only use there of the pair intensity is its upper bound.

In fact every listed location is **certain**. Fix the conditional law. Almost surely the tier rules hold throughout, and independently repeating any one experiment gives a realization satisfying the rules too. These assertions can be made simultaneously for the countable list. If a location used in tier $`k`$ is deleted on repeating its experiment, consider a witness at its original tier. The remaining $`k-1`$ contributors all still have tier $`k`$. This contradicts coverage for $`k=1`$, and for $`k>1`$ contradicts the rule at step $`k-1`$. Thus no experiment with positive use probability can have a positive deletion probability.

Similarly the tier at a location cannot increase on resampling. At a witness for the old tier the point must still contribute by the same argument. With a larger assigned tier this would leave a set of $`k`$ contributors with no earlier tier, forcing the resampled point into tier $`k`$. Symmetry between the two trials proves equality. Thus locations and tiers are measurable in $`\Pi`$.

## 5. Deterministic shortening

For each listed location replace its length by the essential infimum of its conditional length distribution. Denote this shortened process by $`Z`$. Its lengths are no larger than the original ones almost surely, and belong to the same closed allowed set. The process $`Z`$ is $`\Pi`$-measurable and equivariant under all the required transformations by the corresponding properties of the conditional intensity in [Conditional locations §1](locations.md#1-conditional-independence). In particular it has entropy zero for $`L`$.

The shortened intervals still cover. Indeed in the ordinary gate only finitely many locations can contribute at any fixed rational time, almost surely under the conditional law. If it were missed with the infimal lengths then each of those experiments would have positive probability of missing there. Independence would contradict coverage. Rational times suffice by local finiteness. The other projected covers follow by equivariance.

This proves the selection and shortening conclusions in [Theorem 3](README.md#3-a-covering-selection). The passage to a minimizing ordinary process is given in [Minimizing processes](minimum.md).
