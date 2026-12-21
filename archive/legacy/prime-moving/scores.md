# Scores at the two frequencies

[Statements](README.md) · [The pieces](fixed.md#3-pieces) · [Moments](moments.md)

## 1. Cuts and weights

Use the divided system, the pieces and the local notation of [the preceding chapter](fixed.md). All comparisons first use fixed integers $`B,L`$ in the limiting Gram space. We will let $`L\to\infty`$ at fixed $`B`$, then $`B\to\infty`$. On each kept piece take

```math
G_i=\{p\in G:i-1<t(p)\le i\},\qquad B<i\le L.
```

Use nested equal-interval partitions of $`I_R`$ of lengths

```math
e^{-i}i^{-3}/2\le d_i\le e^{-i}i^{-3}
```

as in [the earlier score calculation](../prime-telescope/scores.md#1-scores). For $`\sigma\in I_R`$ let $`c_i`$ be the center of its interval at stage $`i`$. Put

```math
\begin{split}
&\lambda=10^4(\log B)/B,\qquad
v_i=\min(1,\lambda\max(1,i/(2B))),\\
&r_p=p^{-1/2},\qquad
S_p=r_p\big(e^{ic_i\log p}U_p+e^{-ic_i\log p}U_p^*\big)
  \quad(p\in G_i).
\end{split} \tag{17}
```

Here $`B`$ is sufficiently large that $`\lambda<1/2`$. After stage $`2B`$ split each $`G_i`$ into $`O(i^4)`$ consecutive groups of reciprocal sum $`O(i^{-4})`$. Greedy cutting suffices because each summand is smaller than $`i^{-4}`$ and the stage sum is bounded. We may make the groups on $`\mathcal Q`$ before taking pieces, so the cuts are common to all pieces. In each stage allow a final empty group if necessary.

Use as cuts the end of $`2B`$ and all subsequent group boundaries. At a cut in stage $`i\ge2B`$, including just before its first group, use sums over the active primes up to that cut. Write $`h(p)`$ for the stage of $`p`$. At frequency $`\tau`$ put $`\zeta_p=e^{i(c_{h(p)}-\tau)\log p}`$ and

```math
S=\sum_p v_{h(p)} S_p,\qquad
V=\sum_p v_{h(p)}/p,\qquad W=\sum_p v_{h(p)}^2/p,\qquad
Z=\sum_p v_{h(p)}\operatorname{Re}\zeta_p/p.
```

The scores are commuting self-adjoint operators commuting with $`C`$ and frequency multipliers. On sequences the local action is
$`r_p(\zeta_p Z_p+\bar\zeta_p Z_p^*)`$ before weighting, up to the outside rotations from (13).

We will use

```math
V/v_i\ge i/10,\qquad W\le v_i V,\qquad
\begin{cases}
  |Z-V|\ll v_i & \tau,\sigma\text{ in the same finest interval},\\
  |Z|\ll v_i & \tau\in I_L.
\end{cases} \tag{18}
```

Indeed the last half of the stages before $`i`$ have weights at least $`v_i/2`$ and reciprocal sum $`i/2+O(1)`$ by (12). At the matched frequency each $`|c_h-\tau|\log p\le h^{-3}`$ for $`p\in G_h`$. On the separated bands replace $`c_h`$ by $`\sigma`$ with this same error and use partial summation in the [uniformly bounded cosine sums](../prime-prefixes/rows.md#2-two-consequences-of-the-mesh). The omitted primes above $`R`$ have bounded reciprocal sum. At the terminal cut $`V=L+O_B(1)`$ and $`W=L+O_B(1)`$ by (12) and $`v_i=1`$ eventually at fixed $`B`$.

## 2. Factorization

Work on sequences at a fixed frequency, using (13) without the outside rotations on the indicated tests. Temporarily take complex $`z_0`$ of modulus at most one and real coefficients $`0\le u_p\le1`$. We will use the two choices $`u_p=v_{h(p)}/v_i`$ and $`u_p=v_{h(p)}`$. On $`V_p`$ compress

```math
\exp(z_0 u_p r_p(\zeta_p Z_p+\bar\zeta_p Z_p^*))
```

and denote its matrix by $`M_p`$. Write $`D^\sharp(z_0)=D(\bar z_0)^*`$ for an analytic operator function. We have

```math
\begin{split}
&\log a_p^0=(z_0^2 u_p^2+2 z_0 u_p\operatorname{Re}\zeta_p)/p
  +O(|z_0| r_p^3),\\
&M_p/a_p^0=(I+B_p^\sharp)\mathcal D_p(I+B_p),\\
&B_p=z_0 u_p r_p\bar\zeta_p L_p+B'_p,\qquad
B'_p=B'_p Q_p,\qquad \|B'_p\|\ll |z_0|r_p^2.
\end{split} \tag{19}
```

Here $`a_p^0`$ is the $`h_0`$ entry. The operator $`B_p`$ maps the positive indices to $`h_0`$ and kills $`h_0`$. The block diagonal $`\mathcal D_p`$ fixes $`h_0`$ and is $`I+O(|z_0|r_p)`$ on the positive indices. These are [the triangular factors](../prime-telescope/scores.md#2-triangular-factors). For the complex assertion, all Taylor estimates hold on this disk by the norm bound $`2r_p`$ on the local score. The entry $`a_p^0=1+O(1/p)`$ permits analytic division. The upper row after division gives $`B_p`$, its reflected adjoint the lower column, and the remaining block is obtained by subtraction of their product.

Use the support bound of at most $`K b(h)`$ positive indices through each stage $`h`$ on the active primes. It is preserved by all lowering terms and by $`\mathcal D_p`$. We have there

```math
\left\|\prod_p\mathcal D_p-I\right\|
  +\left\|\sum_p B'_p\right\|\ll_K |z_0| R^{-1/3}. \tag{20}
```

Indeed the diagonal errors on each pattern sum to at most
$`O(|z_0|\sum_{h>B}Kh^3\exp(-e^{h-1}/2))`$. For the row errors sum the bounds
$`O(|z_0|(K h^3\sum_{p\in G_h} p^{-2})^{1/2})`$ by Cauchy on each stage. Both series have the asserted bound. Since all upper rows commute and their products at one prime vanish, the product of $`I+B_p`$ is

```math
\exp(\sum_p B'_p)\prod_p (I+z_0 u_p r_p\bar\zeta_p L_p).
\tag{21}
```

In particular the first factor is $`I+O_K(|z_0|R^{-1/3})`$ on the stated support.

## 3. The correction

At output frequency $`\tau\in I_L`$ and a cut in stage $`i`$, take

```math
J(w)=\prod_p(I-v_{h(p)} r_p e^{i(\tau-w)\log p}L_p).
```

For $`|w-c_i|\le d_i`$ this obeys

```math
\|e^{S/2}J(w)F\|^2
  \ll_K e^{W+2Z}\|F\|^2 \tag{22}
```

on a piece with the stated support. This includes a cut just before a group of stage $`i`$.

Indeed the compression of $`e^S`$ is the product in (19) with $`z_0=1`$, $`u_p=v_{h(p)}`$. In (21) the individual lowering coefficient after multiplication by $`J(w)`$ is

```math
v_h r_p(e^{i(\tau-c_h)\log p}-e^{i(\tau-w)\log p})
  \ll r_p h^{-3}\qquad(p\in G_h)
```

since $`|w-c_h|\log p\ll h^{-3}`$ by nested intervals. The sum of these lowering terms in stage $`h`$ has norm $`O_K(h^{-3}h^{3/2})`$ by Cauchy and the stage reciprocal sum. This is summable. Exponentiate the sum, then use (20) and the scalar factors in (19). This proves (22), as in [the corrected comparison](../prime-telescope/scores.md#4-compensating-the-first-row).
