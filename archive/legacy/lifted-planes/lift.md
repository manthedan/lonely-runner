# Making the congruence automatic in a real span

[Theorem and proof guide](README.md) · [Bounded sums](sums.md) · [Counting planes](planes.md)

Retain the notation and parameters of [the sum argument](sums.md#2-bounded-sums), in particular (4) and (6). We need a lattice that remembers short additive relations among the sections. Its ambient dimension is bounded in terms of $`k`$. We can afford to enlarge by one small power of $`P`$ in every dimension because of the factor $`3k+3`$ in (4).

## 1. Removing short relations

Use

```math
d=3k+3,\qquad M=P^{6\eta},\qquad
\Gamma=L_1\oplus\cdots\oplus L_k\oplus\mathbb Z^3,
  \qquad B=K^k\times[-1,1]^3.
```

Map to the original lattice by

```math
\phi(v_1,\ldots,v_k,j)=\sum_i v_i+\sum_{i=1}^3 j_i u_i.
```

We use the same letter for its real-linear extension. The image of $`\Gamma\cap B`$ contains $`U`$ and has size $`\le27|C|`$. For $`t\ge1`$ the image of $`\Gamma\cap tB`$ has size at most $`27\lceil 2t\rceil^d |C|`$, by grouping chosen lifts modulo $`\lceil 2t\rceil\Gamma`$ and subtracting and dividing within each class.

For $`s\ge M`$ take the real span $`R_s`$ of $`\Gamma\cap sB\cap\ker\phi`$. Choose $`s=O_d(M)`$ with

```math
R_s=R_{(2d+2)s}.
```

This follows by taking consecutive powers of $`2d+2`$ times $`M`$ and using the dimension bound. Let $`\pi`$ be the quotient by $`R_s`$. Write $`\Gamma'=\pi\Gamma,\ D=\pi B`$, and $`\psi`$ for the induced real-linear map with $`\phi=\psi\pi`$. The group $`\Gamma'`$ is a lattice since $`R_s`$ is spanned by lattice vectors.

Each element of $`\Gamma'\cap MD`$ has a lift in $`\Gamma\cap(d+1)sB`$. Indeed, start with any lattice lift. It differs from a real lift in $`MB`$ by an element of $`R_s`$. Subtract integer combinations of a basis of $`R_s`$ from $`\Gamma\cap sB\cap\ker\phi`$ to reduce the coefficients of that element to $`[0,1)`$. Two such bounded lifts with equal image differ in $`R_{(2d+2)s}=R_s`$. Thus $`\psi`$ is injective on $`\Gamma'\cap MD`$ and

```math
|\Gamma'\cap MD|\lesssim M^d n,\qquad
\psi(MD)\subset(4k+3)M K.
\tag{7}
```

We used $`|C|\lesssim n`$ and $`u_i\in(k+1)K`$. In particular every point of $`Y\cap U`$ has a unique lift in $`\Gamma'\cap D`$.

## 2. Dimension

For each retained $`L`$, let $`Z_L`$ be the lifts of $`Y_L\cap U`$ and put $`W_L=\operatorname{span}_{\mathbb R} Z_L`$. By (6) and (2) there are $`\gtrsim P^{-4\eta}S`$ of these points. Their images span three dimensions by the good triple condition, so $`e=\dim W_L\ge3`$.

Choose $`e`$ independent vectors from $`Z_L`$ maximizing absolute determinant within $`W_L`$ in any linear coordinates. Every point of $`Z_L`$ has basis coefficients of absolute value at most one by column replacement. Translate $`Z_L`$ by combinations of this basis with coefficients multiples of three between zero and $`(M-1)/e`$. These $`\gg_d M^e`$ copies are disjoint and lie in $`\Gamma'\cap MD`$. All their images are in $`L`$. By (2), (6) and (7),

```math
M^e P^{-4\eta} S \lesssim M^3 S.
```

Since $`M=P^{6\eta}`$, we have $`e=3`$. Hence $`\psi`$ maps each $`W_L`$ isomorphically onto the original real space.

## 3. The index

We claim

```math
\psi(\Gamma'\cap W_L)\subset L.
\tag{8}
```

Otherwise this lattice maps onto the group $`\Lambda/L`$ of prime order $`p`$. Each class can be represented by a point in $`\Gamma'\cap W_L\cap 3D`$. Take an arbitrary representative and subtract integer combinations of three independent members of $`Z_L`$, reducing the real coefficients into $`[0,1)`$. Translating $`Z_L`$ by those representatives gives $`p`$ disjoint copies in $`\Gamma'\cap 4D`$. Thus

```math
P^{1-4\eta} S\lesssim M^d n=P^{6d\eta+2/3}S,
```

contrary to (4). This proves (8).

Each $`W_L`$ occurs for only $`O_g(1)`$ retained lattices. Indeed three independent members of $`Z_L`$ have images of nonzero determinant bounded as in the [triple count](sums.md#1-triple-counts). By (8) every prime attached to that same span divides this determinant. For any such prime the image of $`\Gamma'\cap W_L`$ modulo the prime has rank exactly two, by (8) for a lattice at that prime and the existence of a captured good triple for it. Hence that lattice is unique.
