# An even path with increasing omissions

[Main results and proof index](README.md)

Use the [anchored hypotheses](../tagged-paths/README.md#1-setup). Take a fixed finite set $`I`$ and assign a factorization $`|c|=\prod_{j\in I}c_j`$ into pairwise coprime positive integers on each edge. Write

```math
C_A=\prod_{j\in A}c_j,\qquad d_A=|c|/C_A,\qquad
\rho_A=[C_A]\qquad (A\subseteq I).
```

The exponent brackets denote limiting base-$`N`$ logarithms, fixed throughout a large restriction. We omit the factors in $`A`$ from the data supplied at $`y`$.

## 1. Two families of specified factors

Take $`G_A\mid b`$ of maximal exponent specified by $`x,y,d_A`$, and $`U_A\mid C_A`$ of maximal exponent specified by $`x,z`$. Both are positive. We take the maxima on further large restrictions, successively through the finitely many assignments, as in [the path convention](../prime-threshold/paths.md#2-two-inequalities-from-the-paths). Fix the choices as functions of the indicated data on a further large family. In fact we may take

```math
U_A=\prod_{j\in A} U_{\{j\}}.
```

Each factor of a specified divisor of $`C_A`$ is specified by the same data, by the subpower divisor bound. Conversely the product on the right is specified, proving the equality can be arranged. Write

```math
e_A=\alpha-[G_A],\qquad u_A=[U_A],\qquad
r_A=\rho_A-u_A,\qquad S_A=e_A+r_A.
```

**Lemma 1.** For any fixed $`k\ge1`$ and chain $`A_1\subseteq\cdots\subseteq A_k`$, repetitions permitted, put

```math
L=u_{A_k}+\sum_{i=1}^k S_{A_i}.
```

Then

```math
L\le1\qquad\text{or}\qquad
L\ge\mu-1+u_{A_1}+u_{A_k}. \tag{1}
```

For example if $`A\subseteq B`$ and $`j\ge0`$, this excludes

```math
jS_A+e_B+\rho_B\ \in\ (1,\mu-1).
```

The prefix can stay fixed as the final omission changes.

## 2. Sampling the path

Use a variant of [the stationary path construction](../tagged-paths/walks.md#1-a-coloring-and-a-stationary-path). First color primes independently with colors indexed by $`I`$ and one additional color. Keep an edge only when each prime in $`bc`$ has the following color. A prime in $`c`$ belongs to one block $`c_j`$. Use color $`j`$ if its exponent there exceeds the exponent in $`b`$, and the additional color otherwise. Primes only in $`b`$ require the additional color. Each edge survives with probability $`N^{-o(1)}`$ since all integers are polynomially bounded, hence have $`o(\log N)`$ distinct prime factors. Fix one such coloring preserving a large family. The wrong-color part of each $`c_j`$ and of $`b`$ divides $`(b,c)`$, so all gcds between different blocks or between a block and $`b`$ on **arbitrary** edges are subpower.

Follow a path

```math
z_0,\ y_1,\ z_1,\ y_2,\ldots,y_k,\ z_k
```

with $`x,G`$ common throughout. Here $`G`$ without a subscript is the common speed divisor. At an interior $`z`$ use the vertex $`(x,G,z)`$, and at $`y_i`$ use $`(x,G,y_i,d_{A_i})`$. Thus the two edges meeting at $`y_i`$ have the same tag. Give the first edge probability $`w/W`$ with $`W=N^{2-o(1)}`$ the retained total. At each vertex take a fresh edge according to $`w/D`$, where $`D`$ is the total incident weight at that vertex with its indicated tag if any. Each edge has marginal $`w/W`$ even as vertex types change. Indeed disintegrating that law over any of the given vertex maps preserves it. The reversal uses the same prescription in reverse order, by the product formula with one degree per interior vertex.

With probability $`1-o(1)`$ all degrees on the path satisfy

```math
D\ge N^{-o(1)}/d_{A_i}\text{ at }y_i,\qquad
D\ge N^{-o(1)}\text{ at }z.
```

Sum $`1/d`$ over the possible $`y`$ vertices using the harmonic sum in the tag and the subpower divisor count for $`G\mid x`$. It is at most $`N^{2+o(1)}`$. Use the degree-weighted vertex law and let the tolerance in the exponent go to zero sufficiently slowly. The count at $`z`$ is simpler.

We recall two tests, each applied to an edge about to be sampled under this rule. A list of subpower size of integers $`n>N^\epsilon`$ determined by the history for fixed $`\epsilon>0`$ has probability $`o(1)`$ of containing a divisor of the following quantities.

* At departure from $`z`$, test $`b`$ by the opposite bound. At departure from $`y_i`$, test $`C_{A_i}`$ by the opposite bound with divisor $`d_{A_i}n`$. These use the degrees just established.
* At departure from $`z`$, test $`C_A/U_A`$ for any fixed $`A`$. At departure from $`y_i`$, test $`b/G_{A_i}`$. These use maximality. If the probability did not vanish, choose a most productive history list at each departing vertex. The conditional edge law uses only that vertex. By the marginal edge law a large family remains, with the specified factor times $`n`$ now specified by the corresponding data, allowing every $`G\mid x`$ at subpower cost. This contradicts maximality on further large families.

The tests apply only to transitions with a history. Below they are always used on a later edge than the data tested against it.

## 3. Cancelling parts at consecutive vertices

Use superscripts $`-`$ and $`+`$ at visit $`i`$ for the first and second edges there. Put

```math
H_i^\pm=b_i^\pm/G_{A_i},\qquad
D_i^\pm=\operatorname{sgn}(c_i^\pm) C_{A_i}^\pm.
```

The factor $`G_{A_i}`$ is common by specification. For $`U_A`$ prescribed at $`x,z_j`$ write $`U_A(z_j)`$ whenever there is an incident edge giving these data. Define

```math
\begin{aligned}
  P&=\prod_{i=1}^k H_i^+
    \ \frac{D_1^-}{U_{A_1}(z_0)}
    \prod_{i=2}^k\frac{D_i^-}{U_{A_{i-1}}(z_{i-1})},\\
  Q&=\prod_{i=1}^k H_i^-
    \prod_{i=1}^k\frac{D_i^+}{U_{A_i}(z_i)}.
\end{aligned}
```

All quotients are integral by the nesting. We have

```math
[P]=L-u_{A_1},\qquad [Q]=L-u_{A_k}.
```

Eliminate $`Y_i`$ in the two congruences at $`y_i`$ and cancel the common factors $`G_{A_i},d_{A_i}`$. This gives

```math
H_i^+ D_i^- Z_{i-1}\equiv H_i^- D_i^+ Z_i
```

modulo $`X`$ up to division of the modulus by a subpower divisor. Here $`Z_i=z_i/G`$ and $`X=x/G`$. All coefficients and labels cancelled on this and later steps have subpower gcd with $`X`$. Multiply the congruences, cancel the interior $`Z_i`$ and the factors $`U_{A_i}(z_i)`$ for $`i<k`$, and obtain

```math
P U_{A_1}(z_0) Z_0\equiv Q U_{A_k}(z_k) Z_k
\pmod{X/d},\qquad d\mid X,\quad d=N^{o(1)}.
```

With probability $`1-o(1)`$ we have $`(P,Q)=N^{o(1)}`$. Cross gcds between a $`b`$ and a $`c`$ factor were addressed by the coloring. Later $`H_i^+`$ terms are tested at $`y_i`$ by maximality, and later $`H_i^-`$ terms at $`z_{i-1}`$ by the opposite bound, against all earlier $`b`$ terms. For the $`c`$ terms, the factors of $`Q`$ on later edges are tested by the opposite bound at $`y_i`$. A later factor on the $`P`$ side at step $`i\ge2`$ is, up to sign,

```math
\frac{C_{A_{i-1}}^-}{U_{A_{i-1}}(z_{i-1})}
C_{A_i\setminus A_{i-1}}^-.
```

Test the first factor by maximality at $`z_{i-1}`$. The second is supported on new blocks, handled by the coloring against all earlier factors of $`Q`$. In every test one lists the divisors of the earlier product and lets $`\epsilon`$ tend to zero sufficiently slowly in §2.

## 4. Counting the slope

Fix $`x,G,z_0,z_k`$. This fixes both endpoint $`U`$ factors. By the congruence, for each fixed $`d`$ the cross determinant of two slopes $`P/Q`$ is divisible by $`X`$ up to subpowers. The slopes have absolute size $`N^{u_{A_k}-u_{A_1}+o(1)}`$. Their range has length at most this times $`N^{o(1)}x/M`$. This is immediate if $`[x/M]=0`$. Otherwise all $`y,z`$ labels are fast, and

```math
-\frac{bY}{cZ}=1+O(N^{o(1)}x/M)
```

on each edge by the original equation. Taking the ratio of these estimates at the two edges of each visit and telescoping shows

```math
\frac{P U_{A_1}(z_0)Z_0}{Q U_{A_k}(z_k)Z_k}
  =1+O(N^{o(1)}x/M).
```

Spacing by the determinant and the gcd estimate for $`P,Q`$ now give at most

```math
N^{o(1)}(1+N^{2L-u_{A_1}-u_{A_k}-\mu}) \tag{2}
```

pairs $`P,Q`$ at these labels, including the subpower number of possible $`d`$.

For each $`Q`$ factor it into its indicated factors at subpower cost. At fixed $`x,z_0`$ prescribing $`H_1^-`$ costs probability at most $`N^{-2+o(1)}/|H_1^-|`$ by the opposite bound on $`b`$ and the first edge normalization. For $`i>1`$, prescribing $`H_i^-`$ costs at most $`N^{o(1)}/|H_i^-|`$ conditionally by the same bound and the degree at $`z_{i-1}`$. Each $`D_i^+/U_{A_i}(z_i)`$ costs at most its inverse absolute value times $`N^{o(1)}`$ by the opposite bound at $`y_i`$ with the tag included, using the degree at that vertex. On the final step charge the full $`D_k^+`$ because $`U_{A_k}(z_k)`$ is already known from the fixed terminal label. Thus at these fixed labels and $`Q`$ the path probability is at most

```math
\frac{N^{-2+o(1)}}{|Q| U_{A_k}(z_k)}
  =N^{-2-L+o(1)}.
```

The conditional bounds apply on the retained degree histories and need no conditioning on the future. There are at most $`N^{3+o(1)}`$ settings of the labels and $`G`$. Multiplying by (2) and comparing to the retained probability gives

```math
L\le1+(2L-u_{A_1}-u_{A_k}-\mu)_+,
```

which is (1).
