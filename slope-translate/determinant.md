# An additive determinant

[Main results and proof index](README.md)

## 1. Translation-invariant polynomials

Take fixed $`k`$ and a fixed positive even width $`D`$. Let $`\mathcal V`$ be all polynomials over the rationals of individual degrees at most $`D`$ in $`Y_1,\ldots,Y_k`$ invariant under adding one common scalar to all variables. Order monomials lexicographically by their exponents from the last variable, smallest first.

A basis of homogeneous integral polynomials is indexed by

```math
\mathcal A=\left\{e\in\{0,\ldots,D\}^k:
e_i\le \sum_{j>i}(D-2e_j)\quad(1\le i\le k)\right\}. \tag{1}
```

For each $`e`$ take a product $`P_e`$ of differences $`Y_i-Y_j`$ for $`i<j`$, with $`e_i`$ factors starting at $`i`$ and at most $`D`$ factors touching each slot. Work from the right, using available capacities at larger indices. Their sum is exactly the right side of (1). The first monomial is $`Y^e`$. This proves independence.

For completeness put $`m=kD/2`$ and $`n_s=[z^s]\,(1+\cdots+z^D)^k`$, with $`n_{-1}=0`$. The number of $`e\in\mathcal A`$ with $`|e|=\sum e_i=s`$ equals $`n_s-n_{s-1}`$ at $`0\le s\le m`$, with none at higher degrees. Indeed

```math
(1+\cdots+z^D)^k
  =\sum_{e\in\mathcal A} z^{|e|}(1+\cdots+z^{kD-2|e|}).
```

Induct by adding a slot at the left, using the identity

```math
(1+\cdots+z^b)(1+\cdots+z^D)
  =\sum_{h=0}^{\min(b,D)}z^h(1+\cdots+z^{b+D-2h}),
```

which follows by multiplying by $`1-z`$. The new $`h`$ is the first exponent.

On the full width box the kernel of $`L=\sum_i\partial_i`$ is $`\mathcal V`$. Give monomials an orthogonal inner product with squared norm $`\prod_i\binom{D}{e_i}^{-1}`$. The adjoint of $`L`$ is $`R=\sum_i(DY_i-Y_i^2\partial_i)`$, preserving the width bounds. On degree $`s`$,

```math
LR-RL=(kD-2s)\,\mathrm{Id}.
```

Comparing squared norms shows $`R`$ injective below $`m`$, and $`L`$ injective above $`m`$. Thus $`L`$ has full row rank from degree $`s`$ to $`s-1`$ for $`1\le s\le m`$. This proves the basis claim. In particular

```math
n=\dim\mathcal V=n_m,\qquad
w=\sum_{e\in\mathcal A}|e|
  =m n-\sum_{s<m} n_s. \tag{2}
```

## 2. The column systems

Use any collection of rational columns $`y=(A_i/C_i)_{1\le i\le k}`$ in lowest terms, with

```math
C_i=N^{\alpha+o(1)},\qquad |A_i|\le N^{\alpha+o(1)}.
```

Fix a positive integer modulus $`M_*=N^{x_*+o(1)}`$ where $`x_*>2\alpha`$. All denominators are units modulo $`M_*`$, and the differences between any two slots are constant across columns modulo $`M_*`$. Use uniform exponent errors.

Fix $`\delta>0`$. The procedure below gives a bounded list of systems of translation-invariant integral polynomial equations, of bounded degrees and polynomial coefficient height. The list depends only on the collection and parameters. Each column satisfies one of these systems.

For the current columns use the spaces

```math
\mathcal V_j=\{P\in\mathcal V:\ \partial^aP(y)=0
\text{ at every current column when }|a|<j\}
  \qquad(1\le j\le m).
```

Take bases with integral coefficients of polynomial size using fixed-order minors. Use the defining vanishing conditions for these bases as the system. At a column let $`W_y`$ be the span of the gradients of all its equations, after applying the common invertible diagonal map $`\operatorname{diag}(C_i^{-2})`$. By translation invariance this transformed span annihilates

```math
h=(C_i^2)_{i=1}^k. \tag{3}
```

Remove every column for which $`W_y`$ contains a nonzero integral vector of sup norm at most $`N^\delta`$. Retain the current system for those columns. Repeat until no removals are made, keeping the last system for any remaining **good** columns. There are boundedly many rounds. The spaces $`\mathcal V_j`$ can only grow, and if all are unchanged the transformed spans on the remaining columns are unchanged too.

## 3. The determinant inequality

If good columns remain, use their spaces $`\mathcal V_j`$ and put $`J=\sum_{j=1}^m\dim\mathcal V_j`$. We claim

```math
x_*w \le kDn\alpha+(x_*-2\alpha-\delta)J+o(1). \tag{4}
```

Here and subsequently inequalities with $`o(1)`$ are along the given sequence, taking subsequences if needed. This is the additive version of [the projected gradient estimate](../branches/normals.md#2-good-columns-and-short-vectors).

For each good column choose integer linear perturbations

```math
\widetilde A_i=A_i+a_i t_i,\qquad
\widetilde C_i=C_i+c_i t_i,\qquad
a_i C_i-c_i A_i=M_*,
```

with $`|a_i|,|c_i|\le N^{x_*-\alpha+o(1)}`$ by first taking $`|c_i|\le C_i`$ in its required class. Consider the polynomial column indexed by $`e\in\mathcal A`$ with entries

```math
\left(\prod_i\widetilde C_i^D\right)
P_e(\widetilde A_i/\widetilde C_i).
```

The order-zero vectors and mixed differentials at zero with arbitrary repetitions of coordinate directions, taken over all columns through order $`m`$, span dimension $`n`$. Indeed the annihilator of the vectors of orders below $`j`$ corresponds precisely to $`\mathcal V_j`$, since the substitution has invertible derivative and the prefactor is nonzero there. At $`j=m+1`$ this annihilator is zero.

At order $`j>0`$, replacing input directions by their orthogonal projections to $`W_y`$ changes the vector only by a combination of lower-order vectors. In fact pairing with an annihilator corresponding to $`P\in\mathcal V_j`$ gives the original prefactor times the $`j`$th differential of $`P`$ on the inputs multiplied by $`\operatorname{diag}(M_* C_i^{-2})`$. In each single input this vanishes on $`W_y^\perp`$ by the gradients of the order-$`(j-1)`$ partials in the system.

By [the projected lattice estimate](../nine-rows/tangent.md#2-a-lattice-observation) the integer vectors have projections spanning $`W_y`$ of lengths $`O_k(N^{-\delta})`$, because the dual of the projected lattice is $`W_y\cap\mathbb Z^k`$. Use integer inputs with such projections. The spans through each order are unchanged, so greedily selecting a basis in order of increasing order gives an integral nonzero determinant with total order $`J`$. Its value is unchanged if each input is projected, since the selected lower orders already span all lower-order vectors. The absolute value then has exponent at most the right side of (4). Indeed the $`kD`$ factors in each term have exponent at most $`\alpha`$ before differentiation, and each differentiation replaces one factor by a linear coefficient paired with the input at cost at most $`x_*-\alpha-\delta`$.

For divisibility use the integral inputs. Pick integers $`r_i`$ such that in each original column $`A_i/C_i\equiv r_i+z\bmod M_*`$ with $`z`$ depending on the column. Replace every $`P_e(Y)`$ by $`P_e(Y-r)`$, a determinant-one row operation by translation invariance and the degree filtration of §1. For this entry subtract also the common scalar $`z`$, which does not change it. Each linear polynomial $`\widetilde A_i-(r_i+z)\widetilde C_i`$ has both coefficients divisible by $`M_*`$, by the defining identity for $`a_i,c_i`$ and the invertibility of $`C_i`$. Since $`P_e`$ is homogeneous of degree $`|e|`$, every integral differential in that row is divisible by $`M_*^{|e|}`$. Thus the determinant is a multiple of $`M_*^w`$, proving (4).
