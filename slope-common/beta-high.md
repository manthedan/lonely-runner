# High ratios at shape exponent two

[Main results and proof index](README.md)

Use the [local notation](../slope-radial/local.md), with $`X=M/N`$, $`\|B\|\ll X^{-2-\epsilon}`$ for $`0<\epsilon<1/10`$. We work after the [cofactor cuts](cofactors.md#5-one-divisor-per-pair), the prescribed numerator cuts of [the lift average](layers.md), the auxiliary comparison and the [mask truncation](beta-mask.md). In this chapter $`\mathcal T(\beta)`$ denotes any bound $`O(\tau(\beta)^{O(1)})`$, allowing different fixed powers throughout. Constants can depend on the fixed windows, small-prime cuts and tests. They are independent of the narrowing prime $`q`$ unless indicated. The limit in $`N`$ is at fixed $`q`$.

## 1. Setting and orientation

Write $`g_v=b_0/(b_0,v)`$ as in the local notation. Put

```math
P_d=N^{-1}\#\{v:g_v=d\},\qquad r_d=P_d/\varphi(d).
```

In this display and the summation over divisor classes the index $`d`$ is unrelated to the horizontal dimension. For each ordered test orient the first label $`v`$ and second label $`w`$ with $`r_{g_v}\le r_{g_w}`$, breaking ties arbitrarily. Write

```math
x=\delta'=g_v/(g_v,g_w),\qquad y=\delta=g_w/(g_v,g_w),\qquad
G=(v,w),\quad A=v/G,\quad W=w/G,\quad \beta=(C_v,C_w).
```

Use $`L=L_v`$, $`C=C_v`$, $`U=C/N`$. Assume

```math
\delta,\delta'\le X^\lambda,\qquad
\beta,D_{\mathrm{old}}\le L^{o(1)},\qquad D_{\mathrm{old}}=(m,C)
```

with $`m`$ the first hit numerator. There is **no** required order on $`L_v,L_w`$. We take $`\lambda>0`$ sufficiently small depending on $`\epsilon`$ and the dimension.

Let $`J_0=1`$ through the fixed cofactor cutoff, and $`J_0=D_\beta`$ above it. Use only horizontal indices in $`J_0\mid b'j`$, writing $`B'`$ for the matrix of this horizontal lattice. One can take $`B'=BM`$ for an integral basis matrix of entries $`O_d(J_0)`$ by triangular reduction of the index $`J_0`$ subgroup. Put

```math
C'=C/J_0,\qquad \beta'=\beta/J_0,\qquad
U'=U/J_0,\qquad D=(m,C').
```

The congruence lattice $`\Lambda_v`$ is unchanged since $`J_0\mid C`$. Its character indices now reduce modulo $`C'`$ and the dual quotient has kernel $`(B')^{-\top}\mathbb Z^d`$. In particular all the dual box and long-side generation statements still hold, with box volume parameter $`U`$ and quotient order $`C'`$. In fact the original map on integer indices is $`b_v j\bmod C`$, $`b_v=b/(v,b_0)`$. The restriction has $`J_0\mid b_v j`$ and its divided map is $`b_v j/J_0\bmod C'`$. The vector $`\nu=a^\top/v`$ has index one by pairing.

In the [signed lift formula](../slope-radial/lifts.md#1-the-signed-count) the Fourier prefactor remains $`D/U`$ since $`\Lambda_{v,D}`$ now has covolume $`U/D`$. The vertical weight is $`\psi(q D u/U')`$, since the scaled vertical coordinate is $`qNDu/C'`$. At $`u=0`$ only the omitted origin could contribute, by the shortest length bound. Write $`i=mW-nA\ne0`$ with $`n`$ the partner numerator. Then

```math
A=C'\delta/\beta',\qquad
|i|\ll U\delta/(q\beta),\qquad |u|\ll U'/(Dq),\qquad
s=\beta'i/D.
```

Here $`s`$ is integral by the same identity $`\beta' A=C'\delta`$ as in the [character expansion](../slope-radial/phases.md).

We prove that the part of the signed sum on the dyadic bands

```math
H\le\max(|a_1|,c/\delta)<2H,\qquad
u/s=a_1/c\text{ reduced},\quad c>0,\quad H\ge X^{1/10}
\tag{1}
```

has absolute contribution $`O(q^{-1/3})+o_q(1)`$ after the $`q^2`$ normalization. We may impose further restrictions on label pairs. In particular one can use the stated orientation only for pairs with both $`U_v,U_w`$ sufficiently large. Pairs contributing to (1) necessarily have $`U\ge X^{1/12}`$ and $`U_w\gg U X^{-\lambda}`$ by comparability.

## 2. The signed and positive sums

Fix $`v,g_w,\beta`$. Use the normalization per partner of [the character expansion §3](../slope-radial/phases.md#3-a-divisor-of-the-second-label), namely $`q\beta/(U\delta)`$ times the sum over $`i`$ of the average over all simultaneous lifts. The final sum over label pairs has prefactor $`2/N^2`$. Write $`u=a_1 n_1,\ s=c n_1`$ with signed $`n_1\ne0`$. For dyadic $`K\le |n_1|<2K`$ let

```math
H_0=U'/(qK),\qquad H_D=H_0/D.
```

All fractions here have $`0<|a_1|\ll H_D`$, $`c\ll H_D\delta`$ and $`H_0\gg X^{1/10}`$.

Fix the prescribed numerator valuations, the classes of $`W`$ from [the lift average](layers.md) and a divisor index $`l\le X^\lambda`$ in the second mask. Leave its coefficient $`b_l^+(w)`$ outside. Include the auxiliary error weight separately with $`l=1`$. Write $`S_l(W)`$ for this signed sum on (1) with $`l\mid i`$, and $`P_l^+(W)`$ for the same sum with the central horizontal bump **plus** the average of the two translates. They sum all permitted $`D`$ and all fractions and repetitions on this $`K`$ before splitting any characters. In particular

```math
|S_l|^3\le |S_l|^2 P_l^+
  \tag{2}
```

before Fourier truncation. All weights still present on individual physical rows are nonnegative. The dual transform of the signed test vanishes on the first axis. Truncate both Fourier sums at $`|\xi|\le X^\rho`$ for sufficiently small fixed $`\rho>0`$, with errors smaller than any fixed inverse power of $`X`$ by rapid decay. The index and fraction counts are polynomial in $`X`$, the original lift average has total weight at most a constant, and the dual box has volume $`O(Z^d U)`$ at radius $`Z\ge1`$. These facts also justify the truncation in all the moments below, since $`W`$ ranges through length $`O(A)`$ with $`A/N=U\delta/\beta`$.

For the analytic estimates use [the lift average (1)–(2)](layers.md#1-statement) with $`C',\beta'`$ in place of $`C,\beta`$ and write

```math
a_*=D/(D,A),\quad \beta_*=\beta'/a_*,\quad
k_0=(n_1,\beta_*),\quad B_*=\beta_*/k_0,\quad
k=(l,c),\quad t=l/k.
```

Here $`l\mid W`$ is prime to both $`A`$ and the original $`\beta`$, so also to $`C`$. Thus $`k_0t\mid n_1`$ and $`k B_*\mid c`$. The order parameter $`F`$ from the lift average satisfies

```math
F\mid B_*,\qquad D B_*/F\mid\eta_\xi,\qquad
(c,C'/D)\mid\beta_*. \tag{3}
```

The last claim follows from $`c\mid s=\beta_* j'`$ with $`j'`$ prime to $`(C'/D)/\beta_*`$. Define $`\Lambda=D\lambda_{\mathrm{loc}}`$ with $`\lambda_{\mathrm{loc}}`$ the local frequency in that chapter. Each character has the form

```math
e\left(\frac{\Lambda W}{C'L_0}\right),\qquad
c\Lambda\equiv L_0\beta' a_1\eta_\xi\pmod{C'/\beta_*},
  \qquad L_0\ll\beta,\qquad (L_0,A)=1. \tag{4}
```

Indeed one multiplies the congruence there by $`D`$. For fixed $`D,a_1,c,\xi`$ and fixed $`k_0,F,k`$, the **sum of absolute coefficients** over repetitions and character pieces is bounded at any order $`J`$ by

```math
\mathcal T(\beta)
  \frac{q\beta D K}{U^2\delta\,a_* F k_0 t}
(1+|\xi|)^{-J}
  = \mathcal T(\beta)
  \frac{B_*}{U\delta H_D F t}(1+|\xi|)^{-J}. \tag{5}
```

There are $`O(K/(k_0t))`$ nonzero repetitions. We use (5) also when their characters differ. At $`\xi=0`$ use $`F=1`$. All choices of the prescribed valuations, $`W`$ classes and $`a_*,k_0,F`$ cost only $`\mathcal T(\beta)`$. The actual sums over $`D`$ will be retained where a constant bound is needed.

## 3. Averaging on a progression

Put

```math
E=(C'/\beta')\prod_{\substack{p\mid (g_v,g_w)\\p\nmid xy}}p.
```

For actual partners $`(W,E)=1`$, since $`W=x C_w/\beta`$ and $`(C_w,g_w)=1`$. Also

```math
\frac{\vartheta(E)}{\vartheta(C')}
  \ll\mathcal T(\beta)\,\vartheta(g_w)
\prod_{p\mid xy}(1+2/p),\qquad
\vartheta(n)=\varphi(n)/n. \tag{6}
```

This uses $`(g_v,C)=1`$. Let $`R\le X^{4\lambda}`$, $`(R,E)=1`$, with $`R\mid W`$ required. In the application $`R`$ is a multiple of $`l`$. The actual $`W`$ also lie in $`[1,O(A)]`$.

Use the stopped upper sieve for $`(W,E)=1`$ in [the second moment §2](beta-one.md#2-sieve-and-completion), with cutoff $`L^\lambda`$. It applies since $`E\mid C g_v`$, $`g_v\ll L`$, and all required small-divisor counts and large-prime tails hold there. Denote the resulting nonnegative majorant by $`\mathcal U(W)`$. It consists of $`L^{o(1)}`$ terms on $`z\mid W`$ with $`z\le L^{2\lambda}`$ and $`(z,R)=1`$. Use also a fixed nonnegative smooth majorant $`f(W/A)`$ of the actual interval with compactly supported Fourier transform and rapid decay. Write

```math
\mathcal M(V)=\frac1N\sum_{W\in R\mathbb Z}
f(W/A)\mathcal U(W)V(W).
```

We specify how to use (2) under this enlargement. Keep the local restrictions on $`W`$ at prescribed primes, including the unit condition there when $`p\mid A`$. They have a periodic indicator $`I`$ of modulus $`L^{o(1)}`$ up to fixed constants. Indeed the digits required have bounded depth at each prescribed prime, with the only varying primes dividing $`\beta`$. The total modulus is bounded by a fixed power of $`\beta`$ times a constant. Terms with inconsistent prescriptions are omitted. Keep $`L_0`$ fixed on this class as in (4). On all other primes the physical formula extends to arbitrary $`W`$. The inverse in the character is the product of $`W`$ with a fixed local inverse of $`i/D`$ wherever the character is nontrivial, by [the lift average §3](layers.md#3-combination). Use this very product even for nonunit $`W`$. It still specifies a translate of the same horizontal lattice in the Poisson formula, with integer coset parameter, and no sign is introduced. The relevant condition on $`i`$ at these primes was fixed for the original unit case. Outside the prescribed primes the remaining probabilities are already replaced by weights independent of $`W`$ after stripping the divisor coefficient. Thus on $`I=1`$ the two extended sums are still physical averages satisfying (2). On other classes the trigonometric expressions can simply be extended using (4) with their recorded coefficients.

The desired cubic upper bound is therefore at most

```math
P_{l,0}^+\,\mathcal M(|S_l|^2)
  +\left|\mathcal M\big(I |S_l|^2(P_l^+-P_{l,0}^+)\big)\right|, \tag{7}
```

up to negligible errors. Here $`P_{l,0}^+`$ is the nonnegative coefficient sum at $`\xi=0`$, constant on the class. We removed $`I`$ only in its term.

We first record the necessary equations for a product of two or three frequencies. Absorb signs by negating the corresponding $`a_i`$ in the fractions and their frequencies. Without $`I`$ set $`T_0=1`$. With $`I`$ take $`T_0`$ to be its period and expand into its additive characters of modulus $`T_0`$. At a sieve term $`z\mid W`$, Poisson summation gives prefactor

```math
\frac{A}{NRz}=\frac{U\delta}{\beta Rz}
```

and the necessary congruence for some integer $`r`$,

```math
T_0 Rz\sum_i\Lambda_i\equiv r\pmod{C'L_0},\qquad
|r|\ll T_0 Rz\, C'L_0/A. \tag{8}
```

Indeed one multiplies the real-frequency test by $`C'L_0T_0`$ and reduces modulo $`C'L_0`$. For fixed frequencies, additive character and $`r`$ the corresponding Fourier multiplier is bounded. With $`m_*=[c_1,\ldots,c_j]`$ for $`j=2,3`$, (4) gives

```math
g\,m_*\sum_i (a_i/c_i)\xi_i-\beta' r m_*\nu
  =(B')^{-\top}j_*,\qquad
g=(\beta')^2L_0 T_0 Rz,\qquad j_*\in\mathbb Z^d. \tag{9}
```

Indeed first multiply by $`\beta'm_*`$ to restore the moduli, then use the quotient with index modulo $`C'`$. The same $`L_0`$ is used by all terms within the class, and $`g,|r|\ll X^{6\lambda+o(1)}`$. With two frequencies the vector on the left has length $`O(X^{2+8\lambda+\rho+o(1)})`$, as $`H_0\ll U\ll X`$, $`\delta\le X^\lambda`$ and $`|\nu|=O(1)`$. Hence $`j_*=0`$ by the shape assumption on $`B'=BM`$ and $`J_0=L^{o(1)}`$. We choose $`\lambda,\rho`$ sufficiently small below.

## 4. The zero-frequency term

Let $`\sigma_0=10^{-4}`$. For $`K\le X^{\sigma_0}`$ we prove

```math
\begin{split}
P_{l,0}^+&\ll\mathcal T(\beta)\frac{\tau(l)}{q J_0 K l},\\
\mathcal M(|S_l|^2)
&\ll\mathcal T(\beta)\frac{\vartheta(E)}{\vartheta(C')}
  \frac{\tau(l)^2}{\beta R l}
  +O_q(X^{-1/60}).
\end{split} \tag{10}
```

All factors involving $`\tau(l)`$ in (10) have the displayed fixed powers. First, the count of fractions with $`k B_*\mid c`$ in (3) is at most

```math
\mathcal T(\beta) H_D^2\frac{\delta}{k B_*}
\vartheta(C'/D).
```

Use the sieve on $`c/(k B_*)`$ at the primes of $`C'/D`$ outside $`\beta`$, paying at most $`\mathcal T(\beta)`$ for the omitted factors. The sieve length is sufficient since $`U\ge X^{1/12}`$ and $`H_D\gg U X^{-\sigma_0-o(1)}/q`$ in this range. Multiply by (5) with $`F=1`$, sum over $`k\mid l`$ with $`kt=l`$, and use $`\sum_{D\mid C'}\vartheta(C'/D)/D=1`$. This gives the first estimate.

For the square split by $`a_*,k_0,F,k`$ at cost $`\mathcal T(\beta)\tau(l)`$ by Cauchy–Schwarz. Fix these parameters. Thus $`B_*`$ and $`F`$ are common to both frequencies.

For $`r\ne0`$ in (9) use [the nonzero-shift calculation](beta-one.md#2-sieve-and-completion). Here is the bookkeeping. Two independent vectors determine the fractions, at most $`O(X^{2d\rho}U^2)`$ tuples. For dependent vectors both must lie on the line of $`\nu`$, with nonzero multipliers of size $`O(X^\rho\sqrt U)`$ since the first axis is missing. The shifted scalar product count is at most $`X^{d\rho+o(1)}H_0^2\delta\sqrt U`$, by the same translated Cauchy–Schwarz and divisor count. Use (5), ignoring $`t`$ and all subpower factors, the completion cost $`\ll U\delta`$, and $`O(X^{6\lambda+o(1)})`$ shifts in each term. All $`D`$ and sieve choices cost $`X^{o(1)}`$. The total cost, even allowing $`O(X^{2\lambda})`$ for the $`k`$ splitting and summation, is at most

```math
O_q\left(X^{2d\rho+10\lambda+2\sigma_0+o(1)}
(U^{-1}+U^{-1/2})\right)\ll_q X^{-1/60}.
```

At $`r=0`$, the signed sieve gives the factor $`\ll\vartheta(E)`$ before absolute values. Indeed the Fourier multiplier at zero is common to all sieve terms. Fix the actual pair of characters. The condition is that the order of $`R(\Lambda_1+\Lambda_2)`$ modulo $`C'L_0`$ divide $`z`$. The signed reciprocal weight of such terms is $`\ll\vartheta(E)`$ by the stopped product argument in [the second moment §2](beta-one.md#2-sieve-and-completion), for every order. This uses the full congruence prior to passing to the necessary equation (9). There is no need for the character sum itself to be zero modulo $`C'L_0`$.

It remains to sum equal rational products from (9). For $`D\ge D'`$ at the two frequencies, fix a common dyadic bound $`Z`$ for their lengths and put

```math
F_0=[D,D'] B_*/F,\qquad \eta=1/8,\qquad
J(a)=\prod_{p\mid a}(1+C_d p^{-\eta}).
```

The count is at most

```math
\mathcal T(\beta)
  \frac{Z^d U}{F_0}\frac{\delta}{k B_*}
\vartheta(C'/D)\, H_D H_{D'}
(D'/D)^\eta J(F_0). \tag{11}
```

This is [the unequal-height calculation](beta-one.md#3-two-unequal-heights-on-one-line) with the following substitutions. In the fraction count divide both denominators by $`k B_*`$, preserving reduction. The sieve on the first remaining denominator omits the primes dividing $`\beta`$ at cost at most $`\mathcal T(\beta)`$. Its shortest required range is $`\gg H_D/(k B_* Z\sqrt U)`$, which exceeds $`L^{3\lambda}`$ eventually. For the generator count the two required index divisors are $`D B_*/F`$ and $`D' B_*/F`$ by (3), so their least common multiple is $`F_0`$. This divides $`C'`$ and is $`L^{o(1)}`$. Thus the full block count on the long coordinates, the tail above $`L^{1/10}`$ and the average over pairs of multipliers all apply, giving (11).

Multiplying (11) by (5) twice and by $`U\delta\,\vartheta(E)/(\beta R)`$ cancels the two copies of $`B_*`$ and leaves a factor $`1/F\le1`$. Sum the dyadic radii with rapid decay. Since $`J(F_0)\le\mathcal T(\beta)J([D,D'])`$, the contribution for fixed $`k`$ before the Cauchy–Schwarz loss is at most

```math
\mathcal T(\beta)\frac{\vartheta(E)}{\beta R k t^2}
\sum_{\substack{D,D'\mid C'\\D\ge D'}}
  \frac{J([D,D'])\,\vartheta(C'/D)}{[D,D']}(D'/D)^\eta
  \ll \mathcal T(\beta)
  \frac{\vartheta(E)}{\vartheta(C')\,\beta R k t^2},
```

by [the divisor sum](beta-one.md#4-summing-the-coefficients). As $`k t=l`$, summing over $`k`$ with the Cauchy–Schwarz factor proves (10).

## 5. Power errors and three nonzero frequencies

Uniformly over all $`K`$ on (1) the second term in (7) is $`O_q(X^{-c})`$ for some fixed $`c>0`$. Also the first term is $`O_q(X^{-c})`$ for $`K>X^{\sigma_0}`$. These exponents can be kept fixed as $`\lambda,\rho`$ decrease sufficiently. We give the estimates in the limit $`\lambda,\rho\to0`$, using subsequences to prove these uniform assertions by contradiction. In particular if either bound fails for exponents tending to zero along such a sequence, we can take $`X`$ arbitrarily large after the parameters and the fixed $`q`$. Thus every fixed power of $`\delta,\delta',l,R,X^\rho`$ is $`X^{o(1)}`$, as are $`z,\beta,L_0,T_0,D`$ and all the multiplicities of auxiliary parameters in (7)–(8). The sieve has subpower many terms. The cutoff on $`X`$ may depend on $`q`$. The arguments below have a strictly positive limiting margin depending only on the dimension and $`\epsilon`$.

By (5) the weight per fraction and vector is $`O(X^{o(1)}/(U H_0))`$. The completion costs at most $`U X^{o(1)}`$ and the number of shifts is $`X^{o(1)}`$. There are at most $`X^{o(1)}H_0^2`$ fractions. For two frequencies the count with any prescribed shift in (9) is $`O(X^{o(1)}H_0^2 U)`$ by Cauchy–Schwarz under translation and the [full-box second count](../slope-cubic/cubic.md#4-exact-collisions). Indeed all denominators and numerators are $`\ll H_0 X^{o(1)}`$ and the integral dual box has volume $`X^{o(1)}U`$. Consequently the square costs $`X^{o(1)}`$. The constant term of the positive factor costs at most $`X^{o(1)}H_0/U\ll X^{o(1)}/K`$, enough for $`K>X^{\sigma_0}`$.

For the second term of (7) count three nonzero frequencies. When $`j_*=0`$, the rational vector sum is prescribed. The count is bounded by the geometric mean of the additive energy of the signed terms and the full-box second count, as in [the mixed cubic estimate](../slope-cubic/cubic.md#5-three-nonzero-frequencies). Translating the third term has no effect on its second count. The signed vectors are all off the first axis. Their additive energy is at most

```math
X^{o(1)} H_0^{4-\eta_1} U^3
```

for a fixed $`\eta_1>0`$ by [the fourth moment for rational dilations](../slope-palm/fourth.md#1-the-estimate). Split ordinary heights into dyadic bands up to $`H_0 X^{o(1)}`$, using the fourth norm triangle inequality on a common torus after clearing denominators. Enlarge the longest side by a subpower if necessary to have box volume at least the height of each band, since $`H_0\ll U`$. The resulting count is at most $`X^{o(1)}H_0^{3-\eta_1/2}U^2`$, giving the desired power by $`H_0\gg X^{1/10}`$.

For $`j_*\ne0`$ we explain the precise applicability of [the three-ratio bound](../slope-cubic/aliases.md#1-three-ratios) to (9). Use $`U`$ there as size parameter, since $`U\ge X^{1/12}`$, so all subpower losses are still subpower in $`U`$. The matrix $`B'`$ satisfies $`\|B'\|\ll U^{-2-\epsilon/2}`$ and the quotient has order $`C'`$. Take $`H=H_0`$ there. For $`H_0<U^{1/4}`$ there is no nonzero $`j_*`$ by the direct length bound $`|j_*|\ll \|B'\| U^{o(1)} H_0^3`$. In the other range write $`P`$ for the coordinates of $`(B')^{-\top}`$ in the dual basis and $`y_0`$ for those of $`\nu`$. The equation is

```math
g\sum_i(m_*/c_i)a_i x_i=Pj_*+\beta' r m_*y_0. \tag{12}
```

Here $`(c_i,C')\le D_i\beta'=U^{o(1)}`$ by (3), $`g=U^{o(1)}`$ and the shift coefficient $`\beta' r`$ has the same bound. The proof of the three-ratio estimate uses the following facts, still valid.

* The length bound on $`j_*`$ used in (2) there is unchanged up to subpowers. Indeed $`|\nu|=O(1)`$ and $`\min c_i\le H_0 U^{o(1)}`$.
* For the private divisor $`Q_i=m_*/[c_j,c_k]`$ the shift vanishes modulo $`Q_i`$. The map $`P`$ has kernel size at most $`(C',Q_i)=U^{o(1)}`$ modulo $`Q_i`$. Thus fixing a product or its span gives exactly the same bounds up to subpowers for the number of $`j_*`$, using (12) **before** dividing by $`g`$.
* For a fixed $`j_*`$ require the entire right side divisible by $`g`$, then divide and obtain a prescribed residue of $`a_i x_i`$ modulo $`Q_i`$. All the single-slot bounds there hold for arbitrary prescribed residues. After fixing one or two products the successive residue test and the final integer product are unchanged except for the fixed right side.

Thus (8) and §4 of that estimate give at most $`H_0^3 U^{2-\epsilon/8+o(1)}`$ tuples. The signed slots are off the first axis, as required even when the third frequency lies on that axis. After inserting the three coefficients and completion cost this saves a fixed power as well. This proves the two uniform assertions.

## 6. Summing the moments

For fixed $`v,g_w,\beta,K`$ write $`S_K(W)`$ for the full signed sum of §2 including all second-mask coefficients on this repetition band. Let $`\mathcal W`$ denote the actual partners at these fixed data, counted once through $`W=w/G`$. The preceding estimates give

```math
\frac1N\sum_{W\in\mathcal W}|S_K(W)|^3
  \ll \frac{\mathcal T(\beta)}{q K J_0\beta}\,
  \frac{\vartheta(g_w)}x\,\mathcal V(xy)
  +O_q(X^{-c_1}), \tag{13}
```

where $`c_1>0`$ is fixed and $`\mathcal V(n)=\prod_{p\mid n}(1+C_2 p^{-2/5})`$ with a suitable constant $`C_2`$. Indeed apply [the divisor Hölder inequality (5)](beta-one.md#5-a-second-winner-restriction) to the coefficients of [the mask truncation](beta-mask.md). Use $`R=[x,l,l',l'']`$ for its three divisor indices, since $`x\mid W`$. All are prime to $`E`$ on nonempty classes, and $`R\le X^{4\lambda}`$. In (10) their total summation cost, after removing the common factor $`\mathcal T(\beta)\vartheta(E)/(\vartheta(C')qKJ_0\beta)`$, is bounded by

```math
\sum_{l,l',l''\ge1}
  \frac{\tau(l)^3 l^{-1/2+3/100}(l'l'')^{-3/4}}
{[x,l,l',l'']}
  \ll \frac1x\prod_{p\mid x}(1+O(p^{-2/5})).
```

This is the Euler product computed there. Use (6) for the remaining factor. All classes cost only $`\mathcal T(\beta)`$, including the use of the triangle inequality in the third norm. The power errors in §§4–5 sum with a loss at most $`O(X^{6\lambda+o(1)})`$, absorbed by choosing $`\lambda`$ sufficiently small. This proves (13).

Now fix $`v,g_w`$. The sets $`\mathcal W`$ for different $`\beta`$ are disjoint as **label** sets. Sum (13) on them using [the maximal prime power series](cofactors.md#5-one-divisor-per-pair), since $`J_0=D_\beta`$ apart from finitely many $`\beta`$. The power errors still suffice because there are only $`X^{o(1)}`$ values. By the third norm triangle inequality sum $`K^{-1/3}`$ over the dyadic repetition bands. We obtain

```math
\frac1N\sum_{w:\,g_w=e}|S(w)|^3
  \ll \frac{\vartheta(e)}{q x}\mathcal V(xy)
  +O_q(X^{-c_2})
```

for some $`c_2>0`$, on the actual partner labels, writing $`S`$ for their high-ratio contribution. By Hölder the normalized first absolute moment therefore costs at most

```math
O\left(P_e
  \left(\frac{\vartheta(e)\mathcal V(xy)}{q x P_e}
\right)^{1/3}\right)+O_q(X^{-c_2/3}).
```

Sum over $`e`$ and average over $`v`$. The errors vanish since $`e\mid b_0\ll X`$ has subpower many choices. The main term is $`O(q^{-1/3})`$ by [the weighted least-common-multiple estimate](gamma-lcm.md#4-application-to-divisor-classes) and the chosen orientation. This proves the asserted high-ratio estimate.
