# Endpoints and surviving overlaps

[Main results and proof index](README.md)

Assume the hypotheses of [the theorem](README.md#1-statement) and $`\limsup p_N\le10^{-16}`$. Put

```math
s=1/3,\quad \epsilon_0=10^{-10},\quad m_{\mathrm{tot}}=\sum_v m_v.
```

By the union bound $`m_{\mathrm{tot}}\ge1-p_N`$. The function $`F(t)`$ is continuous with final value $`m_{\mathrm{tot}}`$, so a least $`\tau>0`$ with $`F(\tau)=s`$ exists eventually. We have $`\tau\le\max m_v/v\le N^{-1-\mu+o(1)}`$, so $`v\tau\le N^{-1+o(1)}`$ uniformly. When moving from time $`t`$ to $`t+\tau`$, each label can hit in just one interval of this time segment, ignoring null boundaries.

Use the fast set $`F_*`$ in (5) and suppose the obstruction (8) is impossible on any subsequence.

## 1. The exposures and common hits

Use the tests

```math
A_{1,v}=A_v\mathbin\triangle(A_v-\tau v),\qquad
A_{2,v}=A_v\cap(A_v-\tau v).
```

These detect hits at just one endpoint, called exposed hits, and at both, called common hits. Use the counts $`x,g,u,w_0`$ of [the moment formulas](moments.md#2-the-moment-inputs), the field $`U`$ there, and $`w=w_0+P`$ for independent Poisson padding of mean $`2-m_{\mathrm{tot}}`$. Then

```math
z=(x,g,u,w),\qquad \mathbb E z=(q,b,2s-q,2-s-b),
  \quad q=2F_G(\tau),
```

where $`F_G`$ uses only the terms of $`G`$ in $`F`$. If $`g+w=0`$ and $`x+u\le1`$, at least one endpoint is missed, so this event has probability at most $`2p_N`$.

## 2. The four modified cubics

Let $`T`$ be the sum in the test $`Q`$ of the terms modified by $`l(n)`$, so

```math
T=l(n)\sum_{k=0}^3 a_k (x)_k(g)_{3-k}.
```

We show

```math
\mathbb E T\le\sum_{k=0}^3 a_k q^k b^{3-k}
  +10^4\epsilon_0+o(1). \tag{12}
```

For a $`G`$ label write $`e_i,h_i`$ for the indicator of its exposed and common hits respectively. An ordered triple of distinct labels contributes $`l(n)`$ times the expression

```math
a_3 e_1e_2e_3+\frac{a_2}{3}\sum e_i e_j h_k
  +\frac{a_1}{3}\sum e_i h_j h_k+a_0 h_1h_2h_3,
```

where each sum has three terms. In this expression $`l(n)`$ provides the required fixed completion bound in [the product estimate](levels.md#2-a-product-bound). Indeed each third label must be among the $`n`$ hits and $`nl(n)`$ is bounded.

Split each role into fast and other labels. For any of the seven parts with a fast role, use case 2 of that estimate on each product. All the intervals are in $`[-R/N,R/N]`$ for some $`R=N^{o(1)}`$, using the bound on $`v\tau`$.

For the remaining part write $`L_i=e_i+h_i`$. In the same order of monomials with $`L`$ replacing $`e`$, the four coefficients, **per term**, become

```math
a_3,\quad a_2/3-a_3,\quad a_1/3-2a_2/3+a_3,\quad
a_0-a_1+a_2-a_3.
```

They are nonnegative by (2) and at most 28. Recenter time at $`t+\tau/2`$. The common tests are centered. The union tests $`L_i`$ are contained in centered intervals obtained by filling any gap between the two arcs, of length cost at most $`\epsilon_0/N`$ per label by the failure of (5). Apply case 1 using these containing intervals. The scores retain their original support and caps. The sum of lengths in any one role is at most $`m_{\mathrm{tot}}+s+\epsilon_0<3`$, since the union adds at most the loss $`s`$. Hence replacing the totals for $`L_i`$ by their enlarged totals costs at most $`8\cdot28\cdot3\cdot9\epsilon_0`$ in all.

Without the filling error, expand back to $`e,h`$ in the resulting products of totals. Combining the eight parts gives (12).

## 3. A mesh and the overlap count

Fix $`J=10^7`$ and choose a mesh $`0=t_0<\cdots<t_J=\tau`$ with $`F(t_j)=js/J`$. At step $`j`$ write

* $`L_j`$ for the number present initially and at $`t+t_{j-1}`$ but absent at $`t+t_j`$,
* $`R_j`$ for the number present at $`t+t_j`$ but absent initially,
* $`R_j^*`$ for those in $`R_j`$ also present at $`t+\tau`$.

All these counts are unpadded. Use a superscript $`G`$ to restrict to that list. Take

```math
B=\sum_j L_j^G R_j^{*,G},\qquad \beta_N=\mathbb E B.
```

Every ordered pair counted uses a departing and an arriving label from the exposed set, and is counted at most once. Thus $`0\le B\le x^2/4`$. Also

```math
\begin{aligned}
  \mathbb E L_j&=s/J,\quad \mathbb E R_j=js/J,\\
  \mathbb E L_j^G&=\Delta_j=F_G(t_j)-F_G(t_{j-1}),\quad
    \mathbb E R_j^G=F_G(t_j).
\end{aligned}
```

The tests in each product are disjoint at each label. By the pair formulas, the mixed formula for $`B w`$ and $`0\le\Delta_j\le s/J`$,

```math
\begin{aligned}
  \sum_j \mathbb E L_j R_j &=s^2/2+s^2/(2J)+o(1),\\
  \sum_j \mathbb E L_j^G R_j^G
  &=q^2/8+\tfrac12\sum_j \Delta_j^2+o(1),\\
  \mathbb E B w &=\beta_N m_3+o(1),\qquad
    0\le\beta_N\le q^2/8+s^2/(2J)+o(1).
\end{aligned} \tag{13}
```

## 4. A bound using transient hits

For $`C=\max(B,1_{\{g+w=0\}})`$ we claim

```math
\mathbb E C\le s^2/2-(1-s)(q^2/8-\beta_N)
  +s^2/(2J)+(J+1)p_N+s\epsilon_0+o(1). \tag{14}
```

Indeed $`C-B`$ is the indicator that $`g+w=B=0`$. Outside a set of probability at most $`(J+1)p_N`$ all mesh times are covered. With no common hit, take the first step $`j`$ by which all initial labels have left. Then at least one pair in $`L_j R_j`$ exists. Unless both labels lie in $`G`$, we can charge

```math
\sum_j (L_j R_j-L_j^G R_j^G).
```

In the remaining case with $`B=0`$ we must use one of

```math
T_j=R_j^G-R_j^{*,G},
```

the new $`G`$ hits which are absent at both endpoints.

For labels outside the fast subset of $`G`$, such transient hits have total mean at most $`\epsilon_0`$ at each step. Indeed the only possible transient positions in the initial phase lie in the gap of length at most $`(v\tau-m_v)_+`$ between the two endpoint arcs. Thus for $`T_j'`$ counting the fast part of $`T_j`$, the expected cost of using $`L_j^G(T_j-T_j')`$ summed over the mesh is at most $`s\epsilon_0+o(1)`$ by the pair formulas.

In the remaining case there is also a final hit absent initially. Call the count of those hits $`A`$, of expectation $`s`$. The three tests in $`L_j^G T_j' A`$ are pairwise disjoint at each label. We may first restrict all the mesh counts to be bounded by a fixed constant, meaning we discard the event that any exceeds it. The probability cost tends to zero as that bound increases, by the first moments and fixed $`J`$. This gives the needed completion cap. With the final role in $`G`$ apply case 2 of (9), since the second position consists of fast speeds. With the final role in $`W`$ use the mixed formula.

The cost after sending the bound to infinity is therefore at most

```math
s\sum_j \Delta_j\mathbb E T_j'+o(1)
  \le s\sum_j \mathbb E L_j^G T_j +o(1)
  = s\bigg(\sum_j\mathbb E L_j^G R_j^G-\beta_N\bigg)+o(1).
```

Adding $`\mathbb E B`$, the mesh miss and the preceding charges, we obtain

```math
\mathbb E C\le
  \sum_j\mathbb E L_j R_j
  -(1-s)\bigg(\sum_j\mathbb E L_j^G R_j^G-\beta_N\bigg)
  +(J+1)p_N+s\epsilon_0+o(1).
```

Using (13) proves (14).
