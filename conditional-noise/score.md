# Counting the scored tuples

[Main results and proof index](README.md)

## 1. The law of the original count

Use the deterministic choices of [the selection](selection.md#1-selecting-one-conditional-law). In the limit let $`U`$ be the set of time and cluster marks giving an ordinary hit at clock zero on $`W`$. It requires a root with $`|s|\le1/x`$ and integral finite coordinate. Use $`U_D`$ for the same test on $`Z_D`$. Write

```math
R=S(U),\qquad m_W=\eta(U),\qquad m_D=\mathbb E Z_D(U_D),\qquad
m=m_W+m_D.
```

The original count and its mean have the limits

```math
X_N\ \longrightarrow\ Z=R+P(U)+Z_D(U_D)
  \quad\text{in law},\qquad m_N\to m. \tag{13}
```

The convergence holds also jointly with the processes and any limiting $`\zeta`$ of (12). Indeed by the [original-center estimate](../conditional-lists/deletion.md#2-all-primes) with probability $`1-o(1)`$ no hit center is shared by $`D`$ and $`W`$. On compact speed ranges the two ordinary tests pass to the limit by grouping and null time boundaries. Exhaustion costs arbitrarily little by tightness of speeds and the first moment bounds. The count means pass by the uniform second moment bound (7) of [the deletion argument](../conditional-lists/deletion.md#1-one-prime).

Write $`\sigma=m_W-\nu(U)\in[0,m_W]`$. This is $`\mathbb E[R\mid\mathcal I]`$ by the factorial measure and the invariant description of $`\nu`$, as in [the limit calculation](../conditional-lists/mixture.md#1-the-retained-clocks). For every $`\zeta`$ of (12),

```math
\mathbb E[R\mid\zeta]
  =\mathbb E[\sigma\mid\zeta]. \tag{14}
```

In fact the projection of any bounded function of $`\zeta`$ onto the original process $`X`$ is real-shift invariant. By (12), given $`S,\nu,(A^\gamma)_\gamma,\zeta`$, the remaining count $`Z-R`$ has Poisson law of mean $`m-\sigma`$.

## 2. Choosing the rule

Set $`\delta=\epsilon/10`$. Choose $`T>0`$ so that $`\eta(U\cap\{|s|>T\})<\delta/3`$. Given $`H>0`$, use the earlier cutoff $`-T-H-1`$. The [list approximation](../conditional-lists/rules.md#2-retaining-the-detectable-points) applies using the [detection statement at the selected units](selection.md#1-selecting-one-conditional-law). Namely the $`S`$ hits are on a countable earlier list. Keep a finite number $`L`$ before projecting to any modulus, then at fixed $`M`$ approximate the projected list by a finite menu rule on bounded counts before $`-T-H`$. The expected number of $`S`$ hits omitted, including those outside the time cut, can be made at most $`\delta`$. Also use just clock zero before $`-T-H`$ for a finite menu estimate $`a\in[0,m]`$ with $`\mathbb E|a-\sigma|\le\delta`$. This is possible by measurability in $`\mathcal I`$, approximating by finite cylinders and translating into the past. The actual finite output $`a_N`$ clips this menu to $`[0,m_N]`$.

For clock zero use $`D_M`$ for the tuple projection (1) of a cluster, using its common $`a_p/u_p`$ for the normalized coordinate. Take

```math
r(M)=\sup_d\eta(U\cap\{D_M=d\}).
```

Then $`r(M)\to0`$ as $`\nu_2(M)\to\infty`$ by [the raw estimate](../conditional-lists/rules.md#1-matching-a-diffuse-point). In the limit denote the entire list and estimate menu outputs and the further earlier tests allowed for $`\mathcal H_N`$ by $`V`$, a finite-valued observation. Let $`K`$ be the score on $`X`$ using the list and $`|s|\le T`$. Write $`J`$ for the vector of counts scored at the different predicted tuples, with a fixed ordering and zero padding. Let $`J_*`$ be the same vector obtained by counting only $`S`$ hits. Then

```math
\begin{aligned}
  \mathbb E(R-K)_+&\le\delta,\\
  \Pr\{K\ne R\text{ or }J\ne J_*\}&\le\delta+Lr(M).
\end{aligned} \tag{15}
```

Indeed the expected number of matching $`P`$ hits with $`|s|\le T`$ is at most $`Lr(M)`$. By (6) all earlier observations are determined by $`S,\nu,(A^\gamma)_\gamma`$ and the past of $`P`$ before $`-T-H`$. By (11) the conditional mean on the indicated future window is $`\nu\le\eta`$ after all this information, proving the estimate.

## 3. Joint transfer

The corresponding finite scores and menu variables $`(K_N,J_N,V_N)`$ converge jointly to $`(K,J,V)`$ with (13) and any limiting $`\zeta`$. To see this use [the original-winner scoring argument](../conditional-lists/rules.md#3-scoring-the-original-winner) for each of the finitely many menu tuples simultaneously. On compact speed and tag cuts the score at any given tuple is a continuity test of the grouped process. The probability of disagreement between some matching $`W`$ label at a center and scoring its actual $`Y`$ winner is $`o(1)`$ by the two [shared-center estimates](../clock-occupancy/profiles.md#2-shared-ordinary-hits). They only use the list selection, and the original score is taken at clock zero. The earlier tests converge by the finite continuity windows. One can keep the finite menu index for the estimate in $`V_N`$ before the final deterministic clipping, with the clipped value still converging to $`a`$. This proves the claimed joint convergence.
