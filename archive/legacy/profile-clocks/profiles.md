# Detection of the profile and every normalized coordinate

[Statement and proof index](README.md)

## 1. A statement for the limiting observations

Use the [clock construction](clocks.md). Let $`J`$ be any predictable set of times for the enlarged filtration $`\mathcal G_t`$ with almost surely countable sections. For example one may use the time atoms of the predictable compensator in the natural filtration of clock zero. At each deterministic cutoff $`t`$ put

```math
Q_t=\mathbb E[X|_{s>t}\mid\mathcal G_t].
```

Use regular conditional distributions of the configuration. We claim that almost surely at every actual point $`(s,C)`$ with $`s>t,\ s\in J`$,

```math
(R(C),(\lambda_p(C))_p)
```

is a positive atom of the corresponding projection of $`Q_t`$. We prove this for $`t=0`$ and use stationarity, shifting the predictable set along with the process.

Split the space of profiles into a countable set $`D`$ and its complement $`D^c`$. Use the atoms of the profile marginal of any finite measure equivalent to the cluster intensity $`\tau`$ for $`D`$. A zero intensity is trivial. On $`D^c`$ each profile has zero intensity even after restriction to any finite window, so almost surely there are no two actual points of $`X`$ there with identical profile. This follows by the exact factorial pair law, Fubini on finite products and exhaustion.

## 2. One fixed profile

Restrict $`X`$ to the points of a single profile in $`D`$. This amounts to a projection to a subset of the root labels, since all roots in a mark have the same profile. The common coordinates and nonzero tags now satisfy [the earlier list hypotheses](../prior-coordinates/README.md#1-the-process) for all primes. Use the whole observation filtration $`\mathcal G_t`$.

We give the details allowing this change of filtration in that proof. The real shifts on the full observations and the dilation operations transport $`\mathcal G_t`$ and act as the required shifts and dilations on the projected process. At each prime use (1) of [the clock actions](clocks.md#2-actions-on-the-observations) with the index of this profile. This gives the required shear of the projected process, with the whole observation filtration preserved, for each rational parameter.

* The [color construction](../prior-coordinates/lists.md) uses only covariance of conditioning under those transformations, the tower law for the filtration and the raw bound. Hence the color defined using $`\mathcal G_t`$ is predictable there, and transported by the available transformations.
* The [covariance argument](../prior-coordinates/covariance.md) uses the real-shift invariant field of the enlarged space. This field is still measurable in every completed $`\mathcal G_t`$ by approximating by finitely many clock observations and shifting them into the past. Each $`T_\xi`$ commutes with real shifts and the dilations rescale them. The conditional projection, the colored process and the invariant conditional mean therefore transform jointly under the indicated rational shears.
* This suffices for all subsequent shear uses. The law of the projected colored process extends its shear invariance to all parameters in $`\mathbb Q_p`$ by the compact cuts in [the clock actions](clocks.md#2-actions-on-the-observations). Commutation of a bounded operator on the projected intensity space extends by strong continuity there. The same extension applies to the positive measure in the [last fiber argument](../prior-coordinates/conclusion.md#2-all-coordinates-on-the-same-fiber), since it has marginals bounded by the intensity. These facts justify the two-prime density comparison, the level estimates, the scale comparison and both uses of the support lemma without a continuity claim for the action on the extra clocks themselves.
* In [the conclusion](../prior-coordinates/conclusion.md#1-the-first-coordinate), the predictable restriction missing from the list has a compensator with diffuse time marginal on each finite window. Its expected count on $`J`$ is therefore zero. This last step needs only predictability and countability of the time set in the filtration used throughout.

The resulting atoms for the tuple in this fixed profile are also atoms of the projection of the full $`Q_0`$ including the profile. Take the countable union over $`D`$.

## 3. Different classes outside the countable part

Restrict $`X,\eta,Q_t`$ to profiles in $`D^c`$ throughout the remainder of the proof, keeping the full conditioning and using the same notation. Put

```math
K(f,g)=\mathbb E[Q_0(f)Q_0(g)]-\eta(f)\eta(g)
```

on bounded tests in finite windows of the open future. This covariance is bounded in absolute value by $`\|f\|_2\|g\|_2`$ on $`L^2(\eta)`$ by conditional Jensen and the exact factorial pair law. Its signed measure on finite products is

```math
\Delta=\mathbb E[Q_0\otimes Q_0]-\eta^2.
```

Fix a prime $`p`$ and two different classes at $`p`$. If $`f`$ is supported in the lower class and $`g`$ in the higher one, the shear of [the clock actions](clocks.md#2-actions-on-the-observations) on the lower class preserves the value of $`K(f,g)`$ when applied to $`f`$ alone. Indeed $`T_\xi`$ preserves the joint law and the conditioning field. It fixes the higher process and translates the lower coordinate $`\lambda_p`$, preserving the entire profile in both classes.

First require $`f`$ supported on a bounded $`\lambda_p`$ ball. Take arbitrarily many rational translates whose balls are disjoint, writing $`f_i`$ for the translated tests. Then

```math
|K(f,g)|=\left|K\left(\frac1n\sum_{i=1}^n f_i,g\right)\right|
  \le n^{-1/2}\|f\|_2\|g\|_2.
```

Hence $`K(f,g)=0`$, and by exhaustion this restriction on the support of $`f`$ can be removed. By rectangle uniqueness the measure $`\Delta`$ vanishes between the two classes. Take all ordered pairs of classes and all primes. It follows that $`\Delta`$ is supported on equal profiles. On that set $`\eta^2`$ is zero by §1, so $`\Delta`$ is nonnegative.

## 4. Equal profiles determine all coordinates

Fix a prime $`p`$ and a second prime $`r\ne p`$. Restrict both members of the pair to the same prescribed class at $`p`$ and the same prescribed class at $`r`$. On this restriction $`\Delta`$ is invariant under both dilations and under both simultaneous shears with rational parameters. The equality of profiles ensures that this is a restriction to pairs in a common projected model, with both transformations available from the clock actions. Moreover

```math
\Delta(E\times E)\le\eta(E)
```

for every finite window $`E`$, by the bound on $`K`$. Invariance extends to arbitrary parameters at the two primes by strong continuity applied to $`K`$. The marginals give zero mass to $`\eta`$-null sets because $`\mathbb E Q_0=\eta`$. Thus [the two-prime support lemma](../prior-coordinates/shells.md#1-the-support-lemma) forces equality of $`\lambda_p`$ almost everywhere for this measure. Only those two primes enter the lemma. Take the countably many class choices and all $`p`$.

Consequently $`\Delta`$ is supported on equality of the entire feature

```math
Z(C)=(R(C),(\lambda_p(C))_p).
```

Since $`\eta^2`$ is zero on pairs with equal profiles, the two-future measure $`\mathbb E[Q_0\otimes Q_0]`$ agrees with $`\eta^2`$ off equality of $`Z`$. We explain how this forces earlier detection.

## 5. A diffuse conditional measure off the list

Let $`D_t'`$ be the countable list of positive atoms of the projection of $`Q_t`$ to $`Z`$. As in [the list construction](../prior-coordinates/lists.md), use a strictly positive integrable weight for enumeration on the standard Borel target. The argument there works verbatim for $`Z`$, which is stationary under real shifts and transformed bijectively by rational dilations. In particular the actual points on the open future with $`Z`$ outside $`D_t'`$ agree almost surely, for each deterministic $`t`$, with a single predictable restriction $`Y`$ to points missing from every earlier rational list. The color need only respect shifts and dilations here.

At a deterministic cutoff $`t`$ the conditional mean $`Q_t^Y`$ of the open future of $`Y`$ is $`Q_t`$ restricted to $`Z\notin D_t'`$. Its projection to $`Z`$ is diffuse. For every deterministic finite window $`E`$ in this future,

```math
\mathbb E[Q_t^Y(E)^2]\le\eta(E)^2. \tag{1}
```

Indeed equality of the two feature values contributes zero to the product of this conditional mean with itself. Elsewhere use domination by the product of the original conditional mean with itself and §4, shifted to $`t`$.

To test on $`J`$, fix a finite window $`W`$ given by a bounded time interval and a finite-intensity mark set. Let $`A`$ be an elementary predictable subset of this window. After refinement of the times and mark sets, its indicator is a sum of $`Z_i\mathbf1_{E_i}`$ for disjoint deterministic rectangles $`E_i=(u_i,v_i]\times U_i`$ in $`W`$, with $`Z_i`$ zero-one and $`\mathcal G_{u_i}`$-measurable. Terms of zero intensity contribute nothing. By (1),

```math
\begin{aligned}
  \mathbb E Y(A)
  &=\sum_i\mathbb E[Z_i Q_{u_i}^Y(E_i)]\\
  &\le\left(\sum_i\mathbb E[Z_i]\eta(E_i)\right)^{1/2}
    \left(\sum_i\mathbb E[Q_{u_i}^Y(E_i)^2]/\eta(E_i)\right)^{1/2}\\
  &\le\sqrt{\mathbb E[\eta(A)]\,\eta(W)}.
\end{aligned}
```

The bound extends from this generating algebra to all predictable subsets of $`W`$ by the monotone class theorem, since both measures are finite there. For the restriction to $`J`$ its right side is zero by countability and the Lebesgue time factor of $`\eta`$. Exhaust the windows. Thus there are no actual unlisted points at the times in question. Together with §2 this proves the detection statement.
