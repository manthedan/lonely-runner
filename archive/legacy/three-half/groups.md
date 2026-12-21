# Comparing the three joint miss events

[Main results and proof index](README.md)

## 1. A probabilistic lemma

On a sequence of probability spaces take nonnegative integer counts

```math
C_i\le R_i\quad(i=1,2,3),\qquad Z.
```

Think of $`C_i`$ as the count on a core, $`R_i`$ as the count after expanding that group, and $`Z`$ as the count outside all expanded groups. Assume their second moments are bounded and the probability that $`R_1,R_2,R_3,Z`$ all vanish tends to zero. Use subsequences throughout so that the following expectations have limits, and denote limits by $`\mathbb E`$. It suffices to take limits for the countably many tests used below.

Assume the identities of [the three-group surplus lemma (1)](../three-directions/scalar.md#1-hypotheses-and-notation) hold with $`Z`$ and any choice of one count from each pair $`(C_i,R_i)`$. Explicitly, use $`X_i=C_i`$ or $`R_i`$, $`F_i`$ any fixed bounded function of $`X_i`$, $`Y`$ either $`X_k`$ or $`Z`$, and $`i,j,k`$ distinct. We require

```math
\begin{aligned}
  \mathbb E[F_i Y]&=(\mathbb E F_i)(\mathbb E Y),\\
  \mathbb E[F_i X_j Y]&=(\mathbb E F_i)(\mathbb E X_j)(\mathbb E Y),\\
  \mathbb E[F_i F_j X_k]&=\mathbb E[F_i F_j]\,\mathbb E X_k.
\end{aligned} \tag{6}
```

Put

```math
B_i=\mathbf1_{\{C_i=0\}},\qquad A_i=\mathbf1_{\{R_i=0\}},
  \qquad \beta=\mathbb E Z.
```

We need two additional estimates on core events.

```math
\mathbb E[B_i B_j]=\mathbb E B_i\,\mathbb E B_j,\qquad
\mathbb E[Z B_1B_2B_3]=\beta\,\mathbb E[B_1B_2B_3]. \tag{7}
```

**Lemma.** Suppose $`1/2\le\beta<1`$. These conditions are impossible if all $`\mathbb E A_i>0`$ and there are numbers $`u_i>0,\ h_i\ge0`$ with

```math
\begin{gathered}
\sum_i u_i=1,\qquad \sum_i h_i=1-\beta,\qquad
\gamma_i=u_i+h_i<1,\\
\mu_i=\mathbb E C_i\le u_i,\qquad
\ell_i=\mathbb E(R_i-C_i)\le h_i,\\
  \limsup\mathbb E_N[C_i(C_i-1)]\le u_i^2,\qquad
  \limsup\mathbb E_N[R_i(R_i-1)]\le\gamma_i^2.
\end{gathered} \tag{8}
```

Here $`\mathbb E_N`$ denotes expectation before passing to the limit.

## 2. The two largest groups

Order so that $`\gamma_1=P\ge\gamma_2=Q\ge\gamma_3`$. We show

```math
P+2Q/3\le1. \tag{9}
```

Suppose otherwise. Write $`\rho=1-P,\ \sigma=1-Q,\ t=P+Q-1>0`$.
Use [the surplus bounds (4)–(6)](../three-directions/scalar.md#3-a-restriction-on-the-two-largest-groups) on $`R_1,R_2,R_3,Z`$. Those inequalities and the exclusion of $`t\ge1/2`$ use only the second moments, (6), $`\sum_i\gamma_i=2-\beta`$ and $`\beta\le\rho+\sigma`$. In detail, with $`c=(\rho+P^2)(\sigma+Q^2)`$ they give

```math
\rho\ge t\sigma,\qquad
2t\sqrt{\rho\sigma}\Big(\sqrt c+\sqrt{c-P^2Q^2}\Big)
  \le\beta(PQ)^{3/2},\qquad
t<1/2.
```

The argument in the cited proof using $`\beta\le1/2`$ starts only after this range has been excluded.

Now set $`x=\rho/Q,\ y=Q`$. Since $`Q\le(1+t)/2<3/4`$ we have $`\sigma>1/4`$. The first inequality gives $`x\ge\sigma/(1+\sigma)>1/5`$ and the supposed failure gives $`x<2/3`$. Replace the parenthesis in the second inequality by $`2\sqrt{c-P^2Q^2}`$, use $`\beta\le 1-t`$, divide by $`Q^{3/2}`$ and square. This contradicts [the polynomial estimate (5)](pressure.md#4-a-bound-used-to-obtain-the-domain), since

```math
t=(1-x)y,\qquad P=1-xy,\qquad
c-P^2Q^2=P^2(1-y)+xy(1-y+y^2).
```

This proves (9).

## 3. A lower bound by comparing excess counts

Define

```math
\begin{gathered}
p=\mathbb E[B_1B_2B_3],\quad p'=\mathbb E[A_1A_2A_3],\quad
D_i=B_i-A_i,\quad d_i=\mathbb E D_i,\\
E_i=C_i-1+B_i,\quad E'_i=R_i-1+A_i,\quad
z_i=\mathbb E E_i,\quad b_i=\mathbb E B_i=1-\mu_i+z_i.
\end{gathered}
```

Thus $`E'_i\ge E_i\ge0`$, $`D_i\le R_i-C_i`$ and $`\mathbb E E'_i=z_i+\ell_i-d_i`$. We have $`0\le d_i\le\ell_i`$ and $`0\le z_i\le\min(\mu_i,u_i^2/2)`$ by (8). Put $`q_i^0=1-\mu_i-\ell_i\ge0`$. As in the polynomial lemma, sums indexed by $`i`$ take all three cyclic orders of $`i,j,k`$.

We use the exact expansion behind [the surplus lower bound](../three-directions/scalar.md#2-upper-and-lower-bounds-for-a-joint-miss). For the core counts it gives

```math
p=\prod_i(1-\mu_i)+\sum_i z_i(1-\mu_j)(1-\mu_k)
  +\sum_i(1-\mu_i)\mathbb E[E_j E_k]+S,
  \qquad S=\lim_{M\to\infty}\mathbb E[(E_1\wedge M)E_2E_3].
```

Indeed expand $`(C_1\wedge(M+1)-1+B_1)(C_2-1+B_2)(C_3-1+B_3)`$. At fixed $`M`$ all terms involving $`C_2`$ or $`C_3`$ separate by (6). For the term with $`C_1\wedge(M+1)`$ times bounded indicators, removing the clipping costs $`O(1/M)`$ by (8), and one further application of (6) suffices. This also gives existence of the displayed limit without any third moment assumption. The identical expansion for $`R_i`$ has $`p'`$ on the left, $`q_i^0`$ in place of $`1-\mu_i`$, $`z_i+\ell_i-d_i`$ in place of $`z_i`$ and the corresponding primed excess products.

By (6) and the pair identity in (7), $`\mathbb E[E_jE_k]=z_j z_k`$. The corresponding primed pair products are at least as large. Likewise $`S'\ge S\ge0`$ by comparing at every fixed clipping level. It follows that

```math
\begin{aligned}
  p&=\prod_i b_i-\prod_i z_i+S,\\
  p'&\ge \prod_i(b_i-\ell_i)-\prod_i z_i+S
    +\sum_i(\ell_i-d_i)q_j^0 q_k^0.
\end{aligned}
```

The lower bound on $`p'`$ can only decrease on increasing $`\ell_i`$ to $`h_i`$ throughout. Indeed the derivative of the product is $`-(b_j-\ell_j)(b_k-\ell_k)\le-q_j^0 q_k^0`$, cancelling the only positive derivative in the sum, and all $`q_i^0`$ stay nonnegative. With $`q_i=1-\mu_i-h_i`$ this yields

```math
p'\ge p-\sum_i h_i b_j b_k+\sum_i h_i h_j b_k-\prod_i h_i
  +\sum_i(h_i-d_i)q_j q_k. \tag{10}
```

## 4. Subtracting a selected set of covered events

On the joint miss of the expanded groups, $`Z\ge1`$ except on a set of vanishing measure. Start with the last identity of (7) and subtract the contribution of those joint core misses on which one of the groups in a chosen subset $`S_0`$ has become active. For each single group,

```math
\mathbb E[Z D_i B_j B_k]
  \ge\mathbb E[Z D_i(1-C_j-C_k)]
  =\beta d_i(1-\mu_j-\mu_k).
```

For intersections of two such events,

```math
\mathbb E[Z D_i D_j B_k]\le\mathbb E[Z D_i(R_j-C_j)]
  =\beta d_i\ell_j\le\beta d_i h_j,
```

and the reverse choice gives $`\beta d_j h_i`$ as well. Both calculations use (6) by linearity. Each summand uses just one choice of count per group. Bonferroni's inequality now gives

```math
p'\le\mathbb E[Z A_1 A_2 A_3]\le\beta(p-R_{S_0}), \tag{11}
```

where $`R_{S_0}`$ is the expression in [the polynomial lemma](pressure.md#1-statement).

Comparing (10) and (11) and substituting $`p\ge\prod b_i-\prod z_i`$ shows that the left side of (2) there is nonpositive for every subset. But (8) and (9) allow the polynomial lemma, which makes this expression strictly positive for at least one subset since $`H=1-\beta>0`$ and every $`u_i>0`$. This proves the probabilistic lemma.
