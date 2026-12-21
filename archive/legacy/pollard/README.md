# The exact Pollard minimum for cyclic groups of prime-power order

**AI-assisted preprint for independent review, 16 December 2026.**
For prescribed sizes of two subsets, count their sums, keeping at most $`t`$ representations of each value. We give a formula for the minimum on every cyclic group of prime-power order. It uses just one remainder calculation at each power of the prime. The same number is a lower bound on every finite abelian group of that order. A small exhaustive computation shows why equality needs care outside the cyclic case.

The formula, its lower bound and the cyclic constructions are proved without a computer search. The [separate comparison of the two groups of order 25](#5-checks-and-the-noncyclic-example) uses a finite search. None of the proofs here have been checked in a proof assistant.

## 1. The formula

Let $`G`$ be a finite abelian group of order $`n=p^e`$ for a prime $`p`$ and $`e\ge1`$. For $`A,B\subseteq G`$ put $`a=|A|`$, $`b=|B|`$ and

```math
r(z)=\#\{(u,v)\in A\times B:u+v=z\},\qquad
C_t(A,B)=\sum_{z\in G}\min(t,r(z)).
```

Thus $`C_t`$ is also the sum over $`i=1,\ldots,t`$ of the number of elements with at least $`i`$ representations. Assume $`1\le a,b\le n`$ and $`0\le t\le\min(a,b)`$ is an integer.

**Theorem 1.** The following rule gives a lower bound $`M(n,a,b,t)`$ for $`C_t(A,B)`$. If $`G`$ is cyclic, the bound is the exact minimum.

* For $`t\le a+b-n`$, take $`M=nt`$.
* Otherwise test $`Q=p,p^2,\ldots,n/p`$. For each $`Q`$, let $`u\le v`$ be the two residues of $`a,b`$ in $`[0,Q)`$ in sorted order. Mark the following **open** intervals and all their translates by multiples of $`Q`$.

```math
\begin{array}{c|c}
  \text{condition}&\text{interval}\\ \hline
  u<v &(u,v)\\
  u+v<Q &(u+v,Q)\\
  u+v>Q &(0,u+v-Q)
\end{array}
```

If no marked interval contains $`t`$, take $`M=t(a+b-t)`$. Otherwise choose the **largest** $`Q`$ with an interval $`(l,r)`$ containing $`t`$. Then

```math
\boxed{\displaystyle M=t(a+b-t)-(t-l)(r-t)
  =(a+b-l-r)t+lr.} \tag{1}
```

In particular if any one of $`t,a-t,b-t,a+b-t`$ is divisible by $`n/p`$, the ordinary Pollard bound $`t\min(n,a+b-t)`$ holds. For example at $`n=25,a=10,b=12,t=6`$, the residues at $`Q=5`$ are $`0,2`$. The interval $`(5,7)`$ gives $`M=95`$ in place of $`96`$. At $`n=25,a=b=12,t=6`$, there is no obstruction. The cyclic minimum is $`108`$, while the minimum on $`\mathbf F_5^2`$ is $`109`$.

At $`t=1`$ this problem concerns the size of $`A+B`$. For $`n`$ prime the list of tests is empty and the result is [Pollard's theorem](https://doi.org/10.1112/jlms/s2-8.3.460). For work toward structural extensions in general abelian groups see [Grynkiewicz and Wang](https://arxiv.org/abs/2601.17922). For a majorization theorem on elementary abelian groups of exponent two see [Huczynska, Rakhmonov and Yip](https://arxiv.org/abs/2609.07855). Here we determine a numerical minimum in the cyclic prime-power case. We give examples attaining it, without a classification of equality or a structural theorem for popular sumsets.

The proof uses a determinant from the theory of [modular Jordan partitions](https://arxiv.org/abs/1401.2748) and a [rank bound](rank.md) proved here using a Lubin–Tate formal group. In the cyclic case the rank argument can instead use roots of unity. This work grew out of a [residue-weight problem](../bounded-height/) in Lonely Runner. See also the [related bounds on restricted differences and several linear projections](projections.md).

## 2. Where the ordinary bound holds

Every $`r(z)`$ is at least $`a+b-n`$, proving the first case. Put $`t_0=\max(0,a+b-n)`$, $`t_1=\min(a,b)`$. On the interval $`[t_0,t_1]`$, we will recover the ordinary bound at particular integers and then interpolate.

Take $`1\le t\le t_1`$ with $`t\ge t_0`$. Write $`k=a-t`$, $`m=b-t`$ and $`c=k+m`$. The [rank lemma](rank.md) with no forbidden projections gives

```math
C_t(A,B)\ \ge\
\dim_{\mathbf F_p} V,\qquad
V=\operatorname{span}\{x^i\ell^j:0\le i<t,\ j\ge0\}
\ \subset R=\mathbf F_p[x,y]/(x^a,y^b),\quad \ell=x+y.
```

### A middle multiplication map

Write $`R_h`$ for the homogeneous part of degree $`h`$. Suppose the following map is invertible.

```math
\ell^c:R_{t-1}\longrightarrow R_{a+b-t-1}. \tag{2}
```

Both spaces have dimension $`t`$. All components up through degree $`t-1`$ lie in $`V`$ by writing $`y=\ell-x`$. Each degree from $`t-1`$ through $`a+b-t-1`$ contributes at least $`t`$ dimensions, using the intermediate images of $`R_{t-1}`$ in (2). The last of these components is therefore entirely contained in $`V`$. All higher components lie in $`V`$ as well, since $`R/(\ell)\cong\mathbf F_p[x]/(x^{\min(a,b)})`$ vanishes there. The two triangular ends and the middle give

```math
C_t(A,B)\ge 2\binom{t}{2}+t(a+b-2t+1)=t(a+b-t). \tag{3}
```

### The determinant

In order of increasing $`x`$-exponent, starting at zero in the source and $`k`$ in the target, the integer determinant for (2) is

```math
\Delta(t,k,m)=\det\left(\binom{c}{k+i-j}\right)_{0\le i,j<t}
  =\prod_{i=0}^{t-1}\frac{(c+i)!\,i!}{(k+i)!\,(m+i)!}. \tag{4}
```

This is the determinant used in [Glasby, Praeger and Xia](https://arxiv.org/pdf/1401.2748#page=9). For a verification, use zero for binomial coefficients outside their natural range. Multiply row $`i`$ by $`(k+i)!(m+t-1-i)!/c!`$. Its entry in column $`j`$ is now the evaluation at $`z=k+i`$ of

```math
z^{\underline j}(c+t-1-z)^{\underline{t-1-j}},
```

where the exponents denote falling factorials. The degree is at most $`t-1`$. Translating all evaluation points by $`-k`$ preserves the determinant, since translation acts by a triangular matrix with diagonal one on the monomial basis. At $`z=i`$ the matrix is triangular with diagonal $`i!(c+t-1-i)!/c!`$. Undoing the row factors gives (4).

### The valuation

In Legendre's formula for the $`p`$-valuation of (4), only $`Q=p,\ldots,n/p`$ occur, in powers of $`p`$, since $`c+t-1\le n-1`$. Write $`x,y,z`$ for the residues of $`t,k,m`$ modulo $`Q`$ in $`[0,Q)`$, and put $`s=x+y+z`$. The contribution at $`Q`$ is

```math
(s-Q)_+ +(s-2Q)_+ -(x+y-Q)_+ -(x+z-Q)_+ -(y+z-Q)_+. \tag{5}
```

Indeed sum the four floor terms from (4). Full blocks of $`Q`$ consecutive indices cancel, since the sum of $`\lfloor(i+h)/Q\rfloor-\lfloor i/Q\rfloor`$ over a block is $`h`$. The remaining $`x`$ indices, after removing complete multiples of $`Q`$ from $`k,m`$, give (5) by counting crossings of $`Q`$ and $`2Q`$.

This quantity vanishes if $`xyz=0`$ or $`s\notin(Q,2Q)`$. Otherwise it is positive. According as zero, one, two or three of the pair sums exceed $`Q`$, it equals $`s-Q`$, the unused residue, $`Q`$ minus the residue common to the two pairs, or $`2Q-s`$.

Take $`u\le v`$ from the theorem. The last two residues $`y,z`$ are $`u-x,v-x`$ reduced modulo $`Q`$ in some order. For $`0<x<u`$ the sum $`s`$ is $`u+v-x`$. For $`u<x<v`$ it is $`u+v+Q-x`$, and for $`v<x<Q`$ it is $`u+v+2Q-x`$. The endpoints $`x=0,u,v`$ give zero contribution. This proves that positivity in (5) is exactly membership in a marked interval at this scale. It also proves the divisibility assertion in Section 1.

Consequently (2) is invertible at every unmarked threshold. At zero the bound is immediate.

## 3. Why a single interval suffices

Each endpoint at scale $`Q`$ is congruent to one of $`0,a,b,a+b`$ modulo $`Q`$. It is unmarked at that scale and all smaller scales, since they divide $`Q`$. Each of $`t_0,t_1`$ is unmarked at every scale.

Take a marked $`t`$ and the largest scale in the theorem. The interval $`(l,r)`$ lies between $`t_0`$ and $`t_1`$. Neither endpoint can be inside a marked interval of a larger scale. If it were, that larger interval would have to end or begin between the endpoint and $`t`$, possibly at $`t`$ itself, since it does not contain $`t`$. Its boundary point there would then be marked at the smaller scale, a contradiction.

Thus (3) holds at $`l,r`$. The function $`C_t`$ is concave in the threshold since each summand is. Interpolation between $`l`$ and $`r`$ gives exactly (1). This proves the lower bound in every finite abelian $`p`$-group.

## 4. Sharpness on the cyclic group

We describe a construction for each threshold. The sets may depend on the threshold.

At an unmarked $`t\ge t_0`$, take consecutive intervals starting at zero and reduce them modulo $`n`$. Before reduction the superlevel sets at levels $`i=1,\ldots,t`$ have sizes $`a+b-2i+1`$, summing to $`t(a+b-t)`$. When two nonzero entries of the convolution merge after reduction their sum is $`a+b-n\le t`$, so the cap loses nothing further.

For a marked threshold use the selected $`Q,l,r`$. Interchange $`A,B`$ if needed and write

```math
a=A_0Q+u,\qquad b=B_0Q+v,\qquad 0\le u\le v<Q.
```

Label the cosets of the subgroup of order $`Q`$ by integers modulo $`n/Q`$. The inputs will occupy consecutive cosets, each full except for a possible partial coset of size $`u`$ or $`v`$. Partial cosets can be chosen arbitrarily. Neither input has size $`n`$, as then the first case of the theorem would apply. In particular the labels $`0,\ldots,A_0`$ are distinct, and likewise for $`0,\ldots,B_0`$.

Count pairs by the **integer** sum of their two labels, before reducing modulo $`n/Q`$. For a middle block of $`c`$ labels we charge at most $`cQt`$ after capping. For all remaining labels we charge the entire number of pairs. This is an upper bound even if some sum labels coincide in the quotient. We exhibit blocks with

```math
cQ=a+b-l-r,\qquad \text{tail mass}=lr.
```

**First case.** Let $`l=jQ+u`$, $`r=jQ+v`$, with $`u<v`$. Take both partial cosets at zero and the full cosets at $`1,\ldots,A_0`$ and $`1,\ldots,B_0`$. Since $`l<t\le t_1`$ and $`r\le t_1`$, we have $`A_0>j`$, $`B_0\ge j`$. Remove from the middle block the left tail $`0,\ldots,j`$ and the last $`j`$ labels ending at $`A_0+B_0`$. This leaves $`c=A_0+B_0-2j`$ labels.

The sum label zero has mass $`uv`$. Labels $`1\le i\le j`$ have mass $`(u+v)Q+(i-1)Q^2`$, and labels $`A_0+B_0-i`$ for $`0\le i<j`$ have mass $`(i+1)Q^2`$. The two tails together have mass

```math
uv+jQ(u+v)+j^2Q^2=lr.
```

**Second case.** The two other interval types both have

```math
\{l,r\}=\{jQ,(j-1)Q+u+v\}
```

for an integer $`j\ge 0`$. Now $`A_0,B_0\ge j`$ since both input sizes are at least $`r\ge jQ`$. Take $`A`$ as before, but put $`B`$ full at $`0,\ldots,B_0-1`$ and partial at $`B_0`$. Drop $`j`$ labels at each end of $`0,\ldots,A_0+B_0`$, leaving $`c=A_0+B_0-2j+1`$. For $`0\le i<j`$ the masses at $`i`$ and $`A_0+B_0-i`$ are $`uQ+iQ^2`$ and $`vQ+iQ^2`$. The tail mass is

```math
jQ(u+v)+j(j-1)Q^2=lr.
```

This proves sharpness in both cases and completes the proof of Theorem 1. In fact, each construction with one specified divisor $`Q`$ supplies an upper bound on a cyclic group of any order divisible by $`Q`$. The lower bound here uses the chain of prime powers.

The minimum at each threshold does not determine the smallest number of sums in a prescribed number of output positions by simply optimizing the threshold. For sizes six and nine modulo $`25`$, the resulting bound for the sum of the sixteen smallest counts is eight. The minimum is nine. See the [short proof and optional search](exception.md).

## 5. Checks and the noncyclic example

[check.py](check.py) compares the formula with direct minima at small orders, evaluates the constructions and checks the determinant criterion. These are checks on the proof.

The following additional result uses an exhaustive computation.

**Proposition 2 (computer-assisted).** In $`\mathbf F_5^2`$ the minimum of $`C_6`$ for $`a=b=12`$ is $`109`$.

Number $`(x,y)`$ by $`x+5y`$ for representatives in $`[0,4]`$. Taking both sets to be the first twelve points gives $`109`$. For the lower bound translate the two sets independently to contain zero. Apply a common invertible linear map to both, then translate the first set again to contain zero. These operations permute the sum counts. Thus it suffices to retain one first set per affine orbit. For the second set we keep all $`\binom{24}{11}=2496144`$ possibilities containing zero.

[noncyclic.cpp](noncyclic.cpp) marks the orbits explicitly by enumerating every ordered basis and every choice of an element to translate to zero. It finds $`492`$ representatives. For each it stores the $`25`$ masks $`z-A`$ and evaluates all second sets by population counts. The minimum returned is $`109`$. To reproduce with Python 3 and GCC on a machine with hardware population count, run

```sh
python3 check.py
g++ -O3 -march=native -funroll-loops noncyclic.cpp -o ./pollard-plane
./pollard-plane
```

## 6. A sharp integral bound on the p-adic integers

Write $`\mu`$ for normalized Haar measure on $`\mathbb Z_p`$. Given $`0\le\alpha,\beta\le1`$ and $`0\le u\le\min(\alpha,\beta)`$, put $`F=u`$ if $`u\le\alpha+\beta-1`$. Otherwise use the intervals in Section 1 at scales $`Q=p^{-1},p^{-2},\ldots`$ with real inputs $`\alpha,\beta`$ and real threshold $`u`$. A residue of $`w`$ means $`w-Q\lfloor w/Q\rfloor`$. Write $`d_Q=(u-l)(r-u)`$ on a marked interval $`(l,r)`$ and $`d_Q=0`$ elsewhere. Set

```math
F=u(\alpha+\beta-u)-\sup_Q d_Q.
```

**Corollary 3.** The infimum over measurable $`A,B\subseteq\mathbb Z_p`$ of measures $`\alpha,\beta`$ is

```math
\inf_{A,B}\int\min\{u,\mu(A\cap(z-B))\}\,d\mu(z)=F.
```

In particular for any measurable $`E`$ of measure $`\eta`$,

```math
\int_E\mu(A\cap(z-B))\,d\mu(z)\ge F-(1-\eta)u.
```

To prove this, at a fixed threshold the marked intervals containing it are nested by the endpoint argument of Section 3. Hence the largest one gives the greatest correction. At denominator $`n=p^e`$, on the grid of multiples of $`1/n`$, this gives exactly the finite minimum divided by $`n^2`$. Smaller scales contribute zero on the grid.

The function $`F`$ is continuous. At any one scale $`d_Q`$ is continuous, as can be seen by following the three interval types. When an input residue wraps from $`Q`$ to zero, the limiting marked intervals in the period are $`(0,v)`$ and $`(v,Q)`$ on either side, where $`v`$ is the other residue. A threshold wrapping through zero has correction tending to zero. The bound $`d_Q\le Q^2/4`$ gives uniform control of the remaining scales. At the boundary $`u=\alpha+\beta-1`$ all corrections vanish.

Approximate $`A,B`$ in measure by unions of classes modulo $`p^e`$ and the threshold by admissible multiples of $`1/p^e`$. The capped integral changes by at most the sum of the two symmetric-difference measures and the absolute change in threshold, by Fubini. The finite lower bound passes to the limit. For sharpness, round the two measures and the threshold down to this grid, lift cyclic minimizers, then adjust the measures exactly by changing sets of measure at most $`1/p^e`$ each, possible by nonatomicity. This gives the asserted infimum. Zero input measures are immediate. Discarding the complement of $`E`$ proves the last assertion.
