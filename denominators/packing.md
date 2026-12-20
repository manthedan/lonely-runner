# Projected Fourier sums over many denominators

[Main results and proof index](README.md)

Use $`H=N^\alpha`$, $`0<\alpha<1/2`$, $`n=1/\alpha`$. As in [simultaneous peaks](../peak-cubics/README.md#1-statement), factors $`N^{o(1)}`$ are allowed in $`\lesssim,\gtrsim,\asymp_*`$. All integer parameters below have polynomial size in $`N`$. Lists $`U`$ have at most $`N`$ and at least $`N^{1-o(1)}`$ distinct integer labels and $`|U-U|\lesssim N`$, and

```math
F_U(t)=\frac1N\sum_{x\in U} e(xt).
```

## 1. A Fourier estimate on arbitrary subsets

Suppose $`\emptyset\ne A\subset U`$ lies in one translate of $`G[0,T]`$, with $`G`$ a positive integer and $`T\ge1`$. Take a positive integer $`d`$ and a nonempty subset $`\mathcal B`$ of residues modulo $`d`$. Suppose for each $`r\in\mathcal B`$ there is an angle $`z_r`$ with

```math
|F_U(z_r)|\gtrsim1,\qquad
\|G z_r-r/d\|\lesssim 1/T.
```

Then there is a subset of $`A`$ in one residue class modulo $`Gd`$ of size

```math
\gtrsim |A|\,|\mathcal B|/d. \tag{1}
```

To prove this, take a uniform shift $`h\in U-A`$ and put $`w_h(x)=1_U(x+h)`$. For every $`z`$,

```math
F_U(z)=\frac{|U-A|}N\,
\mathbb E_h\left[e(hz)\frac1{|A|}
  \sum_{x\in A}w_h(x)e(xz)\right].
```

Indeed each member of $`U`$ is counted exactly $`|A|`$ times. Since $`|U-A|\le |U-U|\lesssim N`$, for every $`r\in\mathcal B`$ the expected absolute value of the normalized sum at $`z_r`$ is $`\gtrsim1`$. Its expected square in absolute value is also $`\gtrsim1`$.

Write $`x=x_*+G j`$ on $`A`$, with $`j\in[0,T]`$. For fixed $`h`$ put

```math
P_r(y)=\sum_{x\in A} w_h(x)e(j(r/d+y)).
```

Up to a unit factor the unnormalized sum at $`z_r`$ equals $`P_r(y_r)`$ with $`|y_r|\le C/T`$ for a common $`C=N^{o(1)}\ge1`$. Let $`M`$ be the largest number of members of $`A`$ in one class modulo $`Gd`$. For every $`y`$, orthogonality modulo $`d`$ yields

```math
\sum_{r\bmod d}|P_r(y)|^2\le dM |A|,\qquad
\sum_{r\bmod d}|P_r'(y)|^2\le (2\pi T)^2 dM |A|.
```

Indeed equality of two $`j`$ modulo $`d`$ corresponds to equality of the labels modulo $`Gd`$. Comparing each square to its value at zero, integrating its derivative on $`[-C/T,C/T]`$ and applying Cauchy over all residues at each point gives

```math
\sum_{r\in\mathcal B}|P_r(y_r)|^2
  \ll (1+C)dM |A|.
```

Averaging proves (1). The transfer uses only small growth of $`U`$, so (1) can be repeated on the subset obtained in the preceding step.

## 2. Choosing a common divisor

Take $`H^{s+o(1)}`$ distinct denominators $`q`$ of the same limiting size exponent to base $`H`$. Passing to a subsequence and a family of size $`\asymp_* H^s`$, we can write

```math
q=G d,\qquad d\asymp_* Q=H^\theta,\quad s\le\theta,
```

where $`G`$ is common and almost all ordered pairs $`d,d'`$ satisfy $`(d,d')\lesssim1`$. This pair property persists on every subfamily of size $`\asymp_* H^s`$.

Here are details of the extraction. Take the supremum of possible limiting exponents of a common divisor on a subsequence with a family of size $`\asymp_* H^s`$. Realize it by a diagonal choice, taking indices strictly increasing and letting all exponent errors tend to zero. For every fixed $`\epsilon>0`$ the number of retained $`d`$ divisible by any one $`r\ge H^\epsilon`$ is at most $`H^{s-c(\epsilon)}`$ for some $`c(\epsilon)>0`$ and all large indices. Otherwise a further subsequence and the divisors $`G r`$ give a larger limiting exponent. Hence at any fixed $`d`$ the number of $`d'`$ sharing a factor of size at least $`H^\epsilon`$ is at most $`H^{s-c(\epsilon)+o(1)}`$ by the divisor bound. This proves the pair assertion, letting $`\epsilon\to0`$ sufficiently slowly after any further restriction. In particular for each fixed $`j`$, almost all ordered $`j`$-tuples in such a subfamily have pair gcds subpower.

## 3. Many differences and the length scale

For each of several positions $`i`$, assume a list $`U_i`$ has positive difference set $`V_i`$ satisfying at every retained denominator

```math
\#(V_i\cap q[1,C L])\gtrsim N H^{-\gamma_i},
  \qquad L=N H^\ell,\qquad C=N^{o(1)}\ge1. \tag{2}
```

Summing over $`q`$ and using the divisor bound gives $`s\le\gamma_i`$. Every $`U_i`$ is covered by $`\lesssim H^{\gamma_i}`$ translates of $`q[0,O(CL)]`$ at each fixed $`q`$. Furthermore there is a cover by

```math
M_i\lesssim H^{\gamma_i-s}\ \text{translates of}\
G[0,T],\qquad T\asymp_* Q L. \tag{3}
```

Indeed the union of the differences in (2) contains $`\gtrsim N H^{s-\gamma_i}`$ elements of $`G[1,T/2]`$ for a suitable common choice of $`T`$, by the divisor bound. Take a maximal disjoint family of translates of these elements by $`U_i`$. The union lies in $`U_i+U_i-U_i`$, of size $`\lesssim N`$ by Plünnecke. The bound on the family and maximality give (3), shifting the intervals as necessary. The fixed-$`q`$ assertion follows in the same way from one denominator.

When $`\gamma_i<n/j`$ and $`j\ge2`$ is fixed we also have

```math
(j-1)\theta\le\ell+j\gamma_i. \tag{4}
```

Choose $`j`$ denominators with the pair property of §2. Their least common multiple is $`\gtrsim G Q^j`$. Intersecting their fixed-$`q`$ covers gives $`\lesssim H^{j\gamma_i}`$ cells, each in one residue class modulo this least common multiple and of diameter $`\lesssim G Q L`$. Thus

```math
N\lesssim H^{j\gamma_i}(1+L/Q^{j-1}).
```

The first term is negligible under the stated condition, proving (4).

## 4. Iterating the estimate

At each $`q=Gd`$ of §2 suppose there is a nonempty set $`\mathcal B_i(d)`$ of residues modulo $`d`$, with

```math
\begin{gathered}
|\mathcal B_i(d)|\asymp_* H^{u_i},\\
r\in\mathcal B_i(d)\quad\Longrightarrow\quad
\text{some }z_r\text{ has }
|F_{U_i}(z_r)|\gtrsim1,\qquad
\|Gz_r-r/d\|\lesssim1/(Q L).
\end{gathered} \tag{5}
```

Here the angles may vary freely with the denominator, position and residue. For every fixed positive integer $`j`$ with $`j\theta\le n+\ell+\theta`$,

```math
j u_i\le\theta+\ell+\gamma_i-s. \tag{6}
```

Indeed by (3) begin with a subset of $`U_i`$ of size $`\gtrsim N H^{s-\gamma_i}`$ in one translate of $`G[0,T]`$. Choose $`j`$ residual denominators with pair gcds subpower. Apply (1) successively at these denominators, always taking a subset of the current list. The starting interval remains valid at every step. The final subset has size at least

```math
\gtrsim N H^{s-\gamma_i+j(u_i-\theta)}.
```

It lies in one residue modulo $`G`$ times the least common multiple of the $`j`$ residual denominators, so has size at most

```math
\lesssim 1+ QL/Q^j\lesssim QL/Q^j.
```

This proves (6).
