# A congruence on two coefficients

[Main results and proof index](README.md)

The [divisibility theorem](entropy.md) applies to abstract laws on triples. We can shorten the grid for scores coming from actual hits. On any triple carrying excess above the product estimate, either the triple height is small or there is a short relation among the three speeds. After some large divisors are fixed, a two-dimensional lattice controls the number of possible coefficients of the relation.

## 1. The stronger reduction

Use $`2.70<b<2.702`$ as in [the main theorem](README.md#1-statement). Take the lists, scores and two measures $`\mu,\pi`$ of [the sparse estimate](sparse.md#1-a-triple-estimate), without imposing its grid hypothesis. We use at least one sparse role and all the other score assumptions, including the fixed cap on completions. Assume the private rectangle estimate

```math
\mu(A)\le\pi(A)+o(1)
  \quad\text{on every private rectangle }A \tag{1}
```

of [the score reduction](entropy.md#6-from-score-estimates-to-a-law-on-triples), with $`M_N`$ as there.

**Proposition.** If for some fixed $`B>b+1`$ and some role $`j`$ one has

```math
\sup_g |V_j\cap g[1,N^B]|=o(N), \tag{2}
```

then the total mass of $`\mu`$ is at most the total mass of $`\pi`$ plus $`o(1)`$.

The private estimate used here is proved by projection in [the sparse estimate](sparse.md#1-a-triple-estimate). Its proof uses none of the present reduction. The role $`j`$ in (2) need not be the sparse role.

## 2. Which triples need to be counted

Use

```math
D=\frac{\max(X_1,X_2,X_3)}{\gcd(X_1,X_2,X_3)}
```

for the height of a label triple. Choose a shortest nonzero integral relation on each triple in the maximum norm, with any fixed tie rule. Let $`h_*`$ be its height. Reserve the following triples.

* $`D\le N^2`$.
* $`N^2<D\le N^b`$, with $`h_*\le N\log N`$ and all three coefficients of the chosen relation nonzero.

We claim that the score on the **unreserved** triples within any rectangle $`A`$ satisfies

```math
\mu_{\mathrm{unreserved}}(A)\le\pi(A)+o(1). \tag{3}
```

Indeed restrict the lists to the rectangle and set the score to zero on the reserved triples. The score conditions persist. Make the [two preliminary deletions](widths.md#2-deletions-at-the-product-baseline) with exponent tending to zero sufficiently slowly. They use no height assumption and charge the product on the deleted families. Now $`D/H=N^{o(1)}`$ for each pair height $`H`$ on the remaining triples, by the argument in [widths §3](widths.md#3-the-other-triples). Since $`D>N^2`$ on positive scores, any remaining relation of height at most $`N\log N`$ has three nonzero coefficients.

Fix the Fourier tolerance of that argument. For $`h_*`$ larger than the corresponding fixed multiple of $`N`$, use its positive Fourier majorant, charging the individual product plus the tolerance error. Every other remaining positive triple has $`D>N^b`$, by the definition of the reserve, so the slice and central estimates of the same argument apply on that family. In detail the noncentral levels cost the product on this last family plus $`o(1)`$, and the central part costs $`o(1)`$ by the high-triple argument there. These estimates use the height bounds on the contributing triples only. The charges are on disjoint families. Sending the tolerance to zero proves (3), uniformly by taking any sequence of rectangles.

On any triple of the second reserved kind the score satisfies

```math
\mu(X_1,X_2,X_3)\ll_R\frac{(1+\log N)^2}{N^2h_*}.
\tag{4}
```

Here $`R/N`$ bounds the original hit radii in phase. To see this, divide the three speeds by their common gcd and use uniform time for the resulting primitive vector $`v`$ with $`\|v\|_\infty=D`$. We may ignore all marks and use the full hits. With $`a`$ the chosen primitive relation, the numerators $`n`$ have

```math
|a\cdot n|\le3Rh_*/N,\qquad
\|v\times n\|_\infty\le2RD/N.
```

At fixed integral $`a\cdot n`$ the cross products lie in a translate of $`\mathbb Za`$. Indeed their differences are integral and parallel to the primitive vector $`a`$. Each cross product specifies $`n`$ up to addition of multiples of $`v`$, by primitivity of $`v`$, and gives time measure at most $`2R/(ND)`$ by the largest speed. Consequently the raw measure is

```math
\ll_R (1+h_*/N)(1+D/(Nh_*))/(ND).
```

This gives (4) since $`D>N^2`$ and $`h_*\le N\log N`$.

If the total score exceeds the product by a fixed positive amount along a subsequence, apply [the rectangle removal argument](entropy.md#6-from-score-estimates-to-a-law-on-triples) with the reserve as the low measure and its complement as the high measure. The proof there uses only (1), (3), the pair projection bounds and the triple height bound on the low measure. We obtain a probability law $`\Pr`$ supported on reserved triples, satisfying (1) and (2) of [the entropy theorem](entropy.md#1-hypotheses). In particular $`D\le N^b`$, every marginal atom is $`O(1/N)`$, and (4) holds for the new probability atoms as well, with an extra constant since the mass used for normalization is bounded below.

## 3. A large modulus forces a long residual factor

Fix distinct roles $`i,j,k`$. For any integer $`P_*\le N^{C_*}`$, with $`C_*`$ fixed, write

```math
U_l=\gcd(X_l,P_*),\qquad n_l=X_l/U_l,\qquad
q=U_j/\gcd(U_i,U_j).
```

For every fixed $`0<\delta<1`$ the law just obtained satisfies, uniformly in $`P_*`$,

```math
\Pr(q>N^{1+\delta},\ n_i\le N^{2+\delta/2})=o(1).
\tag{5}
```

The $`U_l`$ have just $`N^{o(1)}`$ choices by the divisor bound. On the first reserved family, $`D\le N^2`$. Fix $`X_i`$ and $`U_j`$, so $`q`$ is fixed. Then $`X_j/\gcd(X_i,X_j)`$ is a multiple of $`q`$ since $`\gcd(U_j,X_i)=\gcd(U_j,U_i)`$. It is at most $`D\le N^2`$. The gcd has at most $`\tau(X_i)=N^{o(1)}`$ choices. Thus if $`q>N^{1+\delta}`$ there are only $`N^{1-\delta+o(1)}`$ possibilities for $`X_j`$ at fixed $`X_i`$, including all choices of $`U_j`$. This is negligible by the $`O(N^{-2})`$ **pair** atom bound.

On the second reserved family, fix $`U_i,U_j`$ and a dyadic range $`L\le h_*<2L`$. For a pair $`X_i,X_k`$ consider the lattice

```math
\Lambda=\{(s,t)\in\mathbb Z^2:
sX_i+tX_k\equiv0\pmod{U_j}\}.
```

Its index is $`U_j/\gcd(U_j,X_i,X_k)\ge q`$, because $`\gcd(U_j,X_i)=\gcd(U_j,U_i)`$. The two corresponding coefficients $`(a_i,a_k)`$ belong to the square $`[-2L,2L]^2`$ in this lattice. For each such choice, $`a_j X_j`$ is determined and nonzero on the triples in question. Thus there are at most $`N^{o(1)}`$ completions by the divisor bound.

If the lattice points in the square span two dimensions, they number $`O(L^2/q)`$. Triangulate their convex hull using all the points as vertices. Each triangle has area at least $`q/2`$ and the number of triangles is at least the number of points minus two. Two-dimensional span also gives $`q\ll L^2`$ by taking a determinant. By (4), the total atom mass for this case is

```math
\ll N^{2+o(1)}\frac{L^2}{q}\frac1{N^2 L}
  =o(1)
```

when $`q>N^{1+\delta}`$.

In the one-dimensional case a generator $`(s,t)`$ of the lattice on that line has both entries nonzero, since actual coefficient pairs have that property. If $`\max(|s|,|t|)>N^{\delta/10}`$ there are only $`O(LN^{-\delta/10})`$ possible coefficient pairs, again sufficient by (4). Otherwise fix this generator and $`X_k`$. We have

```math
sU_i n_i\equiv-tX_k\pmod{U_j}.
```

This confines $`n_i`$ to at most one residue class modulo

```math
U_j/\gcd(U_j,sU_i)\ \ge\ q/|s|>N^{1+9\delta/10}.
```

Up to $`N^{2+\delta/2}`$ there are $`O(1+N^{1-2\delta/5})`$ such values. Summing over $`O(N^{\delta/5})`$ small generators and $`O(N)`$ labels $`X_k`$ gives $`o(N^2)`$ admissible pairs with a fixed power saving. Each has $`O(L)`$ possible coefficient pairs and $`N^{o(1)}`$ completions per coefficient pair. This gives $`o(1)`$ mass by (4). Zero-dimensional span admits no coefficients. All these power savings absorb the divisor losses and dyadic ranges, proving (5).

## 4. One extra bit in the entropy argument

Take $`j`$ as in (2), and fix $`i\ne j`$. Apply [the entropy argument](entropy.md#4-comparing-logarithmic-weights) through its estimates (6) and (8), with a single additional split. In its notation choose the small parameters $`h,\kappa`$ and define $`P`$ from the frequent prime powers. For a fixed $`0<\delta<1`$ mark the bit

```math
\frac{\gcd(X_j,P)}{\gcd(X_i,X_j,P)}>N^{1+\delta}. \tag{6}
```

In [the approximation argument](entropy.md#3-making-the-divisibility-tests-accurate-in-pairs), refine the coarse product partition by this bit **before** running the entropy splits. It is enough to use $`L(2m,h,K)`$ in place of $`L(m,h,K)`$ there. The entropy estimate allows any starting partition and the approximation estimate holds on arbitrary refinements up to that size. Thus every retained cell knows (6). Call the cells where it holds high and the others low.

Use $`g_R`$ of [the entropy construction](entropy.md#2-a-partition-enforcing-most-of-the-highly-frequent-powers) on each retained cell $`R`$, and keep the notation $`L_i,F_i,C_{ij}`$ of [its grid calculation](entropy.md#5-the-grid). In particular $`C_{ij}`$ counts shared prime powers above $`g_R`$, including rare powers. For any union $`A`$ of retained cells write $`\mathbb E_A Z=\mathbb E[1_A Z]`$, without normalization. For any prescribed $`\zeta>0`$ the parameters can be chosen to have

```math
\mathbb E_A F_l\ \ge\ 2\mathbb E_A C_{ij}-\zeta
  \qquad(l=i,j). \tag{7}
```

Indeed the proof of (8) of the entropy argument works on any such subcollection. It bounds the total contribution of the exceptional cells and powers and uses the local bit inequality elsewhere. The same rare-power error (6) there applies by nonnegativity. Choose $`\kappa`$ sufficiently small, then the accuracy of the approximation argument. On every retained cell we also have

```math
L_l\le b+C_{ij},\qquad l=i,j, \tag{8}
```

since $`X_l/\gcd(X_i,X_j)\le D\le N^b`$.

On the low union $`A_0`$ we have $`F_j-C_{ij}\le1+\delta`$ pointwise. Indeed a prime power counted by $`F_j`$ and not by $`C_{ij}`$ divides $`X_j`$ and $`P`$ but not $`X_i`$. Its logarithmic weight is counted by the ratio in (6). Therefore by (7)

```math
\mathbb E_{A_0} C_{ij}
  \le (1+\delta)\Pr(A_0)+\zeta. \tag{9}
```

On any high cell use $`P_*=\operatorname{lcm}(P,g_R)`$ in §3. This is polynomially bounded for the fixed parameters. The ratio $`q`$ there is at least the ratio in (6), since at each prime the positive part of the difference of the two valuations truncated at the same level is nondecreasing in the level. Also

```math
\log_N n_i=L_i-F_i.
```

Consequently $`L_i-F_i>2+\delta/2`$ except on a negligible set in the high union $`A_1`$, by (5) applied separately with the bounded number of cell choices. Combining (7) and (8) gives

```math
\mathbb E_{A_1} C_{ij}
  \le (b-2-\delta/2)\Pr(A_1)+\zeta+o(1). \tag{10}
```

Since $`b<3`$, (8)–(10) show, with $`A=A_0\cup A_1`$ and $`\Pr(A)\ge3/4`$,

```math
\mathbb E_A L_j\le(b+1+\delta)\Pr(A)+2\zeta+o(1).
```

On each retained cell $`g_R`$ divides $`X_j`$ with conditional probability at least $`1-h`$. The marginal atom bound and (2) exclude $`X_j/g_R\le N^B`$ on these divisibility events up to probability $`o(1)`$ in total. Thus

```math
\mathbb E_A L_j\ge (1-h) B\Pr(A)-o(1).
```

Choose $`\delta,h`$ small enough that $`(1-h)B>b+1+\delta`$, then $`\zeta`$ sufficiently small and the remaining parameters as in (7). This is a contradiction and proves the proposition.

## 5. Finite checks

Run [the congruence checks](check_volume.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_volume.py
```

The script counts 2,593 determinant vectors on 235 primitive speed triples, checking the level spacings and the overlap bound in §2 by integer lengths. It checks 69,120 divisor enlargements for the divisibility used in §§3–4. For 14,700 coefficient lattices it enumerates the points in the square. There are 6,184 cases of span zero, 6,452 of span one and 2,064 of span two, with 4,188 non-axis progressions in the one-dimensional cases. The proof is independent of these finite ranges.
