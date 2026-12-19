# A block of selected divisibility bits

[Statement and proof index](README.md)

Use $`P,Z`$ from [ordinary division](division.md). We need to compare a candidate from $`P`$ with the past of its original class $`X_j`$ in $`X`$. Both the assignment to the class and the coordinate $`\lambda`$ can be invisible in $`Y`$. The information estimate here permits that loss.

## 1. Entropy across a finite partition of a ball

Fix a class $`j`$. Fix a ball $`B=p^{-b}\mathbb Z_p`$ and split it into $`M=p^k`$ equal subballs $`B_i`$. Choose a mark window $`V`$ in $`X_j`$ by requiring at least one root with

```math
\ell\in L_n,\quad |u|_p\le p^n,\quad
a_{\ne p}\in d^{-1}\prod_{r\ne p}\mathbb Z_r, \tag{9}
```

for fixed $`n,d`$. Let $`X_i^V`$ consist of the points in this window with $`\lambda\in B_i`$, keeping their whole marks. Put $`O_i=\bigcup_{l\ne i}X_l^V`$. The rate $`v`$ across all the children is finite since a witnessing root has $`|a_p|_p\le p^{n+b}`$.

For stationary symbols write $`h_1`$ for entropy rate under real-time shift by one. By [the entropy estimate across children](../shared-shear/entropy.md#2-conditional-rates) with trivial conditioning, for finite partitions $`E_i`$ of the respective entire observations $`X_i^V`$,

```math
\sum_i h_1(E_i)-h_1\left(\bigvee_i E_i\right)\le v\log M. \tag{10}
```

Indeed translating $`\lambda`$ in $`X_j`$ is a symmetry, and the map from the parent to each child is given by $`D_M`$ followed by such a translation. The outside-$`p`$ windows in (9) stay fixed. Counts of a mark partition on time mesh $`\delta=1/n_0`$ in the children correspond to counts on the parent at mesh $`\delta/M`$, with the time stretch dividing each rate by $`M`$. For partitions by digits of $`\lambda`$, label cuts and outside-$`p`$ residues at common finite levels, with root counts capped in the mark tests, their join refines the parent count partition at mesh $`\delta`$. Given these parent counts the finer time bins cost at most one $`M`$-letter per point, giving the upper bound. The comparison extends to arbitrary finite partitions by the chain rule and finite block approximation as in the cited proof. These tests recover all marks because the label and $`\lambda`$ supply $`a_p`$.

We may give each point of $`X_i^V`$ one additional bit of any jointly stationary coloring, denoting the observation by $`X_i^+`$. For finite partitions $`E`$ of $`X_i^+`$ and $`G`$ of $`O_i`$ we then have

```math
h_1(E)+h_1(G)-h_1(E,G)\le v(\log M+\log2). \tag{11}
```

For count partitions as just described, retaining the bit increases the marginal rate by at most $`v\log 2`$ and cannot decrease the joint rate. For the uncolored case use (10) and subadditivity on the other children. Approximate $`G`$ by finite joins across the other children and then use monotonicity of the rate difference under refinement and finite block approximation. A change of error probability $`\epsilon`$ on a finite alphabet of size $`a`$ costs at most the binary entropy of $`\epsilon`$ plus $`\epsilon\log a`$ by coding the error indicators and replacements. This proves (11), also for countable partitions of finite entropy by truncation.

## 2. An unobserved selection of Poisson points

Use the block $`[0,1)`$. Let $`W`$ give the total number $`N`$ of $`Z`$ points there and the bits $`B_q`$ of each point in time order for $`q\in\mathcal Q`$, with $`\mathcal Q`$ finite as in [the divisibility argument](division.md#1-the-division-map). Write $`W_i`$ for this data on only those points which

* are actual points of $`P`$, and
* arise at points in $`X_i^V`$.

Write $`N_i`$ for their number. This is a subset of the recorded points, as the addition has no times in common with the original process almost surely. Give $`X_i^V`$ the extra bit for this selection. The data $`W_i`$ are then readable from $`X_i^+`$. Indeed at the given time the entire original cluster belongs to the same class and supplies the multiset of reduced marks. All these unit-block symbols have finite entropy for fixed $`\mathcal Q`$ by the finite mean counts and finite bit alphabet.

Let $`F_i`$ be the flags on the $`N`$ points saying which supply $`W_i`$. Then $`W_i`$ is also a function of $`(W,F_i)`$ and

```math
H(W_i)-h_1(W_i)\le m\log2,\qquad m=\tau(\text{all marks}). \tag{12}
```

In fact $`H-h_1`$ is the information of a symbol with its entire strictly earlier symbol sequence. It cannot increase under a symbolwise factor. Since $`W`$ has independent successive blocks,

```math
H(W,F_i)-h_1(W,F_i)
  \le H(W,F_i)-h_1(W)=H(F_i\mid W)\le m\log 2.
```

No independence of the flags is assumed.

For any finite partition $`G`$ of $`O_i`$, conditional subadditivity over words gives

```math
\begin{aligned}
  I(W_i\,;\,G)&\le H(W_i)-h_1(W_i)+h_1(W_i)+h_1(G)-h_1(W_i,G)\\
  &\le m\log2+v(\log M+\log2)
\end{aligned} \tag{13}
```

by (11) and (12). Indeed the word conditional entropy divided by length is at most $`H(W_i\mid G)`$. Taking the supremum gives (13) for the entire $`O_i`$.

## 3. The reference law

For $`a`$ points let $`Q_a`$ be the law of their independent bits with probabilities $`1/q`$, independently for each point and prime. The count is considered fixed. We claim

```math
\mathbb E D(\mathcal L(W_i\mid N_i,O_i)\|Q_{N_i})\le C_{B,M,V}, \tag{14}
```

where $`D`$ denotes relative entropy and the bound is independent of $`\mathcal Q`$.

Given $`N`$, the marks of $`Z`$ are independent with law $`\tau/m`$. Thus

```math
\mathbb E D(\mathcal L(W\mid N)\|Q_N)
  \le m\log(\sigma(L)/m)
```

by the selected-root domination. Conditioning on $`F_i`$ as well increases the left side by at most $`H(F_i\mid N)\le m\log2`$. Given $`N,F_i`$, extract the bits on the selected subsequence. The reference law becomes exactly $`Q_{N_i}`$. Relative entropy cannot increase by this operation, and convexity permits averaging over $`N,F_i`$ at fixed $`N_i`$. Finally conditioning on $`O_i`$ adds $`I(W_i\,;\,O_i\mid N_i)\le I(W_i\,;\,O_i)`$ since the count is part of the symbol. Use (13) to obtain (14).
