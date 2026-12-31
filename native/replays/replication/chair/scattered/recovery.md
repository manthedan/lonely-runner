# A second route to both opening formulas

This note makes the alternative proof operational. [U2–5](blueprint.md) can replace the adjacent-fraction argument in [A](../farey/blueprint.md) and the separation of the center from the upper interval in [B](../farey/allocation.md). It shares elementary residue counting with them. The routes therefore have separate geometric risks and a common arithmetic risk.

## R1. Terminal holes

Use the following extension of U2–5 here only. The set H may consist of nominal deletions with some of them refilled. Permit $`a_i=q<N,b_i=1`$ for such a refill. At a clearing time every failing template index still belongs to the nominal H, which is all U3 needs. At a refilled q this row gives $`D_q\ge1`$ on every lift. Its central term is therefore zero. The counts of nonzero residuals and the truncation by U5 are unchanged, including for the smaller numerator. Do not extend the unpaired-site conclusions to these rows.

Use $`H=\{N-m,\ldots,N-1\}`$. No retained multiple contributes to $`R(q)`$ of U2. Use U5 and substitute $`y=dz/F,\ 0<z<1`$, into each positive interval. For the assigned rows with $`a_i=t_iq`$ the central avoidance law is exactly the function $`F_q(F/(dz))`$ of A8, since $`t_i y\le b_i`$ activates the row. Integrate against $`2d/(NqF)`$ and sum over the indicated units F. The absolute errors in U2 and U5 total $`O(m^2/N^2)`$. Removing $`F<m`$ costs at most a constant times

```math
N^{-2}\sum_{d\le m}d(1+\log(m/d))=O(m^2/N^2).
```

Now use A9 for the half interval. Extending its upper endpoint from $`q/2`$ to N adds $`O(1)`$ inside the reciprocal sum. A10 gives the same formula A2, with all the stated quantifiers. This avoids the use of A4–8 as lemmas. The monotone harmonic approximation is still shared. The inverse A3 uses only the consequence and the row multiplicity estimate of U5.

## R2. The punctured list

Here $`H=\{2\}\cup\{N-m,\ldots,N-2\}`$, including the single-hole case $`m=1`$ for large N. For $`q=2`$, $`R(2)=1/2`$ and the single eligible F is $`N-2`$ for odd N, $`N-1`$ for even N. Thus the central mass before additions is exactly

```math
C=\frac1N((N-2)/F-1/2)
  =\frac{1}{2N}-\frac{\mathbf1_{2\mid N}}{N(N-1)}.
```

A central contact with $`a_i\ge N/2`$ must have $`b_i\ge a_i/4`$ since $`y>1/2`$, hence it costs at most $`8C/N`$. Drop all of these on the central interval. The remaining central rows have $`a_i<N/2`$ and cannot have any upper contact at zero residual. U5 assigns the upper contacts without overlap of row assignments between the two parts.

## R3. The actual optimization

The upper mass before central tests at each such q is $`2d/(Nq)`$ times the unit reciprocal sum over $`d\le F<N`$. The target weight of B1 is the same expression with $`m\le F\le q-m`$, by the identity for $`1/(F(q-F))`$. The total difference is $`O(m^2/N^2)`$ by R1 and the $`O(m)`$ excluded terms at the upper end, each $`O(1/N)`$ inside the sum. On each position replace the assigned tests by the strongest possible independent prime divisibilities as in J3. The survival fraction is bounded below by $`A_q(n_q)`$. It is attained on all the central intervals by adding $`Qq/p_i`$ for each chosen eligible prime, also at $`q=2`$. All these ratios are distinct in lowest terms. The remaining proof is just taking the m largest marginal savings and choosing Q as the product of the primes used. The new list contains Q and for each such prime a speed not divisible by it. This proves B2 with the stated order of additive error independently of the detailed upper geometry in B3–5.

## R4. Stress test

The conclusion is the **asymptotic additive estimate**. It gives no exact finite choice rule. [The independent review §§19–22](../../r2/allocation/extensions.md) gives a pair of primitive competitors at $`m=2,\ Q=15`$. For large odd N, using 20 instead of 10 alongside 6 improves on the prescribed greedy list by an amount of order $`1/N^2`$. At 101 the improvement is $`383/11753875`$. Thus the issue survives both proof routes. The estimate controls the true minimum, while the minimizing replacement set can depend on N even for fixed m.
