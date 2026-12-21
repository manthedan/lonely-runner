# Rational compatibility from simultaneous angular witnesses

[Main results and proof index](README.md)

This is a deterministic geometry lemma. We use subsequences of integers N tending to infinity, and call any positive factor of size $`N^{o(1)}`$ subpower, with the convention that its reciprocal is subpower too. All subpower bounds are uniform within a family. The fixed constants below are independent of N.

## 1. Boxes, grids and maps

A centered box with two axes has integer steps $`u_1,u_2`$, positive integral lengths $`M_1,M_2`$, and image

```math
G(u,M)=\{u\cdot x:x\in\mathbb Z^2,\ |x_i|\le M_i\}.
```

Its volume is $`(2M_1+1)(2M_2+1)`$. An occupied box has volume at most $`N^{1+o(1)}`$ and contains a set of $`N^{1-o(1)}`$ distinct positive integer labels from $`[Y/2,Y]`$, $`N\le Y\le N^C`$. We assume the grid exclusion with fixed $`\kappa>0`$, meaning every $`g[1,N^{1+\kappa}]`$, $`g`$ a positive integer, contains fewer than $`N^{1-\kappa}`$ labels. Write $`h=Y/N`$.

After passing to a subsequence each length is either subpower or at least a fixed positive power of N. We have

```math
M_1 M_2=N^{1+o(1)},\qquad
U=\max_i |u_i| M_i=Y N^{o(1)},\qquad
1\le g=\gcd(u_1,u_2)<hN^{-\kappa}.
\tag{1}
```

Indeed volume bounds give the first assertion and both steps are nonzero by grid exclusion. Assign each occupied label one representation. On any polynomially long axis one fiber has at least $`M_i N^{-o(1)}`$ distinct indices. Its diameter gives $`|u_i| M_i\le Y N^{o(1)}`$. On a subpower axis one index is nonzero by grid exclusion on the other step, and this gives the same bound. The reverse inequality follows from any label. The gcd bound is grid exclusion again.

The shortest nonzero integer kernel vector $`(u_2,-u_1)/g`$ has length

```math
U/(g M_1M_2)\ge N^{\kappa-o(1)}
```

in the norm $`\|x\|_M=\max |x_i|/M_i`$. Therefore any rational representation with $`\|x\|_M\le N^{o(1)}`$ and individual denominator $`\le N^{o(1)}`$ is unique among such representations. Every scalar relation with subpower rational coefficients in a fixed number of such labels lifts exactly, by clearing their finitely many denominators. Two labels of reduced ratio height $`\ge N^{1+\delta}`$ for fixed $`\delta>0`$ have independent rational representations since a nonzero coordinate would give a height $`\le N^{1+o(1)}`$ for a proportional pair.

Two boxes are compatible at distortion D if a rational invertible matrix A gives

```math
u'=u A,\quad \|Ax\|_M\le D\|x\|_{M'},\quad \|A^{-1}x\|_{M'}\le D\|x\|_M,
```

where steps are row vectors, and both matrices have common denominators individually at most D. The relation is symmetric, and distortion multiplies along chains. We say simply compatible for subpower D. Compatible boxes have comparable U up to subpower factors. A fixed number of compatibility steps gives a common rational coordinate system of the size in the preceding paragraph.

## 2. Angular hypothesis and alignment

Take a fixed number of occupied boxes $`G_j`$, with $`Y=\max_j Y_j`$ and $`Y_1=Y`$. Let $`N^\tau\le L\le N^C`$, $`1\le B\le N^{1-\tau}`$ with $`\tau>0`$ fixed. Suppose there are

```math
|\Theta|\ge\frac{Y B^2}{NL}N^{-o(1)}
```

angles separated by at least $`N^{-o(1)}/(YLB)`$. At each angle $`\theta`$ assume for every j there is a positive integer $`b_j=B N^{o(1)}`$ such that

```math
|b_j\theta u_{j,i}-z_{j,i}|\le N^{o(1)}/(L M_{j,i})\quad(i=1,2),\qquad
z_{j,1}u_{j,2}-z_{j,2}u_{j,1}\ne0
\tag{2}
```

for integer vectors $`z_j`$. We call (2) an angular witness for $`G_j`$.

**Proposition.** All the boxes are compatible.

To begin, the possible $`s=b_1\theta\bmod1`$ in (2) are covered by $`(Y/(NL))N^{o(1)}`$ intervals of length $`1/(YL)`$. Indeed, suppress the first box index. Each nonzero determinant is a multiple of g bounded by

```math
N^{o(1)}\frac{U}{L M_1M_2}\le\frac{Y}{NL}N^{o(1)}.
```

For a given determinant all integer vectors z differ by multiples of $`u/g`$, leaving g classes modulo u. For a fixed class the coordinate attaining U locates s to an interval of length $`N^{o(1)}/(YL)`$ modulo one.

If $`\max(b_1,b_j)/\gcd(b_1,b_j)\ge N^\zeta`$ with fixed $`\zeta>0`$ on a subpower fraction of the angles, apply [alignment §§2–3](../spectral-rows/alignment.md) with first family the preceding interval centers and with (2) on the second box already known at every angle, $`q=1`$. Explicitly fix a dyadic reduced height $`R N^{o(1)}`$ retaining a subpower fraction. Some first interval has $`B^2 N^{-o(1)}`$ angles. Discarding $`b_1`$ with $`\gcd(b_1,g_j)`$ larger than a sufficiently large subpower costs a negligible fraction by the divisor bound and the $`B N^{o(1)}`$ angles per $`b_1`$ in this interval.

The inverse-branch count of that §3 applies verbatim with $`r=b_1/(b_1,b_j)`$, $`n=b_j/(b_1,b_j)`$ and the second lengths $`M_{j,i}`$. Its determinant hypothesis holds directly by (2), and the approximation error uses $`Y_j\le Y`$. This gives an upper bound $`B^2 N^{o(1)}(1/R+1/L)`$, a contradiction. Thus by a slow diagonal choice all reduced heights against $`b_1`$ are subpower on at least half the angles.

On these angles set $`d=\operatorname{lcm}_j b_j=B N^{o(1)}`$. Multiplying (2) by $`d/b_j`$ preserves the bounds and nonzero determinants. A $`1/(YL)`$-interval contains $`d\theta\bmod1`$ for at most $`B^2 N^{o(1)}`$ angles by counting d, inverse branches and spacing. Thus there is a family S of $`1/(YL)`$-separated points $`s=d\theta\bmod1`$ satisfying

```math
|S|\ge \frac{Y}{NL} N^{-o(1)},\qquad
|s u_{j,i}-z_{j,i}'|\le N^{o(1)}/(L M_{j,i}),
```

retaining a nonzero determinant for every box. Here the new $`z'_{j,i}`$ account for the change of representatives.

## 3. A common projected lattice

Concatenate all axes of the boxes into t axes and suppress the box indices. Define

```math
P_a=\sum_{i=1}^t [-aM_i,aM_i]u_i,\qquad
M=\operatorname{diag}(M_i),\quad
v=Mu^{\mathsf T},\quad
\Lambda=M^{-1}\mathbb Z^t,\quad \Lambda_0=\Lambda\cap v^\perp.
```

Choose $`A=L N^{-o(1)}`$ with $`A/L`$ small enough that for $`s\in S`$ we have $`\|sx\|\le1/20`$ for every $`x\in P_A`$,
also $`\|s v-M z'\|_2=o(1/A)`$. The sums $`\sum_{x\in P_A}e(\alpha x)`$ have magnitude at least $`|P_A|/2`$ on disjoint neighborhoods of S of length $`N^{-o(1)}/(YL)`$ since $`|x|\le YL N^{o(1)}`$. Parseval gives

```math
|P_A|\le N A^2 N^{o(1)}.\tag{3}
```

Choose a basis of $`\Lambda_0`$ with orthogonalized lengths $`\ell_1,\ldots,\ell_{t-1}`$ as in [spectral-rows §2](../spectral-rows/README.md). The fiber formula (11) of its §5 and $`|P_1|\ge N^{1-o(1)}`$ give

```math
\prod_i \min(A,\max(1,\ell_i))\le A N^{o(1)}.
```

A basis vector with $`\ell_i\le A`$ is orthogonal to $`M z'`$ for every s, by integrality and the preceding $`o(1/A)`$ bound. If this holds for every vector, $`M z'`$ is parallel to v, contrary to the nonzero determinants. Hence exactly one length exceeds A and it must be the last by the near-ordering in spectral-rows (4). All other lengths are subpower or smaller.

Let W be the span of the first $`t-2`$ relation vectors, and $`\pi`$ the orthogonal projection onto $`W^\perp`$. Then $`\Lambda'=\pi\Lambda`$ is a discrete rank-two lattice by rationality. We claim

```math
\operatorname{covol}(\Lambda')\ge N^{-1-o(1)}.\tag{4}
```

Indeed every point of $`\Lambda'`$ in the unit ball has a lift of norm at most a common $`T=N^{o(1)}`$, $`T\ge1`$, by rounding in W along its short basis. Distinct such points have lifts with distinct dot products against v, as no difference of norm at most $`2T`$ can have nonzero last coefficient in $`\Lambda_0`$.
Consequently the number of such points is at most $`|P_T|\le |P_1|N^{o(1)}\le N^{1+o(1)}`$, using spectral-rows (11), the one large length and (3). Formula (5) there bounds this count below by a constant times the reciprocal covolume.

For each axis set $`a_i=\pi(e_i/M_i)\in\Lambda'`$. We have $`|a_i|\le1/M_i`$, $`v\cdot a_i=u_i`$ and $`(Mz')\cdot a_i=z'_i`$ since both test vectors lie in $`W^\perp`$. The two axes of each box therefore give independent vectors by (2). Their determinant in $`W^\perp`$ has absolute value between $`N^{-1-o(1)}`$ by (4) and $`1/(M_1M_2)=N^{-1+o(1)}`$ using local indices. The index they generate in $`\Lambda'`$ is thus subpower.

Express the two vectors of a second box in this first basis, with columns of coefficients A. All denominators divide the index. By Cramer's rule, the bound on the lengths and the lower determinant bound give

```math
|A_{ij}|\le \frac{N^{1+o(1)}}{M_{3-i} M'_j}
  \le N^{o(1)} M_i/M'_j.
```

The analogous inverse bounds follow by symmetry. Testing with v gives $`u'=u A`$, proving the proposition.

## 4. Dividing out a common factor

Suppose an occupied box has $`N^{1-o(1)}`$ labels divisible by a positive integer k. Their divided labels in $`[Y/(2k),Y/k]`$ obey the same grid exclusion by multiplication back. There is an occupied integral box for all these divided labels, compatible with the original box rescaled by $`1/k`$ (allowing rational steps for that comparison). Thus compatibility between divided boxes implies compatibility before division by the common k.

Indeed consider

```math
\Gamma=\{(x_i/M_i)_i:x\in\mathbb Z^2,\ u\cdot x\equiv0\pmod k\}.
```

Its vectors representing the occupied labels span the plane. Otherwise all these representations lie on a single rational line through zero, with coefficients on its primitive vector of size at most $`\max M_i\le N^{1+o(1)}`$, violating grid exclusion. Take a basis as in spectral-rows (4) of orthogonalized lengths $`\ell_i`$. The last length and thus both lengths are $`O(1)`$, since two independent representatives have bounded norm. Write the basis matrix as $`M^{-1}T`$, with integer T, $`M=\operatorname{diag}(M_i)`$. Bounds $`M_i'=\lfloor C_1/\ell_i\rfloor`$ with $`C_1`$ large include every representative and give

```math
M_1'M_2'\asymp 1/(\ell_1\ell_2)=M_1 M_2/|\det T|.
```

Since there are $`N^{1-o(1)}`$ labels, $`|\det T|\le N^{o(1)}`$ and both new lengths can be taken positive. The divided integral steps are $`u'=u T/k`$. The entries of T satisfy $`|T_{ij}|\ll M_i/M'_j`$, and the inverse has the corresponding bound by the coefficient estimate of spectral-rows (4), or by Cramer's rule. The inverse denominators divide $`|\det T|`$, as required.

## 5. Adding an axis

Take the occupied boxes of the proposition in §2 with $`Y_j\le N H`$, where $`H=BL`$ and $`H\le N^{1/3+o(1)}`$. Let a be a positive integer $`\le N^{1/3+o(1)}`$. In addition to (2) at each angle, suppose

```math
1\le b'\le B N^{o(1)},\qquad
\|b'a\theta\|\le N^{o(1)}/(NL). \tag{5}
```

In this variant use ordinary circle measure at least $`N^{-o(1)}B/(NL^2)`$ in place of the separated-angle hypothesis. Then the grid $`a[1,N]`$ embeds in each box after rational enlargement of subpower size. Explicitly, relative to each box there exists $`x\in\mathbb Q^2`$ with

```math
u x=a,\qquad \operatorname{den}(x)\le N^{o(1)},\qquad
\|x\|_M\le N^{-1+o(1)}. \tag{6}
```

Apply §2 to the boxes first, packing the measure set at $`1/(YLB)`$ and retaining all but a negligible fraction with the ratios of the multipliers of the boxes of subpower height. This last assertion follows by applying the same packing to any putative exception of a fixed ratio tolerance on a subpower fraction of the measure. Take the least common multiple b for the boxes, so $`b=B N^{o(1)}`$ with all the witnesses at $`b\theta`$. Put $`h=Y/N`$.

Bin $`b'\asymp B'`$ and $`d=(b,b')\asymp D`$ dyadically, retaining a subpower fraction, and write $`r=b/d`$, $`n=b'/d`$. By the first box there are at most $`(h/L) N^{o(1)}`$ bins of length $`1/(YL)`$ for $`b\theta\bmod1`$. Keep a subfamily of at least $`(h/L) N^{-o(1)}`$ bins of centers s, each receiving ordinary measure at least $`B N^{-o(1)}/(Y L)`$. Indeed no bin has measure above $`B N^{o(1)}/(Y L)`$ by summing over b. We can assume $`(b,a)\le N^{o(1)}`$ throughout, as within any bin the choices of b failing a sufficiently generous subpower cutoff cost arbitrarily little of its claimed lower bound by the divisor bound.

At a fixed such s write

```math
b\theta=s+j+O(N^{o(1)}/(Y L)),\qquad b'a\theta=z+O(N^{o(1)}/(NL))
```

with j,z integral. Thus

```math
|r z-n a j-n a s|\le
  \frac{N^{o(1)}}{N L D}(B+B'a/h).
```

This is $`o(1)`$ since $`B,B',a\le N^{1/3+o(1)}`$. Hence n specifies the integer $`r z-n a j`$. For each choice of r this determines j modulo r up to subpower choices by $`(r,n)=1`$ and $`(r,a)\le N^{o(1)}`$. For each d the actual j then has $`D N^{o(1)}`$ options, and z is determined. For these data the measure of $`\theta`$ is at most

```math
N^{o(1)}\min(1/(YLB),1/(NLaB')).
```

The counts for $`n,r,d`$ are $`O(B'/D), (B/D)N^{o(1)},O(D)`$ respectively.

The lower measure at s forces $`B'=B N^{o(1)}`$, $`a\le h N^{o(1)}`$, and at least $`(B/D)N^{-o(1)}`$ distinct n. For all of them

```math
\|n a s\|\le (B/D) N^{o(1)}/(NL).
```

If $`B/D`$ is subpower take one such n. Otherwise the filling lemma applied to these n and the consecutive-integer argument give an integer $`q_s\le N^{o(1)}`$, positive, with $`\|q_s a s\|\le N^{o(1)}/(NL)`$. Use $`q_s=n`$ in the former case.

The original box estimates and nonzero determinants hold also at the bin centers s with subpower changes, by (1). Replace each s by $`q_s s`$ and retain $`1/(YL)`$-separated points. This costs a subpower, by counting the possible $`q_s`$ and their inverse branches. Section 3 applies to the simultaneous axes, including the extra axis with step a and length N, since $`aN\le Y N^{o(1)}`$. The one-large-length proof requires a nonzero determinant only on one original box. The projected vector for the new axis has length at most $`1/N`$. Expressing it in the basis of either box as in §3 now gives (6).

If instead both boxes and the added axis already have witnesses at **one common** multiplier $`b=B N^{o(1)}`$, then the counting argument of this section may be omitted whenever $`aN\le YN^{o(1)}`$. Indeed packing at $`1/(YLB)`$ directly gives enough directions $`s=b\theta`$ for §3, as at the end of §2.
