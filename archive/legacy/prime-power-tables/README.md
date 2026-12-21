# Errors in partial addition tables at every prime power

**AI-assisted preprint for independent review, 17 December 2026.** Given two incomplete lists of digits and a partially prescribed output list, count errors only where the two input digits and the output digit have all been specified. The minimum depends only on the total size of the lists. We prove a sharp formula at every prime power, without a computational step. This replaces the enumeration in the [power-of-five proof](../partial-tables/) and extends the bound to other primes.

The proof keeps one more coefficient than a rank bound would normally use. At equality the coefficient forces the centers of three lists to add correctly. This lets us count errors in the centers themselves at the next stage.

## 1. Result

Fix a prime $`p`$, write $`N=p^j`$ with $`j\ge0`$, and let $`G_N=\mathbb Z/(pN)`$. A **section** is a subset on which reduction modulo $`N`$ is injective. For three sections $`A,B,C`$ of sizes $`a,b,c`$ define

```math
\begin{aligned}
  E_N(A,B,C)&=\#\{(x,y,z)\in A\times B\times C:
    x+y+z=0\bmod N,\ x+y+z\ne0\bmod pN\},\\
  S&=a+b+c-2N,\qquad F(t)=\lfloor(t_+)^2/4\rfloor,\quad t_+=\max(0,t).
\end{aligned}
```

The ordinary addition convention uses $`-C`$ for the output.

**Theorem 1.** For every triple of sizes in $`[0,N]`$ the minimum of $`E_N`$ is $`F(S)`$. When $`S`$ is positive and odd, equality forces each projection to have counts differing by at most one modulo $`p`$ for $`j\ge1`$. It also forces the center identity (1) below for odd $`p`$, with a version modulo four in Section 6 when $`p=2`$.

In particular, the number of pairs in $`A\times B`$ with sum outside $`-C`$ is at least $`\lfloor(a+b-c)^2/4\rfloor`$ if $`S\ge0`$. Add $`(N-c)(a+b-N)`$ for the missing output residues, by intersection in $`\mathbb Z/N`$. This last bound is sharp by intervals.

For attainment in the theorem take consecutive intervals, translating them to center the sum as nearly as possible at zero. Empty sets are immediate. The diameter is $`2N+S-3`$. There is no error for $`S\le1`$. Otherwise the tails beyond $`[-N+1,N-1]`$ have $`S-1`$ positions in all, split evenly up to rounding. In a tail of length $`r`$ only the innermost position contributes errors, giving $`\binom{r+1}{2}`$ triples since $`r\le S\le\min(a,b,c)`$. The two contributions sum to $`F(S)`$.

For full sets see [minimum carries in every base](../minimum-carries/), which also gives all equality cases there. For zero errors see [the sumset result](../lifts/). The partial table problem arose in studying configurations of unit residues in the [Lonely Runner problem](../bounded-height/).

### Centers

Assume through Section 5 that $`p`$ is odd.

For each nonempty section $`A`$ assign a center $`\lambda_N(A)\in\mathbf F_p`$. At $`N=1`$ use its only element. At $`N=pM`$, let

```math
A_i=\{u\in G_M:i+pu\in A\},\qquad a_i=|A_i|
  \qquad (0\le i<p).
```

If $`p\nmid a`$, take $`\sum i a_i/a`$ in $`\mathbf F_p`$. If all $`a_i`$ are equal take $`(p-1)/2+\sum_i\lambda_M(A_i)`$. In the remaining case use any translation-equivariant choice, for example the negative of the translation giving the lexicographically least list of sorted representatives, reduced modulo $`p`$. A section has trivial period since every nonzero subgroup contains the kernel of reduction modulo $`N`$.

These choices obey $`\lambda_N(A+t)=\lambda_N(A)+t\bmod p`$. For the equal-count rule use the expression $`p^{-1}\sum_i(i+p\lambda_M(A_i))`$, calculated in integers before reduction. The summands are permuted and increased by $`t`$ modulo $`p^2`$ by induction. The extra assertion at positive odd $`S`$ is

```math
\lambda_N(A)+\lambda_N(B)+\lambda_N(C)=0. \tag{1}
```

## 2. Three prime-order estimates

At the first step, $`N=p`$, the center $`\lambda_p(A)`$ of a nonempty section in $`\mathbb Z/p^2`$ is the ordinary mean of its projected residues modulo $`p`$ if $`a<p`$. For $`a=p`$ it is the sum of its lifted elements divided by $`p`$ before reduction, since $`\sum_{i=0}^{p-1}i=p(p-1)/2`$. Thus negation negates the center. A nonempty proper subset of $`\mathbb Z/p`$ and its complement have the same mean in $`\mathbf F_p`$.

Write $`T(X,Y,Z)`$ for the number of zero-sum triples in three subsets of $`\mathbf F_p`$, with sizes $`x,y,z`$. For specified lifts of their members to $`\mathbb Z/p^2`$ write $`J(X,Y,Z)`$ for the number of these triples summing to zero upstairs. The lifts are always individual choices, one per element. Use

```math
R(x,y,z)=xy+yz+zx-(x+y+z)^2/4.
```

We call $`x,y,z`$ triangular if each is at most the sum of the other two.

**Lemma 2.** The following estimates hold.

1. For $`s=x+y+z-2p`$, one has $`T-J\ge F(s)`$. For positive odd $`s`$, equality implies (1) for the lifted sets.
2. For triangular sizes, $`J\le xy-F(x+y-z)=R(x,y,z)+\mathbf1_{x+y+z\ \mathrm{odd}}/4`$. For odd total size, equality forces the sum of the three lifted centers to vanish.
3. Put $`s=x+y+z-p`$. If $`0\le s\le2\min(x,y,z)`$, then $`T\ge F(s)`$. At odd $`s`$, equality forces the sum of the three means to vanish. If $`s>2x`$ we always have $`T\ge x(s-x)`$ by intersection.

Here and below nonempty sets in the equality assertions are automatic.

### A shear and its first two coefficients

Use the variable $`t`$ over $`\mathbf F_p`$ and the unit $`X=1+t`$. In $`\mathbf F_p[t]/(t^q)`$ for $`q=p,p^2`$ the powers $`X^u`$, $`u\in\mathbb Z/q`$, are well defined by Frobenius. For a set $`A`$ of size $`a\le p`$ with different residues modulo $`p`$, the span of the powers on $`A`$ has a basis $`f_i`$ with initial terms $`t^i`$ for $`0\le i<a`$. This follows by the invertible evaluation matrix of $`\binom ui`$ for $`i<a`$. By elimination take

```math
f_i=t^i+O(t^a),\qquad
f_{a-1}=t^{a-1}+\mu_A t^a+O(t^{a+1}).
```

For $`a<p`$, $`\mu_A=\lambda(A)-(a-1)/2`$, where $`\lambda(A)`$ denotes the mean modulo $`p`$. Indeed the functional taking $`X^u`$ to the coefficient $`\binom ua`$ on the set $`A`$ is given by subtracting $`\prod_{v\in A}(u-v)/a!`$ from the polynomial $`\binom ua`$. Its coefficient on the basis polynomial $`\binom u{a-1}`$ is the displayed value. At $`a=p`$, $`q=p^2`$, the top basis vector is the sum of all $`X^u`$ on $`A`$ since $`\sum_{i=0}^{p-1}X^i=t^{p-1}`$. Its next coefficient is $`\sum_{u\in A}\lfloor u/p\rfloor\bmod p`$, giving the same formula with the lifted center. When $`q=p`$ we only use a next coefficient for sizes below $`p`$.

Use the map on the tensor product of two such spans given by

```math
f(t)\otimes g(t)\ \longmapsto\
f(t)g(t+y+ty).
```

We take both variables modulo their $`q`$th powers. It takes a pair of powers to $`X^{u+v}(1+y)^v`$.

### Proof of part 1

Use the lifted sets $`A,B,C`$ of sizes $`a,b,c`$, $`q=p^2`$. The case $`S=a+b+c-2p\le0`$ is immediate. On the result of the shear apply, for each basis element $`h_k(t)`$ of the third span, the functional

```math
H\longmapsto [t^{2p-1}]\,(1+t)^{p-1} H h_k(t).
```

The rank of this map to $`c`$ copies of the $`y`$ space is at most $`E_p`$. Indeed on $`X^w`$ the extraction from $`(1+t)^{p-1} X^w`$ vanishes unless $`w=0\bmod p`$, when it returns $`w/p\bmod p`$. This follows by expanding in $`1+t^p`$ and inspecting the low digit. Thus on each input pair with no error all components vanish.

Order outputs $`y^m`$ in component $`k`$ by degree $`2p-1-k+m`$. On input basis pairs $`f_i,g_j`$ of degree $`D=i+j`$ all outputs have degree at least $`D`$. At that degree the matrix has entries

```math
\binom jm,\qquad m=D+k-(2p-1).
```

Put $`D_0=2p-c`$. At $`D=D_0+v`$ for $`0\le v\le S-2`$ the columns indexed by $`m`$ run from $`0`$ to $`v`$, and the input rows indexed by $`j`$ run from $`D-a+1`$ to $`b-1`$. The rank is $`\min(v+1,S-1-v)`$ by polynomial evaluation at these distinct residues. The ranks add as lower bounds by considering the least degree in a relation. Their sum is $`F(S)`$.

At equality with odd excess write $`S=2r+1`$ and $`D=D_0+r-1=a+b-2-r`$, $`d=b-1-r`$. At degree $`D`$ the input rows have $`j=d,\ldots,d+r`$ and there are $`r`$ output columns. The alternating combination with coefficients $`(-1)^{r-l}\binom rl`$ on $`j=d+l`$ gives, before the extraction, lowest homogeneous part

```math
\sum_{l=0}^r (-1)^{r-l}\binom rl
t^{a-1-l}(t+y)^{d+l}
  =t^{a-1-r}(t+y)^d y^r. \tag{2}
```

Its degree-$`D`$ output vanishes. Its next output must belong to the degree-$`(D+1)`$ row span. Otherwise it supplies one additional independent output, contradicting equality of ranks. This also works at $`r=0`$, when the comparison span is zero.

At $`D+1`$ the rows are $`j=d+1,\ldots,d+r`$, with columns $`0,\ldots,r`$. Apply to these columns the functional with coefficients $`\binom{-d-1}{r-m}`$, using the binomial series. It takes a row of binomial coefficients $`\binom jm`$ to $`\binom{j-d-1}{r}`$, which vanishes on the comparison span. Apply it now to the next output of (2).

* The top basis vector of $`A`$ gives $`(-1)^r\mu_A\binom{-1}r=\mu_A`$. The top vector of $`B`$ gives $`\mu_B\binom rr=\mu_B`$.
* The multiplier $`(1+t)^{p-1}`$ gives $`-1`$ in the last column only. The top vector of $`C`$ adds $`\mu_C`$ there. This column is $`m=r`$, $`k=c-1`$.
* The nonlinear part of the shear gives $`ty\,\partial_y`$ applied to the right side of (2). Only the term obtained by differentiating $`y^r`$ contributes through column $`r`$, giving $`r`$.

Thus $`\mu_A+\mu_B+\mu_C+r-1=0`$. Adding $`(a+b+c-3)/2=p+r-1`$ to the sum of the $`\mu`$'s proves (1).

### Proof of parts 2 and 3

We record the corresponding two-set calculation. For sets $`A,B,D'`$ of sizes $`a,b,c`$ as above in $`\mathbb Z/q`$, let $`s=a+b-c`$ and assume $`0\le s\le2\min(a,b)`$ and $`\lfloor(a+b+c-1)/2\rfloor<q`$. The number of input pairs with sum outside $`D'`$ is at least $`F(s)`$. For odd $`s`$, equality gives

```math
\lambda(A)+\lambda(B)=\lambda(D'). \tag{3}
```

We use (3) only when the sets are nonempty and when at $`q=p`$ they all have size below $`p`$.

Indeed after the shear take the quotient in $`t`$ by the span of the powers on $`D'`$. This kills every successful pair. Eliminate initial terms of orders below $`c`$, leaving representatives supported on orders at least $`c`$. Order by ordinary total degree. At degree $`D=c+v`$ the matrix is again $`\binom jm`$ with $`0\le m\le v`$, except that terms of $`t`$-degree at least $`q`$ are lost. We give the full range argument next.

For $`0\le v\le s-2`$ the rows form a consecutive interval of length $`\min(D+1,a,b,s-1-v)`$. Counting all-zero columns with $`m\ge q`$ as padding, the columns run from $`m_0=\max(0,D-q+1)`$ to $`v`$ and hence have length $`\min(v+1,q-c)`$. Since $`j\ge m_0`$ on these rows and $`j<p`$, division by $`\binom j{m_0}`$ and column scaling on the first square minor of the smaller dimension gives polynomial evaluation in $`j-m_0`$ at degrees beginning at zero. Only columns $`m<p`$ are needed since the number of rows is at most $`p-m_0`$. The rank is the smaller dimension. Both dimensions are at least $`\min(v+1,s-1-v)`$ by the hypotheses. Summing gives $`F(s)`$.

For $`s=2r+1`$, use exactly (2) at $`D=c+r-1`$, $`d=b-1-r`$. Here $`c+r<q`$, so no required coefficient is truncated. At the next degree use the same functional as before. The input vectors and nonlinear shear give $`\mu_A+\mu_B+r`$. Elimination in the quotient replaces $`t^{c-1}`$ by $`-\mu_{D'}t^c`$ to first order, subtracting $`\mu_{D'}`$ in column $`r`$. Thus $`\mu_A+\mu_B+r-\mu_{D'}=0`$, which is (3).

For part 2 use $`q=p^2`$ and for $`D'`$ the negative of the lifted third set. For part 3 take $`q=p`$ and $`D'`$ the complement of $`-Z`$. The conditions follow from the stated size hypotheses. For part 3 at odd $`s`$, no input set can have size $`p`$, since then the other two sizes must coincide and $`s`$ would be even. Taking a complement preserves the mean. This proves the lemma.

### An upper estimate on ordinary triples

For $`l\le b+c`$ in $`[0,p]`$, the number of ordinary zero-sum triples on sets of sizes $`l,b,c`$ in $`\mathbf F_p`$ is at most

```math
\frac{2l(b+c)-l^2+1+(l+b+c-2p)_+^2}{4}. \tag{4}
```

Indeed for $`l<|b-c|`$ use $`l\min(b,c)`$. Otherwise the sizes are triangular. When their total is at most $`2p`$, counting failures against the negative of the third set by the two-set calculation gives at most $`R(l,b,c)+1/4`$. When the total exceeds $`2p`$, inclusion-exclusion on the three complements bounds the count by $`R(l,b,c)+(l+b+c-2p)^2/4`$. Dropping the negative term $`-(b-c)^2/4`$ proves (4).

## 3. A lemma on integer arrays

This is the induction step. Take three integer arrays on $`\mathbf F_p`$. Denote their entries by $`a_i,b_j,c_k`$ for $`i,j,k\in\mathbf F_p`$. Assign one lift in $`\mathbb Z/p^2`$ to each index in each of the three arrays. Write $`e_{ijk}=1`$ if their lifted indices fail to sum to zero, and zero otherwise. All sums over triples of indices in this section and the next are restricted to $`i+j+k=0`$ in $`\mathbf F_p`$.

Put

```math
\begin{aligned}
  S&=\sum_i a_i+\sum_j b_j+\sum_k c_k,\qquad
    t_{ijk}=a_i+b_j+c_k,\\
  Q_e(t)&=F(t)+e\mathbf1_{\{t>0,\ t\ {\mathrm{odd}}\}},\qquad
    L=\sum_{i+j+k=0}Q_{e_{ijk}}(t_{ijk}).
\end{aligned}
```

Call an array balanced if its entries differ by at most one. For a balanced array define its center as follows. For a constant array use the lifted center of the full set of its indices. Otherwise take the mean of the indices of maximum entries. Taking the mean of the complementary set of indices gives the same answer.

**Lemma 3.** We have $`L\ge F(S)`$. At positive odd $`S`$, equality implies that the arrays are balanced and their centers sum to zero in $`\mathbf F_p`$.

### The reduction to four cases

For $`S\le0`$ there is nothing to prove. Induct on positive $`S`$, freely allowing arbitrary integer entries. We can suppose $`L\le F(S)`$. For all integers $`t`$,

```math
Q_e(t)-Q_e(t-2)\ge t-1. \tag{5}
```

If $`S>2p`$, subtract two from every entry of one array. By (5) the decrease is at least $`pS-p^2=F(S)-F(S-2p)`$. This gives the result by induction including the assertion at odd equality, since the shift preserves balance and centers.

Now $`1\le S\le2p`$. Subtract two from just one entry $`a_i`$. The decrease is at least

```math
S+p(a_i-\bar a)-p
```

where $`\bar a=p^{-1}\sum_i a_i`$ is the real mean. By induction it is at most $`F(S)-F(S-2)=S-1`$. Consequently every entry is at most its array mean plus $`1-1/p`$. In each array the maximum is therefore the ceiling of its mean, and the sum of the deficits from the maximum is at most $`p-1`$.

Write $`M`$ for the sum of the three maxima and $`u_i,v_j,w_k`$ for the nonnegative deficits. Then

```math
t_{ijk}=M-u_i-v_j-w_k,\qquad
S=pM-\sum_i u_i-\sum_j v_j-\sum_k w_k.
```

Hence $`1\le M\le4`$. We use $`A,B,C`$ for the index sets of maximum entries, of sizes $`a,b,c`$. For a first subscript $`A`$, for instance, use $`X_A`$ for the indices of deficit one, $`L_A`$ for those of deficit at least two, and $`l_A=|L_A|`$. Put

```math
L_0=l_A+l_B+l_C,\qquad
d_A=\sum_i(u_i-2)_+,\qquad D=d_A+d_B+d_C.
```

The upper bound on the sum of deficits in each array gives

```math
a\ge1+l_A+d_A \tag{6}
```

and cyclically. We abbreviate cyclic sums by $`\sum_{\mathrm{cyc}}`$.

### Case $`M=1`$

Only triples in $`A,B,C`$ matter. We have $`L=T(A,B,C)-J(A,B,C)`$ and $`S=a+b+c-2p-L_0-D`$. Lemma 2(1) proves the bound. At positive odd equality $`L_0=D=0`$ by strict increase of $`F`$ on positive integers. The centers required by that lemma are exactly the array centers.

### Case $`M=2`$

Put $`t=a+b+c-p=S+L_0+D`$. Here $`L\ge T(A,B,C)`$. If $`t\le2\min(a,b,c)`$ use Lemma 2(3). At positive odd equality there are no deficits above one, and the mean identity gives the desired assertion.

Otherwise suppose $`t>2a`$ by symmetry. Keep also the errors on $`X_A,B,C`$. Lemma 2 gives

```math
L\ge a(t-a)+F(t-2a-l_A)\ge F(t-l_A).
```

For the last inequality, if $`t-l_A\ge2a`$ use $`F(y)-F(y-2a)=a(y-a)`$ at $`y=t-l_A`$. Otherwise $`a(t-a)>a^2\ge F(t-l_A)`$. As $`a>0`$, positive odd equality forces $`l_A=0`$ and then $`t=S`$. The errors on $`X_A,B,C`$ attain equality at positive odd excess $`t-2a`$. By Lemma 2(1) the required centers sum to zero, using the common mean of a proper set and its complement.

### Case $`M=3`$

Now $`t=a+b+c=S+L_0+D`$. Keeping the cells with all three maxima and the cells with two maxima and one deficit of one gives

```math
L\ge ab+bc+ca-J(A,B,C)-\sum_{\mathrm{cyc}} T(L_A,B,C).
\tag{7}
```

Indeed a triple of maxima contributes $`2+e`$ and occurs three times in the pair count. Triples with just two maxima contribute one when the other deficit is one.

Suppose $`a,b,c`$ are triangular. By Lemma 2(2) the first four terms of (7) give at least $`F(t)`$. We show that

```math
\sum_{\mathrm{cyc}} T(L_A,B,C)\le F(t)-F(t-L_0).
\tag{8}
```

The estimate (4) applies since $`l_A<a\le b+c`$. The wrap term $`(l_A+b+c-2p)_+^2`$ is at most $`(l_A-l_B-l_C)_+^2`$. At most one such term is positive and their sum is at most $`\sum_{\mathrm{cyc}}(l_A-l_B)^2`$. Write $`m`$ for the number of positive $`l_A,l_B,l_C`$. Applying (4) just for these positive sizes, four times the right side of (8) minus four times its left side is at least

```math
2\sum_{\mathrm{cyc}}a l_A +\sum_{\mathrm{cyc}} l_A^2 -L_0^2
  -\sum_{\mathrm{cyc}}(l_A-l_B)^2-m
  -\mathbf1_{t\ {\mathrm{odd}}}+\mathbf1_{t-L_0\ {\mathrm{odd}}}.
```

The first four terms reduce to $`2\sum_{\mathrm{cyc}}(a-l_A)l_A\ge2L_0`$. Thus (8) holds, with strict inequality if $`L_0>0`$ and $`t-L_0`$ is odd. Since $`t-L_0\ge S`$, at positive odd equality $`D=L_0=0`$ and Lemma 2(2) gives the required center identity.

If the sizes are not triangular suppose $`a>b+c`$. Use $`A,B,C\cup X_C`$ and $`A,B\cup X_B,C`$, counting a triple of maxima twice. Also use the errors on $`A,X_B,X_C`$. Intersecting the first and third sets for each fixed element of $`B`$ in the first count, and similarly for the second, gives by Lemma 2(1)

```math
\begin{aligned}
  L&\ge b(a-l_C)+c(a-l_B)+F(a-b-c-l_B-l_C)\\
  &=(b+c)h+b l_B+c l_C+F(h-b-c),\qquad h=a-l_B-l_C.
\end{aligned}
```

Here $`h>0`$ by (6). This is at least $`F(h+b+c)`$. Indeed for $`h\ge b+c`$ use the same difference identity as before. For $`h<b+c`$ the omitted square term is at most $`(l_B+l_C)^2/4`$ and is more than covered by $`b l_B+c l_C`$, by (6). Since $`h+b+c\ge S`$, positive odd equality requires $`L_0=D=0`$. Now $`a-b-c`$ is positive odd and we get the center assertion from $`A,X_B,X_C`$.

## 4. The fourth case

Here $`M=4`$ and $`p<S\le2p`$. Clip all deficits at two and denote by $`t'`$ the resulting entries of the triple table. Write

```math
S_0=S+D=p+a+b+c-L_0,\qquad
H_A=\{i:u_i\ge3\},\qquad h_A=|H_A|,
```

so $`h_A\le\min(l_A,d_A)`$, and similarly for $`B,C`$. Put

```math
m=\frac{S_0+S}{4}>\frac p2.
```

### The parity count

First use just $`\sum F(t')`$. Here $`-2\le t'\le4`$, so

```math
4\sum F(t')=\sum (t')^2-\#\{t'\text{ odd}\}-4T(L_A,L_B,L_C).
\tag{9}
```

An odd entry is a triple meeting an odd number of $`X_A,X_B,X_C`$. We can replace any two of these three sets by their complements without changing the parity test. Call the three chosen sets $`Y_A,Y_B,Y_C`$ and their sizes $`y_A,y_B,y_C`$. Choose the original three sets if their sizes are triangular. Otherwise retain the largest and complement the other two. In that case the new total exceeds $`2p`$, so the new sizes are triangular.

On the plane of triples each pair of indices is uniform and independent under the uniform distribution. Expanding squares and the parity test gives

```math
\begin{aligned}
  \sum(t')^2&=S_0^2+\sum_{\mathrm{cyc}}\big(y_A(p-y_A)+4a l_A\big),\\
  \#\{t'\text{ odd}\}
  &=p\sum_{\mathrm{cyc}} y_A-2\sum_{\mathrm{cyc}}y_A y_B+4T(Y_A,Y_B,Y_C).
\end{aligned}
```

Indeed the single-array variance contribution is $`p(a+l_A)-(a-l_A)^2`$. It equals the indicated expression for either choice of $`Y_A`$. Add to (9), after division by four, the errors $`T-J`$ on the chosen triple of sets. Lemma 2(2) yields

```math
\sum F(t') + T(Y_A,Y_B,Y_C)-J(Y_A,Y_B,Y_C)
\ \ge\ F(S_0)+\sum_{\mathrm{cyc}}a l_A-T(L_A,L_B,L_C). \tag{10}
```

Here $`\sum y_A`$ has the same parity as $`S_0`$.

### Comparing with the actual cells

The basic cost $`F(t')`$ can exceed $`F(t)`$ only when a deficit of at least three is accompanied by two zero deficits. Its excess there is one. The error count in (10) must also be restricted to positive odd entries of the original table.

With the original $`X_A,X_B,X_C`$, every counted error is at $`t=1`$. The total deduction from the left side of (10) is at most

```math
\sum_{\mathrm{cyc}} h_A\min(b,c)\le mD.
```

To see the inequality, put $`z=\min(b,c)`$. Since $`l_B\le p-b`$ and $`l_C\le p-c`$, we have $`S_0\ge p+4z-2p=4z-p`$ by (6). Use $`S>p`$.

Suppose instead we retain $`X_A`$ and complement $`X_B,X_C`$. The counted errors now have one index in $`X_A`$ and the other two in $`B\cup L_B,C\cup L_C`$. Discard all with both other indices in $`L_B,L_C`$, and also those on $`X_A,H_B,C`$ or $`X_A,B,H_C`$. The remaining errors are at $`t=1`$ or $`3`$. Combining the discarded cells with the basic deductions, the total deduction is at most

```math
h_A\min(b,c)+ h_B c + h_C b + l_B l_C.
```

Indeed in the $`H_B`$ term the first index is in $`A`$ or $`X_A`$, disjoint, and for each fixed pair from $`H_B,C`$ it is unique. Use the same argument for $`H_C`$.

We have $`S_0\ge2c+d_A+d_B`$ since $`c+l_C\le p`$ and (6) holds. Thus

```math
h_B(c-m)\le h_B d_C/4
  \le l_B l_C/4+p(d_C-h_C)/4.
```

Interchange $`B,C`$ for the other term. Using $`m>p/2`$, the total deduction in this case is at most $`mD+3l_B l_C/2`$.

In both cases $`L`$ is bounded below by the right side of (10) less the deduction. In the second case combine the $`l_B l_C`$ part of the deduction with the triple term more precisely. The discarded triples from $`X_A,L_B,L_C`$ and the triples on $`L_A,L_B,L_C`$ together number at most $`l_B l_C`$ by disjointness. Thus in that case

```math
L\ge F(S_0)-mD+\sum_{\mathrm{cyc}}a l_A-3l_B l_C/2.
```

In the first case the same inequality holds since $`T(L_A,L_B,L_C)\le l_B l_C`$. Now $`F(S_0)-mD\ge S^2/4-1/4`$, and by (6)

```math
\sum_{\mathrm{cyc}}a l_A-3l_B l_C/2\ge L_0.
```

Integrality gives $`L\ge F(S)`$, strictly if $`L_0>0`$.

At positive odd equality all deficits are at most one. Then $`S=p+a+b+c\le2p`$. The sizes of the original $`X_A,X_B,X_C`$ have total at least $`2p`$, are triangular, and are odd in total. They are nonempty proper sets since $`a,b,c\ge1`$ and $`a+b+c\le p`$. Equality in (10) requires equality in Lemma 2(2) on those three sets, proving the assertion about centers. This finishes Lemma 3.

## 5. Induction on the modulus

At $`N=1`$ the two claims are immediate. Take $`N=pM`$ and the sections $`A_i,B_j,C_k`$ of Section 1. When $`i+j+k=0\bmod p`$, let $`h=(i+j+k)/p`$ using the representatives from zero through $`p-1`$. The child loss is $`E_M(A_i,B_j,C_k+h)`$. Indeed the required child sum is $`-h`$, at both moduli. Its excess is

```math
t=|A_i|+|B_j|+|C_k|-2M.
```

The loss is at least $`F(t)`$. At positive odd $`t`$, for equality we must have

```math
\lambda_M(A_i)+\lambda_M(B_j)+\lambda_M(C_k)+h=0
  \quad\text{in }\mathbf F_p
```

by induction and translation. All sections in such a cell are nonempty. Accordingly give index $`i`$ of the first array the lift $`i+p\lambda_M(A_i)`$, and use the same rule for the other two arrays, taking arbitrary labels on empty sections. Failure of this equation is exactly an error in the three lifted indices, costing at least one extra unit at positive odd $`t`$.

Apply Lemma 3 to the three arrays of child sizes, subtracting $`2M`$ throughout the third array. Their total is $`S`$, so the theorem's lower bound follows. At positive odd equality each array is balanced. For a nonconstant balanced array, $`\sum i |A_i|/a`$ modulo $`p`$ is the mean on the maximum indices since $`\sum_i i=0`$ in the field. For a constant array the lifted center in Lemma 3 is exactly the second rule in Section 1. Thus the center identity from that lemma gives (1), closing the induction.

## 6. The prime two

Use the same decomposition, but record **twice** the center, $`\theta_N(A)\in\mathbb Z/4`$. Its parity is $`|A|-1\bmod2`$ and translation by $`d`$ increases it by $`2d`$. At $`N=1`$ take twice the only element. For $`N=2M`$ use the following rules when the two counts differ by at most one.

* For $`|A|=2m+1`$ set $`\theta_N(A)=2(i+m)`$ where $`i`$ is the index of the larger count.
* For $`|A|=2m>0`$ set $`\theta_N(A)=1+\theta_M(A_0)+\theta_M(A_1)`$.

These rules have the stated parity. They obey the translation law, since adding one in the second rule interchanges the two children and translates one by one. For unbalanced counts use a fixed representative of each translation orbit as in Section 1, assigning it the required parity and extending by translation.

We prove the bound together with the assertion that at positive odd equality the counts differ by at most one in each list and the three doubled centers sum to zero modulo four. At $`N=1`$ this is immediate. At $`N=2M`$ the four child entries are

```math
t_{ijk}=a_i+b_j+c_k-2M,\qquad i+j+k=0\bmod2.
```

Their sum is $`2S`$. The total cost is at least the sum of their $`F`$ values. At any positive odd entry a further error is forced if

```math
(i+\theta_M(A_i))+(j+\theta_M(B_j))
  +(k+\theta_M(C_k))\ne0\pmod4 \tag{11}
```

by the child assertion and translation as in Section 5.

We can take $`S>0`$. The function $`F`$ is discretely convex, with successive differences $`\max(0,\lfloor t/2\rfloor)`$ from $`t-1`$ to $`t`$. If $`S=2r`$ the sum is at least $`4F(r)`$, sufficient when $`r`$ is even. When $`r`$ is odd we need one more. Unless all entries equal $`r`$, strict convexity at $`r`$ gives this. If all are $`r`$, each pair of child counts is equal by summing over the two triples with a given index. Hence in each of the three parentheses in (11) the two possible values have opposite parity. All four sums cannot vanish. Indeed subtracting the equation at $`(0,0,0)`$ from the other three would make the three odd increments pairwise negatives modulo four.

For $`S=2r+1`$ the sum is at least $`2F(r)+2F(r+1)=F(S)`$. For equality only the following multisets of entries are possible, by the successive differences and their fixed total.

1. Two $`r`$ and two $`r+1`$.
2. One $`r-1`$ and three $`r+1`$ when $`r`$ is even.
3. One $`r+2`$ and three $`r`$ when $`r`$ is odd.

This includes $`r=0`$ since four integers at most one with sum two are all at least minus one. For each index the corresponding marginal sum minus the opposite one is twice the difference of the two child counts. Thus all three pairs of counts are balanced.

In the first case the two entries equal to $`r+1`$ share one index, say in $`A`$. The $`A`$ counts differ by one and the $`B,C`$ counts are equal in each list. Take the two positive odd entries. They share an $`A`$ index $`i`$. Adding the two vanishing sums from (11) gives

```math
2(i+\theta_M(A_i))+\theta_N(B)+\theta_N(C)=0\pmod4.
```

The first term is $`\theta_N(A)`$ whether $`i`$ selects the larger or smaller child, by the child parity formula.

In the other cases write the three sizes as $`2m_A+1,2m_B+1,2m_C+1`$. The three indices of the larger counts have odd sum in case 2, since they are opposite to the indices of the unique minimum. In case 3 their sum is even, since they are the indices of the unique maximum. In either case their sum has parity $`r+1`$. Also $`m_A+m_B+m_C=N+r-1`$ has that same parity. This gives the required center identity and completes the proof.

## 7. Reproducible small cases

The [independent checker](check.cpp) handles $`N=2,3,4,5,7,8,9`$. It sorts the three sizes, tests positive excess, and reduces the first two input lists by translations. Translate the third by the negative sum of the two shifts. We can also apply a common unit dilation to minimize the first list lexicographically. For each possible output residue, the best lift is a most frequent negative sum of the input pair at that residue. The cost is the total frequency less that maximum. Sorting these costs optimizes over the choice of output residues at every size.

The program checks attainment, retains every minimizing choice at positive odd excess, and tests the balance and center conditions, including every common unit dilation. It tests 33,429,333 normalized input pairs, 51,108,149 choices of the third size, and 17,746 normalized triples at odd equality.

**Further question.** At positive odd equality, if all three sizes are at least two, must the sections be progressions of common unit step with their centers summing to zero upstairs? For an even length this convention counts the center as the start plus the step times half the length minus half a step. The three half-step offsets together give an integer because the total size is odd. This property holds throughout the check. It is proved in this repository at [excess one](../lifts/) and for [full sections of odd order](../minimum-carries/). The present proof does not establish it in general.

```sh
c++ -O3 -std=c++20 check.cpp -o ./check-tables
./check-tables
```

OpenAI Codex and collaborating AI agents developed the proof and checks under human direction. The proof has no formal verification. The [repository license](../../../LICENSE) covers the code and excludes the written mathematics.
