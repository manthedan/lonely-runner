# Prime-power shifts

[Main results and proof index](README.md)

Use the setup of [the theorem](README.md), at a fixed common principal level $`M`$. For $`p\equiv1\bmod M`$ put

```math
e=e_p=\min\nu_p(c),\qquad r=r_p=\min_{\mathrm{required}}\nu_p(c),
```

where $`c`$ ranges over the integral speed coefficients of all observed factors. The second minimum uses just the primary horizontal rows and required offsets of [the layer splitting](../pair-incidence/fiber.md#1-separating-the-layers). These minima may vary with $`N`$. We may extract so that for each fixed prime the divided coefficients $`c/p^e`$ stabilize modulo $`p`$. Use all estimates at fixed $`p`$ as $`N\to\infty`$, then take large primes.

For a sublist $`U\subset W`$ let $`X_U`$ count its winners with the original masks $`R_v`$, and write $`m_U`$ for the mean. All sublists here may vary with $`N,p`$. Use the [conditional moments](residues.md) and extract all needed joint limits at each fixed prime. In particular in every such limit

```math
\mathbb E[X_U\mid Z]=\lim m_U,\qquad
\operatorname{Var}(X_U\mid Z)=\lim m_U.
```

The limiting observations include all ordinary and coefficient levels for this fixed system.

## 1. Labels of lower valuation

Let $`U`$ consist of labels with $`\nu_p(v)<e`$, or any sublist of them. Put

```math
Y_U(t)=\sum_{v\in U}\sum_n
R_v(n)1_{\{N(pvt-n)\in p I_v\}}.
```

This counts $`pW`$ with the original election dilated to $`pC_0`$. The mean is $`p m_U`$ and the conditional variance in the limit is $`\lim p m_U`$, since the fixed dilation preserves all hypotheses. For any nonnegative bounded weight $`G(t)`$ invariant under $`t\mapsto t+M/p^e`$ we have

```math
\mathbb E[G X_U]\le
  \frac1p\,\mathbb E[G(X_U+Y_U)]. \tag{2}
```

Indeed at $`v=p^h u`$ with $`p\nmid u`$, $`h<e`$, average over the **one digit** $`t\mapsto t+sM/p^{h+1}`$, $`0\le s<p`$. Each individual shift preserves $`G`$. The term $`s=0`$ supplies the first summand. For $`s\ne0`$ map a hit of numerator $`n`$ to a hit in $`Y_U`$ with

```math
n'=p n-s M u.
```

Its error is multiplied by $`p`$. The possible residues of $`n'`$ are distinct nonzero residues as $`s`$ varies from $`1`$ to $`p-1`$. The retained numerator $`n`$ gives a retained $`n'`$, since every divisor of $`v`$ prime to $`p`$ tests the same on both and $`p\nmid n'`$. In fact $`R_v`$ excludes exactly the divisibilities by $`v/\gcd(v,w)`$ for smaller $`w\in C_0`$. Thus all the nonzero digits taken together are bounded by the indicated single dilated count. This proves (2) by summation.

In particular suppose $`0\le G\le B`$ where $`B`$ is an observation test, read at finitely many levels for this fixed $`p`$, bounded and continuous except on reference null sets. Then

```math
\limsup_N \mathbb E[G(X_U-m_U)]
  \ll_K p^{-1/2}\limsup_N\mathbb E B. \tag{3}
```

Indeed the right side of (2) after subtracting $`m_U\mathbb E G`$ is at most $`p^{-1}\mathbb E[B(X_U+|Y_U-pm_U|)]`$. Apply the conditional moments above and conditional Cauchy–Schwarz. The fixed-prime passage follows by uniform integrability. No measurability of $`G`$ in the limiting observation is needed. The bound holds for any $`B`$ passing to the indicated joint limit with those counts.

## 2. Removing an observation when $`r>e`$

Use induction on the number of nonprimary factors plus the number of free offsets. If $`r>e`$ for infinitely many fixed primes of the progression after extraction, use such a sequence of primes. Consider a test

```math
U_0(t)\,b(Z_N(t)).
```

Here $`U_0`$ is a bounded incidence test of the pair with its arbitrary horizontal weight, using only the primary linear data, required offsets and prescribed columns at level $`M`$, on compact charts of those variables. The function $`b`$ is a bounded continuous observation test, initially compactly supported. Such products generate the desired tests. Indeed locally the columns are specified by integral coordinates of the primary linear and required offset frames, and compact sets meet only finitely many choices in bounded position windows. These local descriptions also apply when primary factors have extra offsets, since the chosen columns use only the required layer directions. We use the finite distinct-center convention of [the positions calculation](../pair-incidence/positions.md#1-uniform-integrability), whose limiting effect on compact charts is precisely independence of the columns.

The shifts

```math
t_s=t+s M/p^{e+1},\qquad 0\le s<p
```

preserve $`U_0`$, since the changes of the original vertical integers on the required variables are integral shears trivial modulo $`M`$. Each $`b_s=b(Z_N(t_s))`$ is read from the observations at a finer fixed level by [the shift lemma](../marked-pairs/shifts.md#2-statement). Split $`X`$ according to valuations below, equal to, or above $`e`$. For those below, (3) gives vanishing of the centered integral as $`p\to\infty`$, since the whole test is unchanged under $`t\mapsto t+M/p^e`$. For a signed test apply (3) also to its complement in a constant, using the exact mean, and take real and imaginary parts.

For the equal-valuation sublist $`U`$ write $`u=v/p^e`$. When $`1\le s<p`$, the shifted count $`X_U(t_s)`$ differs in $`L^1`$ by $`O_K(1/p)`$ from the following subcount $`Y_s`$ in the dilated count $`Y_U`$ of §1, defined by the same formula also for this sublist. The residue condition is

```math
n'\equiv-s M u\bmod p.
```

Indeed the map $`n'=p n-s M u`$ now gives equality of the phase tests after scaling. Each hit of $`X_U(t_s)`$ maps to a hit of $`Y_s`$. A discrepancy of the winner masks requires $`p\mid n`$. This last condition has probability $`1/p`$ among the raw numerators at each $`v`$ if $`e>0`$, and there is no discrepancy if $`e=0`$. Thus $`|\mathbb E Y_s-m_U|\ll_K1/p`$. By the [residue lemma](residues.md) on $`pW`$ with election in $`pC_0`$, the limiting counts $`Y_s`$ have their individual means and variances conditionally on all of $`Z`$, with zero conditional covariance for distinct $`s`$ by disjointness of the restrictions. In particular the variances are $`O_K(1)`$. Since the $`b_s`$ are determined by $`Z`$ in this limit,

```math
\limsup_N \mathbb E\left|
  \frac1p\sum_{s=0}^{p-1} b_s(X_U(t_s)-m_U)\right|
  \ll_{K,b} p^{-1/2}. \tag{4}
```

Use conditional Cauchy–Schwarz for $`1\le s<p`$ after centering $`Y_s`$, and the uniform first moment for the single omitted term. Multiplication by the bounded invariant $`U_0`$ gives the required vanishing for this sublist.

For the greater-valuation sublist $`U`$, replacing $`X_U(t_s)`$ by $`X_U(t)`$ costs $`O_K(1/p)`$ in $`L^1`$ for each $`s`$. The errors are unchanged after translating the integer numerator by $`s M v/p^{e+1}`$. All tests prime to $`p`$ agree, so a difference requires one numerator or its translate divisible by $`p`$. Replace $`b`$ by its shift average and then by its projection onto a smaller observation by the shift lemma. The $`L^2`$ error costs $`o(1)`$ along a further sequence in $`p`$ by the bounded second moments of $`X_U`$ and boundedness of $`U_0`$. The projection is fixed along that subsequence. It keeps all the required variables, and drops at least one other variable because some divided entry is a unit. These are precisely [the retained variables in the pair argument](../pair-incidence/lifts.md#1-when-some-other-variable-is-needed-for-a-unit). Induction in the smaller system applies to this sublist for each fixed $`p`$, using empty intervals outside it. The projected test can be used by compact approximation since the counts are uniformly integrable. Thus this last centered integral vanishes as well.

We can henceforth suppose that $`r=e`$ eventually for each sufficiently large fixed prime of the progression.
