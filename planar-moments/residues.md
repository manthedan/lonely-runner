# Multiplier comparison with congruences

[Main results and proof index](README.md)

This chapter supplements [Planar boxes](../planar-boxes/README.md). Its purpose is to compare one-dimensional time with two uniform torus coordinates while retaining congruence tests on numerators.

## 1. Claim and notation

Take positive coprime $`A,B`$, integral $`1\le I\le J`$ with $`P=IJ=NK`$, and

```math
K=N^{o(1)},\qquad H=\max(AI,BJ)/N,\qquad N^\epsilon\le H\le N^C
```

for fixed $`\epsilon,C>0`$. Both $`K`$ and $`1/K`$ have subpower growth. Rows $`b_i=(x_i,y_i)\in\mathbb Z^2`$ have $`|x_i|\le I`$, $`|y_i|\le J`$ and $`X_i=(x_i/I,y_i/J)`$. Use three lists of $`O(N)`$ distinct rows apiece. Require $`x_1,x_2\ne0`$. The third list either has $`x_3\ne0`$ throughout or lies on the long axis $`x_3=0`$ with $`y_3\ne0`$. In the axis case assume $`I=N^{o(1)}`$. Use shifted rows of nonzero second coordinate and content $`N^{o(1)}`$, where the content is the gcd of their two entries.

Let $`g`$ be a positive integer, $`k`$ a nonzero integer with $`g |k|\le12K`$, $`R=H/g`$ and $`v_*=k(B,-A)`$. Here $`g |k|`$ denotes a product. Require $`|\det(X_i,X_j)|\ge r`$ on the product support of separated weights $`f_i(b_i)`$ bounded by $`N^{o(1)}`$, with $`r^{-1}=N^{o(1)}`$, $`0<r<1`$. Take intervals $`E_i\subset[-5,5]`$ avoiding $`(-r,r)`$.

For a positive modulus $`M=N^{o(1)}`$ prescribe $`h\equiv t\bmod M`$ in $`\mathbb Z^3`$. Write

```math
\mathcal B h=\sum_i b_i h_i,\qquad
\mathcal G=\mathcal B\mathbb Z^3,\quad D=[\mathbb Z^2:\mathcal G],
  \qquad Z=(kB/(RI),-kA/(RJ)).
```

Use $`F_{\mathbf X}`$ for the density of the image of Lebesgue measure on $`\prod_i E_i`$ by $`a\mapsto \sum a_i X_i`$. It is continuous since all pair determinants are nonzero. The comparison is

```math
\begin{aligned}
  &\frac{1}{N^2 R}\sum_{b_1,b_2,b_3}\prod_i f_i(b_i)
    \#\{h:h_i/R\in E_i,\ \mathcal B h=v_*,\
    h\equiv t\bmod M,\ (*)\}\\
  &\qquad =
    \frac{1}{K N^3}\sum_{b_1,b_2,b_3}\prod_i f_i(b_i)
    \frac D M\,\mathbf1_{\{v_*-\mathcal B t\in M\mathcal G\}}
    F_{\mathbf X}(Z)+O(N^{-c}).
\end{aligned} \tag{1}
```

Here $`c>0`$ can be chosen fixed after extraction to a further subsequence, with uniform errors for all these choices on it. As usual, subpower bounds are fixed uniformly before claiming uniformity. The condition $`(*)`$ is vacuous except possibly when all three rows are shifted and $`J\ge H^{2+\Delta}`$ with fixed $`\Delta>0`$. In that case we may use the three cuts

```math
\gcd(h_i,h_j)\le H^\zeta,\qquad i\ne j,
```

with a fixed sufficiently small $`\zeta>0`$ specified below. The cuts cost negligible mass for bounded scores by [the displacement argument](../dense-boxes/transverse.md#3-the-multiplier-cuts).

## 2. Quadratic and larger heights

Suppose $`H\ge N^{1.0001}`$. At a fixed triple the solutions to $`\mathcal B h=v_*`$ are empty or a translate of the primitive relation vector $`a`$, whose entries are the signed complementary minors divided by $`D`$. The residue restriction leaves a progression of step $`M a`$ precisely under the displayed feasibility condition. In the interval cut its count differs from its parameter length by at most two. This gives exactly (1) since the line Jacobian gives parameter length $`RD F_{\mathbf X}(Z)/(M P)`$, with aggregate error $`O(N^{1+o(1)}/H)`$.

For $`N^{.9999}\le H\le N^{1.0001}`$ use [the critical-height comparison](../planar-boxes/critical.md). Its fixed row is the first one, so the third may lie on the axis. Its estimates still hold with $`r`$ as above, by taking $`N`$ large. The coordinate $`c=-k v_1/m`$ there is nonzero even for signed rows, since the minimum scaled kernel length $`\max(B/I,A/J)=H/K`$ eventually exceeds one. In the notation of §2 there use modulus $`m'=mM`$, where $`m`$ is the content of the first row. To distinguish its variables from our prescribed residue, write the latter as $`\tau`$. For residues $`p,q`$ of $`h_2,h_3`$ modulo $`m'`$ use the tests

```math
\begin{gathered}
p\equiv\tau_2,\quad q\equiv\tau_3\pmod M,\\
t p+z q\equiv C\pmod{m'},\qquad
a_2 p+a_3 q\equiv a_0-m\tau_1\pmod{m'}.
\end{gathered}
```

The latter congruence imposes the correct $`h_1`$ residue. Formulas (4) and (7) there hold with $`m'`$ replacing $`m`$, since the first equation $`t h_2+z h_3=C`$ is unchanged.

Every admissible residue pair gives an arithmetic progression with the spacing in (4) there. The union is exactly the original solution line with step multiplied by $`M`$ when feasible, so summing the real lengths gives the required main term by the preceding paragraph. The large-divisor estimates use primes dividing $`m'`$ and the same divisor count since $`m'=N^{o(1)}`$. In the endpoint formula of §4 the denominator acquires the extra factor $`M`$ because the determinant remains $`m e`$ while the step uses $`m'`$. In the bilinear calculation keep the original determinants, using $`i=m' z_0|t|`$ and $`m'`$ in the residue splittings. The product $`i j`$ acquires the factor $`M`$ compared with the calculation there. These changes cost $`N^{o(1)}`$ in all bounds, preserving a fixed power saving.

## 3. Arithmetic on small arcs

Here are two changes to the Fourier computations below. The first is for simultaneous small arcs in both variables. At a primitive center $`\gamma/q`$, the main multiplier average over $`h_i\equiv t_i\bmod M`$ has rational factor

```math
\frac1M\,\mathbf1_{\{q\mid M b_i\cdot\gamma\}}\,
e(t_i b_i\cdot\gamma/q),
  \qquad e(s)=\exp(2\pi\mathrm i s).
```

This follows by taking $`h_i=t_i+M n`$ and averaging $`n`$ modulo $`q`$, with the same real integral as without the residue. The variation error for an interval is $`O(q(1+|w|)/R)`$ as in [the two growing sides calculation](../dense-boxes/intermediate.md#4-removing-pair-gcd-restrictions-on-the-small-arcs), by using step $`M q/R`$ in each residue class.

For the arithmetic sum use the argument of [the unrestricted main term](../dense-boxes/intermediate.md#5-the-unrestricted-main-term). Put $`q'=q/(q,M)`$. Each annihilation condition now has modulus $`q'`$. Its kernel contains an independent pair on the contributing triples, so has $`O(P/q')`$ points in the box and $`q'\le 2P`$. Group the phases in unit orbits using units equal to one modulo $`(q,M)`$. These leave all extra phases invariant since $`q'\mid b_i\cdot\gamma`$. The total over these orbits of absolute sums of the original phase is at most $`q N^{o(1)}`$ by [the phase bound](../planar-boxes/unit.md#1-a-phase-bound), since every contributing $`q`$ is polynomial. Thus the total normalized absolute bound after orbit summation at $`q`$ is $`N^{o(1)} q^{-2}`$. This argument also bounds any part comprising full unit orbits. All the real integral bounds are unchanged. Summing over all least denominators now gives the character sum on $`\mathbb Z^2/M\mathcal G`$ evaluated at $`v_*-\mathcal B t`$. Its order $`M^2D`$ combines with $`M^{-3}`$ to give precisely (1).

If the pair gcd cuts are used, apply the same proof when $`D_i\mid h_i`$ is also imposed in [the Möbius expansion](../dense-boxes/intermediate.md#4-removing-pair-gcd-restrictions-on-the-small-arcs). The requirements are inconsistent or specify one residue modulo $`D'_i=[D_i,M]`$. Choose a representative divisible by $`D_i`$. On the support of the rational factors the extra phase still has denominator dividing $`M`$, since $`q\mid D'_i b_i\cdot\gamma`$ and $`D'_i\mid M D_i`$. The orbit loss is therefore subpower. Also

```math
\frac{(q,D'_i)}{D'_i}\le\frac{(q,D_i)}{D_i}.
```

Hence all nontrivial terms have the same bounds, and the large-divisor and variation errors apply unchanged.

The second change concerns the case $`I=H^{o(1)}`$, where one integrates the short angle on the whole circle. Fix $`z=(x_1,x_2,x_3)`$ and write $`j=(y_1,y_2,y_3)`$. In [the short side calculation](../dense-boxes/short.md#1-the-short-equation) denote the content of $`z`$ by $`m`$, set $`z'=z/m`$, and first require $`C'=kB/m`$ to be integral. We also need $`z'\cdot t\equiv C'\bmod M`$. The plane quadrature of §4 there now has the conditions $`h\equiv t\bmod M`$ and $`z'\cdot h=C'`$. Writing $`h=t+M n`$ and using residues of $`n`$ modulo $`q`$ in the latter plane gives the previous real factor multiplied by $`M^{-2}`$. The mesh error is still at most $`N^{o(1)} q(1+|w|)/R`$ since $`M`$ is subpower.

The average over the plane of residues is zero unless $`j\equiv b z'\bmod q'`$ for a unique $`b\bmod q'`$. In fact the rational frequency on the new variables is $`M\gamma j/q`$. On this support, each rational phase including the target has argument

```math
\frac{\gamma}{q}\big(kA+j\cdot t+b(C'-z'\cdot t)\big).
```

The expression in parentheses reduces to $`kA+bC'`$ modulo $`q'`$. The absolute sum over primitive $`\gamma`$ is bounded by $`(q,M)\sum_{d\mid q',\,d\mid kA+bC'} d`$, by the Ramanujan bound and factoring each divisor of $`q`$ first through its gcd with $`q'`$, at a further divisor-count cost $`N^{o(1)}`$ if needed.

Summing over $`b`$ costs at most $`q N^{o(1)}`$ since $`(kA,C')\mid |k|`$. Each $`b`$ allows $`O((1+J/q')^3)`$ long-coordinate triples and $`q'\mid D'=\gcd(z'\times j)\le 2IJ`$ on this support. This proves the same $`N^{o(1)}q^{-2}`$ bound. The decay of the real factor holds even when $`x_3=0`$. In that case solve for the first multiplier, leaving the second and third in a rectangle after intersecting the second interval with the constraint on the first. Both phase derivatives $`y_2/J-x_2y_1/(x_1J)`$ and $`y_3/J`$ have magnitude at least $`r`$ by the normalized determinant assumptions.

On the integral plane of allowed multipliers the values of $`j\cdot h`$ run through one residue class modulo $`M D'`$, by [the lattice calculation](../dense-boxes/short.md#5-arithmetic-normalization). Hence the sum over all rational centers gives $`M D'`$ times feasibility. With the factor $`M^{-2}`$ this changes the original arithmetic coefficient by precisely the factor $`1/M`$ and the new feasibility test, as required.

## 4. The long-axis case

Assume $`I=N^{o(1)}`$, $`x_3=0`$, $`J\ge H^{1+\Delta}`$ for fixed $`\Delta>0`$. Take $`\eta=\min(\Delta,1)/100`$, $`Q=H^\eta`$, and use the long arcs

```math
u=\gamma/q+w/(RJ),\qquad(\gamma,q)=1,\quad
q\le Q,\quad |w|\le Q.
```

They are disjoint because $`Q^3=o(RJ)`$. Their contribution is the required main term with a power saving by the short-side calculation of §3, summing the mesh errors over at most $`O(Q^3)`$ volume in the primitive residues and $`w`$. We use no multiplier gcd cuts.

In the complement $`\mathfrak m`$, keep $`z`$ fixed and retain the full short angle $`\theta`$. Use [the Fourier normalization of narrower boxes](../narrow-boxes/plane.md#2-parameters-and-fourier-formula) with $`Y=R`$ and fixed $`x_i`$ in each position. Put

```math
F_i(u)=J^{-1/2}\sum_y f_i(x_i,y)e(yu),\qquad
B_i(\theta,u)=Y^{-1}\sum_h w_i(h)e(hx_i\theta)F_i(hu).
```

Up to subpower factors the cost is bounded by $`Y^2/\sqrt J`$ times the integral of $`|\prod B_i|`$. We specify the weights.

The integral in $`\theta`$ vanishes unless $`h_1x_1+h_2x_2=kB\ne0`$. Consequently we can group by $`d=(h_1,h_2)\mid kB`$, at a cost of subpower many choices. At fixed $`d`$ use the separated [coprimality weights](../dense-boxes/fourier.md#3-product-weights-and-sums-over-divisors) on $`h_1/d,h_2/d`$. Concretely require $`d\mid h_1,h_2`$, assign each prime independently to one of these positions uniformly, and for every distinct prime dividing $`h_i/d`$ insert twice the indicator that it was assigned to $`i`$. The average imposes exactly the required gcd, and every pair in the separated supports has gcd exactly $`d`$. Keep the specified intervals and residues in all positions. Thus $`|w_i|\le N^{o(1)}`$.

Put $`A_i(u)=Y^{-1}\sum_{h\in\operatorname{supp} w_i}|F_i(hu)|^2`$. Parseval in $`\theta`$ gives

```math
\|B_i(\cdot,u)\|_2^2\le N^{o(1)} A_i(u)/Y\quad(i=1,2).
```

Here $`hx_i`$ determines $`h`$. The third factor is independent of $`\theta`$, with

```math
\int_{\mathbb T}|B_3(u)|^2\,du\le N^{o(1)}/Y
```

by Parseval in $`u`$, since $`hy`$ is nonzero in this position and has subpower many signed factorizations. Apply [pair incidence (3)](../narrow-boxes/tail.md#1-a-pair-estimate) to the two admissible functions $`|F_1|^2,|F_2|^2`$ at the fixed gcd. Admissibility follows from one-dimensional sampling. We get

```math
\int_{\mathfrak m} A_1 A_2
  \le N^{o(1)}
  \left(d^{-2}+\frac{J}{YQ}+\frac{J d}{Y^3}\right).
```

That proof works with our smaller $`Q`$. It needs $`Y/J=o(1)`$ and exclusion of the hyperbolic arcs $`q\max(1,|w|)\le Q`$, which our exclusion implies. In particular the estimate from the two-dimensional span uses only that being off the arcs forces the displayed approximation quantity there to exceed $`Q/d`$.

Cauchy–Schwarz first in $`\theta`$ at the first two positions and then in $`u`$ gives total cost

```math
N^{o(1)}
  \left(\frac{Y}{J}+\frac1Q+\frac1Y\right)^{1/2},
```

since $`d\le 5Y`$. This saves a fixed power and proves (1) in this case. For the axis case outside this long-side range, if $`H<N^{.9999}`$ then $`J=N^{1+o(1)}`$ ensures the condition for some fixed $`\Delta`$. Larger heights were treated in §2.

## 5. Three shifted rows in the long-side range

Suppose $`J\ge H^{1+\Delta}`$ for fixed $`0<\Delta<1/8`$, and set $`\xi=\Delta/100`$. Pass to a further subsequence with $`I=H^{o(1)}`$ or $`I\ge H^{\epsilon'}`$ for some fixed $`\epsilon'>0`$.

* At $`J\ge H^{2+\xi}`$ use [the first narrow-box comparison](../narrow-boxes/pairs.md#4-the-plane) with its side exponent $`\xi`$, including its three multiplier gcd cuts and its choice of $`\zeta`$. The minor-arc bounds use absolute values on every individual multiplier weight, or Parseval using their frequency multiplicities. Inserting any multiplier residue restriction preserves them. On the intermediate arcs the same observation applies to both the simultaneous and short-side estimates cited there. In the latter case the plane equation and all upper bounds for constrained numbers of multipliers continue to hold with extra restrictions. The small-arc removal of the gcd cuts for a short side uses the count of excluded multipliers alone, so still works. The small arcs, including removal in the growing case, now give (1) by §3.

* At $`J\le H^{2+\xi}`$ use [the linear side threshold proof](../narrow-boxes/plane.md#3-proof-index), without gcd cuts. The same absolute-value and Parseval observations apply in [the central-arc chapter](../narrow-boxes/center.md), using §3 here on the small arcs.

In this second case the [intermediate arcs](../narrow-boxes/rational.md) and [minor-arc remainders](../narrow-boxes/tail.md#3-errors-with-one-or-more-remainders) again use individual absolute values and Parseval. Any restriction at fixed multipliers preserves the orthogonality requiring their common divisor to divide $`kB`$. In [the progression average](../narrow-boxes/offdiagonal.md#5-restriction-to-the-multiplier-interval) one additional mask on the block $`h=s-jb`$ specifies either no indices or one residue class of $`j`$ modulo $`M/(M,b)`$. For the auxiliary primes $`b`$ used there one has $`b>M`$ eventually. Convolve the modulating measure there with uniform measure on the frequencies $`a/M`$. This is still a common measure independent of $`s,b`$, of the same mass, and the off-diagonal estimate is uniform in the modulation. This proves (1) in this range as well.

## 6. The remaining widths

Take $`\sigma=10^{-14}`$ and use §5 with $`\Delta=\sigma/2`$ whenever applicable. It remains to consider $`J\le H^{1+\sigma/2}`$ and $`H\le N^{.9999}`$. We follow [the remaining planar comparison](../planar-boxes/all-boxes.md) with its parameters $`T,U,Y,X`$.

The [sampling estimate](../planar-boxes/sample.md#4-the-square-estimate) permits residue restrictions by the same modulation argument as in §5. The [local bounds](../planar-boxes/local.md) and [clipped estimates](../planar-boxes/clip.md) use this estimate, Parseval and absolute bounds, with the cancellation on the whole torus and its regular-arc subtraction performed for fixed multipliers. The same calculations therefore apply. In the smooth approximation the bracketing and main-term errors are unchanged, since the main term is restricted and multiplied by $`1/M`$.

On [the regular arcs](../planar-boxes/unit.md#2-poisson-summation-on-the-multipliers), write the restriction at one position as the mean over $`0\le j<M`$ of $`e(j(h-t_i)/M)`$. At a fixed modulation the terms (5) there now have offset $`s\in\mathbb Z+qj/M`$, residue $`s'=s-qj/M\in\mathbb Z`$ in $`b\cdot\gamma\equiv s'\bmod q`$, and the real transform uses $`s`$. Each has the harmless external phase $`e(-jt_i/M)`$. The same decay truncates to $`|s|\le U^3`$, allowing only $`s=0`$ for $`q<Y/U^2`$, since every nonzero offset has magnitude at least $`1/M`$. For $`s=0`$ averaging the modulation gives exactly the rational factor of §3. Use its arithmetic summability up to $`q\le U^{10}`$ and its tail estimate above this (through $`q<Y/U^2`$) on the union of complete regular orbits. Equivalently the zero-offset factors are invariant under units equal to one modulo $`(q,M)`$.

For nonzero $`s`$ the expansion by $`l\mid q`$ in §3 of that chapter uses $`s'`$ in the finite phases. In the character norm bound

```math
(l,s')\le (q,s')\le |M s|,
```

since $`M s'=M s-q j`$. Thus the large-divisor estimate changes by only a subpower factor. The small-divisor estimates and unit invariance still hold, using the lcm with $`(q,M)`$ for any zero offsets. This leaves all strict power margins intact and proves (1).
