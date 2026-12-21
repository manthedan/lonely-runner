# Two sparse winners given a structural selection and unrelated observations

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

## 1. Statement

Use [the sparse hypotheses and observations of Relative colors §3](../relative-colors/README.md#3-sparse-moments). Thus $`W\subset[1,N^{4/3+o(1)}]`$, $`|W|\le N`$, $`E_+(W)=o(N^3)`$ and for every fixed $`J`$

```math
\#\{(v,w)\in W^2:\max(v,w)/(v,w)\le JN\}=o_J(N^2).
```

Use the internal election in $`W`$ and the counts $`X_I,X_J`$ of winners in arbitrary bounded families of intervals for the errors $`N(vt-n)`$, with limiting means $`m_I,m_J`$. Let $`Y_{I,J}=X_I X_J-X_{I\cap J}`$.

Partition $`W`$ into groups $`b_c A_c`$ with $`A_c`$ contained in one fixed finite set of positive integers. Assume [negligible loss between groups](../dilation-groups/groups.md#1-statement) and also

```math
\#\{c:p\mid b_c\}=o_p(N)
  \quad\text{for every sufficiently large fixed prime }p. \tag{1}
```

Both assumptions are allowed in approximation. For each $`\epsilon>0`$ one may pass to a further subsequence of every subsequence and remove up to $`\epsilon N`$ labels to meet the assumptions, with all fixed cutoffs allowed to depend on $`\epsilon`$. The conclusion uses the original election.

Take pairwise noncomparable progression presentations with speeds at most $`N^{4/3+o(1)}`$ in each fixed window. Call one the primary presentation and assume it has horizontal dimension at least two. Let $`\omega`$ be the ordinary and polynomial observations, with all fixed levels, of the other presentations. Use the same rules for simultaneous limits as in Relative colors. Let $`T_f`$ count raw hits at selected positive labels in fixed layers and boxes in the primary presentation, with bounded horizontal weights and arbitrary bounded deterministic label intervals, optionally using a fixed vertical congruence $`m\mid n`$. We may also use the winning count for a separate election within these selected positive labels.

**Theorem.** In every joint limiting law,

```math
\mathbb E[Y_{I,J}T_f\mid\omega]
  =m_I m_J\mathbb E T_f. \tag{2}
```

The same holds with arbitrary colors of any individually eligible restrictions of the other presentations included in the conditioning. This includes every other presentation of horizontal dimension one. The primes dividing the horizontal coefficients and offsets of the primary presentation are unrestricted.

## 2. Organization

[Prime projections](channels.md) sets up a separation lemma for the action of rational dilations and finite translations, dividing the primes according to whether the observed speed is a unit. [Matrix densities](decay.md) bounds the spectral contribution of the auxiliary observations. [Separation](separation.md) proves the lemma by a finite-dimensional spectral test, using orthogonal allocations between the two kinds of prime divisibility at the nonunit primes. The proof allows every division of primes between the two cases.

[Application](application.md) identifies the required representation on an incidence with rational vertical coordinates, using the affine conditional Gram formula, and deduces (2).

## 3. Finite checks

Run the [standard-library script](check_allocation.py) using python3 -IB check_allocation.py with assertions enabled. It checks 4,527 local projection identities, 6,561 allocation patterns and 3,888 affine common-center laws. The limiting arguments are independent of the script.
