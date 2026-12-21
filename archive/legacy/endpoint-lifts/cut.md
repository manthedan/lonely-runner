# A cut estimate at the linear step scale

## 1. Statement

Use $`N\to\infty`$, writing $`\lesssim`$ for estimates with $`N^{o(1)}`$ losses. Let

```math
d=A_0 B_0,\quad (A_0,B_0)=1,\qquad
A_0,B_0,H=N^{1+o(1)},\qquad
P=N^{p+o(1)},\quad 0<p<.001.
```

Use primes $`\pi\in[P,2P]`$ coprime to $`d`$. For weights $`|f_u|,|b_\pi|\lesssim1`$ supported at positive integers $`u\le N^{1+o(1)}`$ and the stated primes put

```math
G(\theta)=\frac1N\sum_{u,\pi,n} f_u b_\pi
\psi(\pi n/H)e(\pi n u\theta).
```

Here $`n`$ is a positive integer, $`e(y)=\exp(2\pi i y)`$, and $`\psi`$ is smooth on a fixed compact support in $`(0,\infty)`$ with subpower bounds at all fixed derivative orders. We use normalized counting norms on finite groups.

**Proposition.** There is a power saving, uniform in $`x\in\mathbb R`$, in

```math
\left|\frac1d\sum_{j\bmod d} a(j\bmod A_0)b(j\bmod B_0)
G((x+j)/d)\right|\ll N^{-c} \tag{1}
```

when $`\|a\|_2,\|b\|_2\lesssim1`$ and at least one of the two tests has sup norm at most $`N^{.45}`$. The exponent can be chosen uniformly on compact subintervals of the stated range of $`p`$, by subsequence contradiction.

## 2. Reduction to a bilinear form

Suppose (1) fails, so the magnitude there is $`\gtrsim1`$ along some sequence. We may take $`x\in[0,1)`$ by translating both test coordinates, and by symmetry assume $`\|b\|_\infty\le N^{.45}`$. Split by the exact divisors

```math
g=(u,d),\qquad k=(n,d).
```

On a fixed piece the normalized lift square of $`G`$ is $`\lesssim1/(g k)`$. Indeed orthogonality in $`j`$ groups products $`\pi n u`$ by their residue modulo $`d`$. Each residue occurs subpower many times by the divisor bound and $`\pi n u\le N^{2+o(1)}`$. The number of terms is $`\lesssim N^2/(g k)`$. Thus Cauchy and the independent test coordinates let us fix $`g k\lesssim1`$ while retaining a lower bound $`\gtrsim1`$.

Put

```math
u=g v,\qquad n=k m,\qquad
Q=d/(d,g k),\qquad J=g k/(d,g k).
```

Then $`(J,Q)=1`$ and both $`v,m`$ are units modulo $`Q`$ since $`Q`$ divides both $`d/g`$ and $`d/k`$. The extra restriction on $`m`$ is $`(m,E)=1`$ with $`E\lesssim1`$, as $`d/k\mid g Q`$. Absorb the restriction on $`v`$ into its weight.

Separate the smooth factor

```math
\psi(\pi k m/H)e(x\pi k m g v/d)
```

in $`\pi/P`$, $`m/M`$ and $`v/U`$, where $`M=H/(k P)`$ and $`U=N^{1+o(1)}`$ bounds $`v`$. Its derivatives of all fixed orders are subpower on the required compact ranges, since $`H g U/d\lesssim1`$. Use a smooth Fourier series on a fixed larger box with compact cutoffs, restoring outer cutoffs equal to one on the support, keeping $`m/M`$ away from zero. The unweighted modes before their Fourier coefficients have lift norm $`\lesssim1`$ by the same residue argument. The coefficients decay rapidly up to subpowers, so one may discard modes above a sufficiently large subpower at negligible cost using a fixed sufficiently high order of decay. We may therefore keep one separated term with subpower mode indices and magnitude $`\gtrsim1`$.

Write $`Q=A B`$, $`A\mid A_0`$, $`B\mid B_0`$, so $`(A,B)=1`$, $`A,B=N^{1+o(1)}`$. Average the tests over the fibers down to these two smaller moduli, writing the resulting functions as $`a',b'`$. This preserves the stated upper bounds on their norms. Write $`e_L(t)=e(t/L)`$ and set

```math
X(r)=\sqrt A\,\mathbb E_{j\bmod A} a'(j)e_A(j J r),\qquad
Y(s)=\sqrt B\,\mathbb E_{j\bmod B} b'(j)e_B(j J s).
```

Set both functions to zero on nonunits of their respective moduli. Then

```math
\|X\|_2,\|Y\|_2\lesssim1,\qquad
\max_{h\bmod B}|\widehat Y(h)|\lesssim N^{-.05}, \tag{2}
```

where $`\widehat Y(h)=\mathbb E_{s\bmod B}Y(s)e_B(-h s)`$. Indeed the square bounds are Parseval. Before setting to zero on nonunits the Fourier coefficients are bounded by $`\|b'\|_\infty/\sqrt B`$, and the restriction costs at most $`\tau(B)`$ by expanding the unit indicator into divisibility indicators, each of Fourier $`\ell^1`$ norm one.

By splitting the additive phase $`e_Q(j J\pi v m)`$ via the Chinese remainder theorem, we obtain

```math
\begin{aligned}
  \mathcal T(X,Y)
  &=\frac1{N^2}\sum_{v,m,\pi}
    f'_v\,\phi(m/M)\,b'_\pi\,
    X(\overline B\,\pi v m)\,Y(\overline A\,\pi v m),\\
  |\mathcal T(X,Y)|&\gtrsim1.
\end{aligned} \tag{3}
```

Here $`\overline B`$ is inverse modulo $`A`$ and $`\overline A`$ inverse modulo $`B`$. The change in normalization only costs a factor $`\sqrt Q/N=N^{o(1)}`$. The new weights are bounded up to subpowers and $`\phi`$ has the support and smoothness conditions of $`\psi`$. We retain $`(m,E)=1`$ and may restrict $`v`$ to units modulo $`Q`$. The unit condition on $`m`$ is automatic from the two tests.

## 3. Producing shifted character tests

We use the [affine amplification theorem](../affine-amplifier/amplifier.md). In the needed special case, for $`A=N^{1+o(1)}`$ and $`P`$ as above, let $`Z`$ vanish on nonunits modulo $`A`$ and satisfy $`\|Z\|_\infty\lesssim1`$. If

```math
\frac1{P^2}\sum_{\pi,\nu,\ |h|\lesssim P}
  \left|\mathbb E_{r\bmod A}
Z(\pi r)\overline{Z(\nu r)}e_A(h r)\right|^2
\gtrsim1, \tag{4}
```

where $`\pi,\nu`$ are among our primes, then

```math
\left|\mathbb E_{w\bmod A t} Z(w\bmod A)e_{A t}(r_0 w)\chi(w)\right|
\gtrsim1 \tag{5}
```

for $`1\le t\lesssim1`$, $`|r_0|\lesssim1`$ and some Dirichlet character modulo $`A t`$.

For bounded-up-to-subpowers $`X,Y`$ in (3), (4) holds for $`Z=X`$, and the symmetric condition holds for $`Y`$. Indeed group $`w=v m`$ in (3). Its weight is independent of $`\pi`$, bounded up to subpowers by the divisor bound, and supported on $`1\le w\le W=N^{2+o(1)}/P`$ for a choice of $`W`$. By Cauchy,

```math
\frac1W\sum_{w\in\mathbb Z}\Phi(w/W)
  \left|\frac1P\sum_\pi b'_\pi
X(\overline B\,\pi w)Y(\overline A\,\pi w)\right|^2
\gtrsim1,
```

with any fixed nonnegative smooth compactly supported $`\Phi`$ majorizing one on $`[0,1]`$.

Complete the sum in $`w`$ modulo $`Q`$. At frequency $`h\in\mathbb Z`$ the factor is $`\widehat\Phi(h W/Q)`$, with the real Fourier transform, times the complete average twisted by $`e_Q(h w)`$. The complete average for the pair $`\pi,\nu`$ splits into the product of the correlations in (4) for $`X`$ and for $`Y`$. Indeed the two independent coordinates are $`r=\overline B w\bmod A`$, $`s=\overline A w\bmod B`$ and

```math
e_Q(h w)=e_A(h r)e_B(h s).
```

We may keep $`|h|\lesssim P`$ at negligible cost. To see this precisely, the correlations on each side have sum of squares over **any one period** bounded up to subpowers by Parseval and the suprema of the tests. Hence the sum of absolute products over an interval of length $`T`$ is $`\lesssim(1+T/A)^{1/2}(1+T/B)^{1/2}`$. Use dyadic ranges beyond $`R Q/W`$ for a sufficiently large subpower $`R`$, and the rapid decay bound $`O((T W/Q)^{-4})`$ on $`|h|\asymp T`$. The bound just given makes this tail smaller than any prescribed subpower reciprocal by choosing $`R`$ large enough within subpowers. Since $`Q/W=P N^{o(1)}`$ this is the claimed restriction.

Cauchy over $`\pi,\nu,h`$ now gives both (4) and its symmetric version, since each is bounded above by a subpower again by Parseval and $`P\lesssim\min(A,B)`$ with power slack.

We next extract a single pair of tests from (3) under the original hypotheses (2), which impose only square bounds on $`X,Y`$. Write

```math
\mathcal T(X,Y)=\mathbb E_{r\bmod A,s\bmod B} K(r,s) X(r) Y(s),
```

setting $`K`$ to zero on nonunit pairs. Then $`\|K\|_\infty\lesssim1`$. In fact the two residues determine $`\pi v m\bmod Q`$, and the product range and divisor bound give subpower multiplicity. The normalization costs $`Q/N^2\lesssim1`$.

Put $`K_Y(r)=\mathbb E_s K(r,s)Y(s)`$. It has subpower supremum, and $`\|K_Y\|_2\gtrsim1`$ by (3). Therefore $`\mathcal T(\overline{K_Y},Y)\gtrsim1`$. Clip $`Y`$ to a sufficiently large subpower in this last test only. Its discarded first norm is bounded by its mean square divided by the cutoff, so the lower bound persists. Applying (4)–(5) to $`\overline{K_Y}`$ gives

```math
|\mathcal T(T,Y)|\gtrsim1,\qquad
T(r)=\mathbb E_{\substack{w\bmod A t\\w=r\bmod A}}
e_{A t}(R w)\chi(w). \tag{6}
```

Here the sign and character have been conjugated if needed, $`|R|,t\lesssim1`$. It is important that $`Y`$ in (6) is the **original** test. This follows from the definition of $`K_Y`$ before clipping.

Repeat with $`T`$ fixed, using the bounded function $`\overline{\mathbb E_r K(r,s)T(r)}`$ on the second side. We get

```math
|\mathcal T(T,S)|\gtrsim1, \tag{7}
```

where $`S`$ has the form of (6) at modulus $`B`$, with its own parameters.

## 4. The first character must have large conductor

Write $`q`$ for the primitive conductor of $`\chi`$ in (6). The sum of absolute normalized additive Fourier coefficients of $`T`$ modulo $`A`$ is $`\lesssim\sqrt q`$. Indeed the averaging in (6) selects the frequencies divisible by $`t`$ in the transform modulo $`A t`$, and modulation only shifts frequencies. A character of primitive conductor $`q`$ has Fourier $`\ell^1`$ norm at most $`\sqrt q`$ before the extra unit restrictions, by Parseval on its period. Those restrictions cost at most $`\tau(A t)`$ by the same reasoning as in (2).

We claim

```math
|\mathcal T(T,Y)|\lesssim
P\sqrt q\max_h|\widehat Y(h)|. \tag{8}
```

Expand both tests into additive characters. With one frequency on the first side fixed, the absolute sum over frequencies $`h\bmod B`$ of the corresponding entries of (3), before their Fourier coefficients, is $`\lesssim P`$. To check this write $`\alpha`$ for the angle from the fixed frequency, and use the triangle inequality over $`v,\pi`$. For such a pair it suffices to bound

```math
\sum_{h\bmod B}
  \left|\sum_{(m,E)=1}\phi(m/M)
e\big(m\pi v(\alpha+h/B)\big)\right|
  \lesssim B+M,
```

since $`\overline A`$ only permutes the frequencies.

Here there is no separate $`(m,Q)=1`$ restriction after expanding the tests, since it was automatic on their support before expansion. Remove $`(m,E)=1`$ by Möbius inversion. For $`l\mid E`$ the Poisson bound at $`m=l n`$ is

```math
\lesssim \frac M l
  \left(1+\frac M l\|l\pi v(\alpha+h/B)\|\right)^{-2}.
```

As $`(\pi v,B)=1`$, the arguments modulo one run over a translated grid of size $`B/(B,l)`$, with multiplicity $`(B,l)`$. The sum is $`\lesssim B+(B,l)M/l\lesssim B+M`$. This proves the claim after using $`\#v\lesssim N`$, $`\#\pi\lesssim P`$ and (3).

By (2), (6) and (8) we must have, for large $`N`$,

```math
q>N^{.08}. \tag{9}
```

## 5. Two shifted characters

For the first test choose any inverse $`\beta`$ of $`B\bmod A`$ coprime also to $`A t`$. This is possible by choosing nonzero residues at the additional primes of $`t`$. Factor $`t=t_0 t_1`$ with primes of $`t_0`$ dividing $`A`$ and $`(A,t_1)=1`$. Then for integers $`n`$,

```math
T(\beta n)
  =\xi(n)e_{A t}(R\beta n)\,C(n\bmod t), \tag{10}
```

where $`\xi`$ is the component of $`\chi`$ modulo $`A t_0`$ and $`|C|\le1`$.

Indeed the assertion is automatic for $`(n,A)>1`$ since both sides vanish. Otherwise write $`w=\beta n+j A`$ in (6), $`j\bmod t`$. Its character component modulo $`A t_0`$ is

```math
\xi(\beta)\xi(n)\xi(1+j A\overline{\beta n}),
```

where the final factor depends only on $`n\bmod t_0`$ at fixed $`j`$. The component modulo $`t_1`$ depends only on $`n\bmod t_1`$, and the additional additive phase is $`e_t(R j)`$. This proves (10), including when $`n`$ is a nonunit modulo $`t_1`$.

Apply the same calculation to $`S`$. The resulting product at the two inverse arguments in (3) has the form

```math
\chi_*(n)e(\alpha n) C_*(n\bmod D), \tag{11}
```

where $`D\lesssim1`$, $`|C_*|\le1`$, and $`\chi_*`$ has modulus $`N^{2+o(1)}`$ and conductor at least $`N^{.07}`$ by (9). Indeed the two large components have coprime moduli since $`(A,B)=1`$, and the first has lost a conductor factor at most $`t_1`$. No size restriction on the real angle $`\alpha`$ is needed.

To use (7), expand $`C_*`$ into additive characters, absorbing their shifts into $`\alpha`$. A lower bound $`\gtrsim1`$ must hold on some term. In that term put $`n=\pi v m`$ and $`w=\pi m`$. By multiplicativity and the divisor bound this yields

```math
\left|\sum_{v,w} a_v b_w e(\alpha v w)\right|
\gtrsim N^2
```

for weights bounded up to subpowers on integers up to $`N^{1+o(1)}`$.

This forces $`\alpha=c/l+z`$ with $`l\lesssim1`$ and $`|z|\lesssim N^{-2}`$. Indeed by Cauchy in $`v`$ and a complete interval of summation in that variable, the geometric sum estimate gives $`\gtrsim N`$ differences $`d'`$ with $`|d'|\lesssim N`$ and $`\|\alpha d'\|\lesssim N^{-1}`$. To obtain these thresholds discard differences with norms above a sufficiently large subpower times $`N^{-1}`$, using the bound on the sum of the absolute weights. The points $`(d',b')`$ in the indicated strip, $`|\alpha d'-b'|\lesssim N^{-1}`$, must be collinear since the box has subpower area. More explicitly, if they span the plane, the number of integer points is bounded by a constant times that area. Map the box to a unit square and take a shortest vector followed by a second basis vector reduced along the first. Both lengths are bounded by spanning and the angle is bounded away from zero. The product of the coefficient counts is therefore $`O(1)`$ over the covolume. On the resulting line the primitive generator $`(l,c)`$ has a multiple of size $`\gtrsim N`$ in the box, proving the claim.

Return to (3) with this fixed term of (11). At fixed $`v,\pi`$ the extra phase $`e(z v\pi m)`$ has subpower variation in $`m`$ on the support. The rational phase $`e_l(c v\pi m)`$ and the restriction $`(m,E)=1`$ form a bounded periodic factor of period $`L\lesssim1`$. Thus the sum in $`m`$ is bounded by

```math
\lesssim M^{1/2}N^{3/8}. \tag{12}
```

In fact split by $`b=(m,L)`$ and expand the periodic factor in multiplicative characters on units $`m/b\bmod L/b`$. If $`\chi_*(b)=0`$ the term vanishes. Otherwise each new character product is nonprincipal, since the large conductor cannot be cancelled by a character modulo a subpower. Its modulus is at most $`N^{2+o(1)}`$. Remove the extra unit restrictions beyond the primitive conductor by Möbius inversion. Apply the [ordinary Burgess estimate with parameter two](https://arxiv.org/pdf/2010.09530#page=1) on every resulting interval, then partial summation. This parameter is valid at arbitrary conductors. The lengths are at most $`O(M)`$ and the variation costs are subpower, giving (12).

As $`M=N^{1-p+o(1)}`$, (12) saves a power over $`M`$. Trivial summation over $`v,\pi`$ now contradicts (7). This proves the proposition.
