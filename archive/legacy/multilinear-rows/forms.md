# An integer form on many rows

[The theorem](README.md) · [Choosing the rows](rows.md)

We extend [the diagonal vanishing argument](../clique-rows/jets.md) to a common hyperplane. To treat equal primes it matters which integer vectors one lifts from the residue field.

## 1. The size of the coordinates

Take $`r\ge h+1`$ rows as in [Lemma 3](rows.md#1-the-selection), with $`r`$ to be fixed below. Use the common space $`W`$ from [§3 there](rows.md#3-a-common-space). In orthonormal coordinates of $`W`$ let $`B_0,B_i`$ be the column matrices of the independent vectors chosen in [the preparation](graph.md#2-scales-before-choosing-the-rows), in $`\Lambda_W`$ and the trace $`L_i\cap W`$ respectively. Their indices $`d_0,d_i`$ in these respective lattices are bounded in terms of dimension.

Use the maps

```math
\Phi=d_0 B_0^{-1},\qquad
M_i=\Phi B_i,\qquad
U_i=d_i B_i^{-1} y_i.
```

The map $`\Phi`$ takes the ambient lattice in $`W`$ into $`\mathbb Z^h`$ with bounded index $`d_0^{h-1}`$. Thus $`M_i`$ is integral. The coordinates $`U_i`$ are integral at every chosen label of row $`i`$. The matrices with columns divided by their respective lengths have entries bounded by one and absolute determinant bounded below, by the product of lengths estimate. Hence the rows of the inverse matrices $`B_i^{-1}`$ have norms bounded by a constant times the respective reciprocal lengths. The same holds at $`B_0`$.


In particular $`M_i`$ has entries of absolute value at most $`P^3`$ for large $`P`$, by the ambient determinant lower bound and bounded lengths. By (4) we have $`0\le\omega=1-\epsilon<1`$ and

```math
|U_{ij}|\lesssim P^{\sigma_j},
  \qquad \sum_{j=1}^h \sigma_j\le\omega \tag{7}
```

with the same exponents across the chosen rows.

## 2. Vanishing in characteristic zero

Take $`\omega/h<\gamma<1/h`$ and $`m=\lceil\gamma r\rceil`$. For all sufficiently large fixed multiples $`r`$ of $`h`$ we can find a nonzero integer multilinear form

```math
F(U_1,\ldots,U_r)=\sum_c b_c\prod_{i=1}^r U_{i,c(i)},
  \qquad |b_c|\le P, \tag{8}
```

where $`c`$ takes each value from $`1`$ to $`h`$ exactly $`r/h`$ times, such that

```math
F(V_1,\ldots,V_r)=0
  \quad\text{if any }r-m+1\text{ of the }M_i V_i
\text{ lie in a common linear hyperplane}. \tag{9}
```


Use independent vector variables $`X_1,\ldots,X_h`$. For each map $`s:\{1,\ldots,r\}\to\{1,\ldots,h\}`$ with fewer than $`m`$ uses of $`h`$, impose

```math
F\big((\operatorname{adj}M_i) X_{s(i)}:1\le i\le r\big)=0
```

coefficient by coefficient. Since $`\operatorname{adj}M_i`$ is a nonzero multiple of $`M_i^{-1}`$, these identities imply (9). Choose $`X_1,\ldots,X_{h-1}`$ to span the given hyperplane and complete them to a basis. Expand each $`M_i V_i`$ in this basis and use multilinearity.

The number $`H`$ of unknowns is the balanced multinomial coefficient, at least $`h^r/(r+1)^h`$ since it is maximal. The number of homogeneous linear equations is at most

```math
L=(r+1)^{h^2}\sum_{j<m}\binom rj(h-1)^{r-j}.
```

The prefactor counts possible exponent lists. The sum divided by $`h^r`$ is an exponentially small binomial tail by $`\gamma<1/h`$ (zero for $`h=1`$). Take $`r`$ large enough that

```math
H>(3hr+2)L,\qquad 1+r\omega/h<m. \tag{10}
```

The matrix entries in the system have magnitude $`O_{h,r}(P^{3hr})`$. Evaluating on $`\{0,\ldots,\lfloor P\rfloor\}^H`$ gives at most $`P^{(3hr+2)L}`$ integer outputs for large $`P`$. Subtract two distinct inputs with the same output to get (8)–(9).


## 3. Lifting the modular hyperplane

Fix any record at column $`T`$, of prime index $`p=p_T`$. Since the index of $`\Phi\Lambda_W`$ is bounded, $`\Phi`$ induces an isomorphism modulo $`p`$ for large $`P`$. For some integer row $`a`$ nonzero modulo $`p`$, membership in $`T`$ on $`\Lambda_W`$ is equivalent to $`a\Phi y\equiv0\bmod p`$. Hence

```math
a M_i U_i=d_i a\Phi y_i\equiv0\pmod p.
```

Each $`a M_i`$ is nonzero modulo $`p`$. Otherwise all the columns of $`B_i`$ belong to $`T`$, hence so does the full trace $`L_i\cap W`$, since $`p`$ is coprime to its bounded basis index $`d_i`$. This is excluded by [the common space argument](rows.md#3-a-common-space), even if $`p=p_{L_i}`$.

Thus the gcd of the entries of $`a M_i`$ divides $`a M_i U_i/p`$. Choose an integer column $`Z_i`$ with $`a M_i Z_i=a M_i U_i/p`$. We now have

```math
U_i=V_i+p Z_i,\qquad a M_i V_i=0
```

over the integers. In the multilinear expansion of (8) every term with fewer than $`m`$ uses of $`p Z_i`$ vanishes by (9). Consequently $`p^m\mid F(U_1,\ldots,U_r)`$. But (7)–(8) give

```math
|F(U_1,\ldots,U_r)|\lesssim P^{1+r\omega/h},
```

so the value is zero by (10). Since each row change to $`U_i`$ is invertible over the reals, this yields a nonzero multilinear form vanishing on every selected record, contradicting Lemma 3. This proves [Theorem 1](README.md#1-result).
