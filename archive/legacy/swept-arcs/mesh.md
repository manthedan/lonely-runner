# Using the perturbed mesh

[Main results and proof index](README.md)

Suppose on a subsequence that $`\limsup p_N\le10^{-16}`$, where $`p_N`$ denotes the miss probability in [Theorem 1](README.md#1-a-positive-miss-probability). Use the notation and test of [the two-list calculation](../color-prices/README.md). We describe all changes in its endpoint argument.

## 1. Means and endpoint tests

Set $`s=1/3,\ J=10^7`$ and

```math
F(t)=\sum_v\min(vt,m_v)\qquad (t\ge0)
```

in normalized units, writing $`F_G`$ for the sum on $`G`$ alone. The total $`m_{\mathrm{tot}}=\sum_v m_v`$ is at least $`1-p_N`$. Choose the least $`t_j\ge0`$ with $`F(t_j)=js/J`$ for $`0\le j\le J`$, possible eventually by continuity. We have $`t_J\le\max_v m_v/v\le N^{-1-\mu+o(1)}`$. Use all $`d_{v,j}=v t_j`$ for $`v\in G`$ in the [displacement lemma](levels.md#1-a-uniform-choice-of-displacement), and set

```math
t'_j=r_Nt_j,\qquad \tau=t'_J,\qquad s'=F(\tau).
```

If $`G`$ is empty we may take $`r_N=1`$. By monotonicity and $`F(rt)\le r F(t)`$ for $`r\ge1`$, we have

```math
F(t'_j)=js/J+o(1),\qquad s'=s+o(1).
```

For each label there is at most one interval of hits on $`[t,t+\tau]`$ up to null boundaries, since $`v\tau\le N^{-1+o(1)}`$.

Use $`x,u`$ for the counts of labels hitting just one endpoint in $`G,W`$ respectively, and $`g,w_0`$ for counts hitting both. Add the same independent Poisson padding $`P`$ to get $`w=w_0+P`$ with $`\mathbb E P=2-m_{\mathrm{tot}}`$. The means of $`z=(x,g,u,w)`$ are

```math
m'=(q,b,2s'-q,2-s'-b),\qquad q=2F_G(\tau).
```

Pass to limits of $`q,b`$ denoted by $`q_*,b_*`$. Then

```math
0\le q_*\le2s,\qquad 0\le b_*\le2-s,\qquad
m=(q_*,b_*,2s-q_*,2-s-b_*)=\lim m'.
```

Choose a test $`Q`$ in [the quadratic certificate](../color-prices/prices.md#1-the-test-and-the-prices) using any rectangle containing $`q_*,b_*`$. For this fixed test the moment estimates apply as follows.

* Use the field $`U`$ and all identities in [the moment inputs](../color-prices/moments.md#2-the-moment-inputs), taking the limiting means in the prices. Those estimates use bounded unions of arcs with arbitrary positions and so are unchanged by the offsets or the perturbed mesh. For $`W`$ empty, $`U=P-\mathbb EP`$. The same estimates follow directly from pair factorization, disjointness at each label and the centered second and third Poisson moments. In fact the joint integral error of two arcs at distinct labels is $`O(1/(NH))`$ by the pair spacing bound, where $`H`$ is the reduced pair height of exponent $`\mu>2`$.
* The four modified cubics in $`x,g`$ have nonnegative coefficients. Each has expectation at most its price plus $`o(1)`$ by (2) of [the displacement lemma](levels.md). Indeed the factor $`l(n)`$ in the certificate supplies the pointwise completion bound because $`nl(n)`$ is bounded, with $`n=x+g+u+w`$. All component intervals are subsets of allowed windows at one of the two mesh endpoints. This proves [the cubic bound (12)](../color-prices/endpoints.md#2-the-four-modified-cubics) without any filling error.

## 2. Charging the last departure

Use [the mesh and overlap count](../color-prices/endpoints.md#3-a-mesh-and-the-overlap-count) with $`t'_j`$ in place of $`t_j`$. Thus $`L_j`$ counts departures of initial hits at step $`j`$, $`R_j`$ counts hits there absent initially and $`R_j^*`$ counts those in $`R_j`$ also present at the end. These are unpadded. Let $`B=\sum_j L_j^G R_j^{*,G}`$ with superscript $`G`$ indicating restriction to this list. Then $`B\le x^2/4`$. Put $`\beta_N=\mathbb E B`$, and $`C=\max(B,1_{\{g+w=0\}})`$. We record the estimates to check the effect of the perturbation.

Each step now has mean loss of initial labels $`s/J+o(1)`$. Thus $`0\le\Delta_j=\mathbb E L_j^G\le s/J+o(1)`$ with $`\sum\Delta_j=q/2`$. Since $`J`$ is fixed and $`\mathbb E R_j=F(t'_j),\ \mathbb E R_j^G=\sum_{i\le j}\Delta_i`$, the same pair and mixed formulas give

```math
\begin{aligned}
  \sum_j\mathbb E L_j R_j&=s^2/2+s^2/(2J)+o(1),\\
  \sum_j\mathbb E L_j^G R_j^G&=q^2/8+\tfrac12\sum_j\Delta_j^2+o(1),\\
  \mathbb E B w&=\beta_N m_3+o(1),\qquad
    0\le\beta_N\le q^2/8+s^2/(2J)+o(1).
\end{aligned} \tag{5}
```

Here $`m_3=2-s-b_*`$ is the limiting mean of $`w`$.

For $`C-B=1`$ there is no common hit and $`B=0`$. Outside the mesh miss event of probability at most $`(J+1)p_N`$, charge the first step where all initial hits have left. There is at least one pair in $`L_jR_j`$. Charge all pairs not entirely in $`G`$ by $`\sum_j(L_jR_j-L_j^G R_j^G)`$. On the remaining event we have an initial departure in $`G`$, a transient hit in $`T_j=R_j^G-R_j^{*,G}`$ and at least one final hit absent initially, counted by $`A`$ of mean $`s'`$. These three tests are disjoint at each label.

For $`A`$ restricted to $`G`$ first bound all mesh counts by a fixed cutoff, losing in probability a quantity tending to zero as the cutoff increases by bounded first moments and fixed $`J`$. This supplies a completion cap on $`L_j^G T_j A^G`$ restricted to that event. All three tests split into a bounded number of intervals, each contained in a window (1) at a mesh time, since they require hits there. Thus we can use (2) again for this product with the cutoff. With $`A`$ restricted to $`W`$ use the mixed moment formula directly. Sending the cutoff to infinity yields a combined charge of at most

```math
\begin{aligned}
  s'\sum_j\Delta_j\mathbb E T_j+o(1)
  &=s\left(\sum_j\mathbb E L_j^G R_j^G-\beta_N\right)+o(1)
\end{aligned}
```

by the pair estimates. Adding $`\beta_N`$, the mesh miss and the other pairs gives, by (5),

```math
\mathbb E C\le s^2/2-(1-s)(q^2/8-\beta_N)
  +s^2/(2J)+(J+1)p_N+o(1). \tag{6}
```

## 3. Comparison

Use the price for $`\beta=\min(\beta_N,q_*^2/8)`$. The difference $`\beta_N-\beta`$ is in $`[0,s^2/(2J)+o(1)]`$ by (5). The term $`C`$ has nonnegative coefficient. The coefficients are bounded by seven, and $`m_3\le2`$. By (5), (6), the cubic bound and the other moment estimates, with $`p=\limsup p_N`$,

```math
\limsup\mathbb E Q
  \le -10^{-4}+7\left(5s^2/(2J)+(J+1)p\right)<-9\cdot10^{-5}.
```

The certificate gives $`Q\ge0`$ unless $`g+w=0`$ and $`x+u\le1`$. Then at least one endpoint is missed, costing probability at most $`2p_N`$, and $`Q\ge-21-14|U|`$. By $`\mathbb E U^2\le2+o(1)`$ from the moment inputs,

```math
\liminf\mathbb E Q\ge-42p-28\sqrt p>-10^{-6}.
```

This contradiction proves the theorem.
