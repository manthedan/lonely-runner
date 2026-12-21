# Generating integer relations

[Main results and proof index](README.md)

## 1. All relations from short ones

Keep the [theorem's notation](README.md#1-the-set-of-speeds-and-the-two-scales). Write $`\mathbb Z^U`$ for the integer vectors indexed by $`U`$, with basis vectors $`e_v`$. The integer relation lattice is

```math
\mathcal L_U=\{z\in\mathbb Z^U:\sum_{v\in U}z_v v=0\}.
```

Use the sample $`S`$ and coefficient bound $`H`$ given by the theorem.

**Corollary.** The lattice $`\mathcal L_U`$ is generated over the integers by relations with maximum coefficient magnitude at most $`3H`$, supported on $`S`$ together with at most one extra speed apiece. It suffices to use $`|U|-r+O(r\log N)`$ such relations. The analogous assertion holds for the relations on $`S`$, using only speeds of $`S`$.

In fact put

```math
M=\left\lfloor (1-\alpha)H\sum_{v\in S}v/d\right\rfloor.
```

By the size estimate, $`Md\ge D B`$ for large $`N`$. For every $`0\le j\le M`$ choose $`a(j)\in\mathbb Z^S`$ with coefficients of magnitude at most $`H`$ and $`\sum_v a(j)_v v=jd`$, using $`a(0)=0`$. Take the relations on $`S`$ given by

```math
a(j+1)-a(j)-a(1),\quad 0\le j<M,\qquad
e_v-a(v/d),\quad v\in S.
```

Modulo their integer span, $`a(j)`$ agrees with $`j a(1)`$ by induction and $`e_v`$ agrees with $`(v/d)a(1)`$. Thus every relation on $`S`$ is in this span. Extend by zero to $`\mathbb Z^U`$ and add $`e_v-a(v/d)`$ for $`v\in U\setminus S`$. The same argument generates all of $`\mathcal L_U`$ with the stated supports and coefficients.

To bound the number of relations needed on $`S`$, take $`r-1`$ linearly independent ones from this family. Project away one coordinate, which is injective on the relation space since its defining coefficient there is nonzero. The integer span of the projected rows has index in $`\mathbb Z^{r-1}`$ equal to their absolute determinant, at most $`(3H\sqrt r)^{r-1}`$ by Hadamard's inequality. Whenever another relation is needed, one can add a row of the family which decreases that index by at least a factor of two. This takes $`O(r\log N)`$ additions in all. The remaining $`|U|-r`$ rows suffice to extend to $`U`$.

## 2. Maps preserving relations

Let $`A_0`$ be any abelian group, written additively, and assign $`b_v\in A_0`$ to the speeds in $`U`$. Suppose every relation on $`U`$ with coefficients of magnitude at most $`3H`$ and at most $`r+1`$ nonzero terms satisfies $`\sum_v z_v b_v=0`$. The corollary implies

```math
b_v=(v/d)b_*\qquad(v\in U)
```

for a unique $`b_*\in A_0`$. Indeed take $`b_*=\sum_{v\in S}a(1)_v b_v`$ in Section 1 and use the same induction. This expression also gives uniqueness. On $`S`$ alone we need only relations with support at most $`r`$.
