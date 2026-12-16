# Two four-point sets with one prescribed sum in common

We use the [finite question](../README.md#a-finite-question) at $`G=\mathbb Z/(5n)`$, where $`n`$ is a power of five. Write $`f_i`$ for the relative omission of $`E`$ in each class $`i\bmod5`$.

**Theorem.** Suppose there are $`Q,h,k`$ such that $`Q\equiv h\equiv k\not\equiv0\pmod5`$ and

```math
Q+\{-2,0,1,2\}h\subseteq E,\qquad
Q+\{0,1,2,3\}k\subseteq E.
```

Then the law assigning $`4/15`$ of its mass to multiples of five and $`11/15`$ to units is feasible, with uniform weights on each part.

The two steps can be different. When they are equal, the [single configuration](unit-history.md) yields the stronger $`3/11`$. The new theorem permits choosing each step to reach its own four points.

## Sufficient density conditions

Let $`m`$ be a unit digit. If $`f_m<1`$ and

```math
f_{2m}+f_{3m}+f_{4m}<1
```

the hypotheses follow by taking **any** $`Q\in E`$ in class $`m`$. In each configuration choose a step uniformly in the same class. The other three positions are individually uniform in the three other unit classes. A union bound gives a valid step in each case.

More generally put $`b_j=n f_{(1+j)m}`$ for $`j=1,2,3`$, and

```math
C=\sum_{j=1}^3 b_j-\deg\left(
  \prod_{j=1}^3 (1+jY)^{b_j}\bmod Y^n\right)
```

over $`\mathbb F_5`$. It suffices that $`n f_m+2C<n`$. For a proof, let $`T`$ be the set of points in class $`m`$ from which one specified step requirement can be met, ignoring whether the point itself lies in $`E`$. If $`n=1`$ the claim is immediate. Otherwise, in the two higher coordinates for the point and the step, we have a grid covered by the points of $`T`$ in the first coordinate and the three families of forbidden lines from the other positions. The [monic reduction](transversal.md) gives

```math
X^{|T|}\prod_{j=1}^3 (X+jY)^{b_j}\in(X^n,Y^n).
```

The last offset can be $`-2`$ in place of $`3`$ without changing this polynomial. By the definition of $`C`$ we have $`|T|+C\ge n`$. Excluding at most $`C`$ points for each step requirement and $`nf_m`$ points outside $`E`$ proves the claim.

As an immediate application, write $`x=|E|/|G|`$, and assume all five first classes are represented. For $`x>16/25`$, the law of mass $`4/15`$ now follows except possibly when

```math
(\lfloor5 f_i\rfloor)_{i=0}^4
\ \text{is a rotation of }01223\text{ or }01331
```

by multiplication of the indices by a unit. In fact the [transversal criterion](transversal.md) leaves only eight orbits, each of degree eight containing a three. For any one with $`\lfloor5 f_0\rfloor\ge2`$, the unit omissions sum to less than $`9/5-2/5=7/5`$. The [unit result](unit-history.md) gives $`3/11`$, and one may interpolate with the uniform law. If $`\lfloor5 f_0\rfloor=1`$, take $`m`$ with $`f_m\ge3/5`$. The other three unit omissions sum to less than $`9/5-1/5-3/5=1`$. This leaves just the two displayed words.

## The certificate

Use [the path criterion and the local inequalities](history.md). Scale the labels by a unit so that $`Q,h,k`$ have residue one. Set $`(z,v)=(16,11)`$, $`I=\{-2,-1,0,1,2\}`$, with two past and one future symbols. Use two terms with this data.

| $`e`$ | $`q_e`$ | $`h_e`$ | allowed offsets $`S_e`$ | $`c_e`$ |
| --- | --- | --- | --- | --- |
| $`1`$ | $`Q`$ | $`h`$ | $`\{-2,0,1,2\}`$ | $`0`$ |
| $`2`$ | $`Q+k`$ | $`k`$ | $`\{-1,0,1,2\}`$ | $`-1`$ |

Thus $`q_e+c_e h_e=Q`$ for both terms. In each term use the words $`a_i=\mathbf 1_A(x+i h_e)`$, $`b_j=\mathbf 1_B(q_e-x-jh_e)`$. Mark every occupied pair with $`i-j\in S_e`$, all of whose sums are units. As usual mark all doubles in pure bins. Use the shifts $`\delta=-1,0,1`$ and the same functions $`g,F,G,R`$ as in the path proof, omitting a shift on both sides of a transfer if a layer has no visible slot.

Average by $`\sum_e\sum_{r=0}^4\int d\mu_r(x)`$ with the measures conditional on the residue $`r`$ of $`x`$. Let $`v_0=16/11`$, $`v_r=1`$ otherwise. The local cost is now

```math
\ell=\alpha_{e,r}(a_0-1)+\beta_{e,e-r}b_0
  +C_e+\gamma_{e,r}a_0b_{-c_e}.
```

On every arc impose $`\sum_e\alpha_{e,r}=\sum_e\beta_{e,r}=v_r`$ for each $`r`$, $`\sum_e C_e=0`$ and $`\sum_e\gamma_{e,r}=0`$ for each $`r`$. The product $`a_0b_{-c_e}`$ in either word is exactly $`\mathbf 1_A(x)\mathbf 1_B(Q-x)`$, so its extra price cancels pointwise between the two terms. This is where the common sum is needed. The average of $`\ell`$ is therefore $`L`$. On terminal arcs normalize the nonnegative difference prices by

```math
\sum_{e,r,j:\ e-2r-j=s}d_{e,r,j}=v_s
```

with equality of digits modulo five. The average terminal price is then at most $`M(D)`$. The transfer and path telescoping are unchanged.

Run `python3 -IB check_pair_history.py` for the [checker](check_pair_history.py) using the [integer data](pair-history.gz). It verifies 983,040 local inequalities, all normalizations and monotonicity, with denominator $`110000000000000`$. There are 44 contexts and 96 arcs. The data use the same order as in the history argument except that each gradient block and constant are followed by the five signed $`\gamma`$ entries before any terminal prices.
