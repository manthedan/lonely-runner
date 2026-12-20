# Relations seen by a scalar projection

[Statements](README.md) · [Character estimate](characters.md)

## 1. The case with rational relations

Use the setting of [Theorem 2](README.md#3-joint-absolute-continuity), now dropping the independence assumption. Put

```math
A_z=\{t\in\mathbb Q^k:\ \sum_i t_i\Psi_i\in F_z\}.
```

For $`t\in A_z`$ denote the unique lift in (3) of this combination by $`V_t`$, with components $`V_{t,\infty},V_{t,\ell}`$. The set $`A_z`$ is a rational subspace preserved by (2), and $`t\mapsto V_t`$ is rational linear. Each lift transforms by the factor $`q/d`$.

For a row $`v`$ in the support of the row measure at the datum, either diagonal integral or local integral at each finite place, put

```math
[v,V_t]=\pi\left(v_\infty V_{t,\infty},
  (v_\ell V_{t,\ell})_\ell\right)\in S.
```

The local evaluations are integral almost everywhere in the sense of all but finitely many primes. Indeed $`M_\ell(z)\subseteq K_\ell(X)`$ for all sufficiently large $`\ell`$ by [the agreement formula](../phase-fibers/local.md#2-a-compact-module) and $`V_t`$ has bounded denominator in these modules.

This expression is $`\mathscr I`$-measurable on the preserved event $`t\in A_z`$. At every fixed place the evaluation of the lift is continuous in that row and invariant in (2), and we can use bounded continuous tests of the value. Passing to the restricted product is measurable by testing the integral conditions, with any default on failure. In particular this argument gives the same version for both row measures.

**Corollary 3.** Conclusion (4) remains true with the reference measure using, at each $`(z,v)`$ under $`\mathsf V`$, uniform probability on the coset in $`S^k`$ defined by

```math
t y=[v,V_t]\qquad(t\in A_z). \tag{11}
```

Here $`t y`$ is the rational linear combination of the $`k`$ scalar observations.

Indeed partition by the countably many possible subspaces, on preserved events. Complete a basis of $`A_z`$ to a basis of $`\mathbb Q^k`$ on each piece. Its rows define an automorphism on $`S^k`$ since nonzero rational scalings are automorphisms. The first coordinates in the new basis are exactly (11) for diagonal integral rows, and the remaining phase combinations are rationally independent modulo $`F_z`$. Apply Theorem 2 to those remaining coordinates and adjoin the first ones by the measurable functions above. If there are no remaining coordinates use [row absolute continuity](../phase-rows/README.md#2-two-measures-on-rows) directly. In each case inversion of the basis change gives the claimed uniform coset probability.

## 2. Exact zeros

For any one phase variable $`\Psi`$ carried linearly as in §1,

```math
\nu\{\Psi\ne0,\ w\Psi=0
\text{ for some nonzero rational row } w\}=0. \tag{12}
```

Off $`F_z`$ this follows from Theorem 2 by countable enumeration in measurable rational bases. On $`\Psi\in F_z\setminus\{0\}`$ write $`V`$ for its nonzero lift. Under row volume, at any place where $`V`$ is nonzero the row evaluation avoids the countable set of rational values almost surely.
This is ordinary absolute continuity under a surjective linear form at the real place, or non-atomicity of Haar measure on a nonzero compact open subgroup of $`\mathbb Q_\ell`$ at a finite place. Thus the scalar $`[v,V]`$ is nonzero almost surely. Corollary 3 gives (12) on integral rows, which suffices by clearing denominators.

In particular, for any finite family of such phases, projection by every nonzero rational row simultaneously preserves **all** rational linear relations exactly, almost surely. Indeed apply (12) to their countably many rational combinations. The same holds for affine relations of samples carried by a common affine phase change, using coefficients with sum zero.

## 3. Point masses

Draw two conditionally independent samples $`x,y`$ of $`\sigma_z`$. They transform by a common affine map with linear part $`q/d`$ under (2), so their difference is an admissible variable in (12). Disintegration proves (1) almost everywhere under $`\nu`$. The latter measure is equivalent to the data measure restricted to the event that $`\sigma_z`$ has positive singular mass. Outside that event $`\sigma_z`$ is absolutely continuous for Haar probability. Its projected law is also absolutely continuous since every nonzero rational row is surjective on these solenoids. This gives (1) everywhere required.

If a fiber of a projection has positive conditional mass, (1) implies that the normalized law on the fiber has two independent samples equal with probability one. Thus it is supported on one point. This proves Theorem 1.
