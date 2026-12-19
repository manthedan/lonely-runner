# Information on prime-time balls

[Main results and proof index](README.md)

Work with [Theorem 2](README.md#2-a-process-with-prime-time). Use a mark gate

```math
U=I\times\mathcal C_0,\qquad
\mathcal C_0=\{C:C\text{ meets }
\mathcal L_j\times d^{-1}\widehat{\mathbb Z}^{(p)}\} \tag{3}
```

with $`I`$ a bounded real interval of positive length and $`d`$ a positive integer. These gates have finite mean count on a unit time ball. Retain the full marks whenever a point passes the gate.

## 1. The time words

Write $`D=\mathbb Z_p`$ and

```math
A_n=\{j/p^n:0\le j<p^n\}\subset\mathbb Q_p,
```

so that the translates $`r+D`$ for $`r\in A_n`$ partition $`p^{-n}D`$. For a symbol $`V`$ of finite entropy, use $`V^n`$ for its word of translates by $`\theta_r`$ for $`r\in A_n`$. Write $`\mathcal F=\sigma(F)`$, a field preserved as a whole by the time shifts and dilations. The conditional rate

```math
h(V)=\lim_n p^{-n} H(V^n\mid\mathcal F)
```

exists. Indeed $`A_{n+1}`$ is the disjoint union of $`p`$ translates of $`A_n`$, so the quotients are nonincreasing by conditional subadditivity. All logarithms are natural.

Fix $`i`$. Let $`\nu_i`$ be the mean count on $`D`$ of $`Y_i`$ restricted by a gate (3). Take $`m=p^k`$ and embed $`I`$ as one of $`m`$ consecutive intervals of its length within a larger interval $`P`$. Ignore endpoints of measure zero. Let $`X_1,\ldots,X_m`$ be the restrictions to these intervals using the same outside-coordinate gate and labels. We claim for finite partitions $`V_j`$ of the whole observations $`X_j`$ that

```math
\sum_j h(V_j)-h\left(\bigvee_j V_j\right)
  \le m\nu_i\log m. \tag{4}
```

Use first counts on $`D`$ in the parent gate with $`s\in P`$, with time cells modulo $`p^aD`$ for some $`a\ge0`$. Use finitely many mark classes given by equal subdivisions of $`P`$ and by capped counts of roots in finite label bins and residue cells in bounded outside-coordinate sets. Include all residues at the chosen levels so that multiplication by $`p`$ just permutes the cells. The count symbol has finite entropy by finite means. Write $`h_a`$ for its rate.

Apply $`D_{1/m}`$ and a real translation to transport the parent to each child. Use the transported mark cells in each child with the same time mesh $`p^aD`$. Their join refines the parent counts, since subdivision inside each of $`m`$ equal subintervals refines the original equal subdivision. For $`n\ge k`$, a child word on $`p^{-n}D`$ corresponds to a parent word on $`p^{-(n-k)}D`$ with time mesh $`p^{a+k}D`$. This correspondence preserves conditional entropies since $`F`$ is transported bijectively and is fixed by the real translation in $`Y_i`$. Hence each child rate is $`h_{a+k}/m`$. The deficit is at most

```math
h_{a+k}-h_a\le m\nu_i\log m,
```

since the finer time counts require at most one letter from an alphabet of size $`m`$ for each point after the coarser counts are known.

The deficit for finite words increases on refinement of each symbol by the conditional chain rule. A finite partition on the whole child can be approximated in probability by a coarsening of these counts on a large ball $`p^{-n_0}D`$. Indeed the count tests generate the observations by refinement and exhaustion. For $`n\ge n_0`$, all its translates by $`A_n`$ are read from the counts on $`p^{-n}D`$ since $`p^{-n}D`$ is a subgroup and its mesh is permuted by these shifts. Thus the preceding bound for counts applies to the approximations. The conditional rate error when a symbol on $`r`$ letters is changed with probability $`\epsilon`$ is at most the binary entropy of $`\epsilon`$ plus $`\epsilon\log r`$, by recording the disagreement indicators. This also applies to the join, proving (4).

## 2. A red symbol against the other observations

Independently color the points of $`Z`$ red with probability $`\alpha`$ and green otherwise, $`0<\alpha<1`$. The resulting Poisson processes $`Z_r,Z_g`$ are independent, and the pair is independent of $`F`$.

Take $`W`$ to be any countable finite-entropy symbol on the red process in the unit ball $`D`$. Its translates over $`A_n`$ are independent with their original laws even conditional on $`\mathcal F`$. Use also unit-ball symbols $`C_0`$ on a green gate and $`C_i`$ on one real interval gate (3) of $`Y_i`$. Require finite entropy and that each $`C_i`$, including $`C_0`$, is unchanged by reordering or changing the times inside $`D`$ while keeping the multiset of marks there. For instance one can record counts grouped by finitely many mark tests. Use $`C^\infty`$ for all translates by $`\bigcup_n A_n`$ of the tuple $`C=(C_1,\ldots,C_b,C_0)`$.

For arbitrary $`m_i=p^{k_i}`$ we have

```math
I(W;C^\infty,F,J)
  \le\sum_{i=1}^b
  \left(\frac{H(W)+\sum_{j>i} H(C_j)+H(C_0)}{m_i}
  +\nu_i\log m_i\right). \tag{5}
```

Here the sum over $`j>i`$ ends at $`b`$.

Use the conditional mutual information rate

```math
\mathcal M(V,V')=h(V)+h(V')-h(V,V').
```

First $`I(W;C^\infty,F,J)\le\mathcal M(W,C)`$. To see this keep a fixed word $`C^{n_0}`$ and a finite partition $`J_0`$ of $`J`$. Given $`\mathcal F`$, sum the individual mutual informations for $`W`$ and these observations over $`A_n`$, $`n\ge n_0`$. Independence of the red word entries given $`\mathcal F`$ and conditional subadditivity bound this sum by

```math
I(W^n;C^n\mid\mathcal F)+H(J_0).
```

Indeed $`J_0`$ is unchanged under the shifts, and $`C^n`$ contains the required shifted words. Any change in coset representative is a shift inside $`D`$, under which the observation symbols are unchanged. Divide by $`p^n`$, pass to the rate and exhaust the observations, recalling $`W`$ is independent of $`F`$.

Write $`D_i=(C_{i+1},\ldots,C_b,C_0)`$, in particular $`D_0=C`$. By the chain rule,

```math
\mathcal M(W,D_{i-1})\le \mathcal M(W,D_i)
  +\mathcal M((W,D_i),C_i).
```

The first term at the end of the recursion is $`\mathcal M(W,C_0)=0`$. For the last term take $`m_i`$ copies of $`C_i`$ carried by translations to the $`m_i`$ children in (4). For each one the joint law with $`(W,D_i,F)`$ is the same. Given $`\mathcal F`$, for words $`A`$ of the common symbol and $`V_j`$ of the translated symbols use

```math
\sum_j I(A;V_j\mid\mathcal F)
  \le H(A\mid\mathcal F)+\sum_j H(V_j\mid\mathcal F)
  -H((V_j)_j\mid\mathcal F),
```

by conditional subadditivity. Divide by $`p^n m_i`$, take the limit and apply (4). Countable finite-entropy symbols follow by truncation since the resulting change in rate is at most the one-symbol conditional entropy lost. This proves (5).
