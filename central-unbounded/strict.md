# Crossing the cubic threshold for unrestricted central scores

[Main results and proof index](README.md)

This sharpens [the polynomial cutoff for central scores](polynomial.md). There is an absolute $`\delta>0`$ such that its conclusion holds for

```math
D>N^{3-\delta}.
```

No bound on the speeds is needed. We first prove the claim along a sequence with $`D\ge N^{3-o(1)}`$ and then specify how the argument gives a uniform gap.

## 1. The two limiting cases

Use the setup of the central-score proof through its light-family reduction. In its §2 the stronger estimate

```math
H(x_j,x_k)\ge D/(2h)
```

always holds. If $`x_i`$ is largest, then $`|a_i|x_i\le2h\max(x_j,x_k)`$ and $`u_i\le |a_i|`$. The other case is immediate from $`u_i\le h`$. Thus the many-group exclusion and the comparison with (3) have a fixed power margin.

Suppose as in [the light-family reduction](polynomial.md#5-recovery-at-an-ordered-pair) there is a large family light at $`(x,y)`$ for some fixed $`\zeta>0`$, so each own value $`C_y`$ has weight less than $`H^{-\zeta}`$ there. Use the endpoint classes and path comparison of the central proof, §§5–6. Use all its notation, passing to subsequences for limits. In particular there are endpoint classes at the anchor $`x`$, a fixed copy factor $`F_v`$ in each $`q_v=F_v n_v`$ and signed residuals $`r_v`$. For the modulus $`M_*`$ and real accuracy $`L`$ of an occupied component put $`m_*=\log_N(M_* L)`$. Equation (9) there becomes

```math
m_*\ge 1+2g+R-o(1). \tag{1}
```

Use the minimum over occupied components on the left.

For every fixed $`\kappa>0`$ take the least $`k\ge1`$ with $`kB_0\ge E+\kappa`$. The same bound on $`k`$ as there applies with a constant depending also on $`\kappa`$. The path comparison thus gives

```math
1+2g+R\le m_*\le E+k(2R-B_0)+o(1).
```

Here and below inequalities with vanishing errors may be read on limiting exponents. When $`k=1`$ along any subsequence, $`B_0\ge R`$ and $`E\le1`$ force $`E=1`$, $`g=0`$, $`B_0=R`$, and then $`2\le R\le2`$. In particular $`m_*=3`$. When $`k\ge2`$, the same computation as in §6 of the central proof yields

```math
1+2g+R\le 2g+\kappa+2R+o(1),\qquad R\le B_0<E+\kappa.
```

Unless in the first case, letting the fixed $`\kappa`$ decrease gives $`R=B_0=E=1`$. Now $`k=2`$ eventually for any small fixed $`\kappa`$. Hence $`g\le1/2`$, while $`B_0\ge2(E-g)`$ gives $`g\ge1/2`$ and $`m_*=3`$.

In either case the following hold uniformly, since both residuals are bounded by $`h`$.

```math
\begin{aligned}
  &\alpha=1\ \text{or}\ 1/2,\qquad
    |r_y|,|r_z|,h=N^{\alpha+o(1)},\qquad H\ge N^{\alpha-o(1)},\\
  &J_y,J_z=N^{o(1)},\qquad M_*L\ge N^{3-o(1)}.
\end{aligned} \tag{2}
```

Here the last inequality is used component by component. We only need starting copies on side $`y`$.

## 2. Short paths form a dense matrix

Fix an occupied copy of type $`y`$ and its whole component, using the final pruned graph. From each starting copy of type $`y`$ in this component take paths of length $`\ell=1/\alpha`$, imposing the same gcd tests as in the path comparison. Each such start has path mass at least $`N^{-o(1)}`$, with each path weighted by the product of the edge weights. Write $`A`$ and $`B'`$ for the signed departing and arriving residual products, so

```math
|A|,|B'|=N^{1+o(1)},\qquad (A,B')\le N^{o(1)}.
```

At fixed start $`i`$ and end $`j`$ the ratio $`(-1)^\ell A/B'`$ is unique. In fact, comparing two paths, its determinant is divisible by a divisor of $`M_*`$ of size $`M_*N^{-o(1)}`$ by the central proof, §6. Its absolute value is at most $`N^{2+o(1)}/L`$ by the real comparison, forcing zero by (2). Given the ratio, both products and their lists have $`N^{o(1)}`$ choices by the gcd bound and ordinary divisor estimates. The arriving-list bound gives mass at most $`N^{-1+o(1)}`$ at this entry. Indeed from any copy the next step with prescribed arriving residual has mass at most the reciprocal of its absolute value, by (4) of the central proof.

It follows that each such start reaches $`N^{1-o(1)}`$ end copies. For $`\ell=2`$ this gives as many type-$`y`$ starts. For $`\ell=1`$ every occupied end has weighted degree at least $`N^{-o(1)}`$, and weight per edge at most $`N^{-1+o(1)}`$, so there are again $`N^{1-o(1)}`$ starts. (The first count also follows by reversing the roles for $`\ell=1`$.) There are at most $`N^{1+o(1)}`$ copies on either side. Retain entries of mass at least $`N^{-1-o(1)}`$, choosing the loss slowly enough that $`N^{2-o(1)}`$ entries survive. Fix one witnessing path at every such entry. In particular there are $`N^{2-o(1)}`$ edges of a matrix with row and column sets of sizes $`N^{1+o(1)}`$.

Here is a normalization to units. The congruence for the path is

```math
I(A q_i-(-1)^\ell B' q_j)\equiv0\pmod {M_*},
```

where $`I`$ is the product of interior $`F`$ factors. We have $`(I,M_*),(q_i,M_*),(q_j,M_*)\le N^{o(1)}`$, by the copy bounds and $`n_v`$ a unit. In fact $`M_*\le N^{O(1)}`$ since (1) and the path upper bound apply to this individual component, taking a path of length $`2k`$ from any of its starts of the required type. Thus at a loss $`N^{o(1)}`$ we can fix common $`d_i=(q_i,M_*),d_j=(q_j,M_*)`$ on the two sides as well as $`(I,M_*)`$ and

```math
e=(A d_i,B' d_j)\le N^{o(1)}.
```

At nonempty entries put

```math
a/b=(-1)^\ell A d_i/(B'd_j)
```

in lowest terms, with $`b>0`$. Write $`t_v=q_v/d_v`$ and take the common modulus

```math
M=M_*/\operatorname{lcm}(d_i,d_j,(M_*,I e)).
```

The factor removed is fixed and at most $`N^{o(1)}`$. Dividing the congruence by $`I e`$ gives a congruence modulo $`M_*/(M_*,I e)`$ and hence modulo $`M`$. Also $`t_v`$ is a unit modulo $`M_*/d_v`$, so it is a unit modulo $`M`$ for each endpoint. Thus

```math
|a|,b=N^{1+o(1)},\quad a t_i\equiv b t_j\pmod M,\quad
(ab,M)=1,\quad ML\ge N^{3-o(1)}. \tag{3}
```

The unit assertion follows from the congruence, coprimality and $`t_v`$ a unit. We allow modulus one. At $`L>1`$ the real comparison gives

```math
(a/b)t_i/t_j=1+O(1/L). \tag{4}
```

Here $`L>1`$ is used only when $`\lambda>0`$, so $`L\to\infty`$. For fixed column $`j`$ the fraction at an entry determines the row $`i`$ up to $`N^{o(1)}`$ choices. Indeed (3) fixes $`q_i`$ modulo $`M`$, with only $`N^{o(1)}`$ lifts modulo $`M_*`$. When needed (4) fixes $`\lfloor L\log q_i\rfloor`$ up to boundedly many choices. Use the endpoint class bound in (2).

## 3. A row collision bound

There is a fixed $`c>0`$ such that for each row $`i`$ and each of its occupied columns $`j`$, at most $`N^{1-c}`$ other columns $`j'`$ satisfy

```math
(a,a')(b,b')>N^{1-c}, \tag{5}
```

where $`a'/b'`$ is their entry. This holds even before taking any further dense restrictions.

To see this take $`0<t<\min(1,\zeta)/20`$. First consider $`(b,b')>N^t`$. For **every** retained path to $`j'`$ its arriving product is a multiple of a divisor of $`b`$ of size at least $`N^{t-o(1)}`$. This is because the ratio is unique, and the extra factor $`d_j`$ is $`N^{o(1)}`$. Factor each such divisor over the $`\ell`$ arrivals in all $`N^{o(1)}`$ ways. For prescribed divisors the path mass is at most the reciprocal of their product by the opposite cap. Thus the total mass of these columns at the start is at most $`N^{-t+o(1)}`$.

Otherwise if $`(a,a')(b,b')>N^{1-t}`$ we have $`(a,a')>N^{1-2t}`$. Every such path has departing product divisible by a divisor of $`|a|`$ of size at least $`N^{1-2t-o(1)}`$. Thus there are at most $`N^{2t+o(1)}`$ possible departing products by their size. Each fixes the first departing residual up to $`N^{o(1)}`$ choices. For the fixed starting copy this specifies $`C_y`$ and so costs less than $`H^{-\zeta}`$ by lightness. Remaining departures have total conditional mass at most one by (4) of the central proof at divisor one. Hence the total path mass here is at most $`N^{2t-\zeta/2+o(1)}`$. Each occupied entry retained in §2 has original mass at least $`N^{-1-o(1)}`$. This proves (5) with $`c=t/2`$.

## 4. One auxiliary prime via a mixed determinant

Take $`k=10`$ distinct rows and all their common occupied columns. Each column gives a $`k`$-tuple $`s=(a_i/b_i)_{i=1}^k`$ of rational slopes. They all lie on one nonzero homogeneous form of bounded degree and polynomial height, with constants independent of the rows.

Indeed take $`D_0`$ a large fixed even integer and consider all monomials $`s^e`$ with $`0\le e_i\le D_0`$ and $`\sum e_i=5D_0`$. Let $`n`$ be their number and $`W`$ the sum of the $`n`$ smallest total degrees of monomials in nine variables. We may ensure

```math
10D_0 n < 3W. \tag{6}
```

For instance take $`D_0=16`$. Inclusion-exclusion gives

```math
n=\sum_{j=0}^4(-1)^j\binom{10}j\binom{89-17j}{9}
  =51125645317.
```

Since $`\binom{68}9<n\le\binom{69}9`$, the last included degree is $`60`$ and

```math
W=60n-\binom{69}{10}=2727506269692.
```

Here there are $`\binom{d+9}{9}`$ monomials of degree through $`d`$ in nine variables. These values give (6).

For any $`n`$ columns form the evaluation determinant, clearing each column by $`\prod_i b_i^{D_0}`$. It is an integer of absolute value at most $`N^{10D_0n+o(1)}`$. Divide each column formally by the clearing factor times $`s_1^{5D_0}`$ to evaluate polynomials in $`(s_i/s_1)_{i>1}`$. By (3) all nine coordinates have common residues modulo $`M`$ across columns and all the divisors just used are rational units there. Expand the polynomials in integral translates at those common residues. Multilinearity requires distinct monomials in the translates for any nonzero determinant term, hence the original integer determinant is divisible by $`M^W`$. If $`L>1`$, the same nine real coordinates are within $`N^{o(1)}/L`$ of a common point by (4). That point has coordinates of size at most $`N^{o(1)}`$ because each $`|s_i|=N^{o(1)}`$. Expand instead at the real point. The coefficients cost $`N^{o(1)}`$, and distinct monomials give the absolute upper bound $`N^{10D_0n+o(1)}/L^W`$, valid also for $`L=1`$. Equations (3) and (6) force vanishing. A nonzero integral kernel vector of polynomial height follows by maximal minors, including when fewer than $`n`$ columns are available.

For each incidence of an ordered ten-tuple of distinct rows and a common column choose a homogeneous partial derivative $`G`$ of that form (possibly the original form) and a pivot row position $`i`$ with $`G(s)=0`$ and $`\partial_iG(s)\ne0`$. One can decrease by one the order of a least-order nonzero derivative. There are $`N^{11-o(1)}`$ incidences by power means. Choose a small fixed $`0<\epsilon<c/20`$ and one prime $`P\asymp N^\epsilon`$ coprime to $`M`$ for which on at least half the incidences every slope and the last nonzero derivative are units modulo $`P`$. This follows by averaging, since a nonzero rational of polynomial height excludes only $`O_\epsilon(1)`$ such primes, with implicit constant also depending on $`D_0`$. Keep a common pivot position.

Group by the other nine row labels and their eight projective slope residues modulo $`P`$, normalized to the first of these nine. There are at most $`N^{9+8\epsilon+o(1)}`$ groups. In a group and at a fixed pivot row label the normalized pivot residue has boundedly many possibilities. The form is fixed by all ten labels, and one can try each of its derivatives. The univariate specialization cannot vanish identically when the specified derivative is a unit. Retain one most frequent normalized pivot residue at every such group and pivot label.

Let $`Z_g`$ be the columns remaining at a group $`g`$, and write $`D_g`$ for the number of its remaining pivot-row and column pairs. Then

```math
\sum_g D_g\ge N^{11-o(1)},\qquad \sum_g |Z_g|\le N^{10+o(1)},
```

since the other nine row labels and the column already fix the group. By discarding groups failing either inequality below with a sufficiently slow loss, we find one with

```math
|Z_g|\ge N^{1-8\epsilon-o(1)},\qquad
D_g\ge |Z_g|N^{1-o(1)}. \tag{7}
```

On any two columns here, at every common retained pivot row, the quotient of the two slopes has prescribed residue modulo $`P`$, the ratio of their first reference slopes. This follows from the single choice of normalized pivot residue per row.

## 5. The contradiction

Cauchy gives at least $`N^{1-o(1)}|Z_g|^2`$ triples of a pivot row and two incident columns. Those satisfying (5) are negligible by (7) and $`8\epsilon<c`$. For fixed columns $`j,j'`$ on the remaining triples write

```math
g_1=(a,a'),\quad g_2=(b,b'),\quad a=g_1 a_0,\quad a'=g_1 a_0',
  \quad b=g_2 b_0,\quad b'=g_2 b_0'.
```

Bin $`g_1 g_2`$ dyadically with lower endpoint $`N^w`$, so $`w\le1-c`$. The quotient

```math
\frac{a_0 b'_0}{a'_0 b_0}
```

is reduced up to sign and both entries have size $`N^{2-w+o(1)}`$. It has a prescribed unit residue modulo $`MP`$, by (3) and the auxiliary prime. It lies in an interval of length at most $`N^{o(1)}/L`$, by (4) or the sizes for $`L=1`$. Distinct such rationals differ by at least $`MP N^{-4+2w-o(1)}`$. Thus there are at most

```math
N^{o(1)}(1+N^{1-2w-\epsilon})
```

possible quotients. Each specifies the four subscripted integers up to $`N^{o(1)}`$ choices. There are at most $`N^{w+o(1)}`$ choices for $`g_1,g_2`$, and then at most $`N^{o(1)}`$ possible pivot rows by §2. Summing over the bins gives at most $`N^{1-\min(c,\epsilon)+o(1)}`$ rows for the column pair. This contradicts the lower bound on triples.

We have therefore excluded every large light family for fixed $`\zeta`$. Use the list conclusion and §§7–8 of the central proof without change.

## 6. Uniformity of the gap

Suppose that for every sufficiently large integer $`j`$ there were a violating sequence at threshold $`N^{3-1/j}`$, possibly with a different positive lower bound for the score expectation. Apply the central proof through §2 separately on each sequence. By its §8 there must, for some fixed $`c_{0,j}>0`$ on that sequence and infinitely often, be the large family at the start of its §3. Otherwise regrouping gives a contradiction already for that $`j`$. Pass to the band with parameter $`S`$ as in that section. Choose one sufficiently large instance for each $`j`$, with $`S\ge c_{0,j}T\ge T^{.99}`$ and all preliminary estimates in §§2–3 valid, taking all scales to infinity. The resulting diagonal sequence satisfies $`D\ge N^{3-o(1)}`$. All further uses of the comparison $`S\ge c_0 T`$ in the central proof only need $`S\ge T^{.99}`$, in particular $`T^{632}\le S^{700}`$ and $`\log\log N=O(\log S)`$. Apply §§1–5 here to this sequence for each fixed $`\zeta`$. The list sizes can thus be made $`H^{o(1)}`$ and the weight deletion negligible compared with $`N^2 B^{-100}`$ by a second slow diagonal. The entropy contradiction in §7 of the central proof now applies directly. This proves existence of the asserted gap without uniform lower bounds on the initial score masses.
