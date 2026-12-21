# Two reciprocal terms at an integer modulus

[Main results and proof index](README.md)

## 1. A local bound

Keep the scales in [Rows (5)](rows.md#3-passing-to-units). For $`d\mid n`$ and $`K\ge1`$ of polynomial size put $`B=d K`$. Use the following function, whose two definitions agree up to constant factors at $`H`$,

```math
F(B)=
\begin{cases}
  B^{-1} & B\le H,\\
  H^{-2}+(HB)^{-1/2} & B>H.
\end{cases} \tag{6}
```

Consider any $`\gtrsim H`$ different positive $`A\asymp_*H`$ prime to $`n`$. Take all pairs $`A,A'`$ in this set with

```math
|A-A'|\gtrsim H,\qquad (A-A',n)\lesssim1.
```

These cutoffs can be chosen leaving $`\gtrsim H^2`$ pairs. Indeed the proportion with $`|A-A'|\le H N^{-\epsilon}`$ tends to zero for any sufficiently small fixed $`\epsilon>0`$, and likewise with $`(A-A',n)\ge N^\epsilon`$ by summing over divisors of $`n`$. Let $`\epsilon`$ decrease slowly.

For

```math
t=\frac1A-\frac1{A'}
```

any prescribed residue modulo $`d`$ and real interval of length $`\lesssim 1/(HK)`$ capture at most $`\lesssim H^2 F(B)`$ pairs. All comparisons hold for common choices of the subpower cutoffs, uniformly in $`d,K`$.

To prove this fix one such value $`\theta`$. After $`A`$ is fixed, $`A'`$ is in one residue modulo $`d`$ in a real interval of length $`\lesssim H/K`$, which gives $`\lesssim 1+H/B`$ choices. This proves the bound when $`B\le H`$ and also when $`B\asymp_*H`$.

Pass to a subsequence where $`B/H`$ grows at least by a fixed power. Put $`J=\lceil\sqrt{H B}\rceil`$. There are integers $`1\le s\le J`$ and $`p`$ with

```math
p\equiv s\theta\bmod d,\qquad |p-s\theta|\le d/J.
```

Indeed partition the unit interval into $`J`$ equal bins and apply pigeonhole to the fractional parts of $`j(\theta-\theta_0)/d`$ for $`0\le j\le J`$, with $`\theta_0`$ an integral representative modulo $`d`$. We must have $`p\ne0`$. Otherwise $`s\gtrsim d`$ by the gcd condition on the numerator of $`\theta`$, and $`s\lesssim dH/J`$ since $`|\theta|\asymp_*1/H`$. This contradicts $`J/H`$ growing by a power.

All counted pairs satisfy

```math
p A A'-s(A'-A)=k d,\qquad
|k|\lesssim H^2/J+J H/(d K)\lesssim H^{3/2}/\sqrt B.
```

Indeed $`A A'|\theta-t|\lesssim H/K`$. For each $`k`$ factor

```math
(p A-s)(p A'+s)=p k d-s^2.
```

A nonzero product gives subpower many possibilities. A zero product fixes one of $`A,A'`$ and again there are subpower many possibilities by the first bound at fixed denominator. This proves (6).

## 2. Application to one class

A cell of integers at $`d,K`$ is specified by a residue modulo $`d`$ and a real interval of length $`D/K`$. We will use $`1\le K\le L`$ so $`D/K\gtrsim n`$. For any one fixed $`r\in R`$, differences

```math
u(r,A)-u(r,A')
```

over the pairs in §1 occupy at least $`\gtrsim1/F(d K)`$ cells, also when the interval lengths are increased by a common subpower factor. Indeed in one cell the differences force one residue for $`t`$ because $`(r,n)=1`$, and by (5)

```math
|r t-\text{difference}|\lesssim n.
```

If $`L\asymp_*1`$, all $`t`$ have absolute size $`\lesssim1/H\lesssim 1/(H K)`$. Otherwise, on subsequences where $`L`$ grows by a power, $`y`$ is smaller by a power than $`D`$. Then $`x\asymp_*D`$ on all retained pairs and $`r\asymp_*H D`$. Thus the cell also fixes $`t`$ up to an interval of length $`\lesssim1/(H K)`$. Apply §1. Here and below statements split by limiting exponents follow uniformly by passing to subsequences of any alleged power loss.

Use $`d=n,K=L`$. By $`nL\asymp_*D`$ the differences in $`\mathcal X-\mathcal X`$ number at least

```math
\gtrsim1/F(nL)\gtrsim\min(H^2,\sqrt{H D}).
```

This is greater than $`N`$ by a power whenever $`\alpha>1/2`$ and $`\mu>1+\alpha`$. Thus the first range of (3) is proved.

## 3. A bound for the representatives

We need a stronger use of §2. In any fixed residue modulo $`d\mid n`$, in an interval of length $`\lesssim H D/K`$, let $`R_0`$ be the representatives there. For $`1\le K\le L`$ we claim

```math
\frac{|R_0|}{|R|}\lesssim
\min\left(1,\ H F(B),\ \frac{D}{W B}\right),
  \qquad B=d K. \tag{7}
```

If $`R_0`$ is nonempty, fix one $`A`$ incident with $`\gtrsim |R_0|`$ of its elements by (5). The corresponding labels $`u`$ are distinct since at fixed $`A`$ they determine the class. They lie in one residue modulo $`d`$ and in an interval of length $`\lesssim D/K`$ by (5). This already gives $`|R_0|\lesssim D/B`$ since $`B\le nL\lesssim D`$.

Choose a difference set from one $`r`$ as in §2, with representatives in at least $`\gtrsim1/F(B)`$ cells. The last intervals of $`u`$ can be translated by that many of these differences to get pairwise disjoint translates of our labels, by separating the chosen differences in each residue by more than the length of the interval. Indeed the bound of §2 applies to intervals of that larger length, so we may choose greedily. All the translates are in

```math
\mathcal X+\mathcal X-\mathcal X,
```

of size $`\lesssim N`$ by the [Plünnecke–Ruzsa inequality](../common-residues/tools.md#2-small-sumsets). It follows that $`|R_0|\lesssim N F(B)`$. Since $`|R|\asymp_*N/H`$, this proves (7).
