# Comparing charts at one place

[Statements](README.md) · [Fragments](fragments.md) · [Assignments](assignments.md)

## 1. Local positions

Work in the conditional affine laws of [§1](README.md#1-comparing-two-systems). The conditional distribution of ordered pairs with marks, given all charts and all forward maps, is the product of the two marked intensities, in the sense of expected counts. More explicitly, writing $`\alpha_*`$ for the enlarged mark rate in the component, the conditional expectation of the ordered factorial pair measure is

```math
dg\,\alpha_*(db)\otimes dg'\,\alpha_*(db').
```

The conditional first intensity is $`dg\,\alpha_*(db)`$.

This is the [conditional moment calculation](../point-charts/reconstruction.md#3-the-conditional-intensities). In detail, take a bounded continuous test on finitely many of the local maps. It is unchanged by translations outside the tested places. If the real place was omitted we may include the identity chart there. The test converges back to itself under rational dilations tending to one at the real and tested finite places, by continuity of scaling in local convergence in measure. Thus [Free Charts, Moments](../free-charts/moments.md#1-watching-finitely-many-maps) applies with no further hypothesis on the maps. Countably many such tests and a monotone class argument give both identities. As usual, conditional invariance under almost every reanchoring passes to almost every component by Fubini.

Consequently the evaluations on the points agree for any two versions read on the map space. This includes evaluation of an inverse on the image when the chart is invertible. Also, at each place in an invertible system, almost surely the images of all the points are distinct, by the pair calculation and compact exhaustion.

## 2. Changing the input coordinate

Fix $`v`$, write $`k=k_v`$, and suppress the local subscripts on $`J,L`$. Define

```math
f=L\circ J^{-1}.
```

This is a random measurable function modulo null sets. One may recover the inverse measurably by the [fiber construction](../point-charts/volume.md#3-the-inverse), or use the measurable inverse of inversion on the graph of pairs of inverse maps. Only $`J`$ needs to be invertible.

The law of $`f`$ is invariant under every positive rational dilation by direct substitution. It is invariant under reanchoring at almost every input as well. To see this write $`J_*du=C\,du`$ for the local volume factor, invariant under both operations. Let $`\Phi`$ be a bounded nonnegative test of $`f`$ and $`w`$ an integrable nonnegative weight. Write $`T_a`$ for subtraction of $`a`$ in the original coordinate and $`\rho_b f=f(\cdot+b)-f(b)`$. Reanchoring both maps gives $`f(T_a\omega)=\rho_{J(a)} f`$ for almost every $`(a,\omega)`$. Hence

```math
\begin{aligned}
  \mathbb E\int_k w(b)\Phi(\rho_b f)\,db
  &=\mathbb E\int_k C^{-1} w(J(a))\,\Phi(f(T_a\omega))\,da\\
  &=\mathbb E\left[\Phi(f) C^{-1}\int_k w(-J(-a))\,da\right]\\
  &=\mathbb E[\Phi(f)]\int_k w(b)\,db.
\end{aligned}
```

For the second step, use approximate values. The approximate value at zero of each local map is zero almost surely. Indeed reanchoring at a typical input subtracts its approximate value there by differentiation, and the law is unchanged. Thus the approximate value of the reanchored $`J`$ at $`-a`$ is $`-J(a)`$ for almost every $`(a,\omega)`$, which justifies the substitution under the integral. This is the [volume cancellation](../point-charts/removal.md#1-a-constant-volume-factor) at one place. A countable determining family of $`\Phi`$ proves the asserted symmetry.

## 3. Testing a pair

On the event of (2), take $`x=J_{i,v}`$ and $`y=J_{j,v}`$. With the two predicted local ratios $`r,s`$ respectively, we have

```math
J_{k,v}=(1-r)x+r y,\qquad
f((1-r)x+r y)=(1-s)f(x)+s f(y).
```

The equality $`f(J_{k,v})=L_{k,v}`$ holds for all points by §1.

Suppose $`f`$ is not linear. Almost surely under that restriction, [Fragments §2](fragments.md#2-random-functions-with-the-chart-symmetries) excludes **every** affine piece of positive measure. Thus by [§1 there](fragments.md#1-independent-inputs) the set of $`(x,y)`$ satisfying the last equation is null for each pair of prediction values. The conditional pair identity of §1 above, with both maps known, now gives no such pairs. Indeed for each pair of marks, integration in the two original local positions gives zero by the volume law for $`J`$. Integrate the other coordinates and marks on bounded boxes and exhaust.

Hence any success forces $`f(t)=c_v t`$ almost everywhere and $`L_v=c_v J_v`$ almost everywhere. By §1 this equality holds on all the points. The denominator in the second ratio is nonzero, so $`c_v\ne0`$. The two ratios are equal. Apply this proof at all the chosen places and for all members of a countable list. This proves Theorem 1.

As one special case, suppose a single assignment of real differences as in [Point Charts (1)](../point-charts/README.md#1-differences-on-points) takes a predicted ratio at any triple that already has a predicted real ratio in the original coordinates. Then on this event **all** the assigned differences are a common multiple of the original real differences. We only used a prediction at the same ordered pair in both systems. No assumption on the number of triples predicted was needed.
