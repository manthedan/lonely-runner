# Sharp error counts for partial addition tables at powers of five

**AI-assisted computational preprint for independent review, 17 December 2026.** Suppose three subsets of residues modulo $`N=5^j`$ can each be lifted by one more digit. We measure agreement with addition only on the part of the table where both inputs and their sum are prescribed. For every triple of sizes, we find the smallest possible number of errors. A second conclusion about the locations of equality cases is essential to the induction. The only numerical input is a finite calculation in five classes.

**Update.** A [proof for every prime power](../prime-power-tables/) now gives the sharp error count without a finite enumeration. The argument below provides a separate verification at five.

## 1. The theorem

Put $`G_N=\mathbb Z/(5N)`$ and call any subset projecting injectively modulo $`N`$ a section. Let $`A,B,C`$ be sections with sizes $`a,b,c`$. Use the symmetric form of addition and put

```math
\begin{aligned}
  E_N(A,B,C)
  &=\#\{(x,y,z)\in A\times B\times C:
    x+y+z=0\bmod N,\ x+y+z\ne0\bmod 5N\},\\
  S&=a+b+c-2N,\qquad F(s)=\lfloor\max(0,s)^2/4\rfloor.
\end{aligned}
```

**Theorem.** For every $`j\ge0`$,

```math
E_N(A,B,C)\ \ge\ F(S). \tag{1}
```

For each triple of sizes equality is possible. In the usual addition-table notation take $`C`$ to be the negative of the chosen output section. Thus an excess of $`s`$ places over twice the group order forces at least $`\lfloor s^2/4\rfloor`$ failed additions for $`s\ge0`$.

At zero error this recovers the size bound from [the last-digit theorem](../lifts/), here at powers of five. For three full sections it gives the corresponding case of [the minimum carry probability](../minimum-carries/). The partial problem arose in looking for progressions in [residue sets from Lonely Runner](../bounded-height/).

### Attainment

Empty inputs are immediate. Otherwise use consecutive integer intervals for all three sections and translate their starts so that the sum of the intervals is as centered at zero as possible. Its diameter is $`a+b+c-3=2N+S-3`$. If $`S\le1`$ we can keep it strictly between $`-N`$ and $`N`$. Otherwise the only possible errors are triples with sum $`-N`$ or $`N`$. Beyond the central $`2N-1`$ integer positions the two tails have $`S-1`$ positions altogether, split as evenly as possible. For a tail of $`r`$ positions the number of triples there is $`\binom{r+2}{3}`$, but only the innermost position, at distance $`N`$ from zero, contributes errors. Its count is $`\binom{r+1}{2}`$ by the count of three nonnegative indices of sum $`r-1`$, since every input length is at least $`S`$. Adding the two innermost counts gives $`F(S)`$.

### Counting pairs outside a prescribed partial output

**Corollary.** For sections $`A,B,C`$ with $`a+b+c\ge 2N`$,

```math
\#\{(x,y)\in A\times B:x+y\notin C\}
  \ge \lfloor(a+b-c)^2/4\rfloor.
```

Indeed each of the $`N-c`$ unprescribed output residues has at least $`a+b-N`$ representations modulo $`N`$, by intersection of two sets of sizes $`a,b`$. For prescribed residues the count of failures is $`E_N(A,B,-C)`$. Thus the lower bound is

```math
(N-c)(a+b-N)+F(a+b+c-2N)=\lfloor(a+b-c)^2/4\rfloor.
```

It is sharp by taking input intervals and the $`c`$ most popular consecutive sums. The size hypothesis gives $`|a-b|\le c\le a+b`$, so the mass discarded from the two ends of the triangular or trapezoidal representation counts has the stated size.

## 2. A label for a section

We assign to each nonempty section $`A`$ a label $`\lambda_N(A)\in\mathbf F_5`$ with

```math
\lambda_N(A+t)=\lambda_N(A)+t\bmod5. \tag{2}
```

The strengthened induction statement is that **if $`S`$ is positive odd and equality holds in (1)**, then

```math
\lambda_N(A)+\lambda_N(B)+\lambda_N(C)=0. \tag{3}
```

At $`N=1`$ take the only element of a nonempty section. Both claims are then immediate.

For $`N=5M`$ write

```math
A_i=\{u\in G_M:i+5u\in A\},\qquad a_i=|A_i|,
  \qquad 0\le i<5.
```

Each $`A_i`$ is a section and $`\sum a_i=a`$. Use the following rules.

* If $`5\nmid a`$, put $`\lambda_N(A)=(\sum i a_i)/a`$ in $`\mathbf F_5`$.
* If the counts are all equal and positive, put

```math
\lambda_N(A)=2+\sum_{i=0}^4\lambda_M(A_i).
```

* Otherwise for nonempty $`A`$ any translation-equivariant rule works. For instance choose the unique translate with lexicographically least sorted representatives, and take the negative of its translating element modulo five. There is no nonzero translation preserving $`A`$, since its period subgroup would contain the kernel of reduction modulo $`N`$.

To verify (2) for the second rule, write its value as

```math
\frac15\sum_{i=0}^4 \big(i+5\lambda_M(A_i)\big)
\pmod5
```

using integer representatives. Translation by $`t`$ permutes the five classes and adds $`t`$ to each summand modulo 25 by the inductive translation law, proving (2). The other rules have the law directly.

## 3. The numerical induction step

For $`0\le i,j<5`$ write $`k`$ for the representative of $`-i-j\bmod5`$ in $`[0,4]`$. A triple from these classes requires the three child elements in $`G_M`$ to sum to $`-(i+j+k)/5`$ at the two moduli $`M,5M`$ to be tested. Put

```math
T_{ij}=a_i+b_j+c_k-2M,\qquad
x_i=\lambda_M(A_i),\quad y_j=\lambda_M(B_j),\quad
z_k=\lambda_M(C_k),
```

using zero on empty child sections. The child loss is at least $`F(T_{ij})`$ by induction after translating one section. Moreover whenever $`T_{ij}`$ is positive odd, equality of that loss requires the linear equation

```math
x_i+y_j+z_k+(i+j+k)/5=0
  \quad\text{in }\mathbf F_5. \tag{4}
```

This follows from (2) and (3). All three sections are then nonempty. Each violation of a required equation costs at least one additional error.

We need only consider $`S\ge1`$ and $`\sum F(T_{ij})\le F(S)`$. Put

```math
D=F(S)-\sum_{i,j}F(T_{ij}),\qquad
P_i=5a_i-a,\quad Q_j=5b_j-b,\quad R_k=5c_k-c.
```

Thus $`5T_{ij}=S+P_i+Q_j+R_k`$. The following facts are proved by the finite check described below.

1. Among the required equations (4) at least $`D`$ fail for any values of the fifteen variables.
2. If $`S`$ is odd and just $`D`$ fail, the parent labels use only the first two rules of Section 2 and satisfy (3).

The first fact proves (1). At equality exactly $`D`$ required equations fail, so the second proves the strengthened statement.

## 4. Reduction to finitely many profiles

Choose a positive odd integer $`q`$ with $`|S-5q|\le5`$. For every integer $`u`$,

```math
2F(u)-2F(q)-q(u-q)\ge |u-q|. \tag{5}
```

Indeed $`F`$ is discretely convex and the slopes immediately left and right of $`q`$ are $`(q-1)/2,(q+1)/2`$. Since $`\sum_{i,j}T_{ij}=5S`$, summing (5) gives

```math
\sum_{i,j}|T_{ij}-q|
  \le 2F(S)-50F(q)-5q(S-5q)
  =\frac{25+(S-5q)^2-\mathbf1_{S\text{ odd}}}{2}\le25.
```

The row sum at $`i`$ is $`S+P_i`$. The difference between any two row sums is therefore at most $`25`$, so $`\max a_i-\min a_i\le5`$. The same holds for the other two counts by symmetry, summing over $`j`$ or $`k`$.

Thus all shapes $`P`$ are obtained by taking an ordered word $`v`$ of five digits from zero through five with minimum zero, and forming

```math
P_i=5v_i-\sum_l v_l.
```

In particular $`|P_i|\le20`$ and likewise for $`Q,R`$. If $`S\ge60`$ then every $`T_{ij}`$ is nonnegative. Increasing $`S`$ by ten with shapes fixed increases all $`T_{ij}`$ by two. This preserves the set of required equations, including at $`T_{ij}=0`$, and preserves $`D`$ since $`F(u+2)-F(u)=u+1`$ for $`u\ge0`$. It suffices to check $`1\le S\le69`$. This uses only the numerical shapes, so it is immaterial whether the reduced data are realized as sections.

The first parent rule is evaluated as $`(\sum i v_i)/\sum v_i`$ when the denominator is nonzero modulo five. For the second rule the shape must be zero. At $`S>0`$ the parent set cannot be empty. Both rules are therefore determined from the shapes and child labels.

## 5. Exact replay

The [checker](check.cpp) uses no external libraries. It tries every word just described. It omits a shape if even the minimum of the sum of $`F`$ allowed by its row sums exceeds $`F(S)`$. For each row this minimum is attained by distributing the row sum as evenly as possible among five integers by convexity. It then loops over **ordered** triples of surviving shapes, requiring integral $`T_{ij}`$ and $`D\ge0`$.

Let $`H`$ index the equations required at positive odd $`T_{ij}`$. First $`D\le |H|`$ is checked. For each subset of $`D`$ equations, erase it and reduce the remaining equations by elimination modulo five. If consistent, adding any one erased equation must give inconsistency. This is sufficient since an assignment violating fewer than $`D`$ equations would survive the erasure of a suitable superset of them. When $`S`$ is odd the program also checks that all three parent rules are determined and their sum equation belongs to the span of the retained equations, constants included.

```sh
c++ -std=c++20 -O3 check.cpp -o ./check-profiles
./check-profiles
```

The run covers 147,763 ordered profiles and 3,011,946 systems, of which 115,116 are consistent. It verifies 40,460 parent implications at odd excess. Assertions must be enabled.

OpenAI Codex and collaborating AI agents developed the proof and computation under human direction. The [license](../../../LICENSE) covers the code and excludes the written mathematics. The induction and the checker have no formal verification.
