# Six or seven sums modulo powers of seven

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We give three local weights for the [finite feasibility question](../bounded-height/README.md#a-finite-question). We use the same fourteen bins and terminal requirements throughout. The main proof uses three integer certificates. A [further local test](four.md) gives mass $`2/11`$ on the multiples of seven when fewer than $`10/21`$ of the units are missing.

## 1. Result

Let $`m=7n`$ be a positive power of seven, $`G=\mathbb Z/m`$, and $`w_\lambda`$ the law with mass $`\lambda`$ uniform on $`7G`$ and mass $`1-\lambda`$ uniform on the units. For $`E\subset G`$ let $`h_j`$ count missing elements of $`E`$ in first class $`j\bmod7`$, and put $`S=\sum_{j=0}^6h_j`$, $`M=\max_jh_j`$.

**Theorem.** Each row gives a sufficient condition for feasibility at $`E`$.

| Condition | Feasible mass $`\lambda`$ on $`7G`$ |
| --- | --- |
| $`S+M<2n`$ | $`1/4`$ |
| $`\sum_{j=1}^6 h_j+\max_{1\le j\le6} h_j<2n`$ | $`87746993/351622082>0.24954`$ |
| $`S<2n`$ | $`73585282123/323585282123>0.2274`$ |

In particular the first and last bounds apply at densities strictly above six sevenths and five sevenths, respectively. The middle row applies if more than five sixths of the units belong to $`E`$, without any hypothesis on nonunits. The last bound improves the mass $`13/59`$ from [five unit sums](../bounded-height/seven-powers/README.md) at density above five sevenths. These guarantees do not assert optimality.

## 2. Covering with seven directions

Let $`n`$ be a power of seven including one. Given arbitrary $`H_i\subseteq\mathbb Z/n`$ for $`i=0,\ldots,6`$, write $`u_i=|H_i|`$ and $`s=\sum_i u_i`$. We claim that if

```math
s+\max_i u_i<2n,
```

then some $`a,b\in\mathbb Z/n`$ satisfy $`a+ib\notin H_i`$ for all $`i`$.

Assume a cover. We can exclude $`n=1`$ at once. By the cyclotomic reduction of [the five-direction lemma, Section 2](../bounded-height/seven-powers/README.md#2-finding-five-unit-sums-in-progression), applied with $`i=0,\ldots,6`$, we have

```math
\prod_{i=0}^6(X+iY)^{u_i}\in(X^n,Y^n)\quad\text{over }\mathbb F_7.
```

Indeed the factors before reduction are $`UV^i-\zeta^h`$ for $`h\in H_i`$, where $`\zeta`$ is a primitive $`n`$th root of unity. Vanishing on the full grid gives zero remainder modulo $`U^n-1,V^n-1`$. Reduce $`\zeta`$ to one modulo seven, substitute $`U=1+X`$, $`V=1+Y`$ and take the lowest homogeneous part.

We disprove this membership by induction on $`n`$, and at fixed $`n`$ by induction on $`s`$. If $`n=1`$ it fails for the constant one. For $`n\ge49`$ we have $`s\le2n-6`$, since $`s\ge2n-5`$ would force all $`u_i\le4`$. For $`n=7`$ the cases $`s\ge9`$ require only $`u_i\in\{0,\ldots,4\}`$. The [integer check](check_seven.py) enumerates all these tuples satisfying the strict bound, expanding $`\prod_i(1+iY)^{u_i}`$ through degree six. In each tuple at least one coefficient in degrees $`s-6,\ldots,6`$ is nonzero modulo seven.

It remains to handle $`s\le2n-6`$. We give the descent to clarify the degree condition with the two extra slopes. Put

```math
P(Y)=\prod_{i=1}^6(1+iY)^{u_i},\qquad
V=\prod_{i=1}^6(1+iY),\qquad K=\sum_{i=1}^6 i u_i V/(1+iY).
```

Write $`P=R+Y^nW`$ with $`\deg R<n`$. Membership gives $`\deg R\le s-n`$, and $`R(0)=1`$. Since $`VP'=KP`$ and $`7\mid n`$, the polynomial $`VR'-KR`$ is divisible by $`Y^n`$. Its degree is at most $`s-n+5<n`$, so it vanishes. If $`7\nmid u_i`$ for some $`i\ge1`$, evaluation at $`-1/i`$ forces $`1+iY`$ to divide $`R`$, hence also $`W`$. Divide out this factor and restore homogeneity to get membership with $`u_i`$ decreased by one, contradicting induction on $`s`$.

Otherwise take $`u'_i=\lfloor u_i/7\rfloor`$ for all $`i`$. The homogeneous product is $`X^{u_0\bmod7}`$ times the seventh power of the product with exponents $`u'_i`$. Any nonzero monomial with both exponents less than $`n/7`$ in the latter product survives below $`n`$ in both coordinates, and its image cannot cancel. Membership thus descends to $`n/7`$, contradicting induction since the strict size bound descends as well. This proves the claim.

## 3. Choosing the sums

Write $`e=3`$ or $`4`$. We seek progressions $`q+jh`$ with $`h`$ a unit, $`q/h=e\bmod7`$, and $`j`$ running from $`-3`$ or $`-2`$ through $`3`$. Fix the first digit of $`h`$ to be any specified nonzero $`\beta`$, by choosing an integer $`h_0`$ in that class. Take $`q_0=eh_0`$. With $`i=j+3`$ put

```math
q=q_0+7(a+3b),\qquad h=h_0+7b,\qquad
q+jh=q_0+jh_0+7(a+ib).
```

The missing choices of $`a+ib`$ form a set of size $`h_{(e+j)\beta}`$, with indices modulo seven. Set $`H_0=\varnothing`$ if the first term is omitted.

* For $`S+M<2n`$ take all seven terms with $`e=3`$.
* For the condition on the units take the six terms from $`-2`$ to $`3`$ with $`e=3`$.
* For $`S<2n`$ omit a class of largest deficiency. If that class is zero use the preceding six terms with $`e=3`$. If its index is $`v\ne0`$ take $`e=4`$ and $`\beta=v`$, so the omitted first term is in class $`v`$. In both cases the sum of the six deficiencies plus their maximum is at most $`S`$.

Section 2 gives the indicated progressions. Each set here contains a unit. Consequently one may always decrease a proved mass down to $`1/7`$ by convex combination with the uniform law, using [the single-sum construction, Section 5](../bounded-height/seven-powers/README.md#5-choosing-the-weights).

## 4. Local certificates

We use the [five-site transfer, Sections 3–4](../bounded-height/seven-powers/README.md), with the following parameters. The table lists the unnormalized weights $`v_0,v_*`$ on class zero and on each other class, respectively.

| $`e`$ | Offsets $`j`$ | $`v_0`$ | $`v_*`$ | Certificate |
| --- | --- | --- | --- | --- |
| 3 | $`-3,\ldots,3`$ | 2 | 1 | [all](certificate.gz) |
| 3 | $`-2,\ldots,3`$ | 175493986 | 87958363 | [units](units.gz) |
| 4 | $`-2,\ldots,3`$ | 220755846369 | 125000000000 | [mixed](mixed.gz) |

For clarity the phase is $`r=x/h\bmod7`$. Read $`a_i=1_A(x+ih)`$ and $`b_i=1_B(q-x-ih)`$ at $`-2\le i\le2`$. The local loss is $`v_r(a_0-1)+v_{e-r}b_0`$. Whenever $`a_i=b_j=1`$, $`i-j`$ lies in the specified offset set and $`(r+i,e-r-j)\ne(0,0)`$ modulo seven, record $`i`$ for the doubled projection and $`i+j`$ for the difference projection. This excludes all nonprimitive pairs, including for progressions meeting class zero. The recorded points are $`2x+2ih`$ and $`q-2x-(i+j)h`$, respectively. In pure bins record also all $`i`$ with $`a_i=1`$ for the doubled projection.

All shifts, site lists, bin transitions and gradients of the cited transfer are unchanged. Replace the phase constant three by $`e`$ throughout, including in the inverse child phase on right steps and the terminal class $`e-2r-k`$. With the same averaging $`(7/m)\sum_x`$ the weights now have total $`v_0+6v_*`$. Monotonicity gives (4) there for each step. Equation (5) there charges the recorded terminal points, and the differences of successive four-site gradients in (6) there cancel under $`x\mapsto x+h`$. The averaged potentials divided by $`v_0+6v_*`$ therefore prove feasibility, with $`\lambda=v_0/(v_0+6v_*)`$ as claimed.

The [replay](check_seven.py) uses the unchanged [integer verifier](../bounded-height/seven-powers/check.py). Each file has a positive common denominator followed by 35,903 signed numerators in the order in that verifier. The certificates were found by linear programming and rational elimination. Verification uses only Python integer arithmetic, including 53,760 monotonicity comparisons and 86,016 transfer inequalities per certificate.

```sh
python3 -IB check_seven.py
```

The [repository license](../../../LICENSE) applies to the code and excludes the written mathematics.
