# The lower bound for the relation height

[Main results and proof index](README.md)

Use the hypotheses of Theorem 2 in [the upper height bound](../height-cap/README.md). We call a subfamily large if its weight is at least $`N^{2-o(1)}`$. Write $`[d]`$ for the limiting value of $`\log_N|d|`$ on simultaneous dyadic bands, taking subsequences as necessary. Finitely many such restrictions on polynomially bounded integers cost subpower factors. Assume

```math
\mu=[D]>5/2,\qquad \alpha=[h].
```

We prove the lower bound $`\alpha\ge F(\mu)`$ of Theorem 1 and give the exact formula for $`F`$ in §3.

## 1. Varying the number of rows

The [determinant lemma](../height-cap/determinant.md) has limiting thresholds

```math
b_j=\sum_{i=0}^{\lfloor j/2\rfloor}(-1)^i\binom ji(j/2-i)^{j-1},
  \qquad \rho_j=\frac{j}{j/2-(j-1)!/(2b_j)}.
```

Thus, for a common projective class modulo a modulus of exponent $`u`$, a strict inequality $`\mu+u>\rho_j\alpha`$ suffices on $`j`$ rows. As in the lemma, first choose a sufficiently large fixed even degree parameter. Put

```math
t=1-\alpha,\qquad L=2\alpha+1-\mu.
```

For fixed $`k\ge4`$ with $`\mu>\rho_k\alpha`$ define

```math
s_k(u)=\min\big(\{k-2\}\cup
\{j-2:4\le j<k,\ \mu+u>\rho_j\alpha\}\big).
```

**Necessary condition.** On every large family as above,

```math
\boxed{\displaystyle kt+\int_0^L s_k(u)\,du\ \ge1.} \tag{1}
```

We detail the modifications to [the eight-row proof](../height-cap/main.md), including those needed for $`5/2<\mu\le11/4`$.

**Prime factors and weights.** Write $`G=\gcd(x,y,z)`$ and $`X=x/G,Y=y/G,Z=z/G`$. Put $`A=a,B=b,C=-c`$ so $`AX+BY=CZ`$. Apply the [one-prime proof](../high-primes/main.md) and the [cofactor estimates](../prime-cells/cells.md) on large families. As explained in [the reduction to a large family](../height-cap/main.md#1-reduction-to-a-large-family), their fixed-margin arguments allow this restriction even if our family has weight $`o(N^2)`$. We retain the subpower gcd bounds there. We have $`L\ge0`$, hence $`\alpha\ge(\mu-1)/2>3/4`$, and

```math
|i|=p_i s_i,\quad [p_i]>1/2,\quad [s_i]=\gamma_i
  \quad(i=a,b,c),
```

with distinct primes. If all $`\gamma_i`$ are positive, [the cofactor determinant](../prime-cells/determinants.md) gives $`\max_i\gamma_i\le L/2`$. Otherwise [cofactor comparison](../prime-cells/iteration.md) gives $`\max_i\gamma_i\le t`$. Thus always $`\max_i\gamma_i<1/4`$.

Relabel once so $`\gamma_c`$ is smallest. Scale the weights by a common factor $`N^{\alpha-o(1)}`$ to obtain $`0\le g=g(x,G,y,z)\le1`$ of total at least $`N^{2+\alpha-o(1)}`$. We use (2) of [the same reduction](../height-cap/main.md#1-reduction-to-a-large-family), with $`R_c\ge\mu-2>1/2`$,

```math
\begin{aligned}
  \sum_{y:\ n\mid B}g &\le N^{\alpha+o(1)}/n,\\
  \sum_{y:\ p_c=p}g &\le N^{\alpha-R_c+\gamma_c+o(1)},\\
  \sum_{z:\ p_b=q,\ p_c=p}g &\le N^{o(1)}.
\end{aligned}\tag{2}
```

The first is the hypothesis and the second is the coefficient load bound. For the third, if $`\gamma_c=0`$ use the opposite divisor bound with $`p`$. Otherwise the [iteration](../prime-cells/iteration.md) gives only subpower many choices of $`s_a,s_b`$ at fixed $`x,y,p`$. Now $`B`$ has subpower many choices, and $`A/s_a`$ is fixed modulo $`p`$ given $`s_a,B`$ since $`p\nmid Xs_a`$. Its size exponent is at most $`[p]`$, so this leaves subpower many choices of $`A`$. Then $`Z`$ divides the nonzero $`AX+BY`$. This verifies the use of (2) throughout our range.

## 2. Proof of (1)

If (1) fails, choose $`U>L`$ sufficiently close to $`L`$ and a fixed partition

```math
0=u_0<u_1<\dots<u_m=U,\qquad
S=\sum_{i=1}^m(u_i-u_{i-1})s_k(u_{i-1}),\qquad kt+S<1.
```

This is possible by left sums, including when $`L=0`$. Choose distinct primes $`\ell_i`$ of exponents $`u_i-u_{i-1}`$ by averaging as below, and set $`Q=\prod_i\ell_i`$.

At fixed $`x,G`$, the rows are $`y`$, columns are $`z`$, and occupied positions have slope $`R=B/C`$. On an ordered tuple of rows, repetitions allowed, use common columns with all entries positive. Normalize the slopes by dividing by the first one.

**Class count.** Assume $`X`$ and all $`B,C`$ in use are units modulo $`Q`$. For $`k-1`$ fixed rows there are at most $`N^{S+o(1)}`$ classes of normalized slopes modulo $`Q`$. Indeed, fix their class modulo all previous primes at step $`i`$. For $`s_k(u_{i-1})=k-2`$ the trivial bound $`\ell_i^{k-2}`$ suffices. Otherwise write $`j=s_k(u_{i-1})+2`$. On any $`j`$ rows including the first, the previous modulus gives the determinant lemma with exponent $`u_{i-1}`$. The homogeneous equation becomes a nonzero equation on the $`j-1`$ remaining variables upon setting the first variable to one. Use primitive coefficients so it stays nonzero modulo $`\ell_i`$. Its degree is bounded.

Now use the [monomial reduction](../height-cap/classes.md). For each $`(j-1)`$-subset of the $`k-2`$ variables we have one such equation. Reduce by their leading monomials and by the field equations $`T^{\ell_i}-T`$. A surviving monomial has at most $`j-2`$ exponents at least the common degree bound, and every exponent is below $`\ell_i`$. Thus $`O(\ell_i^{j-2})`$ monomials span the functions on the solutions, by polynomial interpolation and reduction in a monomial order. Multiplication over the steps proves the class count.

**Recovering the last row.** For $`k`$ rows, the determinant lemma with modulus one gives one nonzero homogeneous integer equation on all common columns, with bounded degree and coefficient height polynomial in $`N`$. At each incidence of these rows with a common column, take a partial derivative of minimal order nonzero there over the rationals. Undo its last differentiation in position $`i`$ to get an equation vanishing there with nonzero $`i`$-th derivative.

Incidences weighted by the product of their $`k`$ entries have total at least $`N^{2+k\alpha-o(1)}`$ by the power mean over $`x,G,z`$, with only subpower many $`G\mid x`$. At a given incidence only boundedly many primes in each prescribed dyadic range destroy a unit condition on $`X,B,C`$ or on the nonzero rational derivative value of polynomial height. Averaging therefore allows distinct primes retaining a constant fraction of the incidence weight. Keep one common position $`i`$ at constant cost and permute it to the last row. As in [the recovery argument](../height-cap/main.md#2-rectangles-of-triples), homogeneity preserves both tests after normalization. Given all row labels and the class on the first $`k-1`$ rows, only boundedly many last residues modulo $`Q`$ remain. Indeed at each prime take the roots of all nonzero specializations from the bounded derivative list and combine by the Chinese remainder theorem.

**Grouping.** Group by $`x,G`$, the first $`k-1`$ row labels and their class. There are at most $`N^{k+S+o(1)}`$ groups. In one group write $`a_z`$ for the product of the first $`k-1`$ entries in column $`z`$ in that class, zero elsewhere. For each last row $`y`$ choose one normalized residue maximizing retained incidence weight there. Set $`b_{yz}=g(x,G,y,z)`$ at the retained incidences, zero elsewhere. Write

```math
A_0=\sum_z a_z,\qquad D_0=\sum_{y,z} a_z b_{yz}.
```

The sums of $`D_0`$ and $`A_0`$ over groups are respectively at least $`N^{2+k\alpha-o(1)}`$ and at most $`N^{2+(k-1)\alpha+o(1)}`$. The latter uses the first bound of (2) with $`n=1`$ and a unique class for each base incidence. Thus some group satisfies both

```math
D_0\ge N^{2-kt-S-o(1)},\qquad D_0\ge A_0 N^{\alpha-o(1)}. \tag{3}
```

Indeed the total $`D_0`$ failing either test is negligible for sufficiently slowly vanishing losses.

**Column comparison.** Cauchy in $`y`$ gives $`\sum_{y,z,z'}a_z a_{z'}b_{yz}b_{yz'}\ge D_0^2/N`$. Delete simultaneous repeats of both prime labels $`p_b,p_c`$ in the last row. The last bound of (2) charges $`D_0 N^{o(1)}`$, negligible by (3) and $`kt+S<1`$. At fixed remaining $`z,z'`$ the ratio $`R(y,z)/R(y,z')`$ has a prescribed residue modulo $`Q`$, given by the first row.

The [spacing calculation](../height-cap/main.md#3-looking-from-the-columns) bounds the sum of $`b_{yz}b_{yz'}`$ in this residue by $`N^{v+o(1)}`$, where

```math
v=\max(2\alpha-1+L-U,\ \gamma_b,\ \alpha-R_c+\gamma_c).
```

Indeed for different $`p_b`$ the bound there in each band $`E=[\gcd(B,B')]`$ has exponents $`E\le\gamma_b`$ and $`4\alpha-\mu-U-E\le2\alpha-1+L-U`$. For equal $`p_b`$ and different $`p_c`$ the ratio is unique since $`2\alpha+2\gamma_b<5/2<\mu`$. Its reduced denominator gives a bounded list for $`p_c`$, so (2) applies. These arguments only need the gcd and size conditions already retained. We have $`v<2\alpha-1`$ since $`U>L`$, $`2\alpha-1>1/2`$ and $`1-\alpha+\gamma_c<1/2<R_c`$. Hence

```math
D_0^2/(2N)\le A_0^2 N^{v+o(1)},
```

contradicting (3). This proves (1).

## 3. The exact envelope of these restrictions

For the first five row counts the determinant formula gives

```math
(\rho_4,\rho_5,\rho_6,\rho_7,\rho_8)
  =\left(\frac{16}5,\frac{1150}{383},\frac{66}{23},
  \frac{82418}{29689},\frac{2416}{893}\right).
```

For an eligible $`4\le k\le8`$ the left side of (1) is

```math
C_k=k(1-\alpha)+2L+\sum_{j=4}^{k-1}\min\big(L,(\rho_j\alpha-\mu)_+\big).
```

Use the smallest eligible $`k`$, meaning $`\mu>\rho_k\alpha`$. Every larger row count costs at least as much, since its integrand contains the option $`k-2`$ and all new options are larger. For $`k=4`$ this gives $`6-2\mu<1`$, so $`\alpha\ge\mu/\rho_4`$.

For $`5\le k\le8`$, in the region where $`k`$ is first eligible we have $`\mu/\rho_{k-1}\le\alpha<\mu/\rho_k`$. Every term under the sum switches to $`L`$ at $`\alpha=1/(\rho_j-2)`$, which within $`[0,1]`$ happens only at $`5/6`$ and $`383/384`$ for $`j=4,5`$. Thus $`C_k`$ has slope in $`\alpha`$ at least $`4-k+2(k-4)=k-4>0`$. At a switch of the first eligible row count the cost jumps up by $`1-\alpha`$.

Here is the least possible $`\alpha`$ allowed by (1), written $`F(\mu)`$. For each row the interval runs from the preceding right endpoint (initially $`5/2`$) to the listed endpoint. Adjacent formulas agree. The middle column gives the row count used on the open interval. An entry “switch” means the previous row count has just ceased to be eligible.

| Right endpoint | First eligible $`k`$ at the bound | $`F(\mu)`$ | Test |
|---:|---:|---:|---|
| $`96/37`$ | $`5`$ | $`\mu/\rho_4`$ | switch |
| $`47/18`$ | $`5`$ | $`(15\mu-30)/11`$ | $`C_5=1`$ |
| $`8050/3067`$ | $`5`$ | $`3\mu-7`$ | $`C_5=1`$ |
| $`8/3`$ | $`6`$ | $`\mu/\rho_5`$ | switch |
| $`101112/37331`$ | $`6`$ | $`(4\mu-8)/\rho_5`$ | $`C_6=1`$ |
| $`227502/83471`$ | $`7`$ | $`\mu/\rho_6`$ | switch |
| $`122407/44160`$ | $`7`$ | $`(5\mu-9)/(\rho_5+\rho_6-1)`$ | $`C_7=1`$ |
| $`18956140/6835749`$ | $`7`$ | $`(5\mu-10)/(\rho_6+1)`$ | $`C_7=1`$ |
| $`10425877/3759298`$ | $`8`$ | $`\mu/\rho_7`$ | switch |
| $`\beta_*=11366405/4097082`$ | $`8`$ | $`(6\mu-11)/(\rho_6+\rho_7)`$ | $`C_8=1`$ |

For verification, on each open interval substitute the displayed $`F`$ into $`C_k`$. In the equality rows all summands are affine throughout that interval, giving one. On a switch row the two costs $`C_{k-1}`$ and $`C_k`$ at $`\alpha=F`$ bracket one, the former taken from the left. These tests reduce to the two endpoints by affinity, and the branch and eligibility inequalities are affine as well. The [exact arithmetic check](check_frontier.py) gives the substitutions. At a boundary use the cost on the right in $`\alpha`$ and its left limit. Since $`L\ge0`$ at the tabulated bound, monotonicity proves the claim. The table is exact for (1) alone. It makes no assertion of attainability by triples.

Two useful consequences, also obtained by checking endpoints, are

```math
\begin{aligned}
  1-\alpha &\le \frac{3414235}{3108177}(\beta_*-\mu)
  <1.1(\beta_*-\mu) &&(5/2<\mu<\beta_*),\\
  1-\alpha &\le \frac{6}{\rho_6+\rho_7}(\beta_*-\mu)
  \le1.063(\beta_*-\mu) &&(10425877/3759298\le\mu\le\beta_*).
\end{aligned}
```

For a family in any fixed closed subinterval of $`(5/2,\beta_*]`$, violations of the bound $`\log_N h\ge F(\log_N D)`$ by a fixed positive margin have weight at most $`N^{2-\eta}`$ for some $`\eta>0`$. Otherwise a subsequence of large dyadic bands and continuity would contradict the bound just proved.
