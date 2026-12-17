# Four almost full stocks at cofactor two

[Main results and proof index](README.md)

The term "stock" refers to a collection of indexed copies. This note treats a conditional case of the critical length problem.

**Theorem A.** Along odd primes tending to infinity there is no zero-sum-free family of length $`4p-2`$ in $`\mathbb F_p^3\oplus C_2`$ having $`p-o(p)`$ copies of each of four **odd** terms whose projections, in some basis $`A,B,C`$, are

```math
A,\quad B,\quad C,\quad D=-C+m(A-B),\qquad m\ne0,1,-1.
```

The multiplier may vary arbitrarily with $`p`$. The proof uses no external stability theorem. In particular, the fourth stock need not be full and there can be unboundedly many terms outside the stocks.

## 1. An augmented minimal zero and the two carries

Suppose we have such a family. Every nonempty projected zero in it has odd mark sum, so no two are disjoint. Its length lies in $`[p+1,3p-2]`$. Indeed, $`3p-2`$ projected terms force a nonempty zero by the usual degree-$`3(p-1)`$ Boolean indicator of the three linear equations over $`\mathbb F_p`$. A shorter zero leaves $`3p-2`$ terms for another zero, a longer one contains a nonempty proper zero, also leaving a second zero. In particular, no projection occurs $`p`$ times.

Adjoin minus the total including its mark. The new tuple has length $`4p-1`$ and total zero. Every proper nonempty projected zero still has odd mark and length in $`[p+1,3p-2]`$, by complementing if needed. Choose stocks of sizes

```math
p-1-a,\quad p-1-b,\quad p-1-c,\quad p-1-d
```

in the four indicated odd terms. Write $`s=a+b`$, $`t=c+d`$, $`H=s+t+3=o(p)`$. There are $`H`$ exterior indices $`X`$, including the adjoined term. For a subset $`T`$ of $`X`$ write $`(x,y,z)`$ for the projected sum and put

```math
u=x+y,\qquad v=-z,\qquad w=-x
```

in the field. Brackets denote residues in $`[0,p-1]`$. For each $`k\in[0,p-1]`$ take the following correction counts in stock order

```math
A'=[w-mk],\qquad B'=[-u-A'],\qquad C'=[k+v],\qquad D'=k.
```

They cancel the projection. Only $`s+t`$ choices of $`k`$ at most ask for too many copies, since each count is a permutation. Except for those and the empty and full selections the corrected mark must be odd.

**Small representatives.** Both $`u`$ and $`v`$ have signed representatives $`o(p)`$, uniformly in $`T`$. To prove this, put $`L=[-u]`$, $`M=[v]`$. The parity of the total correction count is the parity of

```math
L+M+\mathbf 1_{A'>L}-\mathbf 1_{k\ge p-M}.
```

Consequently the inverse image under $`k\mapsto [w-mk]`$ of the interval $`[L+1,p-1]`$ differs on only $`o(p)`$ points from a cyclic interval, possibly the complement of $`[p-M,p-1]`$. If either interval length divided by $`p`$ stays bounded away from $`0,1`$, pass to a subsequence with both lengths divided by $`p`$ tending to the same $`\theta\in(0,1)`$. The absolute first Fourier coefficient with normalization $`1/p`$ of the cyclic interval tends to $`\sin(\pi\theta)/\pi`$. For the inverse image it is the absolute coefficient of the original interval at the frequency $`m^{-1}`$. If the signed frequency has unbounded magnitude along a further subsequence, the geometric sum bound gives limit zero. If the magnitude is a fixed $`j\ge2`$, the limit is $`|\sin(j\pi\theta)|/(j\pi)<\sin(\pi\theta)/\pi`$ by the strict triangle inequality for a geometric sum. This contradiction proves uniform smallness.

From now on $`u,v`$ denote those small signed integers. They are additive as ordinary integers on disjoint exterior subsets, since each addition has error $`o(p)`$ divisible by $`p`$. Their total absolute sums on individual positions are $`o(p)`$, by taking all positions of each sign. The total zero gives

```math
u(X)=s+2,\qquad v(X)=d-c,\qquad
w(X)\equiv-a-1-m(d+1)\pmod p.
```

Define integral carries $`q,r`$ by

```math
A'+B'=pq-u,\qquad C'-D'=pr+v.
```

For $`p-o(p)`$ choices of $`k`$ the counts are allowed and $`q=1,r=0`$. Hence the exterior mark of $`T`$ equals $`u+v`$ modulo two. It follows that every proper nonempty allowed correction has $`q+r`$ odd. Here $`q\in\{0,1,2\}`$ and $`r\in\{-1,0,1\}`$. At the empty correction both vanish. For the full selection $`q=2,r=0`$.

The following statements make the carry restrictions precise.

* If $`u\le0`$ then for each $`A'\in[0,-u]`$ the choice $`B'=-u-A'`$ is available. The corresponding $`k`$ has a signed representative $`K=o(p)`$ uniformly, since otherwise $`C',D'`$ are available and $`r=0`$, which is forbidden for $`q=0`$. Write $`L'=K+v`$. At every nonempty $`T`$ in this test,

```math
(K<0\text{ or }L'<0),\qquad (K\ge-d\text{ or }L'\ge-c). \tag{1}
```

Indeed if both are nonnegative, or if both are below their negative deficit thresholds, then $`C',D'`$ are both available with $`r=0`$.
* If $`v\ge d+1`$, choose $`K=-d-1-j`$ with $`0\le j\le v-d-1`$, so $`D'=p+K`$ and $`C'=K+v`$ are available and $`r=-1`$. Then the signed representative $`\alpha`$ of $`w-mK`$ lies in

```math
[-\max(a,u-1),\ \max(-1,b-u)]. \tag{2}
```

Indeed $`q=1`$ with both $`A',B'`$ available is precisely the interval
$`[\max(0,1+b-u),\min(p-1-a,p-u)]`$ for $`A'`$. Its complement yields (2).

## 2. All exterior $`u_i`$ are nonnegative

Write $`v_i^+=\max(v_i,0)`$, $`v_i^-=\max(-v_i,0)`$ and

```math
\sum_X v_i^+=d+\ell,\qquad \sum_X v_i^-=c+\ell.
```

Put $`Z=\{i:u_i\le0\}`$, $`g_i=-u_i`$ there and $`W=\sum_Z(1+g_i)`$. Since on its complement $`u_i\ge1`$, we have

```math
W\ge H-u(X)=t+1.
```

For each $`i\in Z`$ choose the smallest signed $`K_i`$ in the first carry test over $`0\le A'\le g_i`$. Let $`J`$ be the magnitude of the signed representative of $`m^{-1}`$. For $`g_i>0`$ all the admissible $`K`$ are uniformly $`o(p)`$, so their progression has literal step $`\pm J`$ and span $`Jg_i`$. Their maximum is at most $`-1+v_i^-`$ by (1). We can therefore write

```math
K_i=-1-g_i+v_i^--e_i,\qquad e_i\ge(J-1)g_i.
```

These choices add as integers over every subset of $`Z`$. Indeed their $`A'`$ values add to an available count for that subset. Each partial sum has signed residue $`o(p)`$ by the first carry test and the steps are $`o(p)`$, so it cannot wrap. Put $`E=\sum_Z e_i`$. The second condition in (1) for the full $`Z`$ gives

```math
-W-E+\sum_Z v_i^-\ge-d\quad\text{or}\quad
  -W-E+\sum_Z v_i^+\ge-c.
```

Thus

```math
t+1\le W\le t+\ell-E,\qquad E\le\ell-1. \tag{3}
```

In particular $`\ell\ge1`$.

Let $`M`$ now be the signed representative of $`m`$. With $`T=\{i:v_i>0\}`$ the second carry test gives $`\ell`$ successive values $`\alpha`$ in an interval of length $`o(p)`$. They differ successively by $`M`$, so $`|M|(\ell-1)=o(p)`$. If some $`g_i>0`$ this gives $`|M|(J-1)=o(p)`$, impossible since $`J\ge2`$ and $`|M|J\ge p-1`$. This proves the assertion.

In particular $`Z=\{u_i=0\}`$, and $`t+1\le|Z|\le t+\ell`$. Since $`0\le u(T)\le s+2`$, the interval in (2) has length at most $`s+2`$. Hence $`|M|(\ell-1)\le s+2`$ and $`\ell=O(H)`$. When $`\ell\ge2`$ this gives $`|M|\ell=O(H)`$.

## 3. Two integer corner sums

For a nonnegative deficit $`b_0`$ let

```math
P_{b_0}(x)=\binom{x+b_0}{b_0}
  =\frac{(x+1)\cdots(x+b_0)}{b_0!}.
```

It has integer values at all integers, is zero for $`-b_0\le x\le-1`$, and satisfies

```math
P_{b_0}(-b_0-1-x)=(-1)^{b_0}P_{b_0}(x).
```

When a stock count has signed representative $`x=o(p)`$ its validity is exactly $`P_{b_0}(x)\ne0`$ for all sufficiently large $`p`$. We use these **integer** weights, without reduction modulo $`p`$.

In these sums we count each exterior subset and vector of integer correction counts once. The choices among identical copies do not give extra multiplicities.

For $`q=0`$ one must have $`T\subseteq Z`$ and $`A'=B'=0`$. For every such $`T`$, set $`K=\sum_T K_i`$, $`L'=K+v(T)`$, so the signed counts are $`0,0,L',K`$. Define $`C_-`$ and $`C_+`$ to be the sums of

```math
(-1)^{|T|}P_d(K)P_c(L')
```

over the available selections with $`q=0`$ and $`r=-1,+1`$ respectively. By the parity restriction, apart from the empty selection these are the only nonzero terms. Since $`|Z|>t=c+d`$, the alternating sum over all subsets of $`Z`$ of this degree-$`t`$ polynomial vanishes. Thus

```math
1+C_-+C_+=0. \tag{4}
```

For $`r=-1`$ restrict first to $`D'\le p-1-d`$. Equivalently the second carry test lists the possible $`T,j`$, with $`0\le j\le v(T)-d-1`$. In particular $`C'`$ is available here, and (2) applies before we lift the other corrections. Set $`\beta=-u(T)-\alpha`$ with $`\alpha`$ from that test. The signed counts are $`\alpha,\beta,K+v(T),K`$. Sum

```math
(-1)^{|T|}P_a(\alpha)P_b(\beta)P_c(K+v(T))P_d(K). \tag{5}
```

Invalid counts give zero. Valid counts have $`q=0`$ or $`2`$. The former contribute $`C_-`$. The latter are exactly complements of the $`q=0,r=+1`$ selections, since complementation maps $`(q,r)`$ to $`(2-q,-r)`$. Each stock's signed count $`x`$ maps to $`-b_0-1-x`$. By the reflection identities and $`H+s+t`$ odd, these contribute $`-C_+`$. Hence (5) sums to $`C_--C_+`$. We will prove its sum is zero over the integers, contradicting (4).

## 4. Lifting the active corrections for $`r=-1`$

Let $`P=\{i:v_i>0\}`$, $`R=\{i:v_i=0\}`$, $`\tau_i=|v_i|`$, $`\epsilon_i=1-2\mathbf1_{i\in P}`$. Write $`T=P\triangle I`$, with indicators $`X_i=\mathbf1_{i\in I}`$. The active choices have

```math
\tau(I)+j\le\ell-1,\qquad j\ge0.
```

We have $`u(T)=u(P)+\sum_i\epsilon_i u_i X_i`$. Write $`A_0`$ for $`\alpha`$ at $`I=\varnothing,j=0`$. There are integer coefficients $`w_i'`$ giving the following affine expression for $`\alpha`$ on every active choice

```math
\mathcal A(X,j)=A_0+\sum_i\epsilon_i w_i' X_i+Mj.
\tag{6}
```

Indeed for $`\tau_i<\ell`$ take the small signed representative of $`w_i`$, which is $`O(H)`$ by comparing the active empty and singleton choices in (2). Moving through any prefix of an active set and then through successive $`j`$, the small representatives in (2) preclude wrapping. Coefficients with $`\tau_i\ge\ell`$ are arbitrary.

We want the identity

```math
\mathcal A(X,j)+\mathcal A(1-X,-d-1-j)=-a-1. \tag{7}
```

If $`\tau_i\ge\ell`$ for some $`i`$, adjust its unused coefficient to arrange (7). If $`|R|\ge s`$, we may change $`A_0`$ by a rational constant to arrange (7) **for the purpose of summing (5)**. Indeed the change to $`P_a(\mathcal A)P_b(-u(T)-\mathcal A)`$ has degree at most $`s-1`$, and alternating over all subsets of $`R`$ kills this change, as $`j,v(T)`$ and the other weights stay fixed.

It remains to prove (7) when all $`\tau_i<\ell`$ and $`|R|<s`$. Then $`\ell\ge2`$ and

```math
\sum_{i\notin R} (|v_i|-1)=t+2\ell-(H-|R|)\le2\ell-4. \tag{8}
```

We claim $`|Z\cap R|<3\ell`$. By (3) either $`\sum_Z v_i^+\ge d+1+E`$ or $`\sum_Z v_i^-\ge c+1+E`$. In the first case, among positive $`v_i`$ in $`Z`$, remove those with $`v_i-1-e_i<0`$. They cost at most $`E`$ total $`v_i`$. On the remaining set $`S`$ we have $`v(S)\ge d+1`$ and

```math
0\le L'(S)=\sum_{i\in S}(v_i-1-e_i)\le2\ell-4.
```

If $`|Z\cap R|\ge3\ell`$, adjoin $`L'(S)`$ of those indices having $`e_i=0`$, possible by (3). Each contributes $`K_i=-1`$ and lowers $`L'`$ by one. This gives available counts $`A'=B'=C'=0`$, $`D'=p-v(S)`$, forming a proper nonempty projected zero of length

```math
p-v(S)+|S|+L'(S)=p-\sum_{i\in S}e_i\le p,
```

a contradiction. In the other case exchange $`K,L'`$ and $`d,c`$ and negate $`v`$ throughout this argument. This proves the claim.

Thus only $`O(\ell)`$ indices outside $`Z`$ have nonzero $`v_i`$, by (8) and $`|Z|\ge t+1`$. Their total $`\tau`$ is $`O(\ell)`$ by (8). For indices of $`Z`$ we have

```math
\sum_{Z\cap P}K_i=-d+O(\ell),\qquad
\sum_{Z\setminus P}|K_i|=O(\ell).
```

Indeed $`|Z\cap P|=d+O(\ell)`$ by (8) and the positive total $`d+\ell`$, and the errors from $`e_i`$ sum to $`O(\ell)`$. For a negative $`v_i`$, $`|K_i|\le(|v_i|-1)+e_i`$. Every $`|K_i|=O(\ell)`$, so $`w_i'=M K_i`$ on $`Z`$, as these products are $`O(H)=o(p)`$.

On $`X\setminus Z`$ the total of $`\epsilon_i w_i'`$ is $`O(H)`$. Partition these indices into $`O(1)`$ groups of $`\tau`$-cost at most $`\ell-1`$, using that each cost is below $`\ell`$ and their sum is $`O(\ell)`$. Greedy consecutive groups suffice since consecutive full groups together cost at least $`\ell`$. Each group has signed sum $`O(H)`$ by (6) with $`j=0`$. Hence

```math
2A_0+\sum_i\epsilon_i w_i'-M(d+1)=O(H)+M(d+O(\ell))-M(d+1)=O(H).
```

This left side, which is the left side of (7), is congruent to $`-a-1`$ modulo $`p`$ by the total $`w(X)`$ and $`A_0\equiv w(P)+m(d+1)`$. Since $`H=o(p)`$, equality holds over the integers.

## 5. Reciprocal polynomial

With the choice just made put

```math
F(X,j)=P_a(\mathcal A(X,j))P_b(-u(T)-\mathcal A(X,j)).
```

This has total degree at most $`s`$. Since $`u(T)+u(X\setminus T)=s+2`$ and (7) holds, it satisfies

```math
F(1-X,-d-1-j)=(-1)^s F(X,j).
```

Here and below the indicators $`X_i`$ are distinguished by their indices from the exterior index set $`X`$.

The sum (5) is $`(-1)^{|P|+d}`$ times the coefficient of $`z^{\ell-1}`$ in

```math
G(z)=\frac{1}{(1-z)^{c+1}}
\sum_{I\subseteq X}(-1)^{|I|}z^{\tau(I)}
\sum_{j\ge0}\binom{d+j}{d}z^j F(\mathbf1_I,j).
```

Indeed $`P_d(-d-1-j)=(-1)^d\binom{d+j}{d}`$, and $`P_c(\ell-1-\tau(I)-j)`$ is supplied by the prefactor.

This is a polynomial over $`\mathbb Q`$. By linearity take a monomial $`\prod_{i\in J}X_i`$ times $`\binom{j}{r}`$, with $`|J|+r\le s`$. The denominator is $`(1-z)^{c+d+2+r}`$, by the binomial series, and the numerator includes $`\prod_{i\notin J}(1-z^{\tau_i})`$. This either vanishes or supplies at least $`H-|J|\ge c+d+3+r`$ factors $`1-z`$.

Inverting $`z`$ in the inner rational series replaces $`j`$ in $`F`$ by $`-d-1-j`$ and multiplies by $`(-1)^{d+1}z^{d+1}`$. To check this, generate powers of $`j`$ with $`z\,d/dz`$ on $`(1-z)^{-d-1}`$ and use that inversion negates this operator. Inverting the prefactor and complementing $`I`$ then give

```math
G(1/z)=(-1)^{H+c+d+2+s}z^{c+d+2-\tau(X)}G(z)
  =-z^{-2(\ell-1)}G(z).
```

The central coefficient vanishes in characteristic zero. Thus $`C_-=C_+`$ as integers, contradicting (4). This proves Theorem A.
