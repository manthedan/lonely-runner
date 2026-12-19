# Shear projections on a controlled label set

[Statement and proof index](README.md)

## 1. The operators

Use the [projected model](covariance.md#1-projections-to-label-sets) on one controlled part of the [label partition](blocks.md#5-partition-of-the-labels). In particular there are integral levels $`d_l`$ and a finite $`C_0`$ with

```math
\rho\{b:v_l(b)\ne d_l\}\le C_0/l \tag{1}
```

on this part, for all primes $`l`$. We use only the assumptions on the resulting intensity. Work on real $`L^2(\eta)`$ of the open future and put

```math
\begin{aligned}
  R_l f(s,C)&=f(s/l,C/l),\\
  U_y f(s,C)&=y^{-1/2} f(s/y,C),\qquad y>0.
\end{aligned} \tag{2}
```

The two operators are unitary and commute, by invariance of the intensity under simultaneous dilation and by its product form. Write $`H_l=l^{-d_l}\mathbb Z_l`$. Let $`P_l`$ be the averaging projection for shears by $`l^{-1}H_l`$, using Haar probability there. It is an orthogonal projection by invariance under the shears, Fubini and invariance of Haar probability under translations and inversion. A bounded operator commuting with each shear commutes with $`P_l`$, by pairing the averages against arbitrary $`L^2`$ tests.

## 2. A projection identity

Use bounded cylinder tests $`f,g`$ in a common finite root window $`V=d^{-1}\widehat{\mathbb Z}\times B`$ with $`\rho(B)<\infty`$, zero on an empty eligible mark. Use finite label bins, residues of $`da`$ modulo a fixed $`m`$, and any bounded test of the resulting capped counts. Take finite sums of products of these tests with smooth time factors of compact support in $`(0,\infty)`$. We can enlarge $`m`$ to include all earlier levels and window-denominator factors when refining. Such tests span a dense subspace.

For $`l\nmid dm`$ let $`f_l`$ be the same rule on eligible roots of level $`v_l(b)=d_l`$, and likewise $`g_l`$. Let $`E_l`$ be the mark event that at least one eligible root has some other level at $`l`$. Then

```math
|f-f_l|\le C_f\mathbf1_{I\times E_l},
  \qquad \tau(E_l)=O(1/l) \tag{3}
```

on a fixed compact time interval $`I`$ containing the supports. Use (1) and the raw first moment.

Now also require $`l\equiv1\bmod m`$. The test $`f_l`$ is invariant under $`H_l`$ and supported on $`\lambda_l\in H_l`$. Its $`l`$ translates by the cosets in $`l^{-1}H_l`$ have disjoint supports, giving

```math
l\|P_l f_l\|_2^2=\|f_l\|_2^2,\qquad
R_l P_l f_l=l^{-1/2}U_l f_l. \tag{4}
```

For the second equality, $`lP_l f_l`$ is the cylinder test on the level-$`d_l`$ roots with the same outside-$`l`$ gates, allowing $`a_l\in l^{-1}\mathbb Z_l`$. Indeed only one of the translates can put the common coordinate in $`H_l`$, and all the tested roots satisfying the outside gates then become eligible. The cylinder does not read a residue at $`l`$. Applying $`R_l`$ restores the original gate and divides the finite residues at the observed level by $`l`$.

The division leaves these residues unchanged by the chosen class.

## 3. An exterior error

The following average over primes will be used with fixed $`0<a<b`$ and class one modulo $`m`$. For every sufficiently large integer $`j`$ choose $`l`$ uniformly among such primes in $`[a2^j,b2^j]`$. Average over $`j_0\le j\le J`$ with weights $`1/(jT_J)`$, $`T_J=\sum_{j_0\le j\le J}1/j`$. Use $`\mathcal A_J`$ for the resulting average. [Prime number estimates in fixed progressions](density.md#1-separate-scaling-of-time) show that each weight is at most $`C/(lT_J)`$, with interval overlaps bounded. We claim

```math
\mathcal A_J\, lP_l g_l\longrightarrow g
  \quad\text{in }L^2(\eta). \tag{5}
```

By (3) it is enough to estimate $`(lP_l-1)g_l`$. It is bounded by a constant on $`I`$ and supported on an exterior mark set $`D_l`$ where $`\lambda_l\in l^{-1}H_l\setminus H_l`$ and some root of level $`d_l`$ meets the exterior gate in §2. In particular $`\tau(D_l)\ll l`$. For distinct primes $`l,q`$,

```math
\tau(D_l\cap D_q)\ll \min(l/q,q/l). \tag{6}
```

Indeed on this intersection an $`l`$-witness has $`a_q\in\mathbb Z_q`$ while $`\lambda_q\notin H_q`$, so its tag at $`q`$ has valuation greater than $`d_q`$. Apply (1) to the label of this root and use the raw volume $`O(l)`$ of its enlarged gate. The other bound interchanges the roles.

The diagonal contribution to the squared norm of the average of these errors is $`O(1/T_J)`$. For the off-diagonal sum, using dyadic prime blocks and the reciprocal sum in each, (6) gives the bound

```math
\frac C{T_J^2}\sum_{j,k\ge1}\frac{2^{-|j-k|}}{jk}
  =O(T_J^{-2}).
```

This proves (5). No moment beyond the first was needed for this step.

We also record a bound for one block of primes in $`[2^n,(1+\delta)2^n]`$ with $`0<\delta<1/2`$ fixed, in the same class. The same argument gives

```math
\|\mathbb E_n\, l P_l f_l-f\|_2\ll_{f,\delta}\sqrt n,
\tag{7}
```

where $`\mathbb E_n`$ is the uniform average over this single block. Indeed the diagonal contribution to the squared norm of the exterior part is $`O_{f,\delta}(n)`$ since each prime weight is $`O_\delta(n/2^n)`$ for the fixed class, and (6) bounds the off-diagonal by a constant.
