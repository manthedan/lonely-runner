# Four affine subspaces with the same direction

[Overview](README.md) · [Rows seen by circuits](latent.md#4-rows-seen-by-circuits)

In the notation of the row construction suppose $`m_i>0`$ for each role and

```math
T\ge c\max_{i<j<k}m_i m_j m_k
  \qquad(0<c\le1).
```

There are affine subspaces $`P_i\subset C_i`$ of one common direction $`P\le H`$, with $`P_1+P_2+P_3=P_4`$, such that for some $`\eta=\eta(c)>0`$,

```math
\eta\max_i m_i\le |P|\le \eta^{-1}\min_i m_i,
  \qquad T(A_1\cap P_1,\ldots,A_4\cap P_4)\ge\eta |P|^3.
```

In particular $`|A_i\cap P_i|\ge\eta|P|`$ for every $`i`$. All choices may be made from the four records and their joint addition rule.

Indeed put $`M=\max_i m_i`$. Bounding $`T`$ by the smallest threefold product gives $`\min_i m_i\ge c M`$, and the hypothesis then gives $`T\ge c^3 M^3`$. Fix $`\delta=(c^3/8)^4`$. In each role separately, as long as the remaining set $`S`$ has $`E(S)\ge\delta M^3`$, it has $`|S|\ge\delta^{1/3}M`$ and $`E(S)\ge\delta |S|^3`$. By the [small subspace lemma](../panel-fourier/subspaces.md#1-a-large-subset-in-a-small-subspace), after translating the row to $`H`$, one can remove a piece of size at least $`aM`$ contained in an affine subspace of size at most $`BM`$, with $`a,B>0`$ depending only on $`c`$.

There are at most $`1/a`$ removed pieces per role. By the Fourier bound for $`T`$ in the [row construction](latent.md#4-rows-seen-by-circuits), terms using any remainder contribute at most $`4\delta^{1/4} M^3`$ in total. Thus some four removed pieces, one per role, have at least $`d M^3`$ solutions, for $`d=c^3 a^4/2`$.

Choose one such solution $`x_i`$. Write $`U_i`$ for the direction of each containing affine subspace and $`P=U_1+U_2+U_3+U_4`$. The total number of solutions in these containing spaces is exactly $`\prod_i|U_i|/|P|`$ by the kernel size of addition. It follows that $`|P|\le B^4 M/d`$. Also $`|P|\ge a M`$ since one piece has that size. Now $`P_i=x_i+P`$ have the required alignment, and retain all $`dM^3`$ solutions. Taking $`\eta`$ sufficiently small in terms of $`a,B,c,d`$ proves the claim.
