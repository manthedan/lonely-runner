# Two omitted positions from one set of rows

[Main results and proof index](README.md)

Use the notation of [the derivative determinant](../jet-height/second.md). Write $`x=\mu+u`$ and let $`k`$ be seven or eight. Assume $`\mu>5/2`$, $`0<\alpha\le1`$ and the [local restrictions for projected jets](tangent.md) on all these positions and their subtuples. We prove that if

```math
\frac{x}{\alpha} > t_k,\qquad
t_7=\frac{28193}{9665},\quad t_8=\frac{1665778}{593469},\tag{1}
```

then at fixed $`k`$ rows and one fixed projective class modulo $`P`$, all common columns passing the stated restrictions are covered by a bounded list of nonzero homogeneous equations, each on at most $`k-2`$ rows. Their degrees are bounded and they have integer coefficients of magnitude $`N^{O(1)}`$.

The signs used below record which variables occur in the leading monomials of certain multiaffine equations. Eliminating a common variable forces a compatibility condition. This reduces the finite calculation to a count over rooted forests.

## 1. Reducing the equations on $`k-1`$ positions

Take any $`q=k-1`$ positions. Use the derivative determinant on those positions, in the restricted class, with sufficiently large fixed even degree parameter $`D`$. Thus $`m=qD/2`$, $`n`$ is the central coefficient of $`(1+z+\cdots+z^D)^q`$ and $`w=mn-((D+1)^q-n)/2`$. Define

```math
b=\sum_{a=0}^{\lfloor q/2\rfloor}\frac{(-1)^a\binom qa(q/2-a)^{q-1}}{(q-1)!},
  \qquad w_0=q/2-1/(2b).
```

Then $`n=bD^{q-1}+O_q(D^{q-2})`$ and $`w/(Dn)\to w_0`$ as $`D\to\infty`$.

Use the list $`\mathcal H`$ of all basis polynomials in the vanishing spaces $`V_j`$ and their nonzero derivatives of orders less than $`j`$ as in [the multiplicity argument](../jet-height/second.md#4-multiplicities-at-the-original-columns). By [the projected determinant bound](tangent.md#3-using-these-directions-in-the-determinant), with $`a_q=2+1/(q-1)`$,

```math
J=\sum_{j\ge1}\dim V_j,\qquad
xw\le qDn\alpha+(x-a_q\alpha)J. \tag{2}
```

We may assume the set of columns nonempty. The list cannot be empty, since $`J=0`$ would contradict (2) for large fixed $`D`$ by (1).

Suppose an irreducible polynomial $`F`$ using all $`q`$ variables divides every member of $`\mathcal H`$. Then $`F^j`$ divides each polynomial in $`V_j`$, by differentiating a hypothetical lower multiplicity as in the derivative determinant. The factor is homogeneous.

**A variable of degree at least two.** The quotient after division by $`F^j`$ lies in a single homogeneous slice with widths at most $`D-2j`$ on that variable and $`D-j`$ on every other. Thus $`V_j=0`$ for $`j>D/2`$. The dimension of the slice is bounded by the central coefficient for those upper widths, by symmetry and unimodality. For $`0\le z\le1/2`$ put

```math
b_2(z)=\sum_{d=0}^1\sum_{a=0}^{q-1}
  \frac{(-1)^{d+a}\binom{q-1}{a}}{(q-1)!}
  \left(\frac q2-a-d-z\left(\frac{q+1}2-a-2d\right)\right)_+^{q-1}.
```

At $`z=j/D`$ the central coefficient in question is $`D^{q-1} b_2(z)+O_q(D^{q-2})`$ by inclusion-exclusion, with either central integer when necessary. Hence

```math
\frac{J}{Dn}\le J_2+O_q(1/D),
  \qquad J_2=b^{-1}\int_0^{1/2}b_2(z)\,dz.
```

**The multiaffine case with total degree one or $`q-1`$.** Reversing the exponent box if necessary, the dimension of $`V_j`$ is bounded by the slice of width $`D-j`$ in every position with total degree $`qD/2-(q-1)j`$. Negative total degrees give zero. Inclusion-exclusion and integration in $`z=j/D`$ as above give

```math
\frac{J}{Dn}\le J_1+O_q(1/D),
  \qquad J_1=
  \frac{1}{q!b}\sum_{0\le a<q/2}
  \frac{(-1)^a\binom qa(q/2-a)^q}{q-1-a}.
```

Indeed the $`a`$-term before integration uses $`(q/2-a-(q-1-a)z)_+^{q-1}`$ on $`[0,1]`$, zero throughout for $`a\ge q/2`$.

Writing $`T(v)=(q-a_q v)/(w_0-v)`$, the exact values are

| $`q`$ | $`J_2`$ | $`T(J_2)`$ | $`J_1`$ | $`T(J_1)`$ |
|---|---:|---:|---:|---:|
| 6 | $`13903/101376`$ | $`412621/141475`$ | $`137/990`$ | $`28193/9665`$ |
| 7 | $`5000/41209`$ | $`1665778/593469`$ | $`22487/188384`$ | $`7619797/2715222`$ |

In both rows $`\max(T(J_1),T(J_2))=t_k`$, with $`w_0>\max(J_1,J_2)`$ and $`q>a_q w_0`$. Thus (1), which is strict, contradicts (2) in each case for sufficiently large fixed $`D`$. This first degree choice is independent of the later finite count.

Now split one member of $`\mathcal H`$ into irreducible factors over $`\mathbb Q`$, assigning each actual column a factor vanishing there. A factor missing a variable is already a desired smaller equation. If a full-support factor does not divide some other member of $`\mathcal H`$, take their resultant in one variable to obtain a smaller equation, as in [the derivative proof](../jet-height/second.md#5-passing-to-the-cover). Otherwise it is a common factor as just considered. Hence unless the column already belongs to a smaller equation, it lies on an irreducible multiaffine homogeneous polynomial using all $`q`$ variables, of total degree from $`2`$ through $`q-2`$.

## 2. Compatible signs

Combining the choices for all $`k`$ subsets of size $`q`$, we have only boundedly many pieces. Fix a nonempty piece still requiring a smaller equation. For each $`j`$ it satisfies $`F_j=0`$, with $`F_j`$ of the last type in Section 1 and omitting position $`j`$.

Take leading monomials by minimizing the weighted exponent sum with weights $`a_i=B^i`$, where $`B`$ is an integer exceeding all degrees in use. This is a lexicographic choice from the last position to the first. For $`i\ne j`$ assign the bit

```math
h_{ij}=0\quad\text{if the leading monomial of }F_j\text{ contains }R_i,
  \qquad h_{ij}=1\quad\text{otherwise}.
```

Every column of this sign matrix, with its diagonal entry absent, contains between two and $`k-3`$ ones.

Consider three distinct positions $`i,j,l`$. Suppose $`h_{li}\ne h_{lj}`$. Write $`F_i=P_i R_l+Q_i`$, $`F_j=P_j R_l+Q_j`$ and form

```math
R=P_iQ_j-Q_iP_j.
```

One leading term uses $`R_l`$ and the other avoids it, so $`R`$ is nonzero with leading monomial equal to the product of the two leading monomials divided by $`R_l`$. It vanishes on the piece. If $`F_l`$ does not divide $`R`$, elimination between $`F_l`$ and $`R`$ gives the desired smaller equation. Indeed $`F_l`$ is irreducible over $`\mathbb Q`$ and uses every variable other than $`l`$. If $`R`$ omits one of these variables, $`R`$ itself suffices.

We can thus assume $`F_l`$ divides $`R`$. This leaves a quotient independent of $`R_i,R_j`$ since $`R`$ has degree at most one in each and $`F_l`$ has degree one in each. Comparing leading terms gives

```math
h_{ij}=h_{il},\qquad h_{ji}=h_{jl}.\tag{3}
```

In every triple of positions, at most one of its three rows distinguishes the other two positions by their signs. Call this property compatibility.

## 3. Multiplicity bound on the $`k`$ positions

Use the derivative determinant on our entire piece, now with the fixed even $`D`$ specified in Section 5. Its central set of exponent vectors is $`\mathcal E`$, indexed by $`0\le e_i\le D`$, $`\sum e_i=kD/2`$. Use the analogous $`n,w,J,V_j`$ for these $`k`$ rows and choose bases of $`V_j`$ with distinct leading monomials, of integer coefficients polynomially bounded in $`N`$, by ordinary elimination using minors. Choose the same order as in Section 2. Increasing $`B`$ before use allows every required degree.

For each omitted pair $`i,l`$, express $`R_i`$ from $`F_l=0`$ and $`R_l`$ from $`F_i=0`$ in terms of the remaining $`k-2`$ free variables, using their linear terms in those two respective variables. The denominators and numerators are nonzero homogeneous polynomials, of degrees differing by one. The two rational functions therefore have degree one under common scaling. Substitute into all chosen basis polynomials and their derivatives as in Section 1. If any resulting function is nonzero, clearing denominators and multiplying also by both denominators gives a smaller homogeneous equation on the entire piece, including points where a denominator vanishes. All degrees remain bounded and all coefficient sizes are polynomial since the original dimensions are bounded.

In the remaining case every substitution vanishes identically. Set each free variable $`R_s=\delta^{a_s}`$ for positive real $`\delta\to0`$. All numerators and denominators remain nonzero for small $`\delta`$ because distinct monomials have distinct orders. For each omitted position the normalized value $`R_i/\delta^{a_i}`$ tends to zero if $`h_{il}=0`$ and diverges in magnitude if $`h_{il}=1`$. Indeed the leading term of its defining equation either contains $`R_i`$ or avoids it. Likewise $`h_{li}`$ determines the behavior of $`R_l/\delta^{a_l}`$.

For a basis polynomial of $`V_j`$ with leading exponent $`e`$, substitute $`R_i=\delta^{a_i}U_i`$ for all positions and divide by $`\delta^{\sum_i a_i e_i}`$. The polynomial converges coefficientwise to a nonzero multiple of $`U^e`$. Its multiplicity at the normalized point just constructed is at least $`j`$. In each diverging coordinate substitute $`U_i=1/V_i`$ and multiply by $`V_i^D`$, preserving the vanishing order at the current nonzero input. Now the inputs all converge, with limit one on free coordinates and zero on both omitted coordinates. Taking limits of the derivatives of order below $`j`$ gives

```math
j\le |e_i-Dh_{il}|+|e_l-Dh_{li}|.
```

Thus, putting

```math
M(H)=\sum_{e\in\mathcal E}\min_{i<l}
\big(|e_i-Dh_{il}|+|e_l-Dh_{li}|\big),
```

we have $`J\le M(H)`$. Each $`e`$ can be the leading monomial of at most one basis polynomial per $`j`$, and only the indicated initial range of $`j`$ is possible. If $`w>M(H)`$, (2) on $`k`$ rows yields

```math
\frac x\alpha\le\frac{kDn-a_k M(H)}{w-M(H)},\qquad a_k=2+\frac1{k-1}.\tag{4}
```

## 4. Encoding compatible signs by a forest

Choose an exterior label $`0`$ among the $`k`$ labels. For every other label $`i`$ write $`s_i=h_{i0}`$ and

```math
S_i=\{j\ne0,i:h_{ij}\ne s_i\}.
```

If $`j\in S_i`$, compatibility on $`i,j,0`$ gives $`i\notin S_j`$. If $`j\in S_i`$ and $`l\in S_j`$, compatibility on $`i,j,l`$ gives $`l\in S_i`$, since row $`j`$ distinguishes $`l`$ and $`i`$. Finally if two incomparable labels $`i,j`$ both have $`l`$ in their sets, then rows $`i,j`$ each distinguish $`l`$ from the other label, impossible by (3). Thus these are precisely the strict descendants in a rooted forest on the remaining $`k-1`$ labels. Every vertex has a chain of ancestors, and its parent, if any, is its nearest ancestor.

A leaf has a constant sign row, including toward label $`0`$. Hence we can start over choosing a constant row as exterior label $`0`$. Simultaneously complementing every bit preserves $`M(H)`$ by complementing all exponents, so we may take this exterior row to have all bits zero. In the forest, row $`i`$ uses $`1-s_i`$ for its descendants and $`s_i`$ for every other label. Therefore enumerating all such forests with binary signs, keeping only the column sums in Section 2, suffices. Relabeling has no effect on $`M(H)`$. One may sort the trees and all child lists and use the least resulting description over possible choices of constant exterior row, complementing signs as needed.

## 5. The finite count

For each integer $`1\le t\le2D`$, count assignments of the exponents with central sum satisfying the pair inequality of Section 3 with right side at least $`t`$ for every pair. Summing these counts over $`t`$ gives $`M(H)`$. Within a forest use the state

```math
r=\min_i |e_i-Ds_i|.
```

Keep the polynomial counting each state by total exponent. A singleton of sign $`s`$ has one choice at each $`r`$, contributing exponent $`|r-Ds|`$.

* To join disjoint forests of states $`r_1,r_2`$, require $`r_1+r_2\ge t`$ and record $`\min(r_1,r_2)`$. This includes all cross constraints since no vertex of either forest is a descendant of one in the other.
* To place a new root of sign $`s`$ above a forest of state $`r`$, write $`v=|e-Ds|`$ at the root. The required condition is $`D-v+r\ge t`$, since the root reverses its sign toward every descendant. Record $`\min(v,r)`$.
* Add the exterior vertex as a separate singleton with sign zero and take the coefficient at $`kD/2`$.

The [exact computation](forest_signs.py) implements these rules with suffix sums over the states. It stores polynomials as integers in a base larger than $`(D+1)^k`$ and truncates degrees above $`kD/2`$, so no carries can occur.

The [rational check](check_nine.py) uses $`D=20`$ in both cases.

| $`k`$ | Forests | $`n`$ | $`w`$ | $`\max M(H)`$ |
|---|---:|---:|---:|---:|
| 7 | 263 | 43874139 | 2192582529 | 333465193 |
| 8 | 1584 | 864287973 | 50663752146 | 5723961673 |

In both rows $`w>\max M(H)`$ and $`kDn>a_k w`$, so the right side of (4) is increasing in $`M(H)`$. At the respective maxima it is

```math
\frac{32519229251}{11154704016}<\frac{28193}{9665},\qquad
  \frac{882143104665}{314578533311}<\frac{1665778}{593469}.
```

This contradicts (1). Thus every piece admits the required smaller equation. Factoring and eliminating in fixed degree preserve all polynomial height bounds as in [the derivative proof](../jet-height/second.md#5-passing-to-the-cover).
