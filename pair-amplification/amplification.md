# Copies of a deficit at different distances

[Main results and proof index](README.md)

## 1. The separated case

Use (1) and (2) of [Theorem 1](README.md#1-the-lists). Here $`t`$ is uniform modulo one, $`h/B`$ lies in a fixed compact interval in $`(0,\infty)`$ and the fast list lies in $`[A,LA]`$ for some $`A=A_N\ge1`$ and fixed $`L`$. We may take $`A/B\to\infty`$.

Fix a prime $`p`$. Suppose that

```math
\min_{v\in H\cup Y}\nu_p(v)\to\infty.
```

A center $`z`$ of $`Y`$ is a rational point with $`vz\in\mathbb Z`$ for at least one $`v\in Y`$. Call it eligible at $`b`$ if there is such a $`v`$ with $`\nu_p(v)=b`$ and $`p\nmid vz`$. Then $`b`$ equals the valuation of its reduced denominator and is unique. Eligibility is a center predicate, invariant under integer translations. In forming counts always use one representative at each center.

Fix two disjoint bounded intervals $`I_1,I_2`$ of positive separation. Let $`P_0`$ count ordered pairs of centers with

```math
NA(t-z_i)\in I_i,\qquad
z_i\ \text{eligible at }b_i,\qquad
b_i\in E_i,\quad b_1\le b_2. \tag{4}
```

Allow arbitrary sets $`E_i=E_{i,N}`$ of nonnegative integers, restricting them to values attained on $`Y`$. One may replace $`\le`$ by $`<`$ in (4). Suppose

```math
\min_{h\in H}\nu_p(h)-\max E_1\longrightarrow\infty.
\tag{5}
```

Ignore cases of empty lists or empty sets, for which the assertion is immediate.

**Lemma 2.** We have $`\mathbb E[F_H P_0]=p_N(H)\mathbb E P_0+o(1)`$.

An eligible center can be represented by the least speed giving it among those with least valuation. Its eligibility and $`b_i`$ are determined by its denominator and this label. The order comparison is a test on the two labels. Thus the [upper comparison](../prime-exchange/README.md#1-two-lists) already gives one direction. We prove the reverse.

## 2. Many slow events

Take a subsequence on which

```math
\mathbb E P_0-\mathbb E[P_0\mid F_H=1]\longrightarrow d>0. \tag{6}
```

The miss probability is bounded below for large $`N`$ by the [Poisson law](../poisson-rows/README.md#1-the-law), and the counts are uniformly integrable by the distinct-center theorem applied on an enclosing fixed fast window. We derive a contradiction.

For each fixed integer $`e`$, use $`F_e=F_{p^e H}`$ for large $`N`$ when the labels are integral. Along a further subsequence the joint law of $`P_0`$ and $`(F_e)_{e\in\mathbb Z}`$ converges, defining early terms arbitrarily where necessary. Write $`P_\infty`$ for the limit of $`P_0`$, and $`f_e`$ for the limiting bits. The same convergence holds for expectations of $`P_0`$ times cylinder functions of these bits, by uniform integrability.

The law of the limiting bits has a Poisson representation. In the [marked limit for the slow list](../poisson-separation/arithmetic.md#1-joint-limits) take a process $`Z`$ of clusters $`(s,C)`$ with intensity $`ds\,\tau(dC)`$ and rational dilations $`D_q(s,C)=(qs,qC)`$ preserving this law. The bit $`f_e`$ tests absence of a point of $`D_{p^e}Z`$ with a root of integral finite coordinate and $`|s x|\le1`$, where $`x`$ is the speed label $`h/B`$ and $`s`$ is read after dilation. Indeed at finite $`N`$ simultaneous dilation changes the finite coordinate $`h(\beta-z)`$ to $`(p^e h)(\beta-z)`$ and the real test to $`|N(p^e h)(t-z)|\le1`$. For integral $`p^e h`$ this gives exactly the required event. The finite windows are compact and the real boundaries have zero intensity. This proves the representation on taking finite collections of bits.

Put $`a=\Pr(f_0=1)>0`$. Fix an arbitrary positive integer $`n`$. For a positive integer $`J`$ set $`j_i=iJ`$ for $`1\le i\le n`$. As $`J\to\infty`$,

```math
\begin{aligned}
  \Pr(f_{-j_l}=1\ \forall l)&\to a^n,\\
  \Pr(f_{j_i-j_l}=1\ \forall l)&\to a^n,\\
  \mathbb E\left[P_\infty\prod_l f_{j_i-j_l}\right]
  &\to a^{n-1}\mathbb E[P_\infty f_0]\qquad(1\le i\le n).
\end{aligned} \tag{7}
```

To see the mixing used here, the reading window for $`f_0`$ is contained in $`[-R_0,R_0]\times U`$, with $`\tau(U)<\infty`$ by the first moment bound on roots with integral finite coordinate. Before dilation the window for $`f_e`$ is contained in

```math
[-p^{-e}R_0,p^{-e}R_0]\times p^{-e}U,\qquad
\tau(p^{-e}U)=p^e\tau(U).
```

Two such regions have intersection intensity $`O(p^{-|e-e'|})`$. Removing intersections therefore gives independence at vanishing cost for any fixed number of mutually separating indices, also against any fixed finite block of indices separated from them. For the last limit of (7) approximate the conditional expectation of $`P_\infty f_0`$ given all the bits in $`L^1`$ by bounded functions of finitely many bits. This uses no joint independence assumption about $`P_\infty`$.

## 3. The variance bound

Use one event for the target pairs,

```math
G(t)=\prod_{l=1}^n F_{-j_l}(t).
```

For fixed $`n,J`$ this is the miss on a list satisfying (1) at a compact slow scale. Indeed dividing the labels by a fixed integer increases their defects by at most that factor, and each original defect divides the new one. Its probability has a positive lower limit by the Poisson law. Write

```math
\partial_G X=\mathbb E X-\mathbb E[X\mid G=1].
```

For every allowed nonnegative pair test, $`\partial_G X\ge-o(1)`$, by the input comparison.

Let $`X_T`$ be the count of **all** distinct centers of $`Y`$ with $`NA(t-z)\in[0,T]`$, using no eligibility condition. For each fixed $`T>0`$,

```math
\mathbb E X_T=\lambda_N T,\qquad
\lambda_N\le CL,\qquad
\partial_G\big(X_T(X_T-1)\big)\le CLT+o(1). \tag{8}
```

Here $`\lambda_N`$ is the number of centers modulo one divided by $`NA`$. The unconditional factorial moment is $`(\lambda_N T)^2+o(1)`$ by the second line of (3), since the error interval at a representative $`v`$ is $`(v/A)[0,T]`$. The conditional first moment is $`\lambda_N T+o(1)`$ by the first moment input. Nonnegative conditional variance proves the last inequality.

## 4. Filling the square

There is one summable exception in the transport. For $`j\ge1`$ write $`P_{0,j}`$ for $`P_0`$ with the pairs having $`b_2-b_1=j`$ omitted. Take a further subsequence on which $`\mathbb E(P_0-P_{0,j})\to e_j`$ for every fixed $`j`$. Then $`\sum_j e_j\le\lim\mathbb E P_0<\infty`$ by disjointness. In particular $`e_{iJ}\to0`$ for every $`i\ge1`$ as $`J\to\infty`$.

Choose an integer $`S\ge1`$ with $`I_1,I_2\subset[-S,S]`$, and constants $`0<d_0<D_0`$ bounding all distances $`|s_1-s_2|`$ for $`s_i\in I_i`$ from below and above. Take $`J`$ large enough that $`p^J d_0>D_0`$. Set $`Q_i=p^{j_i}`$. For each $`i`$, [the transport lemma](transport.md#1-the-copies) gives a target pair count $`W_i`$ supported on the box $`Q_i I_1\times Q_i I_2`$ in the two coordinates $`NA(t-z)`$. It counts a subset of the ordered center pairs in the box. Its deficit satisfies

```math
\partial_G W_i=\varphi(Q_i)
  \left(\mathbb E P_{0,j_i}-
  \mathbb E[P_{0,j_i}\mid F_{j_i-j_l}=1\ \forall l]\right), \tag{9}
```

where $`\varphi`$ is Euler's totient. Take $`n`$ fixed first. The term in parentheses is bounded below by the same expression with the full counts $`P_0`$, less $`\mathbb E(P_0-P_{0,j_i})`$. By (6), (7) and the summable exception we can take $`J`$ so large that the term in parentheses has lower limit at least $`d/2`$ for every $`i`$.

Let $`T=2S Q_n`$. For $`i`$ use $`Q_n/Q_i`$ copies of $`W_i`$ translated along the diagonal, adding $`(2k+1)S Q_i`$ to both window coordinates for $`0\le k<Q_n/Q_i`$. Every copy has the same deficit up to $`o(1)`$. Indeed it is obtained by translating the time argument by $`O(T/(NA))`$ in the count. Moving the translation to $`G`$ instead changes it on a set of measure $`O_{n,J,T}(B/A)=o(1)`$ by counting endpoints. Apply uniform integrability on the fixed fast box.

All the boxes are disjoint up to null boundaries. For distinct $`i`$ their distance ranges are disjoint. For fixed $`i`$ they occupy successive squares of side $`2S Q_i`$ inside $`[0,T]^2`$. By [the finite predicates](transport.md#2-recognizing-the-images), the unused portion of $`X_T(X_T-1)`$ is a finite sum of nonnegative tests allowed by the upper comparison. Thus (8) and (9) give

```math
CL T\ \ge\ \frac{d}{2}\sum_i
  \frac{Q_n}{Q_i}\,\varphi(Q_i)
  =\frac{d}{2}\,\frac{nT}{2S}(1-1/p).
```

Choosing $`n`$ large enough gives a contradiction, proving Lemma 2. Here $`J`$ and $`T`$ may depend on $`n`$ and are fixed before taking the final limit in $`N`$.
