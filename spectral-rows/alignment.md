# Alignment of two denominators producing long rows

[Main results and proof index](README.md)

## 1. An extra conclusion of the row inverse

Use the notation of [the Fourier corollary](README.md#1-statement). Suppose no translated progression of rank one and length $`N^{1+o(1)}`$ contains $`N^{1-o(1)}`$ labels along any subsequence. Then there are nonzero integers $`u_1,u_2`$, positive integers $`M_1,M_2`$ and $`q=N^{o(1)}`$ a positive integer, with

```math
M_1 M_2=N^{1+o(1)},\qquad M_i |u_i|\le Y N^{o(1)},
```

such that a subset $`S'\subseteq S`$ of size at least $`|S|N^{-o(1)}`$ satisfies

```math
\exists z_i=z_i(s)\in\mathbb Z,\qquad
|q s u_i-z_i|\le N^{o(1)}/(L M_i),\qquad
z_1u_2-z_2u_1\ne0. \tag{1}
```

Here we use real representatives of circle points. The property persists under perturbations of $`s`$ by $`N^{o(1)}/(YL)`$ with a change of the subpower loss, by the size of the steps. The progression with these steps and coefficient bounds $`M_i`$ contains $`N^{1-o(1)}`$ original labels after translation.

Indeed apply the weighted row proof to the differences. In its §6 the first case would give an ordinary translated progression. In the second case use the basis $`b_i`$ chosen there for $`\Lambda'`$ and the coefficient lengths $`M'_i=\lfloor C_r/\ell'_i\rfloor`$ from the two orthogonalized lengths. Put $`u'_i=v\cdot b_i`$. Then $`M'_i|u'_i|\ll_r Y`$ since $`|v|\ll_r Y`$. We can make the exponent tolerance tend to zero sufficiently slowly, absorbing all fixed-dimensional constants in subpower losses. The new steps and lengths cannot vanish along a subsequence because that would also give a translated ordinary progression. The new volume is $`N^{1+o(1)}`$ by the preceding proof and the lower bound on the number of labels captured.

For each $`s\in S_3`$ the old vector $`Mz`$ in that proof has distance at most $`N^{o(1)}/L`$ from $`qsv`$. This $`Mz`$ is perpendicular to $`U_0`$ since its scalar products with the first $`t-2`$ relation vectors are integers of size $`N^{o(1)}/L=o(1)`$. Thus $`z'_i=(Mz)\cdot b_i`$ is an integer by lifting $`b_i`$ to $`\Lambda`$. The error bounds in (1) follow with these data by $`|b_i|M'_i\ll_r1`$.

Finally, if at least half of $`S_3`$ were to give zero determinant in (1), the same rank-one calculation of row inverse §6, using $`g=\gcd(u'_1,u'_2)`$ and $`U=\max_i M'_i|u'_i|`$, would give $`U/g\le N^{1+o(1)}`$. Indeed for every such $`s`$ and $`1\le n\le L`$ one has $`\|qg n s\|\le g N^{o(1)}/U`$, and one uses the occupied frequency bins. This would again give a translated ordinary progression. Rename the new steps and lengths and retain the remaining subset.

## 2. Two simultaneous rows

Let $`N^\tau\le L\le N^C`$, $`1\le B\le N^{1-\tau}`$, and $`N\le Y_2\le Y_1\le N^C`$ for fixed $`\tau>0`$, $`C>1`$. Suppose $`\Theta`$ is a set of angles separated by at least $`N^{-o(1)}/(Y_1 L B)`$, of size

```math
|\Theta|\ge\frac{Y_1 B^2}{NL}N^{-o(1)}. \tag{2}
```

At each $`\theta\in\Theta`$ take positive integers $`b,b'`$ between $`B N^{-o(1)}`$ and $`B N^{o(1)}`$. Suppose

```math
\begin{aligned}
  &b\theta=s+O(N^{o(1)}/(Y_1 L))\pmod1,\qquad s\in S_1,\\
  &b'\theta=t+O(N^{o(1)}/(Y_2 L))\pmod1,\qquad t\in S_2,
\end{aligned} \tag{3}
```

where $`|S_1|\le (Y_1/(NL))N^{o(1)}`$ and $`|S_2|\le (Y_2/(NL))N^{o(1)}`$. The second family $`S_2`$ satisfies the Fourier and multiplicity hypotheses of row inverse §1 at $`Y=Y_2`$, for a fixed list $`V`$ and the same $`L`$. The first family requires only the cardinality bound.

**Alignment theorem.** If $`\max(b,b')/\gcd(b,b')\ge N^\zeta`$ uniformly for some fixed $`\zeta>0`$, then a translated arithmetic progression of length $`N^{1+o(1)}`$ contains at least $`N^{1-o(1)}`$ labels of $`V`$.

To prove the result, suppose the contrary on some subsequence. More precisely, failure of the conclusion gives a fixed exponent gap on a subsequence, since one could otherwise use exponents tending to zero sufficiently slowly. Fix a dyadic range for the reduced height retaining a subpower fraction of $`\Theta`$. Write

```math
b=dr,\quad b'=dn,\quad (r,n)=1,\qquad
r,n=R N^{o(1)},\quad d=(B/R)N^{o(1)},
```

where $`N^\zeta\le R\le B N^{o(1)}`$.

Assign one $`s,t`$ to each $`\theta`$. For each fixed $`t`$, the second approximation in (3) allows at most $`B^2(Y_1/Y_2)N^{o(1)}`$ choices of $`\theta`$, by counting $`b'`$, inverse branches, and separated angles per branch. In view of (2) and the upper bound on $`|S_2|`$, we can restrict to at least $`Y_2 N^{-o(1)}/(NL)`$ members $`t`$ each with at least $`B^2(Y_1/Y_2)N^{-o(1)}`$ angles. Apply §1 to this restricted family. Thus at least $`(Y_1 B^2/(NL))N^{-o(1)}`$ angles enjoy (1) with the same steps, lengths and $`q`$, after replacing $`s`$ there by the exact argument $`b'\theta`$ via (3). Fix one $`s\in S_1`$ accounting for at least $`B^2 N^{-o(1)}`$ of these angles.

Write $`g=\gcd(u_1,u_2)`$. Each $`b`$ allows only $`B N^{o(1)}`$ angles for this fixed $`s`$. The number of $`b\le BN^{o(1)}`$ with $`\gcd(b,g)>T`$ is $`O(B N^{o(1)}/T)`$ by the divisor bound for $`g`$. Thus, choosing $`T=N^{o(1)}`$ sufficiently large, we can also require $`\gcd(r,qg)\le N^{o(1)}`$.

## 3. Counting inverse branches

For each of the remaining angles choose representatives with

```math
r d\theta=s+j+O(N^{o(1)}/(Y_1 L)),\qquad
t_*=n d\theta-k\in[0,1),\qquad j,k\in\mathbb Z.
```

Then $`r t_*=n s+\ell+O(RN^{o(1)}/(Y_1 L))`$ with $`\ell=n j-r k`$. Use (1) at $`t_*`$. The integers

```math
J_i=r z_i-\ell q u_i
```

satisfy

```math
|J_i-n s q u_i|\le R N^{o(1)}/(L M_i)
```

by $`M_i |u_i|\le Y_2 N^{o(1)}`$ and $`Y_2\le Y_1`$. Thus, for fixed $`n`$, the possible pairs number at most

```math
N^{o(1)}\prod_{i=1}^2(1+R/(L M_i))\le N^{o(1)}(1+R/L).
```

For the last inequality use $`M_1 M_2\ge N^{1-o(1)}`$ and $`R\le N^{1-\tau+o(1)}`$. Each pair has

```math
J_1 u_2-J_2 u_1=r(z_1u_2-z_2u_1)\ne0.
```

This integer has polynomial size, so there are at most $`N^{o(1)}`$ choices of $`r`$. The congruences $`J_i\equiv-\ell q u_i\bmod r`$ then determine $`\ell\bmod r`$ to at most $`\gcd(r,qg)\le N^{o(1)}`$ possibilities. As $`\ell\equiv n j\bmod r`$ with $`(r,n)=1`$, the same holds for $`j\bmod r`$.

There are at most $`(B/R)N^{o(1)}`$ possible $`d`$, and each allows at most $`O(d+1)`$ choices of $`j`$ in its prescribed residue class, using $`\theta,s\in[0,1)`$. Each $`j`$ determines $`\theta`$ to an interval of length $`N^{o(1)}/(Y_1 L B)`$ by the first approximation, hence to $`N^{o(1)}`$ choices. With the $`R N^{o(1)}`$ possibilities for $`n`$ this gives in all at most

```math
B^2 N^{o(1)}(1/R+1/L)
```

angles, contradicting the lower bound for the fixed $`s`$. This proves the theorem.
