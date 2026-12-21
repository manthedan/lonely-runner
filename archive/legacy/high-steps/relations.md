# Short relations on the grid steps

[Main results](README.md) · [Many rich steps](dilates.md) · [Fourier estimate](planes.md)

For a triple of positive integers write $`s(a,b,c)`$ for the smallest sup norm of an integer vector with all three coordinates nonzero perpendicular to $`(a,b,c)`$. Write $`R(a,b)=\max(a,b)/\gcd(a,b)`$.

## 1. A power saving

Fix $`C>0`$. There is $`\xi>0`$ such that for $`0\le \rho\le 2/3+\xi`$, any set $`A\subset[1,N^C]`$ of at most $`N^\rho`$ positive integers satisfies

```math
\sum_{\substack{a,b,c\in A\\
\max(R(a,b),R(a,c),R(b,c))\ge N^{\rho+1/10}}}
  \frac1{s(a,b,c)}\le N^{1+\rho-\xi}
\tag{1}
```

for all sufficiently large $`N`$. The threshold is uniform in $`\rho`$.

Suppose otherwise. Taking $`\xi`$ down to zero and passing to a subsequence gives a limit exponent $`\beta\in[0,2/3]`$, at most $`N^{\beta+o(1)}`$ steps and sum at least $`N^{1+\beta-o(1)}`$. Select for each triple one shortest vector with coordinates $`u,v,w`$. On some dyadic range $`S/2<s\le S`$, $`S=N^{\sigma+o(1)}`$, there must be at least $`N^{1+\beta+\sigma-o(1)}`$ triples with all coordinates nonzero. The number of dyadic ranges is logarithmic since one can always take the relation $`(bc,ac,-2ab)`$.

For each $`a,b,u,v`$ we have $`cw=-(au+bv)\ne0`$, allowing at most $`N^{o(1)}`$ choices by the divisor bound at polynomial height. So

```math
1+\beta+\sigma\le \min(3\beta,2\beta+2\sigma),\qquad
1-\beta\le\sigma\le2\beta-1.
```

This forces $`\beta=2/3`$ and $`\sigma=1/3`$.

## 2. Eliminating the equality case

Permute positions so that the large pair in (1) is in the first two positions, retaining at least one third of the triples with a single permutation. Use as vertices the values $`au`$ and $`bv`$ in the indicated triples, in two separate copies. There are at most $`N^{1+o(1)}`$ vertices in each copy and $`N^{2-o(1)}`$ distinct edges. In fact the two products determine the third, and each nonzero value has only subpower many representations as a product here. All the edge sums are in the set of at most $`N^{1+o(1)}`$ values $`-cw`$. Keep one witnessing triple and its coefficients at each edge.

There is a single set $`B`$ of integers with

```math
|B|=N^{1+o(1)},\qquad |B+B|\le N^{1+o(1)}
```

containing both endpoints of at least $`N^{2-o(1)}`$ of these edges. For clarity, first obtain sets $`B_1,B_2`$ on the two sides, retaining this many edges and with $`|B_1+B_2|\le N^{1+o(1)}`$, by the [three-edge path argument](../common-residues/cells.md#6-two-residue-functions-with-one-common-error-set) there with size parameter $`N`$. Each side thus has size $`N^{1+o(1)}`$, and the [sumset inequality](../common-residues/tools.md#2-small-sumsets) with one side as base and the other as added set gives the same upper bound on each self-sum. Take $`B=B_1\cup B_2`$.

Choose a cutoff $`S N^{-o(1)}`$ for calling a grid step rich in $`B`$, with the subpower loss sufficiently large. Steps missing the cutoff together supply at most $`|A|`$ times that cutoff many possible vertices in $`B`$. Even times the maximum degree this loses $`o(1)`$ of the retained edges. In particular $`N^{2/3+o(1)}`$ distinct steps are rich, since each supplies at most $`2S`$ distinct nonzero vertices.

By the [rich-step lemma](dilates.md#1-many-rich-steps), any two rich steps have $`R(a,b)\le N^{2/3+o(1)}`$. This contradicts the imposed pair bound at any surviving edge, and proves (1).
