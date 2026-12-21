# Bounds on the conditional kernel

[Results](README.md) · [At the first point](root.md) · [Observations](observations.md)

## 1. Simultaneous real scaling

Let $`V_w,W_w`$ be essentially bounded measurable fields in a separable complex Hilbert space. Suppose

```math
V_{D_q w}=U_q V_w,\qquad W_{D_q w}=U_q W_w
```

almost everywhere for a unitary representation of the positive rationals and each $`q`$. For each fixed $`R>0`$,

```math
\langle V_{R\cdot w},W_{R\cdot w'}\rangle
  =\langle V_w,W_{w'}\rangle
  \quad(\mu\otimes\mu)\text{-a.e.} \tag{8}
```

The two arguments here are integrated independently.

To see this, use the spectral theorem for commuting unitaries in countably many cyclic summands. In a summand $`L^2(d\sigma(\chi))`$ the action multiplies by $`\chi(q)`$, with $`\sigma`$ finite on the compact character group. Choose jointly measurable versions of the fields there, using $`L^2`$ on each piece of a countable finite-measure partition of the parameter domain. The two scalar identities now hold simultaneously for all $`q`$ at almost every $`\chi`$, for almost every argument. Include the sign of the real displacement in the mark by reflecting negative real coordinates.

For fixed such $`\chi`$ and almost every mark each scalar field $`u(v)`$ satisfies $`u(qv)=\chi(q)u(v)`$ on $`G_+`$ almost everywhere. Its modulus is constant by [one-variable ergodicity](../ratio-root/palm.md#2-a-one-variable-ergodicity-argument). Any two nonzero solutions are proportional almost everywhere by taking the ratio.

Since $`R\cdot v`$ commutes with this action and preserves null sets, the real scaling changes each nonzero solution by the same unit scalar, even across marks. Thus for each pair of such marks the product with the conjugate at two independent arguments is unchanged almost everywhere. Integrate using Fubini and sum the cyclic projections to get (8). This uses no measurable choice of any preferred scalar solution.

## 2. Bounding the density

Write $`h(x,b,w)`$ for the density of the absolutely continuous part in (6). By uniqueness it is invariant under the joint dilations. In $`L^2(Q)`$ take

```math
V_w=\min(2,h(\cdot,w)),\qquad W_w=1_{\{h(\cdot,w)>1\}}.
```

Here the suppressed parameters are $`x,b`$. The two fields intertwine the unitary action induced by the dilations on these parameters.

Take a nonnegative $`\psi`$ of integral one. Write $`\bar V_R,\bar W_R`$ for the averages of the fields with weight $`\psi_R\,d\mu`$. By (8) applied also with the constant field one, the inner product $`\langle\bar V_R-1,\bar W_R\rangle`$ does not depend on $`R`$. Yet $`\bar V_R\le\Gamma_{x,b}(\psi_R)`$ and $`0\le\bar W_R\le1`$, so (7) gives

```math
\langle\bar V_1-1,\bar W_1\rangle\le0.
```

Apply this to the normalized indicator of each positive-measure cell of a finite partition on a finite-measure piece of the $`w`$ domain. Weight by cell volume, sum and refine the partitions to generate its Borel field. Convergence of the conditional averages in $`L^2`$ on the product yields

```math
\int(\min(2,h)-1)1_{\{h>1\}}\,dQ\,d\mu\le0
```

on that piece. Hence $`h\le1`$ almost everywhere, giving (2). If the conditional pair law has no singular part, (2) and the unconditional mean force equality on every bounded box and hence on the whole space.

## 3. Normalizing the displacement

Assume first that the observation in (5) satisfies normalization. In fact we can work with any dilation factor of $`b`$, keeping the root mark $`x`$, by projecting (5) and (6). Keep the notation $`b,P,Q,\Gamma`$ for the projected variables, where $`Q=\pi\otimes P`$. Write the joint measure as

```math
Q(dx,db)\,\Gamma_{x,b}(dw)=\mu(dw)\,K_w(dx,db).
```

These are probability kernels $`K_w`$ by (6). The measures on the left have marginals in $`(x,b)`$ on finite windows absolutely continuous with respect to $`Q`$. Thus exceptional sets in the observation for the specified actions of the countably many $`q`$ may be discarded. We have $`K_{D_q w}=(a_q)_* K_w`$ almost everywhere, with $`x`$ unchanged.

Write $`v_+=(|t|,z)`$ for $`v=(t,z)`$ and incorporate the sign into the mark as before. Apply $`\tau(v_+)^{-1}`$ to the observation in $`K_w`$. The resulting probability kernel is invariant under rational dilations of $`v_+`$. By one-variable ergodicity on a countable determining class it depends only on the second mark and the sign, up to null sets.

For each fixed $`R>0`$ the ratio $`\tau(R\cdot v_+)\tau(v_+)^{-1}`$ is also invariant, since the group is abelian. Thus it equals a fixed $`a(R)`$ almost everywhere. Undoing the transport gives $`K_{R\cdot w}=a(R)_*K_w`$. For any bounded measurable test $`u`$ of $`x,b`$ and any integrable $`\psi`$ with $`\mu(\psi)=0`$ we get

```math
\int u\,\Gamma_{x,b}(\psi)\,dQ
  =\int (u\circ a(R)^{-1})\,\Gamma_{x,b}(\psi_R)\,dQ
  \longrightarrow 0
```

by (7). The action is defined on points, so these transformations are valid even if an individual $`K_w`$ is singular. It follows by a countable determining class that $`\Gamma_{x,b}`$ is a multiple of $`\mu`$ almost surely. Equation (7) for a test of integral one makes this multiple one.

## 4. Compact extensions

Suppose the conclusion $`\Gamma_{x,b}=\mu`$ holds on an intermediate observation $`b`$. Let $`e`$ be a bounded vector on the next factor transforming by a unitary cocycle $`A_q(b)`$, as in Theorem 1. Subtract its conditional mean given $`b`$, preserving covariance. In the left side of (5), weight by this centered vector evaluated at the translated observation, and then project down to $`x,b,w`$, with $`dg\,\alpha(dx)`$ as before. We obtain a vector density $`V_w(x,b)`$ against $`P(db)\,\mu(dw)`$ bounded by the norm bound of the centered vector.

By (6) we have

```math
V_{D_q w}(x,D_q b)=A_q(b)V_w(x,b),
```

which gives a unitary representation in the space of square-integrable vectors over $`Q`$. Hence the $`L^2(Q)`$ norm of $`\int V_w\psi_R(w)\,d\mu`$ is independent of $`R`$ by (8). This average tends to zero in $`L^1(Q)`$ by (7) on the larger factor, followed by conditioning and centering. It is bounded uniformly, so its $`L^2`$ norm vanishes identically. Taking a countable determining family forces the vector density to vanish.

Thus the larger observation retains the exact identity on all such coordinate tests. Indeed one may use finite tensor products, conjugates and direct sums of the original vectors before centering, and pair the resulting coordinates against functions of $`x,b`$. The unital algebra so obtained gives the identity on all bounded tests by a monotone class argument on finite windows. At increasing limits the identity follows in the same way. This proves Theorem 1.
