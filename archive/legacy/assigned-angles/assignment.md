# Sampling two sums at rational approximations

## 1. Data

Use the notation of [Lemma 1](peaks.md#1-statement), fixing $`0<\epsilon<1`$, $`C>2+\epsilon`$ and $`0<\kappa<1`$. Set

```math
H^\epsilon\le M\le H,\qquad
Y=Nh,\qquad X=Y M,\qquad K=hM^2.
```

Let $`V_1,V_2\subset[Y/2,Y]`$ be sets of at most $`N`$ integers with

```math
\gcd(v,w)\le h H^{-\kappa}
  \quad(v\in V_1,\ w\in V_2). \tag{1}
```

Assume that for each set no translated arithmetic progression of length at most $`N H^\kappa`$ contains $`N H^{-\kappa}`$ or more of its elements. Use fixed complex coefficients of magnitude $`\lesssim1`$ on each set, and smooth functions $`\psi_i`$ with all fixed derivatives uniformly bounded, supported in a fixed compact set away from zero. They may depend on $`H`$.

Consider assignments to reduced arcs

```math
t=a/q+u/X\bmod1,\qquad q\in\mathcal D\subset[Q,2Q],\quad
|u|\asymp_* U,\quad Q,U\ge1,\quad
Q U\lesssim K,\qquad \#\mathcal D\lesssim K/(QU).
\tag{2}
```

At $`U\lesssim1`$ allow all $`|u|\lesssim1`$. A measurable assignment chooses one such representation of each point in a set of circle measure $`\gtrsim M/N`$, thus total measure $`\gtrsim K`$ in $`du`$ summed over the fractions. Assume $`a`$ taken modulo $`q`$ and the real representative $`u`$ as in (2).

For some sufficiently small fixed $`\gamma>0`$ take $`P=H^{\gamma+o(1)}`$, using primes $`P\le p\le2P`$. The following tests are available for each position, omitting the index of the set:

```math
\begin{aligned}
  F(t)&=\frac1N\sum_{v\in V}c_v e(vt),&
  G(t)&=\sum_{m\in\mathbb Z}\psi(m/M) F(mt),\\
  D_p(t)&=\sum_{m\in\mathbb Z:\ p\mid m}\psi(m/M) F(mt),&
  W_q(t)&=\sum_{p\nmid q}\alpha_p D_p(t),\\
  \mu_b&=N^{-1}\#\{v\in V:b\mid v\},&
  C_q&=\frac Mq\max_{b\mid q} b\mu_b.
\end{aligned}
```

Here the $`\alpha_p`$ are fixed complex coefficients with $`|\alpha_p|\le1`$. The tests are:

* the ordinary sum $`G(t)`$,
* the weighted sum $`W_q(t)`$, allowing the deletion of any at most $`P^{1/2}`$ prime terms at each point, or
* the divisor bound $`C_q`$, available only when $`U\lesssim1`$.

**Theorem 2.** For all sufficiently small fixed $`\gamma>0`$ depending only on $`\epsilon,C,\kappa`$ no such assignment exists on which both positions have tests of magnitude $`\gtrsim1`$, provided at least one test is weighted or a divisor bound.

We give the proof by subsequences. Throughout the proof at fixed $`\gamma`$, one may take limits of exponents to base $`H`$ after further selection. In particular either $`U\lesssim1`$ or $`U`$ grows as a fixed positive power up to subpowers.

## 2. Character decomposition

At an ordinary or weighted test, split the multipliers according to sign and $`d=(m,q)`$. Write

```math
r=q/d,\qquad L=M/d,\qquad |m|=d n,\quad (n,r)=1.
```

Each denominator has subpower many choices of $`d`$. If a test reaches the specified bound, some term of this split does too up to subpowers. Fix one sign and one dyadic band $`d\asymp D`$ on a restriction of total $`du`$ measure $`\gtrsim K`$. Keep one choice of $`d`$ per point and use the ordinary or full weighted sum on this term, or the removed terms in the weighted case, according to which contribution is large. Write $`L_0=M/D`$.

If $`L_0\lesssim1`$, the test is ordinary since every prime retained in a weighted sum divides $`n`$. We have

```math
|F(m t)|\gtrsim1,\qquad (m,q)\asymp_* M
\tag{3}
```

for at least one actual multiplier $`|m|\asymp M`$ at every retained point. We call this the short case.

In the rest of the analysis of this position take $`L_0`$ growing as a fixed positive power. We use the unit and real transforms of [Blocks §§3–5](../one-grid/blocks.md#3-characters-and-the-real-frequency). To include bounded offsets in the same formulation, on $`|u|\le1`$ translate $`u`$ to $`u+2`$ and absorb the extra factor $`e(\mp2(|m|/M)(v/Y))`$. Taylor expansion to order $`\lceil\log H\rceil`$ has negligible error to any fixed power. Its separate factors can be taken with all fixed derivative bounds subpower on the support, by dividing the monomials by the corresponding powers of a fixed sufficiently large constant and keeping the factorial in the scalar.

Fix one term and the sign of the resulting real coordinate on a further restriction costing subpowers. On all other bands use the original factors. Denote the positive magnitude of the real coordinate again by $`u`$. The two signs below may differ. After changing the fixed coefficients and smooth test as above, the selected full output is

```math
(T_{q,d} F_r)(a,u)=
  \sum_{n>0,\ (n,r)=1}\psi(n/L)c_q(dn)
F_r(na,nu/L),
```

where

```math
\begin{aligned}
  F_r(w,v')&=\rho(v'/U) F(\pm w/r\pm v'/Y),\\
  c_q(m')&=1\ \text{or}\ \sum_{p\nmid q,\ p\mid m'}\alpha_p.
\end{aligned}
```

Use the same $`\rho`$ for all selected $`q,d`$. It is one on the needed support and smoothly supported where $`v'\asymp_* U`$, with all fixed derivatives subpower. We first treat the **full** output. The removed terms will be estimated separately.

This acts on the unit group modulo $`r`$ and positive real coordinate, with the output lifted to the units modulo $`q`$. Expand in the orthonormal basis of characters on the units, and on the real side take the Fourier transform in $`\log v'`$ after multiplying the input by $`\sqrt{v'}`$. Before lifting, the multiplier at character $`\chi`$ and real frequency $`\tau`$ is

```math
\lambda_\chi(\tau)=\sum_{n>0}
\psi(n/L)c_q(dn)\chi(n)(n/L)^{-1/2+i\tau}.
```

Here characters are extended by zero on nonunits. As in [Blocks §3](../one-grid/blocks.md#3-characters-and-the-real-frequency) cut off smoothly to $`|\tau|\lesssim U`$ with errors smaller than any fixed inverse power.

Let $`f`$ be the conductor of $`\chi`$ and let $`P_0=P`$ for the weighted test and $`P_0=1`$ otherwise. The following estimates use counting measure on characters and $`d\tau/(2\pi)`$ on real frequencies:

```math
|\lambda|\lesssim L,\qquad
|\lambda|\lesssim\sqrt{L P_0}\,(f U)^{3/16}, \tag{4}
```

```math
\sum_\chi\int_{\mathrm{cutoff}}|\lambda_\chi(\tau)|^{2j}d\tau
  \lesssim L^j(r U+L^j)
  \qquad (j\ge1\ \text{fixed}). \tag{5}
```

The second estimate in (4) has a possible exception at the principal character for $`|\tau|\lesssim1`$. These estimates follow from (4) and (6) of Blocks with modulus $`r`$. Indeed the ordinary hybrid estimate there applies in the weighted case separately to $`n=p b`$ with $`p\nmid q`$, length $`L/p`$ and the same smooth test. Sum over $`p`$ by the triangle inequality. The moment estimate just needs coefficients bounded by subpowers, true here by divisor counting.

At $`u\asymp_*U`$ the contribution to the output per unit of this spectral measure is at most

```math
\lesssim \frac{|\lambda|}{\sqrt{f U}},\qquad
  \lesssim |\lambda| \sqrt{f/U}\,
\max_{b\mid r}\frac{b\mu_b}{r}. \tag{6}
```

The first bound is [Blocks §5](../one-grid/blocks.md#5-individual-transformed-inputs). The second retains the divisibility condition in that proof.

Indeed the arithmetic coefficient for label $`v`$ after inversion is bounded by

```math
\frac1{\varphi(r)}
  \left|\sum_{w\in\mathcal U_r}\overline{\chi(w)}e(\pm w v/r)\right|
  \lesssim \frac{\sqrt f}r
\sum_{b\mid r/f,\ b\mid v} b,
```

where $`\mathcal U_r`$ denotes the units modulo $`r`$. Expand the additional coprimality from $`r`$ beyond the inducing primitive character by Möbius inversion. The summand with divisor $`l\mid r`$, $`(l,f)=1`$, uses a complete sum on modulus $`r/l`$ with the primitive character repeated $`b=r/(lf)`$ times. It vanishes unless $`b\mid v`$ and is at most $`b\sqrt f`$ by the primitive Gauss sum formula, also for $`f=1`$. The real coefficient after inversion is $`\lesssim U^{-1/2}`$ by the same stationary phase estimate as in Blocks, since $`v\asymp Y`$. For $`U`$ growing as a fixed positive power the low real frequencies of the principal character have negligible total output by repeated integration by parts there. This includes the possible exception to (4).

## 3. Completing a dual sum

We verify a norm estimate following [Rational sampling §4](../one-grid/rational.md). Fix a positive integer $`j`$ with $`L_0^j\gtrsim K`$, and then a sufficiently small $`\rho_0>0`$ with $`4j\rho_0<\epsilon`$. Use the exceptional spectrum

```math
\mathcal E_{q,d}
  =\{(\chi,\tau):|\lambda_\chi(\tau)|>L H^{-\rho_0},
\ \tau\text{ in the cutoff}\}.
```

By (5) each set has measure $`\lesssim H^{2j\rho_0}`$.

We claim that the output from the remaining spectrum cannot be $`\gtrsim1`$ on a restriction of $`du`$ measure $`\gtrsim K`$. Nor can a sum of removed prime terms attain this size on such a restriction. For either assertion take a set of measure $`\asymp_* K`$ on which the lower bound holds. Pair the output with functions $`a_{q,d}(a,u)`$ supported on that set of selected portions, of magnitude at most $`1/\sqrt K`$ with suitable phases. The pairing has size $`\gtrsim\sqrt K`$ and

```math
\sum_{q,d}\|a_{q,d}\|_2^2\lesssim1.
```

All real integrals use the positive coordinate with Lebesgue measure. Use counting measure on the unit numerators modulo $`q`$.

For the surviving spectrum move the spectral restriction to the test function. Use the lifted characters on $`\mathcal U_q`$ coming from $`\mathcal U_r`$ and the same real transform as before. On this lifted subspace apply the smooth frequency cutoff multiplied by $`1-1_{\mathcal E_{q,d}}`$.

Take zero on the orthogonal complement since the full output is lifted. For the resulting functions $`a'_{q,d}`$ we have

```math
\|a'_{q,d}\|_2\ll\|a_{q,d}\|_2,\qquad
|a'_{q,d}(a,u)|\lesssim H^{2j\rho_0}/\sqrt K
  \quad(u\asymp_* U). \tag{7}
```

Indeed projection to the lifted subspace is averaging on fibers. The smooth cutoff alone acts by a kernel of bounded integral norm on the logarithmic coordinate, with square-root real factors costing at most subpowers between the original support and this annulus. For the exceptional spectrum each entry has kernel $`\lesssim1/(\varphi(q) U)`$ between the same two annuli by the two character and two real normalization factors. Sum over the exceptional measure and integrate against $`a_{q,d}`$ to obtain (7).

Pair now with the full output $`T_{q,d}F_r`$ of §2. For the alternative of removed primes, pair instead separately with their outputs using the original test times the indicator of removing that prime at the given angle, denoted $`a_{q,d,p}`$. Thus

```math
|a_{q,d,p}|\le1/\sqrt K,\qquad
\sum_{q,d,p}\|a_{q,d,p}\|_2^2\lesssim P^{1/2}. \tag{8}
```

Here the operator uses just $`n`$ divisible by that $`p`$, with $`p\nmid q`$, so has norm before lifting at most $`O(L/P)`$ by dilation and the triangle inequality.

Let $`\mathcal L_x`$ denote the full pairing just specified with $`F(t)`$ in $`F_r`$ replaced by $`e(xt)`$. Complete the label square by Cauchy–Schwarz to get

```math
M^2=\frac K h\lesssim
  \frac1Y\sum_{x\in\mathbb Z}\Psi(x/Y)|\mathcal L_x|^2, \tag{9}
```

where $`\Psi`$ is smooth nonnegative of fixed compact support, at least one on $`[1/2,1]`$. Here $`\sum_{v\in V}|c_v/N|^2\lesssim1/N`$.

Each frequency in $`\mathcal L_x`$ has the form

```math
\pm n a/r\ \pm v'/Y,\qquad v'=n u/L\asymp_* U,
```

with the rational part reduced. Expand the square in (9).

**Equal rational parts.** Group by $`r`$ and numerator modulo $`r`$. By Poisson summation in $`x`$ the kernel on $`v',v''`$ for equal rational parts is bounded by a constant times $`(1+|v'-v''|)^{-2}`$, since $`U\lesssim K=o(Y)`$. Thus by Cauchy or Young's inequality this part costs at most a constant times the sum over $`r`$ of the squared norms of the grouped adjoint outputs. These are the adjoints applied to the tests above, summed at given $`r`$ and multiplied by the common cutoff $`\rho(v'/U)`$.

For the surviving spectrum each adjoint has norm at most

```math
\lesssim\sqrt D\, L_0 H^{-\rho_0}\|a_{q,d}\|_2.
```

Indeed lifting has norm at most $`\sqrt d`$ and its adjoint respects the lifted spectral restriction. Use Plancherel for the full multiplier before imposing $`\rho`$. At each $`r`$ there are at most $`O(D)`$ pairs $`q,d`$ with $`r=q/d`$. By Cauchy on this grouping the cost in (9) is

```math
\lesssim D^2 L_0^2 H^{-2\rho_0}
  =M^2 H^{-2\rho_0}.
```

For the removed primes the adjoint bound is $`\lesssim\sqrt D\,(L_0/P)\|a_{q,d,p}\|_2`$. Now group $`O(DP)`$ terms for each $`r`$, giving cost by (8)

```math
\lesssim D P \cdot D (L_0/P)^2 P^{1/2}=M^2 P^{-1/2}.
```

**Unequal rational parts.** By smoothness of $`\Psi`$ we can restrict, at an error smaller than any fixed inverse power, to pairs of frequencies within $`H^{o(1)}/Y`$ of one another modulo one. Use a sufficiently slowly increasing subpower cutoff by diagonalization, since all masses and ranges are polynomial. This requires

```math
0<\|n a/r-n'a'/r'\|\lesssim U/Y.
```

For fixed $`q,q',d,d',n,n'`$ the number of possible unit numerator pairs is $`\lesssim Q^2 U/Y`$. Indeed on allowing all residues this difference map is a homomorphism to a finite cyclic subgroup with equal fibers, and the proportion in the indicated interval **excluding zero** is $`\lesssim U/Y`$. Given these numerators, $`v'-v''`$ must lie in a specified interval of subpower length. The real integration thus costs a factor $`\lesssim U`$, since both real dilation factors are bounded above and below by constants.

For each $`q`$ there are subpower many $`d`$ in use and $`O(M)`$ multiplier choices, also when counting an attached prime dividing $`n`$, up to divisor losses. By (7) or (8) the total unequal cost is at most

```math
\lesssim\frac{H^{4j\rho_0}}K
M^2\frac{Q^2 U^2}Y\left(\frac K{QU}\right)^2
  = H^{4j\rho_0} M^2\frac{M^2}N.
```

This saves a fixed power over $`M^2`$ by the choice of $`\rho_0`$. Both costs contradict (9), proving the claims.

## 4. Consequences of large exceptional values

For any test on the assigned portions we obtain, after restriction to a set still of total $`du`$ measure $`\gtrsim K`$, one of two conclusions.

* The test is ordinary and satisfies (3).
* We have

```math
U\lesssim P^8,\qquad
C_q\gtrsim U/P^4,\qquad
QU\lesssim h M P^4. \tag{10}
```

The second conclusion is immediate for a divisor test since $`\mu_b\le h/b`$. For a full ordinary or weighted term with length growing as a fixed power, §3 forces exceptional output of magnitude $`\gtrsim1`$ on such a restriction. Here and below restrictions may depend on the previously made selections. We send $`\rho_0`$ to zero sufficiently slowly at fixed $`j`$. Indeed for each fixed permitted $`\rho_0`$ (9) excludes large surviving output on any such restriction. Equivalently discard points where that output exceeds half the retained lower bound, at a loss negligible relative to the retained measure. A diagonal choice through a sequence of $`\rho_0\downarrow0`$ preserves this assertion and all subpower bounds.

The exceptional sets now have subpower measure. By (6), some entry at each remaining point satisfies

```math
|\lambda|\asymp_* L,\qquad f U\lesssim L^2,\qquad
C_q\gtrsim\sqrt{U/f}.
```

The last inequality uses $`L/r=M/q`$. Unless the exception in (4) applies, it follows that

```math
L\lesssim P_0(f U)^{3/8}
  \lesssim P_0 L^{3/4},\qquad
L\lesssim P_0^4,\qquad f U\lesssim P_0^8.
```

In the exception $`f U\lesssim1`$ by §2. Thus in all cases $`f U\lesssim P^8`$ and $`C_q\gtrsim U/P^4`$, implying (10).

## 5. Combining the two positions

Apply the alternatives of §4 successively to both positions on the retained portions. At least one gives (10). If both do, count the total measure using at most $`O(q)`$ numerators with real windows of length $`\lesssim U`$ at denominator $`q`$. Distinguish the tests by subscripts $`i=1,2`$. We obtain

```math
\begin{aligned}
  K&\lesssim P^8\sum_{Q\le q\le2Q} q C_{1,q} C_{2,q}\\
  &\lesssim P^8 M^2 \sum_{b,b'}(b,b')\mu_{1,b}\mu_{2,b'}
    \lesssim P^8 K H^{-\kappa}.
\end{aligned}
```

Indeed bound each maximum by a sum and count at most $`2Q/\operatorname{lcm}(b,b')`$ multiples of both. Then apply (1) and $`\sum_b\mu_{i,b}\lesssim1`$ by the divisor bound. This is impossible for $`8\gamma<\kappa`$.

Suppose the theorem fails for arbitrarily small fixed $`\gamma>0`$. We can now take a diagonal sequence through the resulting mixed cases, with $`P\lesssim1`$ and all previous subpower losses still subpower. In this last selection we use only **conclusions** (3), (10) and the total measure retained, so no estimates requiring a fixed positive exponent of $`P`$ are applied along the diagonal.

By (10) we have $`Q\lesssim h M`$ and $`U\lesssim1`$. For the short position in (3), each large value $`F(m t)`$ is at distance $`\lesssim1/Y`$ from the fraction $`m a/q`$, with reduced denominator $`q/(m,q)\lesssim h`$. For each such reduced fraction the corresponding circle measure is $`\lesssim M/Y`$, by taking the union over the possible $`m`$ and using preservation of Haar measure under multiplication by $`m\ne0`$. The covering has measure $`\gtrsim M/N`$ since the assigned portions have that total measure in $`dt`$ with one assignment per point. Thus $`\gtrsim h`$ distinct fractions occur. By [Lemma 1](peaks.md#1-statement) the translated progression hypothesis fails. This proves Theorem 2.
