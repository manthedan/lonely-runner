# One long dual coordinate

[Main results and proof index](README.md)

We finish the [small ratio argument](low.md#1-a-positive-majorant), in the remaining case

```math
H<L^\sigma,\qquad \delta<H^\kappa,\qquad
K_v=\prod_{j\ge2}T_j<H^\kappa,\qquad \kappa=1/1000.
```

Here $`K_v`$ tends uniformly to infinity, so we have only growing $`H`$. All auxiliary cutoffs and the translation length are fixed. We show that the normalized **signed** contribution tends to zero.

## 1. An exact rational correction

Use the paired bases of [the local estimates](local.md#4-dual-coordinates). For $`i\ge2`$ we have $`|x_i|\ll K_v<L/2`$ eventually, so these vectors lie in $`a^\perp`$ by the definition of $`L`$. They form a basis of

```math
\mathcal K=B\ker_{\mathbb Z} b',
```

since this lattice is contained in $`\Lambda_v`$. The first dual basis vector is parallel to $`a^\top`$. The covolume $`K`$ of $`\mathcal K`$ in this hyperplane satisfies

```math
K\asymp K_v,\qquad
K=\|a\|/(N b_0),\qquad U\gg L K.
```

The first assertion follows from the basis product bound, the second by adjoining $`x_0=Bj_0`$ with $`b'j_0=1`$ to a basis of $`\mathcal K`$, and the third from $`T_1\gg L`$. In particular on the support of any translate in the signed function $`F`$,

```math
|b'j|\le A_0 N K \tag{1}
```

since the translation direction $`e`$ is perpendicular to $`a^\top`$.

Fix $`v,w`$, write $`z'\in[0,C)`$ for the residue of $`z/g_v\bmod C`$ and

```math
z=g_v z'-\lambda C.
```

At fixed $`v,\delta`$ each $`z'`$ comes from at most $`O(\delta)`$ possible $`w`$, by $`z=w\delta/\gamma\asymp C\delta`$ and the invertibility of $`g_v`$. For a contributing fraction $`a_1/c`$ use [low (2)](low.md#1-a-positive-majorant) to get

```math
c b'j\equiv a_1 z'\bmod C/D.
```

Thus for some rational $`r/s`$ in lowest terms, $`s>0`$,

```math
c b'j=a_1(z'-r C/s),\qquad
s\mid D a_1,\qquad
|z'/C-r/s|\ll c/(L|a_1|). \tag{2}
```

We use $`s`$ here for this new denominator. This rational is unique across all terms at these labels and this height. Indeed every candidate has denominator at most $`2H L^{o(1)}`$ and is within $`O(H^{1+\kappa}/L)`$ of $`z'/C`$. Two distinct candidates would be separated by at least $`(2H L^{o(1)})^{-2}`$. In particular $`|r|\le2s`$.

Put

```math
Y_0=s z'-r C.
```

Then $`c\mid Y_0`$. We can require $`Y_0\ne0`$, since otherwise $`b'j=0`$ and the vertical coordinate in the lattice is a multiple of $`qN`$, whereas the prescribed $`u`$ is nonzero and the support is bounded.

## 2. Large $`s`$ and exceptional divisor sets

For any fixed $`a_1,c,D`$ there is at most one $`j`$ on the central support in the congruence of §1, for large $`N`$. Indeed two solutions would differ by a kernel vector or by a vector whose $`D c`$ multiple is active in $`\Lambda_v`$, both impossible in the fixed support since $`Dc=o(L)`$. Use [the positive estimate (3)](low.md#1-a-positive-majorant) and keep the necessary conditions $`c\mid Y_0`$ and $`s\mid D a_1`$. The weights $`\theta(D)/D`$ over all divisors $`D\mid C`$ are exactly the probabilities for $`(m,C)=D`$ at uniform $`m`$. Their sum for $`s\mid D a_1`$ is at most $`(s,a_1)/s`$. Hence at these partners the normalized positive contribution in the range is at most

```math
O\left(\frac{\tau(s)}{\delta s}
\#\{c:c\mid Y_0,\ 1\le c\le 2H\delta\}\right), \tag{3}
```

since $`\sum_{1\le|a_1|\le2H}(s,a_1)\ll H\tau(s)`$. This is $`O(H^{-2})`$ when $`s>H^{10}`$ even counting all $`c`$.

For $`s\le H^{10}`$ we may, at each fixed $`v`$, omit $`O(N H^{-10})`$ partner labels and assume throughout that the divisor count in (3) is at most $`H^{1/100}`$. In fact (1) and (2) imply $`0<|Y_0|\ll N H^{13}`$. For any fixed $`k`$ the $`k`$th moment of the number of divisors at most $`2H^{1+\kappa}`$ through this integer range is $`O_k(NH^{13+o(1)})`$, grouping divisors by their least common multiple as in [local §2](local.md#2-divisors-near-this-length).

For given $`s,r,\delta,Y_0`$ there are at most $`O(\delta)`$ choices of partner. Sum over these parameters and apply Markov with, for example, $`k=6000`$. The omitted cost is negligible and summable over dyadic $`H`$ by (3), which costs at most $`O(H)`$ per partner.

For $`H^{1/20}<s\le H^{10}`$, (3) now saves a power of $`H`$. All these savings apply once per partner, independently of the number of $`r,s,\delta`$ being considered, by uniqueness. This leaves $`s\le H^{1/20}`$.

## 3. A signed sum in the numerator

Put $`y=Y_0/c`$. A point must have $`b'j=a_1 y/s`$. For each choice of a divisor $`j_1=(a_1,s)`$ write

```math
s'=s/j_1,\qquad a'=a_1/j_1.
```

Then $`s'\mid y`$ and $`b'j=a' y'`$ with $`y'=y/s'`$. Restrict to $`(j_1,c)=1`$ and $`(a',s'c)=1`$. The character index in [the signed count](lifts.md#1-the-signed-count) is most simply handled here by returning to the physical point of the lattice. The required vertical argument of $`\psi`$ is

```math
\frac{q a_1\beta i}{c U},
  \qquad i=mW-nA.
```

Since $`c b_v j=a_1 z-a_1 (g_v r/s-\lambda) C`$, the vertical congruence

```math
\frac{m\, b_v j}{C}
\equiv \frac{a_1\beta i}{c C}\pmod1
```

is equivalent to

```math
s' c\mid s\delta n-(g_v r-s\lambda)m. \tag{4}
```

Conversely with (4) and the specified horizontal value, the vertical congruence supplies exactly this term. In particular $`a_1\beta i/c`$ is then a multiple of $`D`$, and gives the required nonzero $`u`$ after dividing by $`D`$. The congruence is independent of the remaining choice of $`a'`$. This is why the two arbitrary winner masks are admissible. Each auxiliary weight is bounded by two, independently of $`a'`$, and can be evaluated on the original lifts with the replacement (2) of [the character expansion](phases.md#1-auxiliary-mask).

Split $`|a_1|`$ dyadically at $`P_1\ge j_1/2`$, using both signs. Put

```math
\mathcal F(l)=\sum_{b'j=l} F(Bj),\qquad
Z(y')=\max_I
  \left|\sum_{\substack{a'\in I\\(a',s'c)=1}}\mathcal F(a' y')\right|,
```

where $`I`$ varies over subintervals of $`[-2P_1/j_1,2P_1/j_1]`$. One may further impose the original bounds on $`|a_1|`$ using intervals of this kind. At fixed $`m,n`$ summation by parts bounds the signed sum with its factor $`\psi`$ by $`O(Z(y'))`$, since $`\psi`$ has bounded variation even after rescaling its argument.

The number of pairs of numerators available at these labels with (4) and

```math
1\le |i|\ll I_0=
  \frac{U\delta}{q\beta}\min(1,c/(P_1\delta))
```

is $`O(I_0 G s\delta/(s' c))`$. To see this, use integral coordinates $`i,j_2`$ on pairs with the first row $`(W,-A)`$ and the inverse second column $`(A,W)`$, possible by coprimality. Write the right side of (4) as $`a_2 i+b_2 j_2`$.

We have

```math
b_2 G=G\big(s\delta W-(g_v r-s\lambda)A\big)
  = b_0(s z'-r C)=b_0 c s' y'.
```

The count in $`j_2`$ thus uses a complete number of periods. With $`e_2=(b_2,s'c)`$ we need $`e_2/(e_2,a_2)`$ to divide the nonzero $`i`$, and then the count in $`j_2\bmod G`$ is $`G e_2/(s' c)`$. Now $`(e_2,a_2)\le s\delta`$ by the unimodular change of coordinates. This proves the bound including when $`I_0`$ is small.

Restoring the normalization $`q/(\gamma U)`$ of a pair of numerators, the signed contribution at fixed $`w,c,j_1,P_1`$ is therefore bounded in absolute value by

```math
O\big((s/H)\,Z(y')\big), \tag{5}
```

since $`\max(P_1,c/\delta)\gg H`$. The support in (1) gives

```math
0<|y'|\ll N K j_1/P_1.
```

All cutoffs that do not involve the physical numerator $`a_1`$ may be made before applying this upper bound. In particular the auxiliary masks and the restriction on $`D`$ leave this estimate unchanged.

## 4. Averaging transverse rotations

We claim that throughout these ranges

```math
\sum_{|y'|\ll N K j_1/P_1} Z(y')^2
  \ll N K\log^2(2H). \tag{6}
```

Let $`e_a=a^\top/\|a\|`$ and decompose $`x_0`$ into its transverse projection and $`e_a/(NK)`$. For $`\xi\in\mathcal K^*`$ in the transverse hyperplane put $`\theta_\xi=\xi\cdot x_0`$. Poisson summation in this hyperplane gives

```math
\mathcal F(l)=\frac1K\sum_{\xi\in\mathcal K^*\setminus0}
\widehat F_{l/(NK)}(\xi)\exp(2\pi i l\theta_\xi),
```

where $`F_t(x)=F(x+t e_a)`$ on the hyperplane. The missing zero frequency vanishes because the translates are transverse. The Fourier amplitudes and their total variations in $`t`$ are $`O_J((1+|\xi|)^{-J})`$ for arbitrary fixed $`J`$, by smoothness and the common normal support in (1).

Their envelope has sum $`O(K)`$ for fixed $`J>d`$, since the dual basis projected onto $`a^\perp`$ at indices $`2,\ldots,d`$ has uniformly bounded lengths and is a basis of $`\mathcal K^*`$. Thus it suffices by summation by parts and the triangle inequality in squared-mean norm to prove (6) for

```math
\max_I\left|\sum_{\substack{a'\in I\\(a',s'c)=1}}
\exp(2\pi i a' y'\theta_\xi)\right|,
  \qquad 0<|\xi|\le R_0.
```

Larger frequencies cost a negligible amount by the same envelope estimate and $`H\ll R_0`$.

For $`1\le |k|\le 4H`$,

```math
\|k\theta_\xi\|_{\mathbb R/\mathbb Z}
  \gg R_0^{4+\epsilon}/(NK).
```

Indeed subtract from $`k\xi`$ the signed nearest-integer remainder of $`k\theta_\xi`$ times $`a^\top/b_0`$. The result pairs integrally with $`\mathcal K`$ and $`x_0`$, hence belongs to $`B^{-\top}\mathbb Z^d`$. Its transverse component $`k\xi`$ is nonzero of size $`O(R_0^2)`$, so its normal component must have length $`\gg R_0^{4+\epsilon}`$.

For any interval of the allowed $`a'`$ containing $`m_0`$ terms the sum of squares over $`y'`$ is now

```math
O\left(m_0 N K j_1/P_1+
  m_0^2 N K/R_0^{4+\epsilon}\right)
  \ll m_0 N K j_1/P_1
```

by summing geometric series on the off-diagonal. The lower growth of the interval length in $`y'`$ follows also from $`\det B=1/N`$ and the shape bound. If necessary use $`|k|\le8H`$ in the preceding estimate, with the identical proof. Cover the $`a'`$ range by a dyadic interval of comparable size or two such intervals. Each subinterval is a disjoint union of $`O(\log(2H))`$ dyadic pieces. Cauchy followed by summing the last estimate over all dyadic pieces, with total length $`O(P_1/j_1)`$ per level, proves (6).

## 5. Completion

At fixed $`v,\delta,r,s,j_1,P_1`$, sum (5) over partners and their possible $`c`$ and divide by $`N`$. There are at most $`N H^{1/100}`$ such pairs by §2. At fixed $`c\le2H\delta`$ each $`y'`$ comes from $`O(\delta)`$ partners since $`Y_0=c s' y'`$ fixes $`z'`$. Cauchy and (6) bound the normalized cost by

```math
O\left(\frac s {NH}
  (N H^{1/100})^{1/2}
(H\delta^2 N K)^{1/2}\log(2H)\right).
```

We have $`\delta<H^\kappa`$, $`K\ll H^\kappa`$, $`s\le H^{1/20}`$, $`|r|\le2s`$, $`j_1\mid s`$ and $`O(\log(2H))`$ dyadic ranges for $`P_1`$. Even after summing all these parameters the bound is $`O(H^{-1/4})`$. Together with §2 this gives a summable power saving over the growing dyadic range and completes the signed estimate.
