# From real spans to integral generators

[Main results and proof index](README.md)

Take $`A\ge1`$ fixed and $`N\to\infty`$. Let $`U`$ be a nonempty finite set of positive integers with $`\max U/\gcd U\le N^A`$. Write

```math
\Lambda(U)=\{a\in\mathbb Z^U:\ \sum_v a_v v=0\}.
```

Length always means $`\ell^1`$ length.

**Lemma.** Suppose $`L\ge N`$, and the elements of $`\Lambda(U)`$ of length at most $`L`$ span its real span. Then $`\Lambda(U)`$ is generated as an abelian group by its elements of length at most $`C_A L`$ for a constant depending only on $`A`$.

Divide by the common gcd. Take $`n=\lfloor N^{1/4}\rfloor`$, so $`\max U\le n^{5A}`$ eventually. By [the common sampling lemma](../common-sample/sample.md), there is a subset $`S\subset U`$ of size $`O_A(\log N)`$ such that each signed sum of at most $`n`$ terms from $`U`$ is a signed sum of at most $`C n`$ terms from $`S`$, with $`C`$ fixed in terms of $`A`$. Regard $`\mathbb Z^S`$ as a coordinate subgroup of $`\mathbb Z^U`$.

For each coordinate vector $`e_v`$ choose a representation $`P e_v\in\mathbb Z^S`$ of its speed with this length bound, choosing $`P e_v=e_v`$ on $`S`$. This defines an integral linear map $`P`$ preserving represented sums. The relations $`e_v-P e_v`$ have length at most $`1+C n`$. Subtracting their integer combinations reduces every relation on $`U`$ to one on $`S`$. Moreover the projections by $`P`$ of the relations of length at most $`L`$ span $`\Lambda(S)`$ over the reals, since $`P`$ is the identity on $`S`$.

For each short relation $`a`$ on $`U`$ of length at most $`L`$, split its signed terms into at most $`\lceil L/n\rceil`$ vectors $`y`$, each of length at most $`n`$. For each such $`y`$ choose a simultaneous-sum representation $`\widetilde y`$ on $`S`$ of length at most $`Cn`$. Then

```math
P a=\sum_y(P y-\widetilde y)+\sum_y\widetilde y.
```

Each difference in parentheses is a relation on $`S`$ of length at most $`C n^2+C n\le N^{2/3}`$ for all large $`N`$. The final sum is a relation on $`S`$ of length at most $`2C L`$.

The real span of the relations on $`S`$ of length at most $`N^{2/3}`$ has codimension $`d=O_A(1)`$ in $`\mathbb R^S`$. Indeed take $`d`$ coordinate vectors independent modulo it. The $`(1+\lfloor N^{2/3}/d\rfloor)^d`$ combinations with each coefficient between zero and $`\lfloor N^{2/3}/d\rfloor`$ give distinct sums, since a coincidence would provide a short relation. All sums lie in $`[0,N^{A+2/3}]`$. Since $`d\le |S|=O_A(\log N)`$, the bound on $`d`$ follows.

Take a basis of that short span from its defining relations. By the displayed decomposition we can complete it to a basis of the real span of $`\Lambda(S)`$ with at most $`d`$ of the final sums there. For any $`z\in\Lambda(S)`$, round down its real expansion coefficients in this basis and subtract that integer combination. The remainder is still an integer relation, of length at most

```math
|S|N^{2/3}+2CdL=O_A(L).
```

This remainder and each basis element are themselves admissible generators with the stated constant. Together with the original individual replacements this proves the lemma.
