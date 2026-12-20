# The remaining arithmetic progressions

[Main results and proof index](README.md)

At each of $`\gtrsim N`$ different $`y`$ we have (15). Use the notation of [Rows §3](rows.md#3-passing-to-units) and [the upper bound for collisions](ratio.md#3-an-upper-bound-for-those-collisions), and put

```math
S=N/H^2.
```

This is a fixed positive power of $`N`$ since $`\alpha<1/2`$.

Take the representatives in a maximizing cell for $`P(d,K)`$. They number $`\gtrsim S`$. As in [Differences §3](differences.md#3-a-bound-for-the-representatives), fix $`A`$ covering $`\gtrsim S`$ of them. This gives $`\gtrsim S`$ distinct labels $`u=x/e`$ in one residue modulo $`d`$ and one interval of length $`\lesssim D/K`$. Since $`D/(dK)\asymp_* S`$, the original divided list $`X`$ has $`\gtrsim S`$ labels on a translate of

```math
d[-S_0,S_0],\qquad S_0\asymp_* S,
```

where multiplying the length by the subpower $`e`$ is allowed. Take $`S_0`$ common and large enough for all $`y`$. Also

```math
d\mid y,\qquad
y/d\lesssim n/d\le n L/(dK)\lesssim S.
```

Thus the different steps $`d`$ number at least $`\gtrsim N/S=H^2`$.

Set $`\mathcal B=X-X`$ so that $`|\mathcal B|\asymp_*N`$ and $`|\mathcal B+\mathcal B|\lesssim N`$ by [Plünnecke–Ruzsa](../common-residues/tools.md#2-small-sumsets). Here $`|X|\gtrsim N`$ by (2) and the large family. For every obtained step,

```math
|\mathcal B\cap d[-2S_0,2S_0]|\gtrsim S.
```

This follows by subtracting a fixed label in the translate there. In fact the whole set of obtained steps has size $`\lesssim H^2`$, since every distinct $`d`$ accounts for $`\gtrsim S`$ nonzero differences in $`\mathcal B`$ divisible by it, and every nonzero difference has only subpower many divisors. Apply the [rich steps lemma](../high-steps/dilates.md#1-many-rich-steps) at step count exponent $`2\alpha`$ and length exponent $`1-2\alpha`$. It gives an integer $`b>0`$ such that

```math
k_d d=m_d b,\qquad 1\le k_d\lesssim1,\qquad
1\le m_d\lesssim H^2.
```

Fix a common $`k=k_d`$ keeping $`\gtrsim N`$ of the labels $`y`$. Each corresponding $`d`$ is a multiple of $`g=b/(b,k)`$ with $`d/g\le m_d\lesssim H^2`$. Hence all these $`y`$ lie on $`g[1,N^{1+o(1)}]`$. Each one carries weight $`\gtrsim N`$ in the family at the start of [Rows §2](rows.md#2-many-classes). This contradicts the grid exclusion of [Rows §1](rows.md#1-normalization-and-grids), proving Theorem 1.
