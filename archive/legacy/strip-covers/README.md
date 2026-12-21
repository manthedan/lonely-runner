# A limit on covers by translates of short progressions

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

We study the integer coefficient records used in [the common dilates argument](../small-dilates/README.md). Even a single set with small additive growth cannot have too many labels in a translate of a short arithmetic progression. The other two sets can be arbitrary. We first prove a version for whole covers which needs no additive assumption.

## 1. Statement

Use $`N\to\infty`$, $`H=N^\alpha`$ for $`0<\alpha<1/2`$, and write $`\lesssim,\gtrsim,\asymp_*`$ allowing uniform factors $`N^{o(1)}`$. Fix $`\mu>1+\alpha`$ and put

```math
R=N^\mu,\qquad
\beta=(\mu-1)/\alpha>1.
```

On three lists $`X,Y,Z`$ of at most $`N`$ positive integers each consider records consisting of labels $`x,y,z`$ in these lists and primitive integer triples $`a,b,c`$ with

```math
ax+by+cz=0,\qquad
|a|,|b|,|c|\asymp_*H.
```

On every record assume the two largest labels are $`\asymp_* R`$ and the three pair gcds of the labels are subpower. Use nonnegative weights of total $`\gtrsim N^2`$ satisfying, at every fixed $`x,y`$,

```math
\sum_{n\mid c} w\lesssim 1/n
  \qquad(n\text{ any positive integer}), \tag{1}
```

and likewise in the other two positions. A restriction of total weight $`\gtrsim N^2`$ is called large.

**Theorem 1.** Fix $`0\le\gamma<1`$ with $`\alpha(2+\gamma)<1`$. Suppose the labels in one role, say $`Z`$, on a large restriction are covered by $`\lesssim H^\gamma`$ translates of one progression $`g[-L,L]`$, where $`g,L`$ are positive integers. Then

```math
g\lesssim H^{1+\gamma},\qquad
L\gtrsim R/H^{1+\gamma}. \tag{2}
```

Here and below progression indices are integers.

**Corollary 2.** Suppose $`|Z-Z|\lesssim N`$. Take $`\gamma`$ as in Theorem 1. For **any** translate of $`g[-L,L]`$ containing $`\gtrsim N/H^\gamma`$ participating labels of $`Z`$, (2) holds. The same conclusion holds for a progression in the difference set, in the sense that one may replace the participating labels by members of $`Z-Z`$ in the count, with no size bound on unused labels.

Indeed the participating labels already number $`\gtrsim N`$ by (1). Write $`A`$ for the intersection with the given progression in either case. The [small sumset bounds](../common-residues/tools.md#2-small-sumsets) give $`|Z+A|\lesssim N`$. By a maximal disjoint family of $`z+A`$, $`z\in Z`$, the set $`Z`$ is covered by $`\lesssim H^\gamma`$ translates of $`A-A\subset g[-2L,2L]`$. Apply Theorem 1.

In particular, if $`\alpha<1/3`$ and $`\mu\ge1+2\alpha`$, a translate of length $`\lesssim N H^\sigma`$ cannot contain $`\gtrsim N/H^\gamma`$ such labels whenever $`0\le\gamma<1,\ \gamma+\sigma<1`$. This applies to any one of the three positions.

## 2. Assigning the three lists to cells

Restrict to the large family in the theorem and discard unused labels for the proof, so all labels are polynomially bounded. Assume also that all coefficient pair gcds are subpower as in [the coefficient preparation](../small-dilates/groups.md#1-preparation). Indeed $`(b,c)\mid x`$ by primitivity, so at fixed $`x,y`$ use (1) on all divisors of $`x`$ larger than $`N^\epsilon`$ for any fixed $`\epsilon>0`$. Apply the permutations and send $`\epsilon`$ slowly to zero. Combine duplicate records.

Write

```math
M=\max(g,R/L).
```

Suppose on a subsequence that $`M\ge H^{1+\gamma+\eta}`$ for a fixed $`\eta>0`$. Assign the labels $`z`$ to progression translates from the hypothesis, with one assignment per label. Partition $`X`$ and $`Y`$ by residue modulo $`g`$ and by real intervals of length $`gL`$ starting from zero. Each list uses $`\lesssim M`$ cells, since the number is at most $`g(1+\max(X\cup Y)/(gL))`$ up to an absolute factor.

For each cell $`U`$ in $`X`$ or $`Y`$ put

```math
T_m(U)=\#\{(i,j)\in U^2:m\mid i-j\}.
```

For $`m`$ up to a common subpower multiple of $`H`$ we have

```math
\sum_m T_m(U)\lesssim H |U|+|U|^2
```

by the divisor bound on each nonzero difference, with the first term allowing the diagonal. For any fixed $`\epsilon>0`$, at most $`\lesssim H N^{-\epsilon}`$ of these moduli can have $`T_m(U)>N^\epsilon (|U|+|U|^2/H)`$.

For the cells $`U,V`$ of $`x,y`$ respectively we may therefore impose

```math
T_{|c|/(a,c)}(U)\lesssim |U|+|U|^2/H,\qquad
T_{|c|/(b,c)}(V)\lesssim |V|+|V|^2/H. \tag{3}
```

Indeed at fixed $`x,y`$ each exceptional modulus allows only subpower many absolute coefficients $`|c|`$, by the coefficient gcd bounds. Each $`|c|`$ costs $`\lesssim 1/H`$ by (1). Take $`\epsilon`$ decreasing sufficiently slowly. This argument costs no factor for the number of cells as the two cells were fixed by $`x,y`$ before any use of $`c,z`$.

At each triple of cells, one from each of the lists, consider the rational linear span of its remaining coefficient triples. The ranks below refer to that span.

## 3. Ranks at most two

Fix actual $`x,y`$ and one cell of $`Z`$ giving this case with their two cells. There is a fixed nonzero integer triple $`(u,v,w)`$ of polynomial height with

```math
ua+vb+wc=0
```

for all normals in these cells. This follows by taking a cross product, using an auxiliary coordinate vector if the rank is one and omitting empty cells. If $`u=0`$, the ratio $`b/c`$ is fixed so the subpower gcd allows only subpower many $`|c|`$. Otherwise

```math
c\mid b(uy-vx).
```

If $`uy-vx\ne0`$, the same bound on $`|c|`$ follows by the divisor bound and $`(b,c)`$ subpower.

If $`uy=vx`$, then $`z=wx/u`$ is fixed too. There is just one primitive coefficient triple up to sign at this fixed triple of labels. Otherwise a cross product of two such independent triples is a nonzero integer multiple of the primitive label triple, and has height $`\lesssim H^2`$. This is impossible by the label gcd bounds and $`\mu>2\alpha`$.

Thus ranks at most two at any fixed $`x,y`$ cost $`\lesssim H^{\gamma-1}`$ by summing (1) over $`|c|`$ and the cells of $`Z`$. They cannot support a large family.

## 4. Rank three

With the three cells fixed take one actual solution $`(x_0,y_0,z_0)`$ there. All coefficient triples in those cells satisfy

```math
a x_0+b y_0+c z_0\equiv0\bmod g,\qquad
|a x_0+b y_0+c z_0|\lesssim g L H.
```

The congruence defines a lattice of determinant $`g/(g,x_0,y_0,z_0)\gtrsim g`$. The strip and the coefficient cube give a symmetric convex body of volume at most

```math
\lesssim H^3 \min(1,gL/R)
```

by slicing in a coordinate of largest label. Hence the number of different coefficient triples here is

```math
\lesssim H^3/M. \tag{4}
```

Indeed take the half-open parallelepiped of three independent triples. Its translates by the triples lie in four times this body and overlap at most the index of the sublattice generated by the three triples, since within each coset they are disjoint. The parallelepiped volume is the same index times the lattice determinant, proving (4).

Put $`Q(U)=(|U|+|U|^2/H)^{1/2}`$. At each coefficient triple the number of records in the cells is

```math
\lesssim Q(U)Q(V)
```

by Cauchy's inequality on $`ax\equiv-by\bmod |c|`$ and (3), since $`z`$ is then fixed. Each record has weight $`\lesssim 1/H`$. Summing over $`X`$ cells gives

```math
\sum_U Q(U)\lesssim \sqrt{NM}+N/\sqrt H,
```

and likewise in $`Y`$. Thus the total weight for rank three is

```math
\lesssim \frac{H^\gamma H^3}{MH}\,(NM+N^2/H)
  =N H^{2+\gamma}+ N^2 H^{1+\gamma}/M.
```

By the assumptions on $`\alpha,\gamma`$ and the hypothesized lower bound on $`M`$, this saves a fixed power on $`N^2`$. Together with §3 it contradicts the total weight. This proves Theorem 1.

## 5. Scope and checks

The estimate gives an obstruction for [common integer dilates](../small-dilates/README.md#1-statement) when many of their steps concentrate in short progressions. It leaves the general question of excluding those dilates open.

Run `python3 -IB check.py`. [The script](check.py) tests the local residue bounds, rank alternatives, lattice count and summation over cells by exact integer arithmetic.
