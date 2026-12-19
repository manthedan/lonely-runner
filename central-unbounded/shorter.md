# A cutoff from one-step and two-step paths

[Main results and proof index](README.md)

This strengthens [the cubic cutoff](strict.md). A one-step or two-step path gives an entry in the [weighted matrix obstruction](matrix.md). The argument uses the two-prime version of that obstruction on seven rows.

**Theorem.** In [the central score theorem](polynomial.md#1-statement), replace the lower bound on the triple height $`D`$ by $`D>N^{82418/29689+\xi}`$ with any fixed $`\xi>0`$. Then the total expectation is still $`o(1)`$. There is no absolute height assumption.

## 1. The path alternatives

Write $`d=82418/29689+\xi`$, $`\Delta=3-d`$, taking $`0<\xi<1/100`$ without loss. Follow [the polynomial proof](polynomial.md) through §5. In §2 use $`H(x_j,x_k)\ge D/(2h)`$ as in [the cubic comparison](strict.md#1-the-two-limiting-cases). Thus the comparison with $`N^{1+o(1)}`$ and (3) there has a fixed power margin. We will exclude a large light family for each fixed $`\zeta>0`$. The list conclusion, entropy and regrouping of the polynomial proof then finish the theorem unchanged.

Suppose a large light family exists and keep the parameters from §§5–6 of that proof. Put $`Z=H^\sigma`$. Require also $`1/\log(2+S)=o(\sigma)`$ in the slow choice of [the local factor thresholds](../freeze/recovery.md#2-divisors-and-the-choice-of-local-factors). This is permitted by taking the upper threshold to zero sufficiently slowly. Write $`[a]=\log_N|a|`$ and take limiting exponents along subsequences. Denote the two moving roles by $`y,z`$ and write

```math
\alpha=[h],\quad g=1-\alpha,\quad
\delta_v=[J_v],\quad E_v=1-\delta_v,\quad E=\min(E_y,E_z)=1-\delta,
```

```math
\rho=[r_y],\quad \tau=[r_z],\quad R=\rho+\tau,\quad
B_0=\max(R,2(E-g)).
```

Here $`J_v`$ are the class-size bands of §5, and $`r_v`$ are the signed residuals there. In particular $`0\le \rho,\tau\le\alpha\le1`$ and $`0\le E_v\le1`$ at the limit. Formula (9) of §6 becomes, uniformly in occupied components,

```math
[M_* L]\ge m-o(1),\qquad
m=d-2+2g+R=1-\Delta+2g+R. \tag{1}
```

For any fixed small $`\kappa>0`$ take the least $`k`$ with $`kB_0\ge E+\kappa`$ using the actual dyadic exponents as in §6. The same length-$`2k`$ comparison there, from a starting copy in any component on a side attaining $`E`$, gives

```math
[M_*L]\le E+k(2R-B_0)+o(1).
```

This also gives polynomial upper bounds on each $`M_*`$. For $`k\ge2`$ the right side is at most $`2g+\kappa+2R+o(1)`$ since $`(k-1)B_0<E+\kappa`$ and $`B_0\ge2(E-g),R`$. For $`k=1`$ it is at most $`2g+2R+o(1)`$ since $`E\ge-o(1)`$. Consequently $`R\ge1-\Delta>0`$ at the limit by taking arbitrarily small $`\kappa`$. In particular $`S\gg\log N`$ since $`|r_v|\le H`$. We now have $`Z=N^{o(1)}\to\infty`$, with $`\log N`$ and all divisor counts at any polynomial size bounded by $`Z^{o(1)}`$, by the ordinary divisor bound and our choice of $`\sigma`$.

Take $`k`$ least with $`kB_0>E`$ at the limit, realized by a sufficiently small fixed $`\kappa`$ in the preceding comparison. Since $`R>1/2`$ this gives two possibilities.

* For $`k=1`$,

```math
m\le E+2R-B_0,\qquad
2g+\delta\le\Delta,\qquad R\ge 1-\Delta+E. \tag{2}
```

The last bounds use $`B_0\ge R`$ and $`B_0\ge2(E-g)`$ respectively.
* For $`k=2`$,

```math
1-\Delta\le R\le B_0\le E,\qquad
E\le2g\le E+R-1+\Delta. \tag{3}
```

Indeed $`B_0\le E`$ and $`m\le E+4R-2B_0\le E+2R`$.

In both cases $`\delta\le\Delta`$ and $`m\ge3(1-\Delta)`$. In case $`k=2`$ interchange moving roles as necessary so that $`\delta_y=\delta`$. We no longer need a specified side to be light.

## 2. A matrix on the endpoint classes

Fix an anchor $`x`$ with total retained edge mass at least $`N Z^{-o(1)}`$, available by averaging after the last pruning in §5 of the polynomial proof. Keep all its components as separate blocks. Take paths of length $`k`$ starting at copies in side $`y`$, weighted by the product of the edge weights. For $`k=2`$ impose the successive gcd tests of §6 there. The starting total edge mass and at least $`Z^{-4}/2`$ available second-step mass give total path mass at least $`N Z^{-4-o(1)}`$. From either endpoint copy total path mass is at most one by the degree cap, dropping the gcd tests when necessary.

Rows are starting classes and columns are ending classes as in §5 there. Put $`v=z`$ for $`k=1`$ and $`v=y`$ for $`k=2`$. Use

```math
J_1=J_y,\quad J_2=J_v,\quad r=E_y,\quad s=E_v,\qquad
(p,q)=\begin{cases}
  (\rho,\tau)& k=1,\\
  (R,R)& k=2.
\end{cases}
```

These have the row and column count and degree bounds of [the matrix obstruction](matrix.md#1-statement). In either case $`m>p+q`$. For $`k=1`$ use (1), and for $`k=2`$ use $`R\le E\le2g`$.

Let $`A,B'`$ be the products of signed departing and arriving residuals along a path. They have exponents $`p,q`$ respectively, and $`(A,B')=N^{o(1)}`$ by (6) of the polynomial proof and the path tests. The path congruence is

```math
I(A q_i-(-1)^k B' q_j)\equiv0\bmod M_*,
```

where $`i,j`$ are the endpoint copies, $`q_i=F_i n_i`$, and $`I`$ is the product of interior $`F`$ factors. We have $`(I,M_*),(q_i,M_*),(q_j,M_*)\le N^{o(1)}`$ by §6 there. If $`L>1`$ then $`(-1)^k A q_i/(B' q_j)=1+O(1/L)`$.

Within each block fix $`d_1=(q_i,M_*),d_2=(q_j,M_*)`$ and $`(M_*,I e)`$ with

```math
e=(A d_1,B'd_2).
```

Indeed all three fixed quantities divide $`M_*`$ and $`M_*`$ is polynomial. Keep the most massive choice in each block, leaving at least $`N Z^{-5}`$ in total. We need only $`e=N^{o(1)}`$ and do not fix it. Put

```math
M=M_* /\operatorname{lcm}(d_1,d_2,(M_*,I e)),\qquad
  \frac{a}{b}=(-1)^k\frac{A d_1}{B'd_2}
```

in lowest terms with positive denominator. At a row or column take $`T_i=q_i/d_1`$ or $`T_j=q_j/d_2`$ using one representative of the respective class. These are units modulo $`M`$ since $`M`$ divides both $`M_*/d_1`$ and $`M_*/d_2`$.
The residues of the representatives modulo $`M`$ are common to the class. Their logarithms at $`L>1`$ vary by at most $`1/L`$. Thus (1) of the matrix obstruction holds, $`ML\ge N^{m-o(1)}`$, and the key condition there holds since $`M_*/M=N^{o(1)}`$ and $`d_1,d_2`$ are fixed within the block. Each pair of these classes gives a unique rational entry. Indeed by (1) of the obstruction its determinant with another candidate is divisible by $`M`$ and at most $`N^{p+q+o(1)}/L`$ in absolute value, impossible for a nonzero determinant. Sum all path weights with these classes at that entry.

## 3. Local and individual entry bounds

A prescribed divisor $`d`$ of $`a`$ forces $`d/(d,d_1)\mid A`$. For fixed ending copy, count backwards over the path. Distributing $`d/(d,d_1)`$ across the departing residuals has at most $`N^{o(1)}`$ possibilities, and these residuals are the opposite ones when moving backwards. Applying the opposite cap $`1/d'`$ at each step gives a total at most $`N^{o(1)}/d`$. Summing over the column copies gives the column divisor bound. In exactly the same way at a fixed row we have the bound $`J_1 N^{o(1)}/d`$ for $`d\mid b`$.

Moreover for any fixed $`\epsilon>0`$ and any nonzero integer $`D'`$ of fixed polynomial size, if $`(D',ab)\ge N^\epsilon`$, one of the at most four residuals has gcd with $`D'`$ above $`H^\eta`$. Here use $`d_1,d_2=N^{o(1)}`$ and $`\eta\to0`$. At a specified step starting from either side, such a gcd has at most $`Z^{o(1)}`$ possible values and each costs at most $`Z^{-100}`$ by the local caps since $`H^\eta\ge Z^{100}`$ eventually. Other steps cost at most one. This proves the final local hypothesis of the obstruction, including at columns by reversing the paths.

Every entry therefore has weight at most

```math
N^{o(1)}\min(J_1 N^{-q}, J_2 N^{-p})
```

by the two opposite bounds. At $`k=1`$ it also has weight at most $`N^{o(1)}J_1 J_2 N^{-\alpha}`$ by the original pointwise bound and one triple per copy pair. At $`k=2`$ we have

```math
N^{o(1)} J_y^2 J_z N^{-2\alpha}.
```

In fact the fixed entry determines $`A,B'`$ up to $`N^{o(1)}`$ choices by the small gcd bound and the fixed $`d_1,d_2`$. Then both lists of signed residuals have only $`N^{o(1)}`$ choices. From the starting copy, the first pair of residuals specifies the middle class up to $`N^{o(1)}`$ choices as in §5 of the polynomial proof. Count its at most $`2J_z`$ copies, both endpoint copies and use the pointwise bound twice.

Consequently the entry exponent is at most $`1-r-s+t+o(1)`$ for

```math
t=\begin{cases}
  \min(g,r-p,s-q),&k=1,\\
  \min(1+\delta_z-2\alpha,r-R),&k=2.
\end{cases} \tag{4}
```

Counting all possible entries against the aggregate mass shows $`t\ge0`$.

## 4. Checking the parameters

Put $`\delta'=1-s`$. In both cases

```math
r,s\ge1-\Delta,\quad \delta+2t\le\Delta,\qquad
2(p+q)-m-r+2t\le \Delta-\delta'-2t. \tag{5}
```

For $`k=1`$ the middle bound follows from (2). For the last bound use $`p+q\le r+s-2t`$ and $`g\ge t`$ in (1). At $`k=2`$, (3) and (4) give

```math
1-\delta_z+t\le2g\le1-\delta-(1-R)+\Delta,\qquad
1-R\ge\delta+t.
```

Since $`\delta_z\le\delta`$ this proves the middle bound. For the last one use

```math
3R-1+\Delta-2g-r+2t
  \le\Delta-2\delta+\delta_z-2t\le\Delta-\delta'-2t.
```

Also $`m\ge d(p+q)/2`$. For $`k=1`$ use $`p+q=R\le2`$ in (1). For $`k=2`$ use $`p=q=R`$ and

```math
m-dR\ge(2-\Delta)(1-R)-\delta\ge0.
```

In both cases $`2p+q-m\le\Delta`$, since for $`k=1`$ this follows from $`p\le1`$ and for $`k=2`$ from $`2g\ge R`$. Thus

```math
q-r+4t+(2p+q-m)_+
  \le\delta+3t+\Delta\le5\Delta/2<m/3.
```

Finally take $`K=7`$. We have $`d>\rho_7=82418/29689`$ and $`r>2t`$. By (5) take $`u`$ slightly larger than $`\Delta-\delta'-2t\ge0`$. We use [the two-prime version](matrix.md#6-saving-one-residue-at-a-second-prime). Because $`p+q\le2`$ and $`m\ge d(p+q)/2`$, we have

```math
(\rho_6(p+q)/2-m)_+\le\rho_6-d
```

for our range of $`\xi`$. Thus the required strict inequality holds since

```math
s-8t-4(\Delta-\delta'-2t)-(\rho_6-d)
  =5d-11-66/23+3\delta'>0.
```

The obstruction applies in full, proving the theorem.
