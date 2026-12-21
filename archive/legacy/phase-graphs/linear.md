# Extending from a dense set to a rational map

[Positive restriction](limits.md) · [Intrinsic subspaces](invariance.md)

## 1. A bounded number of differences

Use the boxes $`D,J,L`$ from [Lemma 1](grids.md#2-a-dense-set) and the restricted probability $`Q`$, with its homogeneous partial map $`\phi`$ and (10) from [the weak limit argument](limits.md#4-many-rows-on-the-restriction).

Put $`D'=JD\subseteq[-L,L]^r\cap\mathbb Z^r`$. On integer vectors write $`\psi(a)=\phi(J^{-1}a)`$ wherever defined. Any sum of at most $`2r+4`$ terms from $`D'`$ taken with either sign has a defined value of $`\psi`$, given by the corresponding signed sum of their values. Indeed by (10) each joint character is within $`o(1)`$ of a unit constant in $`L^2(Q)`$, uniformly on this set. The product is still within $`o(1)`$ of such a constant by the triangle inequality. Its coefficient is therefore nonzero and its second coordinate is fixed by the graph. More generally, if $`\widehat Q(w,v)\ne0`$ at a **fixed** pair, adding any of these bounded sums to that pair preserves a nonzero coefficient once $`L`$ is large enough.

Fix

```math
\epsilon=1/(100+10r).
```

For any integer vector $`a`$ of maximum norm at most $`L^{1-\epsilon}`$ use the $`r+1`$ vectors

```math
a,\ a_1 e_1,\ldots,a_r e_r \tag{11}
```

where $`e_i`$ are the coordinate vectors. Some common positive multiple $`n`$ takes all these vectors into $`D'-D'`$.
Indeed translate the product set $`(D')^{r+1}`$ by $`j`$ times the tuple in (11) for $`0\le j\le L^\epsilon`$ integral. These translates cannot be disjoint by (3), since they lie in the integer box of radius $`2L`$ in dimension $`r(r+1)`$. Use the difference of two indices giving an intersection.

Applying this first to $`a=e_i`$ for each $`i`$ defines every $`\psi(e_i)`$ by rational homogeneity. Now apply the bounded sum rule to $`n a=\sum_i n a_i e_i`$ and divide by $`n`$. This gives

```math
\psi(a)=M a,\quad M e_i=\psi(e_i),
  \qquad |a|_\infty\le L^{1-\epsilon} \tag{12}
```

for the rational linear map $`M:\mathbb Q^r\to B`$ specified by its columns. It may depend on the box.

## 2. A useful prime

There is a prime $`q\in[P,2P]`$, $`P=L^{2\epsilon}`$, for which the differences

```math
d\in D'-D',\qquad |d|_\infty\le L^{1-\epsilon} \tag{13}
```

cover every residue in $`(\mathbb Z/q\mathbb Z)^r`$.

Indeed take a subbox of side $`H=\lfloor L^{1-\epsilon}\rfloor`$ containing a subset $`F`$ of $`D'`$ of size $`\ge H^{r-o(1)}`$, by averaging, using integer half-open boxes. For primes in the indicated range take all nonzero frequencies $`\xi=b/q\bmod\mathbb Z^r`$. Any two different frequencies have distance at least $`1/(4P^2)`$ on some coordinate circle.

For normalized counting measure on the integer subbox, the Gram matrix of these exponentials has diagonal one and other entries of modulus $`O(P^2/H)`$ by summing a geometric series. Its norm is at most $`1+O_r(P^{r+3}/H)\le2`$ for large $`L`$ by the row sums. Hence

```math
\sum_\xi\left|\sum_{a\in F} e^{2\pi i \xi\cdot a}
\right|^2\le2 H^r |F|.
```

A prime at which at most half of the residues occur in $`F`$ contributes at least $`|F|^2`$, by finite Parseval and Cauchy after removing the constant coefficient. There are at most $`L^{o(1)}`$ such primes. The prime number theorem gives one outside this set. More than half the residues occur there, which gives (13) by subtraction.

## 3. Fixed rows

Fix $`(w,v)`$ with $`\widehat Q(w,v)\ne0`$. Let $`b`$ be a positive integer clearing $`w`$ in $`\Gamma^*`$. By (3),

```math
a=b Jw\in\mathbb Z^r,\qquad |a|_\infty\ll_w L
```

after taking $`b`$ to be the least such integer. We require (12) at this larger vector.

With $`q`$ from §2 apply (13) to choose $`d`$ with $`a+b d\equiv0\bmod q`$, since $`q>b`$ for sufficiently large boxes. The vector

```math
a'=(a+b d)/q
```

is integral with maximum norm at most $`L^{1-\epsilon}`$ for large $`L`$.
On the other hand $`d`$ is a single difference, so adding the corresponding joint row to $`(w,v)`$ preserves a nonzero coefficient as in §1. By homogeneity and (12),

```math
v+M d=\phi(w+J^{-1}d)=\psi((q/b)a')=(q/b)M a'.
```

Here the notation $`\psi`$ extends to rational arguments on its domain. Consequently $`v=M J w`$ exactly.

Thus any fixed finite family from the Fourier support is contained in a single rational linear graph, by taking a sufficiently large box. Taking a basis of the rational span from that support shows that the whole support is contained in one graph. We have proved the following.

**Lemma 2.** For almost every datum of the interaction there is a nonzero restriction of $`\rho`$ whose Fourier support lies in a rational subspace of $`A\oplus B`$ of dimension at most $`r=\dim A`$.

Indeed the graph is proper since $`B\ne0`$. The auxiliary restriction and the maps need no measurable selection in this lemma.
