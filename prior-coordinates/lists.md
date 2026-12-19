# A predictable choice of the points missing from the list

[Statement and proof index](README.md)

## 1. Atoms of one coordinate

Use the [process and filtration](README.md#1-the-process). For each deterministic $`t`$ let $`D_t`$ be the set of positive atoms of the projection of $`Q_t`$ to the coordinate $`\lambda_2`$. This is a countable random list measurable from $`\mathcal F_t`$. To construct it one may first multiply $`Q_t`$ by a strictly positive deterministic weight with finite total $`\eta`$-integral, which makes the projection finite almost surely and leaves its atoms unchanged. On any standard Borel target one can embed it measurably in $`[0,1]`$, take the quantiles at all rational levels in $`(0,1)`$ of the normalized finite measure, and retain the points of positive mass, omitting repeats. Use an empty list at zero total mass. The same applies to the full tuple later.

For deterministic $`t_1<t_2`$, almost surely every actual point later than $`t_2`$ whose coordinate belongs to $`D_{t_1}`$ has it in $`D_{t_2}`$. Indeed the countable list $`D_{t_1}\setminus D_{t_2}`$ is $`\mathcal F_{t_2}`$-measurable and has zero mass in the projection of $`Q_{t_2}`$. This proves the assertion by conditioning. An entry can be lost from a list if no actual point in the common open future uses it.

For each fixed real time translation, rational dilation or shear, the lists are transported under the transformation, with the cutoff moved along with time. This follows by covariance of conditioning, since the transformation preserves the law, transports the full filtration and acts by a fixed bijection on the coordinate.

## 2. Divisibility on a mark window

Take a root window $`V=d^{-1}\widehat{\mathbb Z}\times B`$ as in the model. Let $`U`$ be the set of cluster marks meeting $`V`$. For every prime $`p`$ we have $`pU\subseteq U`$ and $`\tau(pU)=\tau(U)/p`$. We claim

```math
\frac1{T(L)}\sum_{p\le L}\mathbf1_{pU}
  \longrightarrow\mathbf1_U
  \quad\text{in }L^1(\tau),\qquad
T(L)=\sum_{p\le L}1/p. \tag{1}
```

Select a root from $`C\cap V`$ measurably on $`U`$. Its marginal is dominated by $`da\,\rho(db)`$ on $`V`$ by the raw intensity bound. Under this finite reference measure normalized to probability, the events $`d\cdot a\in p\widehat{\mathbb Z}`$ are independent with probabilities $`1/p`$ by Haar measure. Here $`d\cdot a`$ inside the event denotes the product of the integer $`d`$ and the root coordinate $`a`$. Thus the normalized sum of their indicators tends to one in $`L^2`$ by the variance bound $`1/T(L)`$ and divergence of the prime reciprocal sum. The conclusion for the selected marginal follows in $`L^1`$. At the cluster this selected event implies membership in $`pU`$. The integral of the left side of (1) is exactly $`\tau(U)`$, so the nonnegative difference has vanishing integral, proving (1). The zero-reference case is immediate.

## 3. Detection at all fixed leads or at none

For each mark set $`U`$ of finite intensity define $`g_U(r)`$ for almost every $`r>0`$ by

```math
\mathbb E\sum_{(s,C)\in X}
\mathbf1_{\{s-t\in I,\ C\in U,\ \lambda_2(C)\in D_t\}}
  =\int_I g_U(r)\,dr
```

for bounded intervals $`I\subset(0,\infty)`$. It lies between zero and $`\tau(U)`$ and is independent of $`t`$ by stationarity. By §1 it has a nonincreasing version. In fact for every fixed $`h>0`$ one has $`g_U(r+h)\le g_U(r)`$ almost everywhere by comparing the same future interval at two cutoffs. Averages over $`[r,r+\epsilon]`$ are thus nonincreasing in $`r`$, and the limit superior as $`\epsilon\downarrow0`$ gives the version. By dilation $`g_{pU}(r)=p^{-1}g_U(r/p)`$ almost everywhere.

Take $`U`$ as in §2. For each $`I`$,

```math
\begin{aligned}
  \frac{1}{T(L)}\sum_{p\le L}\frac1p\int_I g_U(r/p)\,dr
  &=\frac{1}{T(L)}\sum_{p\le L}\int_I g_{pU}(r)\,dr\\
  &\longrightarrow \int_I g_U(r)\,dr
\end{aligned}
```

by (1), since the selected intensity is bounded by $`\eta`$. The left side tends to $`|I|g_U(0+)`$ by monotonicity and boundedness. Thus $`g_U`$ is constant almost everywhere. Together with the inclusion in §1, equality of these expected counts on the common future intervals gives equality of the actual selected points there. Exhaust the root windows and times.

Consequently almost surely each actual point $`(s,C)`$ has its coordinate on the list at every rational cutoff strictly before $`s`$, or at none. Give it the **unlisted** color in the latter case. The selection is predictable on time and marks, since its complement is the union of the tests $`t<s,\ \lambda_2(C)\in D_t`$ over rational $`t`$. At every fixed cutoff $`u`$, on the open future the color agrees almost surely at all actual points with the test $`\lambda_2(C)\notin D_u`$. This follows by taking all the same comparisons with the additional cutoff. One may include any fixed countable set of cutoffs.

This last fact gives joint invariance of the colored and original processes under each of the stated symmetries. For any fixed transformation include the transformed rational cutoffs together with the original ones, then use the list transport of §1. Only a separate almost sure assertion for each fixed transformation is needed.
