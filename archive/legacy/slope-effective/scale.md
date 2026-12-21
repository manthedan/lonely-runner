# Using the reduced numerators in the shape estimate

[Main results and proof index](README.md)

## 1. Two scales

Consider the sublist, linear factor and common interval given by [the order reduction](../slope-orders/README.md#1-the-reduction). We use the notation of [the signed comparison](../slope-common/setup.md) for this chapter, in particular

```math
\begin{aligned}
  b=aB=b_0 b',\qquad &b_0=\gcd(b),\qquad
    \gamma_v=(v,b_0),\qquad g_v=b_0/\gamma_v,\\
  C_v=v/\gamma_v,\qquad &U_v=C_v/N,\qquad
    v\asymp M,\qquad M\ge\|a\|.
\end{aligned}
```

Thus $`b'`$ is primitive and $`g_v`$ is the denominator of $`v/b_0`$ in lowest terms. Write $`\rho`$ for the exponent in that reduction. We use three conclusions from [its proof](../slope-orders/README.md#3-selecting-a-group-with-small-distances), uniformly on the sublist.

1. $`C_v=N^{\rho+o(1)}`$ and $`M/(Nb_0)\to\infty`$.
2. For all labels $`v,w`$,

```math
\frac{g_v}{(g_v,g_w)},\quad \frac{g_w}{(g_v,g_w)}
\ \le N^{o(1)}. \tag{1}
```

3. For every fixed $`\epsilon>0`$ there are only $`o(N^2)`$ ordered pairs with $`(C_v,C_w)\ge N^\epsilon`$. Indeed use the uniform divisor conclusion with $`m=C_w`$, noting $`C_v\mid A_v`$ in that reduction.

Take $`s=11/6-\theta_d`$ in [the shape theorem](../slope-kakeya/README.md#2-conditional-sparse-pairs), with $`0<\theta_d<1/12`$ as there. We show that the contradiction in that theorem still follows if for some positive $`\alpha`$ one has

```math
X=N^\alpha,\qquad \max_v U_v\ll X,\qquad
\|B\|\ll X^{-s}. \tag{2}
```

Whenever the earlier proof uses an auxiliary small exponent, keep its original meaning, independently of $`\alpha,\rho`$ here.

Use the original $`M`$ for the sizes of the labels and for comparison with $`\|a\|`$. Use $`X`$ in all divisor estimates, dual lengths and logarithmic exponents. The earlier argument had $`X=M/N`$. We give the changes that allow these parameters to be separated. In particular no upper bound on $`M`$ or on the content $`b_0`$ by a power of $`N`$ is assumed.

## 2. Preliminary cuts

Since $`X=N^\alpha`$, condition (1) makes the two parameters $`\delta,\delta'`$ of [the orientation](../slope-common/setup.md#1-orienting-the-pairs) at most $`X^{o(1)}`$. It also implies that only $`X^{o(1)}`$ values of $`g_v`$, hence of $`\gamma_v`$, occur. Indeed fix $`v_0`$ and count the reduced fractions $`g_v/g_{v_0}`$. This replaces the use of the divisor bound on $`b_0`$ and makes the earlier projection on pairs of divisor classes unnecessary.

Retain the original election and perform the preliminary sparse deletion and the [basic cuts](../slope-radial/local.md#1-basic-cuts). The shortest nonzero projection length $`L_v`$ there tends uniformly to infinity. The argument about $`bj=i v`$ with bounded $`i`$ for bounded lengths uses just comparability to $`M`$ and $`\|a\|\ll M`$. It gives $`g_v\ll L_v\ll U_v\ll X`$. The shortest horizontal length including zero projections also diverges and the dual coordinate conclusions are unchanged.

For the [local divisor bounds](../slope-radial/local.md#2-divisors-near-this-length) use (2) of that chapter through $`r\le X^{3/2}`$ as in [the modified preliminary estimates](../slope-shift/inputs.md#1-preliminary-estimates). This needs only $`X^{3/2}\|B\|=o(1)`$. Where the variable $`Y\ge L_v`$ in the divisor count there has $`Y^{a_1 k}>X^{3/2}`$ for fixed positive $`a_1,k`$, use $`\tau(C_v)=X^{o(1)}=Y^{o(1)}`$ as $`C_v\ll NX`$. Primes dividing $`C_v`$ above $`X^{3/2}`$ have total reciprocal sum $`o(1)`$ by the same bound. This supplies local (3)–(5) with the original cutoffs even when $`L_v`$ grows very slowly.

By item 3 of §1 we may assume $`\beta=(C_v,C_w)\le X^{o(1)}`$ after omitting $`o(N^2)`$ pairs. Take a sufficiently slow diagonal in the fixed exponents there. This costs $`o(1)`$ in the normalized witness estimate at distinct centers by the elementary pair bound. In particular every prime power in $`\beta`$ is now at most $`X`$, as needed for [the cofactor cuts](../slope-common/cofactors.md). Thus the original deduction of that power cutoff from $`(v,w)\ll X`$ can be dropped. The other estimates including the simultaneous large-prime square cut apply as in [the modified preliminary estimates](../slope-shift/inputs.md#1-preliminary-estimates), with $`X\|B\|=o(1)`$. The shifts at a power $`p^a\parallel\beta`$ use the entire orbit of order $`p^{a+\nu_p(b_0)}`$ and do not estimate this order by size. We obtain the same localization $`\beta\le\min(L_v,L_w)^{o(1)}`$ and the single restriction of index $`J_0`$.

## 3. The signed comparison

Take $`\gamma=\gamma_v`$ at the first label and $`G=(v,w)`$, and keep the original anchor region

```math
|qN(vt-m)|\le1,\qquad
1\le|m w-v n|\le C_1 M/(Nq)
```

at the fixed narrowing prime $`q`$. In particular keep $`M/N`$ in the displacement cutoff of [the setup §2](../slope-common/setup.md#2-one-sublattice-and-a-signed-test). On writing $`A=v/G,\ W=w/G`$ the relations are

```math
G=\gamma\beta/\delta,\qquad A=C_v\delta/\beta,\qquad
W=C_w\delta'/\beta,\qquad
1\le|mW-nA|\ll U_v\delta/(q\beta).
```

The last estimate follows from $`M/v\asymp1`$. Thus the displacement divided by $`G`$ has the original bound in terms of $`U_v,\delta,\beta`$, while $`A,W\ll NX^{1+o(1)}`$. At a fixed divided displacement there are $`G`$ lifts. Their average has the same normalization as before since $`qNG/v=q\beta/(U_v\delta)`$. The shear to the first center is bounded because $`\|a\|/v\ll1`$.

Use both orientations from [the setup §1](../slope-common/setup.md#1-orienting-the-pairs). The estimate for discarded divisibility classes uses $`g_v\ll L_v`$, and (1) supplies the ratio bound there. Thus (2) in that chapter and the preceding estimates hold. This gives the same signed count, sublattice and two auxiliary masks. In particular the [mask comparison](../slope-radial/phases.md#1-auxiliary-mask) estimates the error off the prescribed primes by averaging over the lifts, with total variation summed over the **divided** displacements. Its bound is uniform in the prime factors of $`G`$. The [mask truncation](../slope-common/beta-mask.md) concerns divisors of $`W`$, and the [common part calculation](../slope-common/layers.md) has its number of classes bounded in terms of $`\beta`$ and the fixed cutoffs. Thus none charges a count of the possible prime factors of $`G`$.

For the [low](../slope-common/low.md) and [middle](../slope-common/middle.md) ranges the cleared equations use $`L_v\ll U_v\ll X`$, $`\delta,\delta'\le X^{o(1)}`$ and the lower bound $`\gg X^s/J_0`$ for the dual kernel minimum. The truncated transverse rotation uses the same bounds by [the small and middle estimates](../slope-shift/inputs.md#2-small-and-middle-heights), since $`s>7/4`$. The original $`M`$ remains in the bounded-ratio coincidence argument in [the low-range proof](../slope-radial/low.md). There the progression speed $`c b j-a_1\delta w`$ has size $`O(M)`$ for the bounded coefficients and bounded horizontal window, and the comparison uses $`v\asymp M`$. All first-center estimates on varying partners use the divided variable $`W`$.

## 4. The three-frequency count

In [the high-ratio proof](../slope-common/beta-high.md) and [its treatment of nonzero frequencies](../slope-shift/inputs.md#3-high-ratios), there are $`X^{o(1)}`$ possible $`g_w`$ at any first label by (1), in place of the count via $`b_0\ll X`$. Use only those actually occurring when summing errors in §6 of the high-ratio proof. In the main term the [weighted least-common-multiple estimate](../slope-common/gamma-lcm.md) applies uniformly to the law on these $`g_v`$. The high-ratio power estimates before the average over the first label use $`C_v,U_v,\delta,\delta'`$ and the local divisor bounds, all available. The same holds for the omissions and the counts at two frequencies or with a parallel third vector in [the refined comparison](../slope-trim/README.md).

For completeness consider the moving first label in [the slice count §2](../slope-trim/slices.md). That argument fixes the value $`\gamma_v=\gamma`$ at a subpower cost. Use (1) again to do this. The parameter

```math
K=M g_v/\|a\|
```

has the same bounds as before, by the primitive vector $`\nu_v/g_v`$ in the dual lattice with $`\nu_v=a^\top/v`$. In particular $`1\ll K\ll U_v`$. For labels with $`U_v=X^{u+o(1)}`$, the sums of these labels with shifts by $`\gamma b'w`$ for $`\|Bw\|\le K`$ are multiples of $`\gamma`$ of size $`O(M)`$, hence have at most $`O(M/\gamma)=NX^{u+o(1)}`$ values. Thus (5) there holds exactly as stated. Equivalently, after fixing $`\gamma`$ we could divide the labels, $`a,b`$ and $`M`$ by $`\gamma`$ in the moving-label argument. This preserves the lattices $`\Lambda_v`$, the vectors $`\nu_v`$ and the shift identities, and the new speed row has content $`g_v\ll U_v`$. The subsequent slices and [the endpoint extraction](../slope-kakeya/endpoint.md) depend on $`u\le1`$, the shape exponent and the resulting shift and multiplicity bounds. They have the same power gain under (2).

These changes give the same [averaged errors and completion](../slope-shift/inputs.md#4-completion), with their improvement in the shape estimate. In particular the high-ratio upper bound is $`O(q^{-1/3})+o_q(1)`$. All arithmetic errors vanish at fixed narrowing prime and translation distance before the prime averages. The [signed comparison and translation step](../slope-common/README.md#2-proof-and-dependence-of-the-estimates) uses the original center, preserved election and actual speed range. Hence the linear witness vanishes and the conditional pair formula holds on the selected sublist, a contradiction.
