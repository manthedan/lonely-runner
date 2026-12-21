# Removing low valuations and moving the residual mark

[Main results and proof index](README.md)

## 1. Lower valuations on the slow list

Fix a finite set $`S\subseteq\mathcal P`$. Along a further subsequence there is a sublist $`L\subseteq H^-`$ with

```math
(b_{p,N}-\nu_p(h))_+\ \text{tight on }L\quad(p\in S),\qquad
\Pr(F_L=1,\ B_W^c)\to0\quad\text{for each fixed }W. \tag{9}
```

Use the lists and the test $`B_W`$ of [the scale reduction](scale.md#2-a-finite-window-of-other-roots). The same $`L`$ will work for all these tests.

For $`p\in S`$ use $`r_p(v)=(b_{p,N}-\nu_p(v))_+`$. As in [the valuation cuts](../joint-occupancy/cuts.md#1-removing-slower-labels-at-low-valuations) take limits of the normalized numbers of $`H^-`$ labels at each fixed value of $`r_p`$. Choose integers $`K_N\to\infty`$ so slowly that at each $`p`$ the total absolute error in these frequencies through $`2K_N`$ tends to zero. Delete from $`H^-`$ the $`o(N)`$ labels with $`K_N<r_p\le2K_N`$ for some $`p\in S`$. This preserves (7) of that argument on the speed scale, by the union bound. In the remaining list the part with $`r_p\le K_N`$ has tight values of $`r_p`$.

In $`B_W`$ use only $`Y`$ labels with $`r_p\le K_N/2`$ at every $`p\in S`$. This loses $`o(1)`$ in probability by tightness. In testing for roots of $`H^0`$ at the same center, we may also restrict to labels with $`r_p\le K_N`$ at every $`p\in S`$. Indeed a discarded $`h`$ accompanying a retained $`v`$ at $`z`$ would have $`dhz\in\mathbb Z`$ and hence

```math
\nu_p(vz)\ge K_N/2-\nu_p(d)
```

at some $`p\in S`$. The right side is also at most $`\nu_p(v)`$ in such a comparison. Among the $`v`$ numerators the proportion with this divisibility tends to zero. Summing the corresponding ordinary lengths over $`v`$ and the fixed primes gives $`o(1)`$. Denote this modified test by $`B'_W`$.

Process the primes in $`S`$ successively. At $`p`$ remove the remaining slow sublist $`D`$ with $`r_p>2K_N`$. When nonempty take $`a=b_{p,N}-K_N>0`$, $`Q=p^a`$. All the remaining slow labels and all labels tested in $`B'_W`$ are divisible by $`Q`$. Thus $`B'_W`$ and the remaining slow miss are invariant under adding $`j/Q`$ to the real sample. In fact $`z\mapsto z+j/Q`$ preserves both the integrality condition for $`v`$ and the test $`dhz\in\mathbb Z`$ for the other labels.

For uniform averaging $`P_Q`$ over these shifts,

```math
\|P_QF_D-p_N(D)\|_2=o(1).
```

Its second moment uses two times with difference uniform on the subgroup of order $`Q`$. For fixed $`k\ge0`$ condition on the difference numerator having valuation $`k<a`$. The resulting difference is uniform over shifts by units divided by $`p^{a-k}`$. It is a mixture of differences of two independent shifts in distinct classes modulo $`p`$ at this exponent. Since $`\nu_p(h)<a-K_N`$ on $`D`$, the [shifted comparison](../diffuse-exchange/shifts.md#1-a-shifted-comparison) gives the product of miss probabilities up to $`o_k(1)`$. The tail with numerator divisible by $`p^{k_0}`$ costs at most $`p^{-k_0}`$ for any fixed $`k_0`$ and large $`N`$. This proves the norm bound.

Against the product of the remaining slow miss and the indicator of $`(B'_W)^c`$ we may replace $`F_D`$ by $`P_Q F_D`$, then by its mean at $`o(1)`$ cost. The mean is at least $`e^{-2C}+o(1)`$ by the same comparison. Thus (7) persists after removing $`D`$. After all these cuts return to $`B_W`$, proving (9). For empty $`S`$ take $`L=H^-`$.

## 2. No infinite tag at a shared time

Write $`X_{\mathrm{all}}`$ for the joint limit on the scale $`A`$ before forming $`X`$. Only $`Y,H^0`$ contribute. At any fixed $`p\in\mathcal P`$, no $`Y`$ root has tag $`\infty`$ almost surely, by lower tightness and the first moment bound on compact windows. We claim that no $`H^0`$ root at the same time as any $`Y`$ root can have tag $`\infty`$ either.

On fixed compact windows put all finite coordinates in $`d^{-1}\widehat{\mathbb Z}`$ and restrict the $`Y`$ tags at $`p`$ to $`r_p\le K`$. If at a common center an $`H^0`$ label $`h`$ has $`r_p(h)>K+J`$, the $`Y`$ numerator $`dvz`$ is divisible by $`p^J`$, which divides $`dv`$. In fact $`dhz`$ is integral and $`\nu_p(v)-\nu_p(h)>J`$. The expected number of such $`Y`$ roots in the window is $`O(p^{-J})`$ by the first moment. Pass to the limit at fixed $`K,J`$ by equal-time grouping, using the open and closed tag cuts. Send $`J`$ to infinity, then increase $`K`$ and exhaust the windows. This proves the claim.

## 3. Transport of the residual mark

At the compact quotient sample $`(t,\beta)`$ use a positive rational dilation and finitely many shears. Write $`g=D_q L_c`$ for a shear by $`c_p\in\mathbb Q`$ at $`p\in S`$, followed by dilation by $`q`$. The sample changes to

```math
\big(qt,\ q(\beta+(p^{-b_{p,N}}c_p)_{p\in S})\big)
```

modulo simultaneous rational translation. This preserves the quotient law. A root at $`z`$ is transported to the one at $`qz`$, with the same translation used for the representative. The action on the observed variables is exactly

```math
(s,a)\mapsto\big(qs,\ q(a+(c_p u_p)_{p\in S})\big).
```

Take joint limits of the original observations and the observations from each of finitely many transformed samples. On roots with the active tags in any compact open balls, these formulas preserve the tag cuts and pass exactly by continuity with compact inverse images of compact windows. Exhaust all finite tags in this way. By §2, the lost roots with an infinite active tag are irrelevant to forming $`X`$ at both the original and transformed samples. Hence the marked $`Y`$ processes formed after taking the limits agree exactly with $`X`$ and $`gX`$, including the bit on clusters. All of them have the same marginal law. The same argument with no change of finite coordinates gives stationarity under real translations by shifting the sample by $`\Delta/(NA)`$, and the bit is unchanged there too.

Finally $`X`$ has ordered factorial measure $`\eta\otimes\eta`$. The joint process on $`H^0\cup Y`$ has this product property for its own intensity, by [§1 of the scale reduction](scale.md#1-three-parts-of-the-other-list) and the [cluster pair theorem](../cluster-pairs/README.md#1-the-theorems). Selecting times carrying $`Y`$ and assigning the bit is just a measurable map of each surviving cluster.
