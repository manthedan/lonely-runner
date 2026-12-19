# Transport of the two eligible centers

[Main results and proof index](README.md)

## 1. The copies

Use the notation of [the amplification argument](amplification.md#1-the-separated-case). Fix $`n,J,i`$, put $`j=j_i`$ and $`Q=p^j`$. All labels under consideration are divisible by $`p^{j+1}`$ for large $`N`$.

In this chapter omit from (4) the pairs with $`b_2-b_1=j`$, as allowed by [the summable exception](amplification.md#4-filling-the-square). Write $`P_{0,j}`$ for the resulting subcount. For $`b=b_1\in E_1`$ and $`0\le r<Q`$ prime to $`p`$, send a pair satisfying (4) at a source time $`u`$ to

```math
t=Qu+r/p^b,\qquad z_l^*=Qz_l+r/p^b
  \quad(l=1,2). \tag{10}
```

Use simultaneous real lifts. These are centers of $`Y`$ because $`b_l\ge b`$. They are distinct and their scaled displacements from $`t`$ are in the dilated intervals $`QI_l`$. For fixed target time $`t`$ and proposed $`b,r`$, read the source time and centers by the inverse of (10) on the real line.

For fixed $`b,r`$ the number of pairs so obtained at $`t`$ is periodic of period one. Changing $`t`$ and its center lifts by one changes $`u,z_l`$ by $`1/Q`$, preserving eligibility at every label since $`p^{j+1}`$ divides every label. Furthermore different $`b,r`$ give **disjoint sets of pairs**. Indeed

```math
p^b z_1^*=Q p^b z_1+r
```

is a $`p`$-adic unit with residue $`r`$ modulo $`Q`$. The first target center has reduced denominator of valuation $`b`$, and then determines $`r`$ too. This argument uses $`b\ge j+1`$ so the residue is unaffected by the choice of its lift.

Let $`W_i(t)`$ count the union over these $`b,r`$. It counts each image pair once. For fixed $`b,r`$, integration in $`t`$ equals integration in $`u`$ over a full period because the target function is periodic and $`Qu+r/p^b`$ is uniform modulo one. By (5),

```math
G(Qu+r/p^b)=\prod_l F_{j_i-j_l}(u)
```

for all sufficiently large $`N`$, since $`p^{j_l+b}`$ divides all labels of $`H`$. In particular the probabilities of the two conditioning events agree. Sum the count and its integral against $`G`$ over $`b,r`$. There are $`\varphi(Q)`$ choices of $`r`$ at each $`b`$, giving exactly [equation (9)](amplification.md#4-filling-the-square).

## 2. Recognizing the images

We verify the use of the upper comparison on complements of these counts. At each target center $`z^*`$ elect a representative $`v_0`$ with least $`\nu_p(v_0)`$, breaking ties by the least speed. Put

```math
m=\nu_p(v_0),\qquad y=p^m z^*\bmod p^{j+1}.
```

The residue $`y`$ is obtained from $`v_0 z^*\bmod p^{j+1}`$ by division by the unit $`v_0/p^m`$. For $`0\le c\le j`$ let $`L_c`$ be the bit recording the existence of a label $`v\in Y`$ with $`vz^*\in\mathbb Z`$ and $`\nu_p(v)=m+c`$. These bits use only the denominator of $`z^*`$ in lowest terms. All this information is permitted by the [fixed-level comparison](../prime-exchange/residues.md#1-extension-of-the-comparison). Use period $`p^{j+1}`$, or a common higher power for finitely many boxes. The functions being integrated are one-periodic.

Write $`m_l,y_l,L_{l,c}`$ for the data of the two centers. A proposed image must have $`b=m_1\in E_1`$ and

```math
p\nmid y_1,\qquad y_1\equiv r\pmod {p^j},
  \qquad \nu_p(y_1-r)=j. \tag{11}
```

The final test means divisible by $`p^j`$ but not $`p^{j+1}`$, so only the displayed precision is used. These conditions are necessary and sufficient for the first source center to be eligible at $`b`$ under the inverse map. Necessity uses the fact that the original witness label is also a label of the target center. Hence $`m_1\le b`$ and the denominator gives $`m_1\ge b`$. For sufficiency take the target representative itself.

For the second center require some $`0\le c\le j`$ such that

```math
\begin{aligned}
  L_{2,c}&=1,\qquad b_2=m_2+c\in E_2,\qquad b_2\ge b,\quad b_2\ne b+j,\\
  \nu_p\big(p^c y_2-r p^{b_2-b}\big)&=j.
\end{aligned} \tag{12}
```

Use $`b_2>b`$ if the strict comparison was required. For necessity, the original witness label $`w`$ with valuation $`b_2`$ gives the second target center. Thus $`b_2\ge m_2`$. In addition

```math
p^{b_2} z_2^*-r p^{b_2-b}=Qp^{b_2}z_2
```

has valuation $`j`$. If $`b_2>b+j`$, the second term on the left is divisible by $`p^{j+1}`$, so the reduced denominator of $`z_2^*`$ has valuation $`b_2-j`$, giving $`m_2\ge b_2-j`$. If $`b_2<b+j`$, the second term has valuation less than $`j`$ and the first must have the same valuation, so the denominator has valuation $`b`$ and $`m_2\ge b`$. The omitted case $`b_2=b+j`$ is the only one in which cancellation can lower the denominator valuation arbitrarily.

For sufficiency use a label $`w`$ in $`L_{2,c}`$. Then $`wz_2^*-rw/p^b`$ is an integer of valuation exactly $`j`$ by (12), so $`wz_2`$ is an integer prime to $`p`$. The same calculation with $`v_0`$ proves the sufficiency used in (11).

For any fixed box the two finite vectors $`(y_l,(L_{l,c})_{0\le c\le j})`$ can be read by separate predicates on the two representatives. For each pair of vectors the truth of (11) and (12) with some $`r,c`$ is a function only of the **two labels**, since they supply $`m_1,m_2`$. This holds also for the negation of the test. Thus both the transported subcount and its complement in that box are finite sums of the permitted pair tests. In the large square of [Amplification §4](amplification.md#4-filling-the-square) subdivide also at all real endpoints. The part outside the disjoint boxes requires only the original representative choices. This proves the assertion about the unused pairs.
