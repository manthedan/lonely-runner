# Lifting the pairs

[Main results and proof index](README.md)

We finish the proof of Theorem C. Use [the subdivision (20)](erasure.md#3-a-finite-subdivision) and write

```math
Z(t)=\sum_l e^{m(T_l)}Y_{D_l}(t)F_{T_l}(t).
```

Thus $`Z\le e^2 A^2`$. We will show

```math
\limsup_N\big(\mathbb E Z-\mathbb E Y_{\mathcal R}\big)\ll_K\delta, \tag{21}
```

with a constant independent of the number of classes. Apply this starting with a subsequence realizing the limsup of $`\mathcal I(\mathcal R,S)-\mathbb E Y_{\mathcal R}`$. Then (20) and $`\delta\downarrow0`$ give the first inequality in (7). The unconditioned mean there is [(16)](erasure.md#1-unconditioned-means-and-changes-of-marks).

## 1. Prime divisors of the determinant

For a winning pair at time $`t`$, define

```math
g=\gcd(v,w),\qquad R=\frac{\max(v,w)}{gN},
  \qquad d=\frac{|v n_w-w n_v|}g.
```

Use actual integer numerators with respect to a lift of $`t`$. Changing that lift does not change $`d`$. Distinct centers and the hit conditions give $`1\le d\le2KR`$. For each fixed value of $`d`$ the measure of times for this pair is at most $`4K/(N^2R)`$. Indeed, with either sign, there are at most $`g`$ choices of the two centers modulo one, and the overlap has length at most $`2K/(N\max(v,w))`$. In particular the measure with $`p\mid d`$ is $`O_K(1/(pN^2))`$ by counting multiples.

Fix $`L\ge2`$ and truncate $`Z`$ to $`A\le L`$. For each prime $`p`$ let $`Z^{(p)}`$ denote the same truncated sum with the additional requirement $`p\mid d`$ inside each pair count. For any fixed finite prime set $`\mathcal Q`$ with $`H=\sum_{p\in\mathcal Q}1/p>0`$ we have

```math
\left|\mathbb E[Z\mathbf1_{A\le L}]
  -\frac1H\sum_{p\in\mathcal Q}\mathbb E Z^{(p)}\right|
  \ll_K H^{-1/2}+o_{\mathcal Q}(1). \tag{22}
```

Indeed on a long consecutive interval of integers $`d`$, the mean square of $`\sum_{p\in\mathcal Q}(\mathbf1_{p\mid d}-1/p)`$ is at most $`H+o(1)`$ by periodicity and the Chinese remainder theorem, with $`\mathcal Q`$ fixed. Apply Cauchy–Schwarz on $`1\le d\le2KR`$ and the measure bound per $`d`$. All weights outside the pair sum are at most $`e^2`$. The pairs with bounded $`R`$ are negligible by (6), first keeping the bound fixed and then letting it increase.

## 2. From a divisible determinant to two narrow hits

For a fixed $`p`$ and each $`l`$, choose a minimizing threshold $`h=h_{l,p}`$ in (20) and put

```math
T_{l,p}=(T_l)_{\ge h},\qquad
D'_{l,p}=\{(v,w)\in D_l:\rho_p(v,w)\le h\}.
```

For an empty class use $`h=0`$. Dropping the other pairs in $`Z^{(p)}`$ costs at most $`O_K(\sum_l r_{D_l}c_{l,p}/p)`$ by §1. For an upper bound replace $`F_{T_l}`$ by $`F_{T_{l,p}}`$, keeping the original exponential.

At time $`t`$ let $`B_{r,q}(t)`$ count distinct centers hit with radii $`K/(qNv)`$ from all $`v\in V`$ divisible by $`p^r`$, so $`B_{0,q}=A_q`$. At fixed $`q`$ these counts are nonincreasing in $`r`$. Also

```math
B_{r,p}(t)\le B_{r,1}(pt).
```

Multiplication by $`p`$ maps each narrow hit to the corresponding hit at $`pt`$. The centers in its domain lie within $`K/(pN)`$ of $`t`$ so the map is injective there for $`N>2K`$.

We claim the following inequality for each retained pair, writing $`r=\rho_p(v,w)`$ and $`T=T_{l,p}`$.

```math
\begin{aligned}
  &\mathbb E_t[Y_{vw,1}(t)\mathbf1_{p\mid d}\mathbf1_{A(t)\le L}F_T(t)]\\
  &\qquad\le p\,\mathbb E_t[Y_{vw,p}(t)\mathbf1_{B_{r,p}(t)\le L}F_T(pt)]
    + O_K(1/(p^2N^2)).
\end{aligned} \tag{23}
```

Here $`p^r`$ divides every label of $`T`$.

**Case $`r=0`$.** Given a target time $`u`$, use the $`p`$ preimages $`(u+j)/p`$, $`0\le j<p`$. The congruences

```math
n_v+jv=n_w+jw=0\bmod p
```

have exactly one solution when $`p\mid d`$, since $`p\nmid g`$, and no solution otherwise. At the chosen preimage divide the two numerators by $`p`$ after adding $`jv,jw`$. They give the required narrow hits. A winning center lifts to a winning center, since any smaller label giving the lifted center also gives its image. Distinct target centers give distinct lifted ones. The target cap implies the source cap by injectivity as above. Integrating over all preimages gives the factor $`p`$ in (23).

**Case $`r\ge1`$.** At the target relax the marks as in [the previous chapter](erasure.md#1-unconditioned-means-and-changes-of-marks) and enlarge the cap to $`B_{r,1}\le L`$. These changes only increase the integrand. Average over the $`p^r`$ translations by $`a/p^r`$. The miss event, the enlarged cap, the relaxed pair test and the determinant are invariant. The numerators shift by $`av/p^r,aw/p^r`$. The coefficients are primitive modulo $`p`$, and the consistency condition for simultaneous divisibility by $`p`$ is $`p\mid d`$, since $`g/p^r`$ is a unit modulo $`p`$. Exactly a fraction $`1/p`$ of the shifts make both numerators divisible by $`p`$ under that condition. Thus in the integral we can replace $`\mathbf1_{p\mid d}`$ by $`p\mathbf1_{p\mid n_v,\,p\mid n_w}`$.

Now set the target time equal to $`pt`$, using invariance of uniform measure. Both numerators at $`pt`$ being divisible by $`p`$ gives narrow hits at $`t`$ on division by $`p`$, using real lifts throughout. This divisibility is independent of the target lift since $`p`$ divides both speeds. The relaxed tests are unchanged by division by $`p`$ because the remaining divisors are prime to $`p`$. The cap at the target implies $`B_{r,p}(t)\le L`$. Restore the true winning marks on the right of (23) using (18) with $`q=p`$ and the factor $`p`$ already present. This proves (23).

## 3. One cap for many valuations

After applying (23) the surviving narrow pairs at a given source time $`t`$ all satisfy

```math
B_{\rho_p(v,w),p}(t)\le L.
```

There are at most $`L^2`$ such pairs with $`Y_{vw,p}(t)=1`$ across all classes. If any survive, take the least occurring valuation $`r`$. Both centers of every surviving pair occur among the $`B_{r,p}(t)`$ centers. Each center has only one true winner, and the classes are disjoint.

Take $`p\in\mathcal P_j`$ and $`P=2^j`$. For $`M\ge2`$ the part of the lifted sum with $`A_P>M`$ therefore costs at most

```math
e^2 p L^2\Pr(A_P>M)\ll_K\frac{L^2}{p M^2},
```

by (17) and $`P\le p<2P`$. On $`A_P\le M`$ drop the caps and restore the whole pair families by positivity. In total,

```math
\begin{aligned}
  \mathbb E Z^{(p)}
  &\le p\,\mathbb E\left[\mathbf1_{A_P\le M}\sum_l
    e^{m(T_l)}Y_{D_l,p}(t)F_{T_{l,p}}(pt)\right]\\
  &\quad+ O_K\left(\frac1p\sum_l r_{D_l} c_{l,p}
    +\frac1{p^2}+\frac{L^2}{p M^2}\right).
\end{aligned} \tag{24}
```

Replace the last indicator $`F_{T_{l,p}}(pt)`$ inside the expectation by $`\alpha_{l,p}=\exp(-m(T_{l,p}))`$ plus the centered difference. For the constant part drop the cap. Since $`0\le m(T_l)-m(T_{l,p})\le 2c_{l,p}`$, (16) gives the upper bound

```math
\frac1p\mathbb E Y_{\mathcal R}
  +O_K\left(\frac1p\sum_l r_{D_l} c_{l,p}\right)+o_p(1). \tag{25}
```

Here and below terms tending to zero with $`N`$ can depend on the fixed subdivision and fixed primes.

## 4. Summing the differences over a block

Fix $`l`$. At $`t`$ there are at most $`A_P(t)(A_P(t)-1)`$ possible ordered pairs with a narrow winning hit for some $`p`$ in the block. For a possible pair the centers are fixed, and the primes giving the hit form an interval in $`\mathcal P_j`$. Indeed both original signed errors are multiplied by $`p`$ and tested against fixed intervals. Consequently the block sum of the differences in (24) for this one class, before taking expectation, is bounded on the good set of [(14)–(15)](clocks.md) by

```math
2P e^2 A_P(t)(A_P(t)-1)
  \left(P^{1-\eta/4}+|\mathcal P_j|(2\delta_{j,N}+2/P)\right).
```

We used the clock estimate with $`S_p=T_{l,p}`$ and summation by parts. In detail, a sum over an interval with positive increasing weights $`p`$ is a nonnegative combination of sums over terminal subintervals, with total coefficient at most $`2P`$. Only the upper deviation is needed.

On the exceptional set the bound $`2e^2P^2 M^2`$ suffices because of the cap. Thus by (17) the sum of expected differences for one class over the block is at most

```math
O_K\left(
  P^{-\eta/4}
  + \left(\delta_{j,N}+1/P\right)\sum_{p\in\mathcal P_j}1/p
  + M^2 P^2(P+1)^2 e^{-P^{\eta/2}/2}
\right)+o_j(1). \tag{26}
```

## 5. Order of limits

Take $`\mathcal Q=\bigcup_{j_0\le j\le J}\mathcal P_j`$ in (22), starting beyond the prime threshold in (20). First take $`N`$ to infinity at fixed $`J`$, then $`J`$ to infinity. By (5) the sum $`H`$ tends to infinity. For fixed subdivision and $`M`$, the sum of (26) over the finitely many classes and all blocks divided by $`H`$ has nonpositive upper limit. Indeed the first and last bounds are summable in $`j`$, and the coefficient of the middle prime sum tends to zero in the specified order of limits.

Summing (24) and (25), the total of the terms with $`c_{l,p}`$ divided by $`H`$ is $`O_K(\delta)`$ in limsup by (20), and $`\sum_p p^{-2}<\infty`$. We obtain

```math
\limsup_N\big(\mathbb E[Z\mathbf1_{A\le L}]-\mathbb E Y_{\mathcal R}\big)
  \ll_K\delta+L^2/M^2.
```

Finally take $`M\to\infty`$ and then $`L\to\infty`$, using (17) at the target. This proves (21).
