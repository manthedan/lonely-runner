# Combining tests at unknown masses

[Main results and proof index](README.md)

Use the [selection counts](README.md#1-selection-counts) and the [reduced-fraction estimates](fractions.md). The [price list](prices_45.txt) specifies universal inequalities in the $`X_{i,d}`$ whose right sides can depend on a small number of unknown integers. We bound their weighted sum simultaneously for all possible values of these integers.

## 1. Rounding masses

For $`1\le i\le17`$ set $`p_i=\lceil40P_i\rceil`$. Then

```math
0\le p_i\le31,\qquad
0\le p_{i+1}-p_i\le10,\qquad
A(p_i)\le P_i\le B(p_i),\qquad
A(p)=\frac{(p-1)_+}{40},\quad B(p)=\frac p{40}.
```

Indeed $`P_i\le R=94/125`$ and the full grid adds mass at most $`1/4`$ over a quarter interval. Here $`B(p)`$ denotes a function, distinct from the number $`B`$ of cells. For $`c=2,3,6`$ put $`r_c=\min(20,\lceil20U_c\rceil)`$. We have $`U_c\ge(r_c-1)_+/20`$. For $`r_c<20`$ also $`U_c\le r_c/20`$.

## 2. Rows and weights

Each line ends with its signed integer price, giving the weight after division by $`10^7`$. Only the prefix prices denoted by $`p`$ can have either sign.

A line starting with $`d,a,u,v,h_2,h_3`$ gives the [diagonal row](sampling.md#2-shifted-samples-with-larger-common-factors) at bin $`a`$, $`t=u/v`$, with the stated projective directions. All other tests use the following table. Use $`s,t,n,z,z_0`$ for bin $`b`$ as in [the two basic tests](fractions.md#2-two-basic-tests). In the last three rows check all the restrictions in [the three further tests](fractions.md#3-three-further-tests). The functions $`S,D`$ are from [the prime calculation](fractions.md#4-the-fraction-of-denominators-passing-a-test).

| Initial entries | Left side | Lower bound |
| --- | --- | --- |
| $`f,b`$ | $`M(b,n,1)`$ | $`S(z_0,0)`$ |
| $`h,b,c`$ | $`M(b,n,c)`$ | $`D(r_c/(20z))`$ |
| $`u,b,k,i`$ | $`M(b,k,1)`$ | $`\max(S(z,0), S(s,B(p_i)))`$ |
| $`l,b,k,i`$ | $`M(b,k,1)`$ | $`\max(S(z_0,0),D((R-A(p_i))/s))`$ |
| $`t,b,k,i`$ | $`M(b,k,1)`$ | $`S(s-(k+1)(t-1)_+,R-A(p_i))`$ |

For the $`h`$ row with $`r_c=20`$ the lower bound is zero since $`z\le1`$. The maxima take two bounds on the same left side, using $`k=n`$ in the $`u`$ row and $`k\ge n`$ in the $`l`$ row. All uses of $`A(p_i),B(p_i)`$ weaken the corresponding tests. The $`l`$ row uses the criterion $`(R-A(p_i))/s<\phi_j`$, so the threshold calculation uses $`D`$ directly.

The other two kinds of lines adjust the prices of the masses themselves.

* A line starting with $`p,i`$, with weight $`\alpha`$, adds $`\alpha P_i`$ to the weighted left side. On the right add $`\alpha A(p_i)`$ if $`\alpha\ge0`$, and $`\alpha B(p_i)`$ otherwise.
* A line starting with $`r,c`$, with positive weight $`\beta`$, adds $`\beta U_c`$ on the left and $`\beta(r_c-1)_+/20`$ on the right.

## 3. Lower bounds for the prime probabilities

Here is the computation of rigorous lower bounds for $`D`$ in [the checker](check_45.py). In the finite law on $`(I,e)`$ round the probability of each state down to a multiple of $`1/U`$ with $`U=10^{15}`$. Use two separate calculations, one for $`e<2`$ and one for $`e=2`$, and add their contributions. Let $`w_i`$ be the integer weight for $`I=i`$ in the corresponding part after rounding.

Round its threshold $`r`$ up to $`j/B_0`$ with $`B_0=10000`$, capping $`j`$ at $`B_0`$ since the answer vanishes there. This only decreases $`G`$. For $`i>j`$ the value before taking the positive part is

```math
\frac1{1900}\left(1899-\frac{j}{i-j}\right).
```

Thus only $`i>j+\lfloor j/1899\rfloor`$ need to be kept. On those terms use the upper estimate $`h_{i-j}/V`$ for the reciprocal, where $`V=10^{12}`$, $`h_d=\lceil V/d\rceil`$ for $`d>0`$ and $`h_0=0`$. These changes give a lower bound, which may also be replaced by zero when negative.

For efficiency the checker computes all $`\sum_{i>j}w_i h_{i-j}`$ by multiplying

```math
\left(\sum_{i=0}^{B_0} w_i Z^i\right)
  \left(\sum_{d=0}^{B_0}h_d Z^{B_0-d}\right)
```

at $`Z=2^{96}`$. Every coefficient is at most $`UV<Z`$, so the required term is exactly the base-$`Z`$ digit at $`B_0+j`$. The checker subtracts the finitely many omitted terms and uses suffix sums for the constant part.

## 4. The minimum and the contradiction

Every weighted right side is constant or depends on one $`p_i`$ or one $`r_c`$. Sum the constants. For each $`c`$ add the minimum of its total contribution over $`r_c=0,\ldots,20`$. For the prefixes let $`V_i(j)`$ be the sum of the contributions assigned to $`p_i`$ evaluated at $`p_i=j`$. Use

```math
T_1(j)=V_1(j),\qquad
T_i(j)=V_i(j)+\min_{\max(0,j-10)\le k\le j}T_{i-1}(k)
  \quad (0\le j\le31).
```

This is the minimum through index $`i`$ ending at $`j`$ subject to the step constraints in §1, since exactly these $`k`$ can precede $`j`$. Add $`\min_j T_{17}(j)`$. The resulting number $`D_*`$ bounds the total right side from below for all actual masses.

Write $`\Lambda_{i,d}`$ for the total coefficient of $`X_{i,d}`$ on the left, including both kinds of adjustments in §2. The checker verifies

```math
D_*\ge141.496371,\qquad
\sum_{i,d}(\Lambda_{i,d}-\pi_d)_+<.086185.
```

Since $`0\le X_{i,d}\le1`$, we conclude

```math
L\rho\ge D_*-\sum_{i,d}(\Lambda_{i,d}-\pi_d)_+
  >141.41>LR.
```

This contradicts $`\rho\le R`$ and proves the theorem.
