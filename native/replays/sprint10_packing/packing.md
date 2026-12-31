<!-- Sprint 10 (29 December 2026) source file, copied on import. Links to files outside this package were reduced to their text. Where it disagrees with blueprint.md, the blueprint wins. -->

# The sharp density of disjoint bad intervals after merging centers

Chair draft, 29 December 2026. This edition corrects §14 following independent review (sprint file `round4/pack/REPORT.md`, not shipped). The original packet (sprint file `chair/pairs/packing.md`, not shipped) remains frozen. The proof below needs no distribution theorem once the speeds carrying the union have been put on one family of rational grids. The separate reduction (`sprint10_transfer/transfer.md`) gives that step at arbitrary heights under pinned inputs. The argument here is a proposed paper proof for independent review.

## Statement

1. Let $`R`$ have at most $`N`$ distinct positive integer speeds. At each rational center modulo one keep the widest open bad interval, of radius $`1/(Nv)`$ from the least speed $`v`$ having that center. Let $`X_R`$ count these centers at uniform time, $`M(R)=\mathbb E X_R`$, and $`B(R)=\{X_R>0\}`$. All limits are as $`N\to\infty`$. Suppose

```math
\Pr(X_R\ge2)=o(1).
\tag{1}
```

For integer $`d=d_N>0`$ let $`R_j`$ retain the speeds $`v`$ for which $`j!v/d`$ is integral and $`v/d\le jN`$. Assume

```math
\lim_{j\to\infty}\limsup_N |B(R)\setminus B(R_j)|=0.
\tag{2}
```

Then

```math
\limsup_N |B(R)|\le 1/\zeta(2)=6/\pi^2.
\tag{3}
```

If equality is approached, along the sequence in question there exist positive integers $`b_N`$ with

```math
|b_N[1,\lfloor N/2\rfloor]\setminus R|=o(N).
\tag{4}
```

These statements allow residual labels with negligible union. Under (1), $`M(R)=|B(R)|+o(1)`$, by Cauchy and the elementary distinct-center bound $`\mathbb E X_R^2\le 2+4`$. Indeed the common-center term is left out, and the decreasing overlap trapezoid summed over the two nonzero half-meshes costs at most the continuous product $`4/N^2`$ per pair. The full half-grid attains (3) since distinct reduced centers cannot meet in their interiors and $`\sum_{q\le x}\varphi(q)/q=x/\zeta(2)+O(\log(2x))`$ by divisor inversion.

## Recording heights and divisibility

2. Pass to subsequences freely. Use ordinary uniform residues $`x`$ at all levels, i.e. a Haar point of $`\widehat{\mathbb Z}=\prod_p\mathbb Z_p`$. Allow also $`x\in\mathcal A=\bigcup_{L\ge1} L^{-1}\widehat{\mathbb Z}`$, identifying these spaces in the usual rational enlargements at each prime. Give $`L^{-1}\widehat{\mathbb Z}`$ total mass $`L`$ by sampling $`x=u/L`$ with uniform $`u`$. These measures agree on restrictions since multiplication by an integer $`k`$ has image of index $`k`$ and takes Haar to normalized Haar there. Rational translation preserves measure. Only valuations $`y=\nu(x)=(\nu_p(x))_p`$ will be used except for translations. Infinite entries have measure zero. Their measure $`\lambda`$ is the image of this measure. On $`y\ge0`$, independently,

```math
\Pr(y_p\ge a)=p^{-a}\quad(a\ge0).
```

On $`y\ge-\nu(L)`$ use $`L`$ times this law shifted down by $`\nu(L)`$. Write $`y k=y+\nu(k)`$, $`y/k=y-\nu(k)`$. Multiplication takes a set of mass $`m`$ to one of mass $`m/k`$.

3. For fixed $`j`$, $`L=j!`$, record $`v\in R_j`$ as

```math
(s,y)=(v/(dN),\nu(v/d)),\qquad \text{weight }1/N.
```

Since $`q=Lv/d`$ is a distinct positive integer $`\le LjN`$, all these measures have subsequential limits with density $`\le1`$ against $`ds\,d\lambda(y)`$ there. This follows by counting in fixed residue cylinders and real intervals, then approximating. The high-exponent tail in each fixed coordinate is bounded by counting multiples. One may first use the compactification with an infinite value at each coordinate. Take a simultaneous subsequence for all $`j`$. The restrictions agree since a smaller box is a continuity set given by a real cutoff and finitely many lower bounds on valuations. Call the resulting density $`f`$. Define $`h_0(y)`$ as the essential highest $`s`$ with $`f(s,y)>0`$, zero if none, and take the increasing envelope

```math
h(y)=\sup_{k\ge1} h_0(y/k).
```

All versions are used up to null sets. Finite rational changes preserve null sets. In particular $`h(yk)\ge h(y)`$.

4. For almost every independent $`y,z`$ with both heights positive,

```math
h(y)+h(z)\le D(y,z):=\prod_p p^{\min(y_p,z_p)}.
\tag{5}
```

The product terminates almost surely by $`\sum_p p^{-2}<\infty`$ on each box. Here are the details. First count on one fixed box. In integer coordinates $`q,r\le CN`$, $`C=Lj`$, a positive fraction of pairs with $`q,r\ge\delta N`$ and

```math
q+r>N(q,r)+\delta N
```

would contradict (1). For each such pair put $`e=(q,r)\le 2C`$. In the rescaled time $`(d/L)t\bmod1`$ the centers with $`ar-bq=e`$ overlap for length at least $`c_{\delta,C}/N^2`$, by subtracting the separation $`e/(qr)`$ from the sum of the radii and capping at twice the smaller radius. Both reduced denominators are at least $`\delta N/(2C)`$, since $`(a,q),(b,r)\le e`$. At any time only boundedly many such centers are active by their spacing $`1/(C^2N^2)`$ in an interval of length $`2/(\delta N^2)`$, and each has bounded multiplicity. So the projected double-hit set has positive measure. Whenever the piece is nonempty the time multiplier $`d/L`$ may be nonintegral. To handle this exactly, sample the original time modulo $`L`$, which preserves every original periodic event, and project by $`d/L`$. Distinct centers downstairs have distinct preimages at the time tested. This proves the pair exclusion.

5. The large-prime common-divisor tail for $`q,r`$ is at most $`C^2\sum_{p>P}p^{-2}`$ in mass, with the high powers of fixed primes handled the same way. Thus the pair exclusion passes to the product limit at every strict violation, first away from the axes. Use rational $`\delta\downarrow0`$ and exhaust the boxes. Taking essential suprema in both real variables gives (5) for $`h_0`$. Apply it simultaneously to $`y/k,z/l`$ for all positive $`k,l`$. Their common divisor is no larger, giving (5) for $`h`$.

## The real packing bound

6. For Haar-almost every $`x\in\widehat{\mathbb Z}`$, draw on the real line an open interval at each rational $`a`$ of radius $`h(\nu(x+a))`$, omitting zeros. Their interiors are disjoint. To justify use on a dependent pair, fix distinct rationals $`a,b`$. After clearing denominators by $`L`$, the common divisor of $`L(x+a),L(x+b)`$ divides the nonzero integer $`L(a-b)`$. On any alleged violation choose positive rational lower bounds on the two radii summing to more than $`|a-b|`$. At almost every such sample, each bound holds with conditional probability tending to one on cylinders fixing successively more valuation coordinates of its own point, by martingale convergence. This holds for both points since each marginal is absolutely continuous on the box. Now sample the two points independently on their respective cylinders. Once all primes dividing $`L(a-b)`$ are included, the product of the fixed common powers divides $`L(a-b)`$. The probability of any further common prime tends to zero. This contradicts (5). Countably many pairs suffice.

7. Write each rational position as $`a_0+j`$ with $`a_0\in\mathbb Q\cap[0,1)`$ and $`j\in\mathbb Z`$. The expected total length inside $`[0,1]`$ is

```math
2\int h\,d\lambda\le 1.
\tag{6}
```

Indeed integer translations preserve the law, integration over the cell and summation over $`j`$ recover the full interval length, and $`a_0+\widehat{\mathbb Z}`$ partition $`\mathcal A`$. The same identity holds on any unit cell. In particular positive infinite radii occur on a null set. Truncation proves the formulas without any prior integrability.

## The loss from merging

8. Return to the integer coordinates of §4, with $`H(u)=Lh(u/L)`$ on integral valuations $`u`$ (notation of §2). Thus

```math
\int_{u\ge0} H(u)\,d\lambda(u)=\int_{y\ge-\nu(L)}h(y)\,d\lambda(y).
```

Put $`\beta(u)=\prod_{p:u_p>0}(1-1/p)`$. At a primitive denominator $`b`$, the widest active interval is supplied by the smallest $`k`$ with $`kb`$ present. In projected time there are $`\varphi(b)`$ primitive centers there. Consequently

```math
\limsup_N |B(R_j)|\le 2\int_{u\ge0}\beta(u) I_H(u)\,d\lambda(u),\qquad
I_H(u)=\int_0^\infty \max_{k\ge1}\frac{1_{\{ka<H(uk)\}}}{k}\,da.
\tag{7}
```

An empty maximum means zero. Indeed use $`a=b/N`$, and the original union is exactly the projected union by the period argument in §4. The finite upper sum before taking limits is $`2/N`$ times the sum over $`b\le CN`$ of $`\varphi(b)/b`$ times the maximum of $`1/k`$ over those $`kb`$ present. To justify the envelope, fix a finite number of $`k`$'s and extract the joint indicators for their presence, $`a,u=\nu(b)`$. The unmarked limit is Lebesgue times the integral valuation law, and the marginal on presence of $`kb`$, after mapping to $`(ka,uk)`$, is dominated by the limiting list measure in integer coordinates. Thus the corresponding mark vanishes outside $`ka\le H(uk)`$, with equality a null graph. The discarded maximum for $`k>K`$ is $`\le1/K`$ per denominator. Truncating the primes of $`\beta`$ gives error bounded by $`2C\sum_{p>P}1/p^2`$. This proves (7) with no regularity assumption on $`h`$.

9. Let $`Z=\zeta(2)`$. The law $`dP_*(u)=Z\beta(u)d\lambda(u)`$ on integral valuations is a probability. If $`u`$ has this law and independently $`k`$ has probabilities $`1/(Zk^2)`$, then $`uk`$ has ordinary integral valuation law. This follows prime by prime, or by summing $`\sum_{k\mid b}\varphi(b/k)=b`$ over integer $`b`$. In detail the local geometric generating functions for the two summands are
$`(1-p^{-1})(1-z/p^2)/((1-z/p)(1-p^{-2}))`$ and $`(1-p^{-2})/(1-z/p^2)`$.

10. Fix $`u`$ and write $`h_k=H(uk)`$. These heights increase under divisibility. For $`s>0`$ let $`r(s)`$ be the least $`k`$ with $`h_k>s`$, infinite if none. Then

```math
I_H(u)\le \int_0^\infty \frac{ds}{r(s)^2}
  \le \int_0^\infty \sum_{k:h_k>s}\frac{ds}{Z k^2}
  =:J_H(u).
\tag{8}
```

For the first inequality assign $`a`$ to the least eligible $`k`$, and put $`s=ka`$. At $`s`$ every smaller $`i`$ has $`h_i\le ia<s`$, so $`k=r(s)`$. The contribution is $`ds/k^2`$. Conversely this contribution is lost if some $`i<r(s)`$ has $`h_i>is/r(s)`$. The second inequality counts all multiples of $`r(s)`$. By §9, $`\int J_H\,dP_*=\int H\,d\lambda`$. Combining (6)–(8) gives (3), using (2). This proves the sharp bound without any equality analysis.

## Rigidity of the optimum

11. We record a uniform loss in (8), to keep equality information even as the integer scale $`L`$ increases. Fix a prime $`p`$. Then

```math
\sum_k\frac{\min(h_k,(h_{pk}-h_k))}{Zk^2}
\ \le\ (3+5p^2)(J_H-I_H).
\tag{9}
```

To see this, integrate the weights for $`h_k\le s<\min(2h_k,h_{pk})`$, ignoring endpoints. Put $`r=r(s), r_0=r(s/2)`$. If $`r\nmid pk`$, charge to the second loss of (8) at $`s`$, using index $`pk`$ and factor $`p^2`$. If $`r_0\nmid k`$, charge there at $`s/2`$, costing factor two after integration. Otherwise $`r_0<r`$, since $`r\nmid k`$. The remaining sum of weights is at most $`p^2/r^2`$. For $`r_0\le r/2`$ the full $`1/r^2`$ was lost at the first inequality by the earlier index $`r_0`$. For $`r/2<r_0<r`$, $`r_0\nmid r`$, and the second inequality lost at least $`1/(Zr^2)`$ at $`s/2`$. The second loss at $`s`$ is used with factor $`p^2`$, the second at $`s/2`$ with factor $`2+2p^2Z`$ after integration, and the first at $`s`$ with factor $`p^2`$. Since $`Z<2`$, the displayed constant suffices. All comparisons hold almost everywhere by integrability after averaging.

12. Now suppose $`|B(R)|\to1/Z`$. As $`j\to\infty`$, (2), (6)–(8) force $`\int h=1/2`$ and $`\int(J_H-I_H)\,dP_*\to0`$. Averaging (9) using §9 and undoing the scaling gives

```math
\int_{y\ge-\nu(L)}\min(h(y),h(yp)-h(y))\,d\lambda(y)\longrightarrow0.
```

The integrand is nonnegative and independent of $`L`$. Hence $`h(yp)=h(y)`$ wherever $`h(y)>0`$, almost surely, simultaneously for all $`p`$. Its positive value is constant almost everywhere. Indeed for each cutoff $`c>0`$, the event that some positive integer multiple has height $`>c`$ is invariant under multiplication or division by any integer. On integral valuations it is a tail event of independent coordinates, hence null or full. The same verdict holds on each rational enlargement by multiplication. On the positive support it is just $`h>c`$. Take countably many cutoffs. Write the constant as $`D/2>0`$.

13. Equality in (6) gives a tiling up to null length for almost every $`x`$, simultaneously on all unit cells. Equal lengths $`D`$ imply that the occupied rational positions form an entire arithmetic progression $`a_x+D\mathbb Z`$. In particular $`D`$ is rational. Let $`A\subset\mathcal A`$ be the positive support, read through valuations. The progressions imply $`1_A(z+D)=1_A(z)`$ for almost every $`z`$, by using all shifts $`a_0`$ of §7. Thus $`A`$ is a union of cosets of $`D\widehat{\mathbb Z}`$ modulo null sets. Indeed on each coset the integer translation after division by $`D`$ is ergodic, as follows by averaging on each finite quotient. Each coset has mass $`1/D`$, and $`\lambda(A)=1/D`$, so there is just one. Since multiplying by 2 preserves membership on $`A`$, that coset is zero.

14. Write $`D=e/f_0`$ reduced. Along our subsequence $`b_N=d_ND`$ is eventually integral. If not, there are a prime $`p\mid f_0`$ and an integer $`a`$ such that, on a further subsequence, $`\nu_p(d_N)=a<b=\nu_p(f_0)`$. Every recorded speed has $`\nu_p(v/d_N)\ge-a`$. The complementary cylinder $`y_p<-a`$ therefore carries no limiting list mass in any fixed box. On it $`h_0=0`$ almost everywhere. For each integer $`k\ge1`$, $`(y/k)_p\le y_p`$, so by nonsingularity of these maps and countability the envelope $`h`$ vanishes there too. Yet by §§12–13 it must equal $`D/2`$ almost everywhere on $`D\widehat{\mathbb Z}`$. The part of this coset with $`y_p=-b`$ has measure $`(1-1/p)/D>0`$ and lies entirely in the forbidden cylinder. This contradiction establishes integrality.

For each fixed $`j`$, all but $`o(N)`$ members of $`R_j`$ lie in $`b_N[1,\lfloor N/2\rfloor]`$ by the support, (5)–(13) and the null boundary in $`s`$. Discarding the exceptions costs $`o(1)`$ in union. Thus by (2) the intersection of $`R`$ with that half-grid has union tending to $`1/Z`$. Every missing index $`q`$ of the half-grid loses at least $`\varphi(q)/(Nq)`$ in union. At its primitive centers any other supplying label is at least $`2q`$, and different centers of the full grid do not overlap. A linear number of omissions costs a fixed amount, since $`\sum_{q\le N}q/\varphi(q)=O(N)`$ by expanding $`\prod_{p\mid q}(1+1/(p-1))`$ and averaging. This proves (4). A subsequence contradicting (4) with any fixed positive missing proportion would have admitted this same extraction, which concludes the proof.
