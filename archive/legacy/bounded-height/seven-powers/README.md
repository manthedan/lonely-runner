# Five unit sums in progression and residue weights modulo powers of seven

**AI-assisted preprint for independent review, 16 December 2026.** One part of the proof uses a finite certificate checked by integer arithmetic. There is no Lean verification here.

**Theorem.** Let $`m=7^j`$ with $`j\ge1`$ and $`G=\mathbb Z/m`$. For every choice of $`E_k\subseteq G`$ with $`|E_k|=k`$ for $`1\le k\le m`$, there are [feasible laws](../README.md) $`w_k`$ at $`E_k`$, invariant under multiplication by every unit, with

```math
\sum_{k=1}^m w_k(x)=1\quad(x\in G),\qquad
w_k(G^\times)\ge\frac{46}{59}\quad(1\le k\le m).
```

Thus the positive tail condition in the finite question holds here with $`b_\delta=46\delta/59`$ for $`0<\delta<1`$. This covers all powers of seven. The finite question for a sequence eventually divisible by every fixed integer prime to six remains open in this work.

The proof has two main steps. If more than two thirds of the units belong to $`E`$, then $`E`$ contains a progression of five units with unit common difference. A calculation on ten binary variables then gives a feasible law assigning $`13/59`$ of its mass to the multiples of seven. Only the five sums in the progression are needed in the calculation.

## 1. The finite test

For nonempty $`E\subseteq G`$ and any row $`A,B\subseteq G`$, use the pairs

```math
a\in A,\qquad b\in B,\qquad a+b\in E,\qquad
(a,b)\notin7G\times7G.
```

Let $`D`$ be the set of differences $`b-a`$ and $`U`$ the set of doubles $`2a`$ of such pairs. Use bins $`i=0,\ldots,13`$. At $`i<4`$ or $`i\ge11`$, called pure bins, enlarge $`U`$ to $`2A`$. A step from $`(i,A,B)`$ to $`(j,A',B')`$ is permitted by the following rules.

| Bin | Next bin | Condition on $`A'`$ | Condition on $`B'`$ |
| --- | --- | --- | --- |
| $`i<7`$ | $`2i`$ or $`2i+1`$ | $`A'\subseteq U^c`$ | $`B'\subseteq D^c`$ |
| $`i\ge7`$ | $`26-2i`$ or $`27-2i`$ | $`A'\subseteq D^c`$ | $`B'\subseteq U^c`$ |

Call these directions left and right respectively. For a probability law $`w`$ put $`L=w(A)+w(B)-1`$. Feasibility at $`E`$ requires a nonnegative table $`P_i(A,B)\ge L`$ such that

```math
P_i(A,B)\le w(D)\quad(i\ge12),\qquad
P_i(A,B)\le P_j(A',B')-L(A',B')
```

for every permitted step, including steps from bins 12 and 13. Feasibility persists on increasing $`E`$, since the projections grow and the permitted steps can only decrease. A convex combination of laws feasible at the same $`E`$ is feasible by combining the tables.

## 2. Finding five unit sums in progression

**Covering lemma.** Let $`n`$ be a power of seven, including 1, and $`H_i\subseteq\mathbb Z/n`$ for $`1\le i\le5`$. Write $`h_i=|H_i|`$, $`M=\max_i h_i`$ and $`S=\sum_i h_i`$. If

```math
S+M<2n, \tag{1}
```

there exist $`a,b\in\mathbb Z/n`$ with $`a+i b\notin H_i`$ for all $`i`$.

**Proof.** The case $`n=1`$ is immediate. Suppose the five sets of lines cover the full grid. We first show that in $`\mathbb F_7[X,Y]`$

```math
\prod_{i=1}^5(X+iY)^{h_i}\ \in\ (X^n,Y^n). \tag{2}
```

Indeed, for a primitive $`n`$th root of unity $`\zeta`$, the polynomial

```math
\prod_{i=1}^5\prod_{t\in H_i}(UV^i-\zeta^t)
```

vanishes on the grid of $`n`$th roots of unity. Its remainder after division by $`U^n-1,V^n-1`$ is zero by interpolation. Division is monic, so all coefficients stay in $`\mathbb Z[\zeta]`$. Reduce to $`\mathbb F_7`$ by sending $`\zeta`$ to $`1`$. This is well defined since the cyclotomic polynomial $`\Phi_n`$ has $`\Phi_n(1)=7`$. Substitute $`U=1+X,V=1+Y`$ and take the lowest homogeneous part. The ideal becomes $`(X^n,Y^n)`$ by Frobenius, proving (2).

We show that (2) and (1) cannot coexist, by induction on $`n`$ and then $`S`$. The claim for $`n=1`$ holds since (1) forces $`S=0`$. For $`n\ge7`$, (1) forces $`S\le2n-4`$. Indeed if $`S\ge2n-3`$ then $`M\ge\lceil S/5\rceil\ge3`$. Replace $`X`$ by $`X-Y`$ in (2), preserving the ideal by Frobenius. This gives

```math
X^{h_1}\prod_{i=1}^4(X+iY)^{h_{i+1}}\ \in\ (X^n,Y^n).
```

Set $`X=1`$ in the product and write

```math
P(Y)=\prod_{i=1}^4(1+iY)^{h_{i+1}}=R(Y)+Y^nW(Y),
  \qquad \deg R<n.
```

Homogeneity shows that $`\deg R\le S-n\le n-4`$, and $`R(0)=1`$. Put

```math
V=\prod_{i=1}^4(1+iY),\qquad
K=\sum_{i=1}^4 i h_{i+1}\frac{V}{1+iY}.
```

We have $`VP'=KP`$. Since $`7\mid n`$, it follows that $`VR'-KR`$ is divisible by $`Y^n`$, yet has degree at most $`n-1`$. Hence $`VR'=KR`$.

If $`7\nmid h_{i+1}`$ for some $`1\le i\le4`$, evaluating at $`Y=-1/i`$ shows $`1+iY`$ divides $`R`$, since $`K(-1/i)\ne0`$. The same factor divides $`W`$. Thus dividing $`P`$ by $`1+iY`$ leaves the low part of degree at most $`(S-1)-n`$ and the high part divisible by $`Y^n`$. Restoring homogeneity and undoing the variable change proves (2) with $`h_{i+1}`$ lowered by one. Condition (1) still holds, contradicting induction on $`S`$.

We may therefore suppose $`7\mid h_2,h_3,h_4,h_5`$. Write $`h'_i=\lfloor h_i/7\rfloor`$ for all five exponents. The transformed homogeneous product is $`X^{h_1\bmod7}`$ times the seventh power of the transformed product with exponents $`h'_i`$. For every monomial $`X^aY^b`$ with $`a,b<n/7`$, its image $`X^{7a+(h_1\bmod7)}Y^{7b}`$ has both exponents below $`n`$. Such monomials do not cancel under the power map. Consequently (2) holds at $`n/7`$ with exponents $`h'_i`$, after undoing the variable change. The sum and maximum satisfy (1) there as well, contradicting induction on $`n`$. This proves the covering lemma.

**Further scope of the lemma.** The same bound holds with five arbitrary integer slopes pairwise distinct modulo a prime $`p\ge7`$, and $`n`$ any power of $`p`$. Choose positive integer representatives preserving the slopes modulo $`n`$. The reduction uses $`\Phi_n(1)=p`$ for $`n>1`$, and the degree estimate uses only $`n\ge7`$. After subtracting the first slope the remaining four are distinct and nonzero in $`\mathbb F_p`$, so the four simple roots used in the argument remain available. Replace the seventh power by the $`p`$th power in the last step.

**Corollary.** If $`|E\cap G^\times|>4m/7`$, then $`E`$ contains five units in arithmetic progression with unit common difference.

**Proof.** Write $`m=7n`$. For each of the six unit classes $`r\bmod7`$, count how many of its $`n`$ elements lie outside $`E`$. The sum of these six counts is less than $`2n`$. Omit a unit class $`u`$ where this count is largest. Choose an integer $`b_0\equiv-u\bmod7`$. The five distinct classes $`i b_0`$ for $`i=1,\ldots,5`$ are all the remaining unit classes. Define

```math
H_i=\{x\in\mathbb Z/n : i b_0+7x\notin E\}.
```

The omitted count dominates $`\max_i|H_i|`$, so (1) holds. Take $`a,b`$ from the covering lemma. For $`z=7a`$ and $`h=b_0+7b`$ we have $`z+i h\in E`$ for $`1\le i\le5`$. These sums and $`h`$ are units. The threshold is sharp, since four whole unit classes cannot contain five such sums.

## 3. Using a progression

Suppose $`E`$ contains $`q+t h`$ for $`-2\le t\le2`$, with $`h`$ and all five sums units. Normalize the first digit map by $`\pi(x)=x/h\bmod7`$. The hypotheses imply $`\pi(q)\in\{3,4\}`$, so reversing $`h`$ if necessary gives $`\pi(q)=3`$. Use $`v_0=39`$ and $`v_r=23`$ for $`r\ne0`$ in $`\mathbb F_7`$. Assign total mass $`v_r`$ uniformly to class $`r`$, obtaining a measure $`M`$ of total mass $`177`$. We prove $`M/177`$ is feasible. In this section work before division, so that $`L=M(A)+M(B)-177`$.

At each $`x\in G`$ of phase $`r=\pi(x)`$ read the word of ten bits

```math
a_i=1_A(x+i h),\qquad b_i=1_B(q-x-i h),\qquad
i\in I=\{-2,-1,0,1,2\}.
```

All $`2^{10}`$ words will be tested. Write $`\langle f\rangle=(7/m)\sum_{x\in G}f(x)`$. Then

```math
\ell=v_r(a_0-1)+v_{3-r}b_0,\qquad
\langle\ell\rangle=L.
```

Let $`J=\{-4,\ldots,4\}`$. Record sets $`H_U\subseteq I`$ and $`H_D\subseteq J`$ as follows. Whenever

```math
a_i=b_j=1,\qquad |i-j|\le2,\qquad
(r+i,3-r-j)\ne(0,0)\pmod7,
```

record $`i`$ in $`H_U`$ and $`i+j`$ in $`H_D`$. In pure bins also record every $`i`$ with $`a_i=1`$ in $`H_U`$. The matched pair has sum $`q+(i-j)h`$. Hence the recorded positions give

```math
2x+2ih\in U\quad(i\in H_U),\qquad
q-2x-kh\in D\quad(k\in H_D). \tag{3}
```

### Passing to a child word

Label ordinary left and right steps 0 and 1, pure left and right steps 2 and 3, and a terminal test 4. For bin $`i`$, write

```math
b(i)=1_{i\ge7}+2\,1_{\{i<4\ \text{or}\ i\ge11\}},\qquad
C(i)=\begin{cases}
  \{b(i)\}&i<12,\\
  \{b(i),4\}&i\ge12.
\end{cases}
```

For step $`o<4`$ and $`\delta\in\{-1,0,1\}`$ pass to a child centered at

```math
x'=\begin{cases}
  2x-\delta h &\text{left},\\
  q-2x-\delta h &\text{right}.
\end{cases}
```

This is a bijection, inducing a permutation $`\tau_{o,\delta}`$ on phases. For the given direction, form the following list of correspondences, retaining only entries whose child index lies in $`I`$.

| Parent index | Left child bit | Right child bit |
| --- | --- | --- |
| $`i\in I`$ for $`H_U`$ | $`a'_{2i+\delta}`$ | $`b'_{-2i+\delta}`$ |
| $`k\in J`$ for $`H_D`$ | $`b'_{k+\delta}`$ | $`a'_{-k+\delta}`$ |

For each phase, step and shift, let $`g_{r,o,\delta}`$ be a nonnegative function on subsets of this list, nondecreasing under inclusion. On a word of phase $`r`$ define

```math
\begin{aligned}
  F_o&=\sum_\delta g_{r,o,\delta}(\text{entries recorded by this word}),\\
  G_o&=\sum_\delta g_{\tau_{o,\delta}^{-1}(r),o,\delta}
    (\text{entries whose child bit in this word is zero}).
\end{aligned}
```

For $`F_o`$ use the pure or ordinary record specified by $`o`$. In the second expression view the current word itself as the child. On every allowed step $`i\to j`$ of type $`o=b(i)`$, each recorded entry of the parent has zero child bit at the corresponding center $`x'`$ by (3). Monotonicity followed by a change of center separately in each summand yields

```math
\langle F_o\rangle_i\le\langle G_o\rangle_j. \tag{4}
```

Here each average uses the chosen row at its bin.

Define a terminal expression $`F_4=\sum_{k\in H_D}d_{r,k}`$ with nonnegative coefficients satisfying

```math
\sum_{\substack{r,k\\3-2r-k=c\bmod7}}d_{r,k}=v_c
  \qquad(c\in\mathbb F_7). \tag{5}
```

For fixed $`k`$, $`x\mapsto q-2x-kh`$ maps each class bijectively onto its image class. Thus (3) and (5) give $`\langle F_4\rangle\le M(D)`$.

### Cancellation under translation

For each permitted bin transition $`i\to j`$ and $`s\in C(j)`$, take the ordered pair $`(o,s)`$ with $`o=b(i)`$. There are 12 distinct such pairs. Let $`u_-`$ denote the four pairs of bits at sites $`-2,-1,0,1`$ and $`u_+`$ those at $`-1,0,1,2`$. The certificate supplies a function $`R_{o,s}`$ of a phase and a four-site word for every such pair. The inequalities checked are

```math
\ell+G_o+R_{o,s}(r,u_-)-R_{o,s}(r+1,u_+)\le F_s. \tag{6}
```

The two terms involving $`R`$ cancel after averaging, as the last four sites at $`x`$ become the first four at $`x+h`$.

Put $`P_i=\min_{s\in C(i)}\langle F_s\rangle_i`$. For every permitted step the averaged inequalities (6) at the child, followed by (4), give

```math
P_j\ge L_j+\langle G_{b(i)}\rangle_j
  \ge L_j+\langle F_{b(i)}\rangle_i\ge L_j+P_i.
```

All $`F_s,G_o`$ are nonnegative. Every bin has an incoming bin transition, so (6) also gives $`P_j\ge L_j`$ for every row there, whether or not a particular predecessor row has been chosen. At bins 12 and 13, $`P_i\le\langle F_4\rangle_i\le M(D)`$. Division by 177 proves feasibility once the stated conditions on the functions have been checked.

## 4. Integer certificate

Run the [checker](check.py) with Python 3.8 or newer and assertions enabled.

~~~sh
python3 -IB check.py
~~~

The [certificate](certificate.gz) is a compressed text file beginning with the common denominator $`10^9`$, followed by 35,903 signed integer numerators. It was found by linear programming and conversion to rational values. Verification uses only integer arithmetic and the Python standard library. All indices are in lexicographic order with the conventions below.

* The 63 values of $`d`$ are indexed by $`(r,k)`$.
* The 21,504 values of $`R`$ use the ordered pairs $`(o,s)`$ in the order given by ARCS in the checker, then phase and four-site word. Bits 0 through 3 encode the first input and 4 through 7 the second, in increasing order of site.
* The 14,336 values of $`g`$ use phase, step number, shift and subset. Give successive bits starting with bit zero to the retained $`H_U`$ positions in increasing order, followed by the retained $`H_D`$ positions in increasing order. Read the subsets in numerical order of the masks.

The checker reconstructs the set of ordered pairs from the fourteen bins, checks nonnegativity of $`d,g`$ and the equalities (5), and performs 53,760 monotonicity comparisons and $`7\cdot 2^{10}\cdot12=86{,}016`$ tests of (6). Every phase and word is included.

## 5. Choosing the weights

Write $`m=7n`$ and let $`w_\lambda`$ give mass $`\lambda`$ to $`7G`$ and $`1-\lambda`$ to $`G^\times`$, uniformly within each part. For any $`q\in E`$, use $`w_{1/7}`$ if $`q`$ is a unit and $`w_0`$ otherwise. In either case

```math
P_i(A,B)=w(A\cap(q-B))
```

suffices. The law is preserved by $`x\mapsto q-x`$, $`x\mapsto 2x`$ and $`x\mapsto q-2x`$. The matched mass of the two complements equals $`P_i-L`$, giving $`P_i\ge L`$. Every matched pair in the support is primitive and its difference contributes to $`D`$, so $`P_i\le w(D)`$. The two images $`2x,q-2x`$ sum to $`q`$ and lie in the child complements in the required order. Hence $`P_i\le P_j-L_j`$.

Use $`w_0`$ whenever $`E_k`$ contains no unit, and let $`a`$ count those ranks. Then $`a\le n`$. Start with $`w_{1/7}`$ at every other rank. The deficit from uniformity on $`7G`$ is $`a/7`$. At each of the top $`2n`$ ranks we have $`k>5n`$ and therefore $`|E_k\cap G^\times|>4n`$. By Sections 2–4 the law $`w_{13/59}`$ works there, giving an excess of

```math
\frac{13}{59}-\frac17=\frac{32}{413}.
```

Mix it into the uniform law with coefficient $`59a/(64n)`$ at those ranks. This exactly cancels the deficit. All laws are constant on the two parts, so the summed law equals one at every element. Each law gives at least $`46/59`$ of its mass to the units, proving the theorem.

Code is covered by the [repository license](../../../../LICENSE). The license excludes the written mathematics.
