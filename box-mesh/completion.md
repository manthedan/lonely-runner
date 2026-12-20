# Completing the integral and recovering the masks

[Fourier comparison](harmonics.md) · [Rational vectors](shells.md) · [Slices](weights.md)

## 1. Extending the ranges

Use the smooth product retained in [the rational-vector calculation](shells.md#4-returning-to-smooth-tests) with the twist from (9). In (14) the three factors $`h`$ cancel with the area factor $`1/(h^2 N)`$ and $`1/\mu_h=N/h`$. This leaves the coefficient $`c_H/N^3`$ on the sum over labels. The twist is

```math
e(-kK\cdot a/q)e(-kT_0\cdot\Delta).
```

There are at most $`\lesssim_*N`$ rank-one triples, since the first vector fixes the primitive direction and all contents are subpower. On the retained ranges the total cost of summing numerators and integrating shells is $`O(H^{11\alpha})`$ per triple before the common prefactor, apart from subpower losses. Thus these triples cost a power error for small $`\alpha`$.

On rank-two triples extend to all $`q\ge1`$ and $`\Delta\in\mathbb R^2`$. To justify the extension fix a primitive $`a\bmod q`$. All three $`J_i`$ lie in the same lattice $`a\cdot J\equiv0\bmod q`$ of index $`q`$. Group the largest $`|\Delta\cdot (J_i/L)|`$ by a dyadic upper bound $`B\ge1`$ including magnitudes below one at $`B=1`$. Within the common box cut by this strip the number of possibilities for a vector is

```math
\lesssim_* \frac{NB}{q\langle\Delta\rangle}.
```

Indeed if there is a qualifying triple, two independent vectors lie in the common symmetric convex region. Translate their parallelogram as in [the lattice count](mesh.md#3-gcds-with-the-last-vector). This bounds the count by nine times the area divided by the index. Also $`q\lesssim_* N`$ by the determinant of those two vectors, even without the strip.

Use rapid decay in $`B`$. Before bounding absolutely average over multiplication of $`a`$ by units. The three conditions and weights in (14) are unchanged, so [the Ramanujan estimate (16)](shells.md#1-two-prime-restrictions) applies. The bound at fixed $`q,\Delta`$, summed over primitive numerators and including $`N^{-3}`$, becomes

```math
\lesssim_* q^2 q^{-1}(q\langle\Delta\rangle)^{-3}
  = q^{-2}\langle\Delta\rangle^{-3}.
```

This gives a power error for both extensions.

For a fixed rank-two triple let $`\Lambda,D_0`$ be as in (10). The rational vectors $`a/q`$ used in (14) over all denominators list the characters of $`\mathbb Z^2/\Lambda`$ exactly once. Summing the first twist thus gives $`D_0 1_{\{kK\in\Lambda\}}`$. The $`\Delta`$ integral is Fourier inversion for the density of the pushforward in (10), since the transforms have arguments $`-\Delta\cdot(J_i/L)`$. The density is smooth and compactly supported by rank two. This proves [Lemma 2](harmonics.md#1-fourier-comparison).

## 2. Reassembling the determinant kernel

Return to the notation of [the divided labels](transfer.md#5-dividing-the-labels). Apply Lemma 2 and restore the exact gcds by averaging the signs. All power errors sum to $`o(1)`$. At one rank-two triple and given $`d_i`$, $`J_i'=D'z_i/d_i`$, write

```math
\begin{gathered}
\Lambda=\sum_i\mathbb Z J_i',\quad D_0=[\mathbb Z^2:\Lambda],\qquad
U=(s_1 L_1,s_2 L_2)/(NH),\quad T_0=K/(h'L)=g'(U_2,-U_1),\\
B(b)=\sum_i b_i J_i'/L,\qquad U\cdot B(b)=D'x'\cdot b.
\end{gathered}
```

The function $`f`$ in (10), after summing the tensors for the kernel, is now the pushforward density by $`B`$ of $`T(x,(B_i b_i)_i)\,db`$, where $`B_i=\prod_{j\ne i}d_j`$. The scalar factors of the arithmetic expansions are still to be applied. We may take the common subpower cutoff for $`k`$ in (8) large enough to include every $`k`$ with $`k T_0`$ in the image of this support, by scaled lengths.

Since $`s\cdot\Lambda=D'g'\mathbb Z`$ and $`s`$ is primitive, the integers $`k`$ with $`kK\in\Lambda`$ are precisely the multiples of

```math
\lambda=D_0/(D'g').
```

Indeed the lattice index is the product of the index in the image and the index in the kernel. Put $`r`$ for the primitive dependence of the original rational vectors, $`a_0=(d_i r_i:1\le i\le3)`$ for the gcd and $`r_i'=d_i r_i/a_0`$. Then $`r'`$ is the primitive dependence of $`J_i'`$. Its entries up to common sign are the signed opposite minors divided by $`D_0`$, since the minors generate the second exterior power of $`\Lambda`$.

We use the following identity for every real $`l`$. Take the negative cyclic cofactor row divided by $`D_0`$ for $`r'`$ and choose $`r`$ accordingly. The sign is immaterial upon summing both signs of $`l`$. Set $`D_*=\prod_i d_i`$ and $`L_r(a)=r\cdot(x\times a)/(N|x|^2)`$. Then

```math
D_0 f(l\lambda T_0)=\frac{a_0}{D_*}
\int T(x,a)\delta(x\cdot a)
\delta(L_r(a)-a_0l)\,da. \tag{18}
```

To verify it, use first the output coordinates $`U\cdot B`$ and $`\sigma=T_0\cdot B/|T_0|^2`$. Their area relative to the original output coordinates is $`1/g'`$. Thus $`D'g' f(\sigma T_0)`$ is the density in $`\sigma`$ obtained from $`T(x,(B_i b_i)_i)\delta(x'\cdot b)\,db`$. Write $`b_i=a_i/B_i`$. The volume factor is $`D_*^{-2}`$, and $`x'\cdot b=x\cdot a/D_*`$, leaving $`1/D_*`$.

On that plane write $`a=-x\times y`$, so $`b=-x'\times y'`$ with $`y_i'=y_i/d_i`$. Expanding the minors gives

```math
B(-x'\times y')=\lambda T_0(r'\cdot y'/N),\qquad
r'\cdot y'/N=(r\cdot y/N)/a_0=L_r(a)/a_0.
```

Indeed the determinants of $`J_i'/L`$ are their original determinants divided by $`N`$, and $`r\cdot x=0`$. The coordinate $`\sigma`$ is therefore $`\lambda L_r(a)/a_0`$. Changing this density variable and using $`\lambda D'g'=D_0`$ proves (18). The entire identity is a linear change of variables on planes, with two independent real constraints since $`r\ne0`$ and $`r\perp x`$.

## 3. Returning to the original list

Define

```math
F_T(t)=\int T(x,a)\delta(x\cdot a)\delta(L_r(a)-t)\,da.
```

By [the kernel comparison (7)](transfer.md#4-a-positive-replacement-for-masks),

```math
0\le F_T(t)\le f_r(t)+\eta f_r^+(t), \tag{19}
```

where the densities on the right use [the box formula (2)](weights.md#1-the-density-on-a-slice), first with $`\Phi`$ and then with the larger cube. Indeed $`y=x\times a/|x|^2+u x`$ has volume element $`\delta(x\cdot a)\,da\,du`$ and $`r\cdot y/N=L_r(a)`$. This change of variables also works on each of the indicated slices.

Sum (18) over nonzero integers $`l`$. By [the divisibility identity (4)](weights.md#1-the-density-on-a-slice) this is exactly $`\sum_{j\ne0}\omega_j F_T(j)`$ with divisibility masks $`d_i\mid n_i`$. In particular its absolute value is $`O(1/D_*)`$ by (19) and (3) there. Upon summing the expansion coefficients we may therefore replace the truncated mask expansions by the entire ones at total cost

```math
O\left(\max_v\tau(v)^{12}/B_1\right)=o(1).
```

Indeed any changed term has some $`d_i>B_1`$. This extension is made in the slice formula only. The restrictions on the actual label triple are independent of the divisor choices, since the gcd $`g'`$ was summed over all possible values for $`g\le G_0`$. Thus $`\omega_j`$ now uses the original three masks and is nonnegative.

We have obtained the upper bound

```math
\mathbb E S\le
  \frac{c_H}{N^3}\sum_{\operatorname{rank}(z_1,z_2,z_3)=2}
\sum_{j\ne0}\omega_j f_r(j)
  +O(\eta+\delta)+o(1). \tag{20}
```

Here we added back all label triples of rank two by positivity. The cost of the larger cube in (19) is uniform since $`0\le\omega_j\le1`$ and (3) applies. All $`o(1)`$ terms are taken for fixed test intervals and fixed $`\eta,\delta`$. The larger cube can be chosen independently of small $`\eta`$. Also $`0\le c_H\le1+o(1)`$ by the prime sum, used only after reassembly.

For Theorem 1 use the centered estimate following (3). For Theorem 2 use [the spacing estimate (5)](weights.md#2-spacing-versus-periods) and bound the exceptional triples by (3). In each case the product of the three stated means follows by summing over all triples. Send $`\eta,\delta`$ to zero and remove the initial rounding as in [the preliminary restrictions](transfer.md#1-preliminary-restrictions). This proves both theorems.
