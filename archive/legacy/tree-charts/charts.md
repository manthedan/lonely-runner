# Reanchoring and a maximal list

[Results](README.md) · [Several charts](several.md)

## 1. The new translations

Use $`T_a=T_{0,a}`$ for the finite translations of the full data in an admissible law. We may carry countably many charts jointly, acting by (1) on each. For a particular chart $`J`$ use the new translations

```math
S_b\omega=T_{J^{-1}(b)}\omega.
```

They act as ordinary translation by subtraction of $`b`$ on $`X^J`$. They form an action by (1), commuting with real translations, and $`D_d S_b=S_{db}D_d`$. All the identities can be read pointwise on the space of configurations and charts.

For $`L=dK`$ and a bounded measurable test $`f`$,

```math
P_L f(\omega):=\frac{1}{|L|}\int_{a\in L} f(T_a\omega)\,da
  =\frac{1}{|L|}\int_{b\in L} f(S_b\omega)\,db \tag{3}
```

by the volume-preserving change $`b=J(a)`$. The operation $`P_L`$ preserves the mean. So does each $`S_b`$, by applying (3) to $`f\circ S_b`$ with $`b\in L`$ and using right invariance of the second average. Thus $`P_L`$ is the orthogonal projection onto the $`L`$-invariant subspace for either action in $`L^2`$. In particular both actions have the same invariant field $`\mathcal I_F`$ by exhaustion. Their real translations are identical.

The pair law for $`X^J`$ follows from [Prime Mixtures, Theorem 1](../prime-mixtures/README.md#1-setting). Indeed in the ordinary cell the process is real stationary and has every prime projection identity by $`S_b`$ and the dilations. Its real component mark rate equals $`\alpha`$ almost surely, since the ordinary times and marks are unchanged and the original product pair law gives mean square convergence of normalized counts. Its first and second count bounds and the infinite agreement property with subpower counts of agreeing primes are unchanged too. The latter property holds at every original pair almost surely by the same theorem. Thus we have the product intensities on the ordinary cell, and then everywhere by dilation. This step permits the choice of $`J`$ to depend on the data.

Any list of points of $`X^J`$ equivariant for its affine action pulls back to an equivariant selection under the original action. To handle null sets, equivariance under each fixed $`S_b`$ implies simultaneous equivariance almost surely for Haar almost every $`b`$ by Fubini. Hence it holds almost surely for almost every $`T_a`$ since $`b=J(a)`$ preserves Haar for each sample. Now it holds almost surely for **each** fixed $`T_a`$ by writing $`a`$ as a difference of two good translations and using stationarity. This argument works in either direction. Other variables with intrinsic transport laws on the points can be handled the same way. In particular it applies to the list $`Y_F^J`$. Computing that list on a stationary extension gives the same result since almost every ergodic component projects to an ergodic component, so that displacement intensities agree on projection.

## 2. The union

Couplings with a common first marginal $`X`$ can be joined conditionally independently given $`X`$, with joint invariance under (1). In fact for each fixed transformation the conditional kernels transport by uniqueness of disintegration, and so do their products.

Take the supremum of the expected number of distinct selected points in $`[0,1)\times K`$ in unions over countably many jointly admissible charts. It is finite. Join a sequence approaching the supremum conditionally independently over $`X`$. The resulting countable union attains the supremum. Any further admissible extension including these charts can add almost surely no point to the union. This holds first in the indicated box by equality of expected counts, then everywhere by stationarity.

In particular two independent copies of the maximizing union given $`X`$ agree almost surely. Thus the union is a measurable function of $`X`$, giving an equivariant $`Y_*`$ on that process. To see the measurability directly, enumerate the points measurably and use that two conditionally independent membership bits agreeing almost surely have conditional mean zero or one. Joining any other chart by the same procedure proves the asserted maximality.

In the $`S_b`$ coordinates the inverse chart $`J^{-1}`$ is admissible over $`X^J`$. Indeed reanchoring at $`b`$ sends it to $`v\mapsto J^{-1}(v+b)-J^{-1}(b)`$ by (1). Conversely any admissible chart $`L`$ over $`X^J`$ can be joined given $`X^J`$ in the new coordinates. One then has the input coordinates via $`J^{-1}`$, using §1 for the return translation action. In the original coordinates the composition $`L\circ J`$ is admissible, since reanchoring $`J`$ at $`a`$ calls for reanchoring $`L`$ at $`J(a)`$. Its finite list comes from exactly $`(X^J)^L`$. Applying this to a countable maximizing family over $`X^J`$ proves containment of its maximal list in the original one. Using the inverse chart proves equality.

## 3. Only the agreements are needed

An independent Haar chart $`J`$ has admissible joint law with $`X`$. For a fixed $`a`$, condition on $`J(a)=b`$. Given this value, $`T_a J`$ has Haar conditional law among the charts sending $`-a`$ to $`-b`$. This follows on each finite tree containing the endpoints by the bijection (1), and then on all finite levels. Since $`-b`$ has the distribution of a Haar chart applied to $`-a`$, mixing restores Haar. Conjugating by $`d`$ also preserves Haar, by group automorphism.

Use a measurable version of the maximal list of the marginal law after this independent change. For each original point, test whether its image belongs to that list in $`(T_a X)^J`$, with $`a`$ sampled from a fixed law equivalent to Haar independently of $`X,J`$. By §2 and stationarity these bits recover the original membership almost surely at all points at once. Given $`X`$ their probabilities are therefore each zero or one almost surely.

Compare two enumerated configurations with identical times, marks and valuations on all pair differences. At every prime the matching of coordinates extends to an isometry of $`\mathbb Q_p`$. Indeed subtract one matched point on each side. Any finite set of constraints extends by permuting branches wherever prescribed children match and completing the permutations arbitrarily. One can work on any sufficiently large ball and extend by identity outside, then use compactness of the zero-fixing group for countably many constraints. Restoring the matched point gives a coordinatewise isometry $`B:F\to F`$, possibly moving zero. The empty configurations need no comparison.

If the anchor for the first configuration is $`a`$, use $`B(a)`$ for the second. Their laws of anchors are equivalent. Replace $`J`$ for the second by

```math
v\mapsto J\big(B^{-1}(v+B(a))-a\big),
```

which has the same Haar law for each anchor by right invariance. The two tested configurations now agree exactly. Hence the zero or one decisions agree whenever both are defined. Taking two independent copies conditional on the enumerated data in Theorem 1(3) proves that assertion by the same conditional bit argument.

## 4. An example

Use [Four Cosets, (5)](../four-cosets/model.md#2-the-translates) with its notation $`A,B,C,D`$ and random tree isometry $`J_f`$. The chart $`J_f^{-1}`$ is admissible by [the symmetry formulas there](../four-cosets/model.md#3-symmetries), including the unchanged finite map on real translations. In its output the four lists in order

```math
C,\ D,\ A,\ B
```

obey exactly the original construction with their widths permuted and with the inverse tree isometry, which has the same law. Indeed the signed phase relation reads $`\tau_B=\tau_C+\tau_D-\tau_A`$, and every three phases are conditionally independent uniform. Thus the output finite list comes from $`D,A`$, whereas the identity finite list is $`B,C`$. The maximal list is the whole process although $`D`$, of arbitrarily high relative intensity, has neither original recurrence. This example does not have interval coverage at any bounded radius.
