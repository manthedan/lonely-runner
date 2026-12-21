# Sums of reciprocals and the varying modulus

[Main results and proof index](README.md)

Use the range $`0<\alpha<1/2`$, $`\mu<1+2\alpha`$ of Theorem 1. Recall $`D=N^\mu`$. Thus

```math
NH\ll D\ll NH^2,\qquad W^2\gg N \tag{8}
```

with fixed power gaps. Choose a fixed integer $`J\ge3`$ so large that $`2J\alpha>\mu`$.

## 1. The local calculation

At any $`y`$ with the data of [Rows (5)](rows.md#3-passing-to-units), take any set $`\mathcal A`$ of $`\gtrsim H`$ positive integers $`A\asymp_*H`$ prime to $`n`$. As usual use common subpower bounds. For $`2\le j\le J`$ take the multiset

```math
\mathcal T_j=\left\{\sum_{i=1}^j(-1)^{i+1}/A_i:
A_i\in\mathcal A\right\}
```

with the additional restrictions

```math
|A_1-A_2|\gtrsim H,\qquad (A_1-A_2,n)\lesssim1,\qquad
(A_i,A_l)\lesssim1\quad(1\le i<l\le j).
```

The cutoffs can be chosen with $`|\mathcal T_j|\gtrsim H^j`$ by the same divisor argument as in [Differences §1](differences.md#1-a-local-bound). Indeed for each fixed $`A`$, at most $`\lesssim H N^{-\epsilon}`$ members share a divisor at least $`N^\epsilon`$ with it.

As a rational number each $`t`$ in this multiset has denominator $`\asymp_* H^j`$ in lowest terms and occurs with subpower multiplicity. To see this, in the numerator over $`\prod_l A_l`$ the gcd with $`A_i`$ equals $`(\prod_{l\ne i} A_l,A_i)`$. The reduction therefore cancels only a subpower factor. The reduced denominator then fixes the product up to subpower choices, and factoring leaves just subpower multiplicity.

For $`d\mid n`$ and $`1\le K\le L`$ put $`B=dK`$. Write $`\mathcal T=\mathcal T_J`$. For two independent uniform members $`t,t'`$ of the multiset let

```math
E(d,K)=\Pr\{t\equiv t'\bmod d,\
|t-t'|\le C/(H K)\},
```

using a fixed common $`C=N^{o(1)}`$ as large as needed. We have for each $`2\le j\le J`$

```math
E(d,K)\lesssim\min\left(F(B),\
H^{-j}+H^{j-1}/B\right). \tag{9}
```

For the first bound fix $`t'`$ and all but the first two denominators of $`t`$ and use (6). For the second, fix all but the first $`j`$ in $`t`$. Distinct rationals in $`\mathcal T_j`$ in one residue class have real spacing $`\gtrsim d/H^{2j}`$ by cross multiplication. Multiply the resulting count by the $`\lesssim H^{J-j}`$ choices of fixed denominators and divide by $`|\mathcal T|`$.

Consequently $`B E(d,K)^2`$ saves a power whenever $`B`$ exceeds one by a fixed power and is separated by fixed powers from each $`H^{2k}`$ for $`2\le k<J`$. Indeed, through $`H`$ use $`1/B`$. From $`H`$ up to $`H^4`$ we have $`\lesssim 1/H+B/H^4`$. From $`H^{2j-2}`$ to $`H^{2j}`$ for $`3\le j\le J`$ we have $`\lesssim B/H^{2j}+H^{2j-2}/B`$. In all cases $`B\le nL\lesssim D`$, strictly below $`H^{2J}`$ by a power.

## 2. The remaining denominators

We may remove a power-small fraction of the $`\gtrsim N`$ choices of $`y`$ and obtain the same saving at every transition $`B\asymp_*H^{2k}`$, $`2\le k<J`$. The deletion can be made independently of the choice of $`\mathcal A`$.

Fix such $`k`$ and write $`j=k+1`$. For a small fixed $`\theta>0`$ discard $`y`$ if some $`d\mid y`$ with

```math
y/d\lesssim N^\theta D/H^{2k}
```

divides the cross-multiplied numerator of $`t_j-t'_j`$ on at least $`H^{2j-k} N^{-\theta}`$ ordered $`2j`$-tuples of positive integers of size $`\lesssim H`$, with $`t_j\ne t'_j`$ as rationals. Here each sum uses $`j`$ denominators with the same alternating signs as above. The cross multiplication uses all $`2j`$ denominators. Take the integer ranges and the subpower factor above large enough for all applications. Every tuple with $`t_j\ne t'_j`$ supplies only subpower many possible $`d`$ by divisors of a nonzero polynomially bounded integer. Thus there are $`\lesssim H^k N^\theta`$ such $`d`$ and at most

```math
\lesssim N^{2\theta} D/H^k
```

discarded labels. This is power-small against $`N`$ by (8) for sufficiently small $`\theta`$ since $`k\ge2`$.

Consider now $`H^{2k} N^{-\theta}\le B\le H^{2k} N^\theta`$. Here $`y/d\lesssim n L/(dK)\lesssim N^\theta D/H^{2k}`$. For $`y`$ retained above, two independent uniform members $`t_j,t'_j`$ of $`\mathcal T_j`$ agree modulo $`d`$ with probability

```math
\lesssim H^{-k} N^{-\theta}+H^{-j}.
```

Indeed the first bound covers the pairs with $`t_j\ne t'_j`$ by the deletion, and the second covers exact equality by §1. The same upper bound applies to $`E(d,K)`$. Fix the last $`J-j`$ denominators in each summand and drop all conditions except membership of the first parts in $`\mathcal T_j`$ and the prescribed difference of their residues. Any fixed shift has at most the unshifted agreement count by Cauchy on the multiplicities in each residue. Sum over $`\lesssim H^{2(J-j)}`$ choices for the tails and divide by $`|\mathcal T|^2`$.

By decreasing $`\theta`$ at the start if needed we obtain

```math
B E(d,K)^2\ll N^{-c} \quad\text{for }B\ge N^\epsilon \tag{10}
```

for any sufficiently small fixed $`\epsilon>0`$ with some $`c>0`$, by (9) in the other ranges. This is the only use of $`\mu<1+2\alpha`$.
