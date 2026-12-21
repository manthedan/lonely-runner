# Most earlier prime factors are common

[Main results and proof index](README.md)

Continue with $`A,B,h`$ from [prime comparisons](comparison.md). The result from [one later prime](sparse.md) will provide enough later common primes for a two-step count.

## 1. The loss in a second selection

Fix a cap $`K\ge1`$. In a configuration $`Y`$ with distinguished ordered pair let

```math
M=\min(K,(X-2)_+),\qquad
M_q=M(Y^{[q]}),\qquad
U_A=\sum_{q\in A}(I_q M-M_q).
```

Here $`X`$ is its number of centers. The empty selection contributes zero and $`U_A\ge0`$. Use $`G_A`$ from [comparison §3](comparison.md#3-arbitrary-changes-of-representatives).

We claim

```math
\mathcal E_T\sum_{p\in B}
(U_A+G_A)(Y^{[p]})\ll K L^{3/2}, \tag{1}
```

where the whole summand is zero on a failed selection. First we bound $`U_A`$ in the complete narrower configurations at $`T/p`$. Set $`F(s)=\mathcal E_s M`$. By [comparison (5)](comparison.md#3-arbitrary-changes-of-representatives),

```math
\sum_{p\in B}\frac1p\mathcal E_{T/p}
\sum_{q\in A} I_q M
  =h\sum_{p\in B}\frac{F(T/p)}p+O(KL^{3/2}). \tag{2}
```

At $`q\in A`$ use [projection (5)](projection.md#3-exact-change-of-variables). With $`s=T/p`$ this gives

```math
\mathcal E_s M_q=\frac{F(s/q)}q+O(Kq^{-1-1/100}).
```

Indeed outside irregularity at $`q`$ in the window $`s/q`$, all centers survive the level cut, and the irregular pair integral is $`O(q^{-1/100})`$ by [windows (3)](windows.md#1-rare-level-patterns). Since $`s^2F(s)`$ is nondecreasing and $`F(s)\ll K`$, [comparison (4)](comparison.md#2-shifting-the-average-over-later-primes) shows that the sum of these terms with weights $`1/p`$ differs from the main term in (2) by $`O(KL e^{-L/2})`$. This proves

```math
\sum_{p\in B}\frac1p\mathcal E_{T/p} U_A\ll K L^{3/2}. \tag{3}
```

Project the summands in (1) at $`p`$. The selection rules at $`q\ne p`$ use only levels and agreement of the returns, unchanged by (4) of [projection](projection.md#3-exact-change-of-variables). More precisely, after the change at $`p`$ the same $`q`$ cut and the same group passing the $`q`$ digit are obtained. This follows by comparing each eligible return to a distinguished representative at the cut, since its agreement with that representative is exactly the passing test. At $`T/p`$ outside irregularity at $`p`$ we keep every return. On an irregular configuration use $`U_A\le K m^+`$ and $`m^+\le h+G_A`$ for the **full** configuration, since agreement can only increase on adding returns. The quantity $`G_A`$ also cannot increase on restricting the configuration while retaining the pair. This follows from the monotonicity of $`|u-h|+u`$ in $`u=m^+`$ and of $`-m^-`$ under enlargement. Apply [windows (3)](windows.md#1-rare-level-patterns) for the $`h`$ term and comparison (5) for $`G_A`$. With (3) this proves (1).

## 2. Reconstructing a triple

Suppose that $`X_T\le K`$ and that no $`p\in B`$ has divisible returns at two distinct centers. Fix any three individual returns with different centers and a common prime $`p\in B`$. All three choices of two distinguished centers give the **same** selection $`Y^{[p]}`$ containing the triple, by [projection §2](projection.md#2-the-choice-at-a-prime). Work in that selection. Write $`U_{ij},G_{ij}`$ for $`U_A,G_A`$ using the $`i,j`$ pair there.

For pair $`1,2`$ the number of successful $`q`$ tests in $`A`$ is at least $`h-G_{12}`$. At most $`U_{12}`$ of these tests lose the third center, since the cap is inactive and each loss contributes one or more to $`U_{12}`$. If the test succeeds and the third center survives, each of the three pairs has some representatives agreeing at $`q`$. For a given pair $`i,j`$ at most $`m^+-m^-\le G_{ij}`$ such primes fail agreement on its designated representatives. Consequently

```math
h-\omega_A(d)\le U_{12}+G_{12}+\sum_{i<j}G_{ij}. \tag{4}
```

No estimate for the number of individual returns at one center enters (4).

If $`\omega_B(d)\ge\delta L`$ but $`\omega_A(d)< h-L^{9/10}`$, (4) gives at least $`\tfrac12\delta L^{19/10}`$ in the unnormalized sum of (1), over all distinguished pairs and $`p`$. Use Markov's inequality and restore the factor $`T^2`$. The exceptions have probability $`O(\sum_{p\in B}p^{-2}+K^{-11/4})`$ by [the individual pair bound](projection.md#1-windows-and-pair-integrals) and [the distinct-center tail](../distinct-tails/README.md#1-the-bound). With $`K=\lceil L^{1/10}\rceil`$ we obtain

```math
\Pr\{\exists\text{ triple}:\ \omega_B(d)\ge\delta L,\
\omega_A(d)< h-L^{9/10}\}
  \ll_\delta L^{-1/4}. \tag{5}
```

Any fixed positive multiple of $`L^{9/10}`$ can replace $`L^{9/10}`$ here by allowing the constant to depend on it.

The upper estimate for each $`\omega_A(D_{ij})`$ holds without the later-prime condition. In (1) of [comparison §1](comparison.md#1-counting-prime-factors-on-one-pair) take $`b`$ a sufficiently small positive constant times $`L^{-1/10}`$. Exponential Markov gives probability $`O(\exp(-c_3 L^{4/5}))`$ that **any** individual pair exceeds $`h+L^{9/10}`$, after summing over all speeds and restoring $`T^2`$. Again one can use any fixed positive multiple.

## 3. Propagation over many scales

For a given $`L`$ use all blocks with parameters $`L_j=2^j L`$ for $`j\ge0`$. Apply Theorem 2 and (5) simultaneously to all permitted steps from $`j`$ to $`j-2`$ or $`j-3`$, that is, whenever the target index is nonnegative. Use the error $`(L_{j-2})^{9/10}`$ or $`(L_{j-3})^{9/10}`$ at the target. Include the individual-pair upper bound for every block. By summation the probability of any failure is $`O(L^{-1/4})`$.

If some prime dividing $`d`$ has $`\log\log p\ge16 L`$, take its block $`L_j`$, $`j\ge4`$. Write $`j`$ as a sum of at least two integers each equal to 2 or 3. Descend by those steps. Theorem 2 gives at least $`\delta L_j`$ common primes in the first target block. This exceeds $`\delta`$ times the target parameter, so (5) applies at the next step. Each subsequent bound also exceeds $`\delta`$ times its own parameter for large $`L`$, taking $`\delta<1/2`$. This reaches the claimed estimate (2) of [Theorem 1](README.md#1-the-estimates) at $`L`$. The same argument, starting at any larger $`L_i`$, proves the simultaneous assertion.
