# One extra speed, from the largest denominator to the compact boundary

<!-- Sprint 10 (29 December 2026) source file round1/grid/REPORT.md, copied on import. Links to files outside this package were reduced to their text and replay commands removed. Where it disagrees with blueprint.md, the blueprint is the packaged statement. -->

29 December 2026 · Independent review of [methods §2](methods.md) · base c87e930c7bb86c22f7d27bd0bf7ac010cb61493d

**Pass.** I find no fatal objection. The fifth-power bound, the signed mesh including its axes, both endpoint limits, the gcd cutoff and the estimate at omitted denominators work. Steps 1–8 audit that proof. Steps 9–16 give a separate proof and a stronger law **at each exact gcd**, including the missing compact-range criterion and the full interval of attainable limits in Steps 16a–c. Steps 17–21 apply it after merging centers and give adversarial examples. The extensions are research drafts. No starting witness, inductive case, GRH, Lean result or unverified gln assertion is used.

## Audit of the proposed asymptotic

1. Let $`N\to\infty,\ \vartheta=m/N\to\theta\in(0,1)`$, with $`N,m,g,r`$ positive integers, $`t`$ uniform on the circle, $`U=\{y:\min_{1\le i\le m}\|iy\|>1/N\}`$, $`p=|U|`$. Put $`r/g=A/B`$ reduced, $`T=A/N,\ S=T+B,\ P=(N/2)\Pr(gt\in U,\ \|rt\|<1/N)`$. The audited conclusion for $`S\to\infty`$ is

```math
P=p\Pr_{j\bmod A}((j,A)\le S)+o(1).
```

   On the hit write $`t=(n+u/N)/r`$, $`n\bmod r`$ uniform, $`u`$ independent uniform on $`[-1,1]`$. Then $`gt=(j+Bu/N)/A\bmod1`$, $`j=Bn\bmod A`$ uniform since $`A\mid r`$. This works for $`B>N`$ with repeated wraps. All overlap assertions concern length. At finite $`N`$, equality may still give isolated safe points.

2. For each ordered coprime pair $`q,v\le m<q+v`$, take $`a/q<b/v`$ in $`[0,1]`$ with $`bq-av=1`$. Existence and uniqueness follow from inversion modulo $`q`$ with $`a=0`$ for $`q=1`$. Interior fractions require positive integer coefficients in this basis, hence denominator at least $`q+v`$. These are all gaps since for each left endpoint the admissible $`v`$ is the unique inverse residue in $`(m-q,m]`$. Smaller positive denominators use coefficients of opposite signs or one zero, hence absolute errors at least the smaller endpoint error inside the gap. The surviving interval is $`(a/q+1/(Nq),b/v-1/(Nv))`$ when $`q+v<N`$. At equality its strict length is zero. Write $`Q=q/N,R=v/N,\ \mathcal D_\theta=\{0<Q,R\le\theta,\ \theta<Q+R<1\}`$. Then

```math
p\longrightarrow p_\theta=\zeta(2)^{-1}\int_{\mathcal D_\theta}\frac{1-Q-R}{QR}\,dQ\,dR>0.
```

   Indeed on $`Q,R\ge\eta`$ this is primitive Riemann summation by Möbius inversion with tails $`\ll\sum_{e>L}e^{-2}`$. For $`q<\eta N`$ there are at most $`q`$ intervals of length $`O_\theta(1/(Nq))`$, similarly for $`v`$. For $`\theta=1/2`$, take $`m=\lfloor N/2\rfloor`$ to evaluate the same limit. Then $`p_\theta=1-1/\zeta(2)`$, since the bad arcs at distinct reduced centers are disjoint for $`2m\le N`$ and $`\sum_{q\le m}\varphi(q)/q=m/\zeta(2)+O(\log(2m))`$ by inversion.

3. **Fourier input, pass.** With $`e(t)=\exp(2\pi it)`$, write $`K(c,h;q)=\sum_{z\bmod q}^{*} e((cz+h\bar z)/q)`$. For a quadruple $`(a+s,a+t,a,a+s+t)`$ of units of equal pair sums and equal inverse sums, clearing denominators gives $`st(2a+s+t)=0\bmod q`$. There are at most $`2(s,q)(t,q)`$ choices of $`a`$, so the fourth moment over $`c,h\bmod q`$ is at most $`2q^4\tau(q)^2`$ by orthogonality and $`\sum_{s\bmod q}(s,q)\le q\tau(q)`$. Unit scaling preserves $`K`$ on at least $`\varphi(q)/(h,q)`$ coefficient pairs, by projection to the second coefficient. Multiply once by $`|K|\le\varphi(q)`$ to obtain $`|K|^5\le2q^4\tau(q)^2(h,q)`$. This reconstructs the [modular inverse input, lines 59–121](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/MaassForms/Automorphic/SpectralGap/Kloosterman.lean#L59-L121). Completion on any interval of length $`\le q`$ costs $`O(\log(2q))`$ times the maximum over $`c`$ by the geometric-series bound $`O(q/(1+|c|))`$ for centered frequencies. Modulus one is trivial.

4. **Both Fourier estimates, pass.** Fix $`q\le v`$. Admissible $`v`$'s form an interval of at most $`q`$ integers before the unit test. Remove $`e(-ha/q)`$ with $`a=-\bar v\bmod q`$. The residual oscillatory integral runs from $`1/(Nq)`$ to $`(N-q)/(Nqv)`$, so its supremum and variation are $`O_\theta(1/(Nq))`$ by monotonicity of the endpoint. Reflect for $`v<q`$. Alternatively integrate the exponential explicitly and fix each endpoint's own denominator, giving $`O(1/|h|)`$ per endpoint before cancellation. Step 3 and partial summation give

```math
|\widehat{1_U}(h)|\ll_\theta N^{-1/5+o(1)}\min(1,N^2/|h|),\qquad 1\le |h|\le N^8.
```

   Indeed $`\sum_{q\le N}q^{-1/5}(q,h)^{1/5}\ll N^{4/5}\tau(|h|)`$ by summing over common divisors. Throughout, $`\tau(n),n/\varphi(n)=n^{o(1)}`$ follow by bounding each local factor by $`p^{\epsilon a}`$ at sufficiently large primes $`p^a\Vert n`$, with fixed constants at smaller primes.

5. **Height split, pass.** For $`A\ge N^3`$ the translated mesh costs $`O(N^2/A)`$ by Step 2. Otherwise the surviving frequencies $`\ell A`$ acquire multiplier bounded by $`\min(1,N/(B|\ell|))`$. With $`S\ge N^{9/10}`$ the two minima together are $`\le 2N^{1/10}/|\ell|`$, giving $`o(1)`$ through $`|\ell|\le N^5`$. The tail is $`O(N^{-2}/(AB))`$ by $`O(N^2/|h|)`$ from endpoints. These integrals can use Fourier pairing in $`L^2`$ before absolute summation. In both ranges $`\Pr((A,j)>S)\le\tau(A)/S=o(1)`$, using $`S\ge A/N`$ at unbounded height. The equality cutoffs belong to the large cases. Even if $`N\ge3`$ stays bounded, Step 1 for growing $`S`$ follows by the same translated mesh bound or the $`O(N/B)`$ density error from periodizing $`Bu/N\bmod1`$.

6. **Small $`S<N^{9/10}`$, pass.** In a gap set $`x=Ab-jv,\ y=jq-Aa`$, so $`A=qx+vy,\ j=ax+by,\ d=(x,y)=(A,j)`$. Use every integer lift, including $`j=A`$. Put $`c=T/S,\ z=x/S,\ w=y/S,\ s=Bu/S`$. The probability $`W`$ is the fraction of $`[c-1,1-c]`$ in $`((c-w)/Q,(z-c)/R)`$, of uncut length $`c(1-Q-R)/(QR)`$ on $`zQ+wR=c`$. On the trim $`Q,R\ge\eta`$, $`W=O_\eta(c)`$ by this formula for $`c\le1/2`$, and trivially otherwise. It has variation $`O_\eta(c)`$ on the line since clipping leaves boundedly many rational pieces of bounded degree and hence boundedly many monotone pieces. Its support has $`|z|,|w|\ll_\eta1`$.
   For $`H=S/d,\ (i,l)=(x,y)/d`$ primitive, the solutions of $`iq+lv=A/d=D`$ have step $`(l,-i)`$. For each squarefree $`e\mid D`$, exactly one parameter class modulo $`e`$ makes both coordinates zero modulo $`e`$, by Bézout, also on the axes. Inclusion-exclusion thus gives density $`\varphi(D)/D`$ and error $`O_\eta(c\tau(D))`$ per line. The sum of errors divided by $`A`$ is $`O_\eta(c S^2\tau(A)/A)=o(1)`$. Spacing in $`Q,R`$ is $`H|(z,w)|/N`$, and $`D=NcH`$. Thus the term for $`d`$ has weight $`\varphi(D)/A`$ multiplying the primitive mesh $`H^{-2}\sum F(i/H,l/H)`$, with $`F=\int W\,d\ell/(c|(z,w)|)`$ over the line inside $`\mathcal D_\vartheta\cap\{Q,R\ge\eta\}`$, using arclength $`d\ell`$.

7. **Strongest objection, resolved.** At $`c\to0`$, convergence of $`W/c`$ need not hold on the boundary $`|z|=R`$. At $`c\to1`$, equality $`z=1`$ or $`w=1`$ needs exclusion too. Off those equalities the limits are $`(1-Q-R)1_{\{|z|<R\}}/(2QR)`$ and $`1_{\{z>1,w>1\}}`$, respectively. Parameterize by eliminating the variable with larger absolute coefficient. Off the origin and a null set of coefficient pairs, a limiting line meets each exceptional boundary or polygon edge in at most one point or misses it. Hence convergence holds along moving mesh representatives after integration. The majorant $`O_\eta(1/\max(|z|,|w|))`$ on bounded support costs $`O_\eta(\rho)`$ near zero both in the integral and on each nonzero mesh by square shells. Dominated convergence away from zero and Möbius inversion with tails $`O_\eta(\sum_{e>L}e^{-2})`$ apply. At fixed $`Q,R,s`$, eliminate $`w=(c-zQ)/R`$ with factor $`1/R`$. The length of $`c<z-sR<c(1-R)/Q`$ times the combined factor $`1/(cR)`$ gives exactly the Step 2 integrand. Thus the primitive mesh tends to the trimmed $`p_\theta`$ for $`H\to\infty`$, is uniformly bounded and vanishes for small enough $`H`$. Step 15 below removes every fixed intermediate band.

8. **Untrimmed sampling, pass.** At $`q<\eta N`$, the left endpoint requires $`T<j q-Aa+qBu/N\le C_\theta T`$. Nonzero $`j q-Aa`$ count $`O_\theta((T+qB/N)/(q,A))`$ possible multiples, each with at most $`(q,A)`$ residues $`a\bmod q`$, one $`j`$ apiece and probability $`O_\theta(\min(1,A/(qB)))`$. Including $`1/A`$, this costs $`O_\theta(1/N)`$ per $`q`$. At zero, $`q\mid A,\ d=A/q<B`$ and the conditional probability is $`O_\theta(d/B)`$. For bounded $`B`$ this is impossible eventually since $`d>T/\eta`$. For growing $`B`$, discard $`d<\delta B`$ at cost $`O_\theta(\delta)`$ under the gcd law and use Step 15 on the rest. Reflect and let $`\eta\downarrow0`$. This completes the original argument once the elementary window lemma is supplied.

## Independent route and compact criterion

9. **Single primitive denominator.** For any integer $`D\ge1`$, any real $`\beta>0`$, put $`\lambda=D/N,\ H=\lambda+\beta`$. Let $`j`$ be uniform on units modulo $`D`$ (zero for $`D=1`$), $`x`$ independent uniform on $`[-\beta,\beta]`$, and $`P^*=\Pr((j+x/N)/D\in U)`$. Define

```math
\Lambda_Y(t)=\{(i/Y,Y(it-\ell)): i,\ell\in\mathbb Z\},\qquad
M_{\lambda,x}(h)=\{(\lambda(k-eh),x(k-eh)-e/\lambda): e,k\in\mathbb Z\}.
```

   Write $`\Psi_\vartheta(\lambda,\beta)`$ for the chance $`M_{\lambda,x}(h)`$ avoids $`[-\vartheta,\vartheta]\times[-1,1]`$ off the origin, with **continuous** uniform $`h\bmod1`$, independent of $`x`$. Then, uniformly along all such sequences,

```math
P^*=\Psi_\vartheta(\lambda,\beta)+o(1),\qquad
H\to\infty\ \Longrightarrow\ P^*,\Psi_\vartheta(\lambda,\beta)\to p_\theta.
```

   In fact the same approximation holds for every continuous compactly supported lattice test $`F`$, with the normalized invariant lattice mean $`\mu F`$ replacing $`p_\theta`$. This per-denominator conclusion precedes any gcd averaging.

10. **Exact coordinates.** Initially set $`y=\bar j\bmod D,\ h=y/D`$. Take $`i=Dk-ey,\ \ell=(ij+e)/D`$, a bijection on integer pairs by the inverse congruence. Thus $`\Lambda_N((j+x/N)/D)=M_{\lambda,x}(h)`$. A vector with $`i=0`$ is vertically at least $`N`$ long unless zero. Consequently the rectangle test is exact. For continuous $`h`$, the second column $`(\lambda,x)`$ has length $`Y=\sqrt{\lambda^2+x^2}`$. Take the oriented basis $`(1/Y,Yt),(0,Y)`$ of $`\Lambda_Y(t)`$ and rotate $`(0,Y)`$ onto it. The first column of this rotated $`\Lambda_Y(t)`$ and that of $`M`$ at $`h=0`$ differ by a real multiple of the second since both determinants are one. Varying $`h`$ uniformly therefore gives a rotation of the uniform $`t`$ law. For $`H\to\infty`$, $`Y\to\infty`$ in probability.

11. **Elementary frame integration.** For a smooth function $`f`$ of compact support on determinant-one matrices with first entry $`Q>0`$, sum $`f`$ over all oriented determinant-one bases of a lattice to make a test $`F`$. These tests are uniformly dense among continuous compactly supported functions. Indeed every lattice has such a basis and sufficiently small neighborhoods project injectively, since only finitely many integer basis changes meet two compact matrix sets. Use a finite partition of unity on the support and smooth approximation in coordinates. For $`F_Y(t)=F(\Lambda_Y(t))`$,

```math
\widehat F_Y(h)=Y^{-2}\!\!\sum_{\substack{q>0,\ v\in\mathbb Z\\ (q,v)=1}}
e(-h\bar v/q)\int_{\mathbb R} f\!\begin{pmatrix}Q&R\\z&(1+Rz)/Q\end{pmatrix}
e(-hz/(Yq))\,\frac{dz}{Q},\qquad (Q,R)=(q/Y,v/Y).
```

   Indeed completions $`qb-va=1`$ have $`a=-\bar v\bmod q`$ and $`z=Y(qt+a)`$ runs over the line once, $`dt=dz/(Yq)`$. For $`h=0`$ primitive Riemann sums give the local measure $`\zeta(2)^{-1}dQ\,dR\,dz/Q`$, invariant under left and right determinant-one transformations because the ambient four-entry volume disintegrates as $`dQ\,dR\,dz\,d(\det)/Q`$ and both volume and determinant are preserved. This agrees in overlapping charts and has full support.
   It has total mass one. For uniform $`t`$ and $`Y\ge2`$, a nonzero vector of length below $`\epsilon<1`$ has probability at most $`2\epsilon^2`$ by summing $`1\le i\le\epsilon Y`$. A shortest vector has length at most three by the pigeonhole principle at $`\lceil Y\rceil`$. It is primitive, and reducing a basis partner along it bounds the partner's length by $`2+1/\epsilon`$ off the exceptional event. This proves tightness. Hence $`\Lambda_Y(t)`$ tends to this probability $`\mu`$, uniformly under rotations by compactness. A specified rectangle edge has zero probability of containing a nonzero vector by the chart density and countably many coefficients. By Step 2 the avoidance probability is $`p_\theta`$, including for moving $`\vartheta\to\theta`$. This proves the continuous-$`h`$ assertion at growing $`H`$.

12. **High $`H`$, primitive sampling.** In Step 11 at $`Y=N`$, $`q\asymp_f N,\ |v|\ll_f N`$. The integral and its variation in $`R`$ are $`O_f((1+|h|/N^2)^{-2})`$ by integrating twice by parts in $`z`$, also after differentiating in $`R`$. Hence the same trivial bound holds for $`\widehat F_N`$, improved by a factor $`N^{-1/5+o(1)}`$ for $`1\le |h|\le N^8`$ by Step 3, splitting the $`v`$ range into $`O_f(1)`$ intervals of length at most $`q`$ per $`q`$. The primitive average at frequency $`h\ne0`$ has multiplier bounded by

```math
\frac{\sum_{a\mid(D,h)}a}{\varphi(D)}\min(1,ND/(\beta|h|))
```

   by Möbius inversion and integrating in $`x`$. If $`D\ge N^3`$, the trivial Fourier bound sums over nonzero multiples of $`a`$ to $`O_f(N^2/a)`$, giving total error $`O_f(N^2\tau(D)/\varphi(D))=o(1)`$. If $`D<N^3,\ H\ge N^{9/10}`$, use $`O_f(N^{-4})`$ for the tail beyond $`N^8`$ with multiplier at most one. For the rest, sum $`1/|h|`$ on multiples of $`a`$. The error is at most

```math
N^{-1/5+o(1)}\frac{\tau(D)\log N}{\varphi(D)}\min(N^2,ND/\beta)
  \ll N^{-1/5+o(1)}N/H=o(1).
```

   Thus the primitive laws also tend to $`\mu`$ here, since the limit on compact tests has mass one.

13. **Small $`H`$, including arbitrarily small $`\lambda/H`$.** For $`H<N^{9/10}`$ replace the discrete $`h`$ by a continuous one for compact tests. Away from $`x=0`$ change coordinates to

```math
u=h+1/(\lambda x),\qquad M_{\lambda,x}(h)=
  \begin{pmatrix}1/x&\lambda\\0&x\end{pmatrix}
\begin{pmatrix}1&0\\-u&1\end{pmatrix}\mathbb Z^2.
```

   Fix $`0<\epsilon<1/2`$. Drop $`|x|<\epsilon\beta`$ at cost $`O_F(\epsilon)`$. Partition each remaining sign interval into equal pieces of length $`w\asymp_\epsilon\beta^2/H,\ w\le\epsilon^3\beta^2/H`$, by rounding the number upwards. On each piece freeze $`x`$ at an endpoint $`a`$ in the first matrix only. The ratio to the frozen matrix has diagonal $`a/x,x/a`$ and upper right $`\lambda(1/a-1/x)`$, with magnitude $`\le\lambda w/(\epsilon\beta)^2\le\epsilon`$, so the ratio is $`I+O(\epsilon)`$. Compact tests change uniformly by $`o_{\epsilon\to0}(1)`$, by continuity on a compact enlargement of their support.
   The shift $`1/(\lambda x)`$ runs through an interval of length $`L\ge w/(\lambda\beta^2)\gg_\epsilon1/(\lambda H)`$ with monotone density bounded by $`O_\epsilon(1/L)`$. Its periodization has variation $`O_\epsilon(1/L)`$, counting both endpoint jumps before periodizing. Convolving with the unit residues, of interval discrepancy $`O(\tau(D)/\varphi(D))`$ by inclusion-exclusion, gives a density for $`u\bmod1`$ within $`O_\epsilon(\lambda H\tau(D)/\varphi(D))=o(1)`$ of one uniformly, since $`D\le NH`$. This uses partial summation and works even for $`D=1`$. For continuous $`h`$, $`u\bmod1`$ is uniform already. Average, then send $`\epsilon\downarrow0`$. Together with Steps 10–12 this proves the growing-$`H`$ assertion and the compact-test statement of Step 9.

14. **Compact boundary.** When $`H`$ is bounded and $`D\to\infty`$, at each $`x`$ only integers $`|e|\le\lambda+\vartheta|x|`$ matter. The forbidden $`k-eh`$ lie in the intersection of $`[-\vartheta/\lambda,\vartheta/\lambda]`$ and $`\{w:|xw-e/\lambda|\le1\}`$. For $`e\ne0`$ this projects to at most $`|e|+1`$ intervals of $`h\bmod1`$, even if it wraps. For $`e=0`$ it blocks precisely when $`\lambda\le\vartheta,\ |x|\le1`$, independently of $`h`$. Thus unit discrepancy gives $`o(1)`$, retaining the **finite** equality convention. These interval unions integrated in $`x`$ define the score explicitly.
   If $`\lambda\to0,\ \beta\to b>0`$, the continuous law tends by Step 10 to a uniform mixture of $`\Lambda_y(t)`$ over $`0<y<b`$, with sign rotation immaterial. No edge atom occurs since $`y`$ is continuous and $`t`$ uniform. Thus Step 13 transfers the indicator as well, even at bounded $`D`$. The limiting score is

```math
b^{-1}\int_1^b \Pr_t(\|it\|>1/y,\ 1\le i\le\lfloor\theta y\rfloor)\,dy
```

   for $`b>1`$, and zero for $`b\le1`$, with an empty list always clear. If $`H\to0`$ the second column itself blocks. Subsequences exhaust all cases.

15. **Gcd law and the audited window input.** Step 1 disintegrates with $`d=(n,A), D=A/d,\ \beta=B/d,\ H=S/d`$ and probabilities $`\varphi(D)/A`$. For every fixed $`K>1`$, $`S\to\infty`$ gives $`\Pr(S/K\le d\le KS)=o(1)`$ by Wave 72E Step 5 (project file native/blueprints/wave72e.md at c87e930c). For completeness, lift to a uniform residue modulo a common multiple of $`A`$ and the integers in the finitely many dyadic bins. In $`[Y,2Y)`$, write $`L=\sum_{p\le Y^{1/4}}1/p\to\infty`$ over primes, by the divergent harmonic series and Euler product. All but $`O(Y/L)`$ integers have at least $`3L/4`$ distinct such factors, by Chebyshev counting multiples and pair multiples with errors $`O(1/Y)`$ per probability. Independent geometric valuations $`\Pr(\nu_p\ge j)=p^{-j}`$ model the finite divisibility events by CRT. Their sum over these primes has mean $`L+O(1)`$ and variance $`O(L)`$. It exceeds $`3L/2`$ with probability $`O(1/L)`$. Given divisibility by a typical bin integer, the sum is shifted by at least $`3L/4`$, so remaining below that threshold costs $`O(1/L)`$ conditionally. Sum with reciprocal weights and include the atypical integers. This proves the window bound including its edges. For $`d<S/K`$ use Step 9 as $`K\to\infty`$, for $`d>KS`$ use the blocking second column. This reproves Step 1. Any fixed-factor change to the cutoff, or replacing $`\le`$ by $`<`$, is asymptotically harmless **only in this escaping assertion**.

16. **Criterion and retained centers.** For any $`S`$, let $`w_d=r^{-1}\#\{n\bmod r:(n,A)=d,\ n\text{ retained}\}`$, for a rule depending only on $`(n,r)`$. This includes keeping the smallest speed in any prescribed containing list at $`n/r`$, since a competitor $`v`$ shares it exactly when $`r\mid vn`$. Given $`d`$, retention does not bias $`j/d\bmod D`$ in Step 1. Units modulo $`r`$ act transitively on the base classes with gcd $`d`$ modulo $`A`$ by CRT, preserving the rule on lifts. For the retained normalized overlap $`P_{\mathrm{ret}}`$,

```math
P_{\mathrm{ret}}=\sum_{d\mid A} w_d\Psi_{\vartheta}(T/d,B/d)+o(1),\qquad
S\to\infty\ \Longrightarrow\ P_{\mathrm{ret}}=p\sum_{d\mid A,\ d\le S} w_d+o(1).
```

   The error is uniform in all choices by Step 9 and $`\sum w_d\le1`$. At bounded $`S`$ only $`d<\max(B,A/m)`$ can contribute by the second column. Thus a fixed positive excess $`\liminf P/p>1`$ is equivalent to the liminf of this finite sum with $`w_d=\varphi(A/d)/A`$ exceeding $`p_\theta`$. For retained excess above the retained baseline subtract $`p_\theta\sum w_d`$ instead. Replacing continuous $`h`$ by uniform units as in Step 10 makes the finite formula exact at every $`N`$.

16a. **All possible overlaps at a compact ratio.** Fix $`B,\ T=A/N\to t_0\ge0`$. Choose an integer $`M>\max(B,t_0/\theta)`$, put $`J=\operatorname{lcm}(1,\ldots,M)^2`$, and fix $`A\equiv a\bmod J,\ (a,B)=1`$. If $`t_0=d\theta`$ for an integer $`1\le d\le M`$, distinguish $`A>dm`$ from $`A\le dm`$. Let $`\psi_d`$ be the Step 14 limit of $`\Psi_\vartheta(T/d,B/d)`$, with the $`e=0`$ blocker switched off on the first side and on for $`|x|\le1`$ on the second at this equality. At $`t_0>0`$ all $`e\ne0`$ boundaries are null by continuous $`h,x`$, so these limits exist. Use the displayed mixture at zero.

```math
C(a)=\sum_{\substack{d\le M\\d\mid a}}\frac{\psi_d}{d}
\prod_{\substack{p\le M\ {\mathrm{prime}}\\p\mid a/d}}(1-1/p),\qquad
P=C(a)\prod_{\substack{p>M\ {\mathrm{prime}}\\p\mid A}}(1-1/p)+o(1).
```

   Indeed $`d\mid A`$ and $`pd\mid A`$ are read modulo $`J`$ for $`p,d\le M`$, and larger primes survive division by $`d`$. Apply Step 16 to the raw overlap.
16b. **The attainable limits are exactly $`[0,C(a)]`$** for individual ratios, with $`g=B,r=A`$ available. Here the lower side allows approaching equality from below, without requiring $`A=dm`$ identically. For any desired large-prime product in $`[0,1]`$, choose finitely many primes above an arbitrarily large threshold to approximate it. Successive drops are bounded by the reciprocal threshold and divergence allows products tending to zero. Through a sufficiently large fixed $`Y`$, impose divisibility by those selected primes and residue one at all other primes above $`M`$, jointly with $`a\bmod J`$. In each fixed positive-length scaled interval on the prescribed side of $`t_0`$, the progression contains $`\gg N`$ labels. Their average $`\sum_{p>Y,p\mid A}1/p`$ is at most $`\sum_{k>Y}k^{-2}+o(1)`$ by counting multiples with total rounding error $`O_{Y,J,\mathrm{interval}}(\log N/N)`$. Thus a positive fraction have product within any prescribed tolerance by taking $`Y`$ large. Shrink the interval and tolerance diagonally. In particular a fixed positive excess is possible precisely when $`C(a)>p_\theta`$, and then occurs for $`\gg N`$ numerators in every fixed sufficiently small one-sided neighborhood. Here $`P`$ is defined even on duplicate labels, which have zero overlap.
   For the average over **all** numerators in that class on such an interval, first let $`N\to\infty`$, then shrink the interval to $`t_0`$ from the selected side. The limiting average is $`C(a)\prod_{p>M}(1-p^{-2})`$. For a fixed prime cutoff, Riemann sum the piecewise continuous Step 14 scores on each residue class. At primes above $`M`$ through the cutoff divisibility is independent with probabilities $`1/p`$ by CRT, and the same tail bound controls larger primes.
16c. At $`\theta=1/2,\ B=1,\ t_0=1,\ M=3`$, odd $`a`$ prime to three gives $`C(a)=1/2`$. For $`a\equiv2\bmod4,\ 3\nmid a`$, it jumps from $`1/4`$ on $`A\le2m`$ to $`3/4`$ on $`A>2m`$. Indeed $`\psi_1=1/2`$ from $`e=1`$ on the positive half of $`x`$ and its reflection, while $`\psi_2`$ switches from zero to one. For $`A=2p`$, $`p`$ prime tending to infinity, take $`N=2p`$ or $`2p-2`$ with $`m=N/2`$ to attain both upper values.

## Consequences and falsification tests

17. Let $`V=g[1,m]\sqcup R,\ |V|=N-1,\ \theta=1/2`$. Elect once per center in $`R`$, let $`X`$ count its elected hits, $`\omega_r=\sum_d w_{r,d}`$, $`L=(2/N)\sum_{r\in R}(1-\omega_r)`$, $`E=\mathbb E[(X-1)_+\mid gt\in U]`$, and $`p_N(V)`$ be the strict safe length. With each label's own $`A,B,T,S`$, define

```math
C_K=\frac{2}{Np}\sum_{r\in R:S\le K}\sum_{d\mid A}w_{r,d}\big(\Psi_\vartheta(T/d,B/d)-p\big).
```

   Then $`\lim_{K\to\infty}\limsup_N|p_N(V)/p-L-E+C_K|=0`$. Indeed $`p_N(V)/p=1-(2/(Np))\sum P_{\mathrm{ret}}+E`$, with $`2|R|/N\to1`$. Among $`S>K`$, the lost weight $`S<d\le JS`$ is negligible as $`K\to\infty`$ for fixed $`J>1`$ by Step 15. For $`d>JS`$, the projected center has reduced denominator $`D=A/d<N/J`$ and $`r=gDd/B>JgD`$. At most $`g\varphi(D)`$ centers lift that denominator, each retained once, so the total of these weights is at most $`\sum_{D<N/J}g\varphi(D)/(JgD)\le N/J^2`$. Send $`J\to\infty`$. Thus at vanishing safe length the compact scores must pay both merging loss and actual excess coverage. If all but $`o(N)`$ labels escape every fixed compact range, both terms must vanish. At any $`\theta`$, with at most $`(1/2-\kappa)N`$ extras and minimum $`S\to\infty`$, Step 1 alone gives the claimed lower bound $`(2\kappa-o(1))p`$, even for a subset of the grid.

18. **A direct test for positive safe length.** Keep a subset of $`g[1,m]`$ and allow any number up to $`N`$ of compact extras with $`a_0\le A/N\le C,\ B\le C`$ and $`\inf_{k\ge1}|A/N-k\rho|\ge a_0`$ for fixed $`C,a_0>0,\ \theta<\rho<1`$. Add at most $`(1/2-\kappa)N`$ other labels with minimum $`S\to\infty`$, fixed $`\kappa>0`$. A neighborhood of $`\operatorname{diag}(\rho,1/\rho)\mathbb Z^2`$ clears the grid and compact labels because a compact hit entails $`(A/N,N(Agt-Bn))\in\Lambda_N(gt)`$ with second coordinate of magnitude at most $`C`$. These forbidden regions stay a positive distance from the diagonal lattice, excluding the origin, and are bounded. Take $`0\le F\le1`$ continuous with compact support in the neighborhood and $`\mu F>0`$. Each escaping label contributes at most $`(2/N)(\mu F+o(1))`$ to the integral of $`F(\Lambda_N(gt))`$ over its hit by Steps 9–15, since $`H\to0`$ forces a short vector outside fixed compact support. Hence safe length is at least $`(2\kappa-o(1))\mu F`$. This is an elementary sufficient test. The archived conditional mean also yields the aggregate conclusion.

19. **A positive density of resonances with no divisor in the suggested window.** Let $`N=2m,\ B=1,\ N<A<3N/2,\ A`$ odd. Every nonunit center is blocked since $`D\le A/3<m`$. At unit centers, use $`x\in[0,1]`$ by sign symmetry. Only $`e=\pm1`$ can hit, since $`e=0`$ requires $`D\le m`$. An index $`1\le i\le m`$ coprime to $`A`$ gives the inverse classes $`y=-i,i\bmod A`$ respectively, disjoint as $`2m<A`$. The two losses are $`1`$ and $`\min(1,(A-N)/i)`$ by $`|ix-Ne|\le A`$. Thus exactly

```math
P=\frac1A\left(\varphi(A)-\sum_{\substack{i\le m\\ (i,A)=1}}\left[1+\min(1,(A-N)/i)\right]\right).
```

   For $`A<(1+1/512)N,\ \varphi(A)/A\ge9/10`$ this is $`\ge9/20-9/512>2/5>p_{1/2}`$. Use at most half the units by reflection, and bound the second sum by the integral of the decreasing function from zero to $`m`$, at most $`(N/512)(1+\log 256)`$. Also $`\zeta(2)\le\sum_{j=1}^5 j^{-2}+1/5<5/3`$. To obtain $`\gg N`$ such odd $`A`$, restrict to $`1\bmod 32!`$ and average $`\sum_{p\mid A,p>32}1/p`$ there. Counting progressions gives at most $`\sum_{k>32}k^{-2}+o(1)\le1/32+o(1)`$, so a positive fraction have sum $`\le1/10`$.
   In an actual race at $`g=1`$ take $`\lfloor\delta N\rfloor`$ such labels for small fixed $`\delta>0`$, then fill to $`N-1`$ with distinct primes $`>N^4`$. No extra has a divisor in $`(m,N]`$. All its contributing centers are units and win. For the primes $`P=p+O(N^{-2})`$ by Step 5, so $`\liminf\mathbb E[X\mid U]>1`$. Yet Step 18 with $`\rho=3/4`$ gives positive safe length. This refutes the informal small-cofactor divisor heuristic in Idea 4 (project file native/replays/research_index_notes/helium_ideas_2026_12_20.md at c87e930c), while respecting its linear-cutoff alternative and LRC.

20. **Contrasting controls at half.** For the ladder $`V=[1,N-1],\ N=2m`$, equality holds at $`1/N`$, strict length is zero by circular gaps among $`0,t,\ldots,(N-1)t`$, and only unit centers of $`m<r<N`$ contribute on $`U`$, all elected. With $`T=r/N`$, the continuous unit score has only $`e=1`$ at $`x>0`$. Its loss is $`\int_{(1-T)/T}^{1/(2T)}(1-(1-T)/(Tw))\,dw`$, at most $`2(T-1/2)^2/T`$ by the endpoint maximum. On $`[1/2,1]`$, $`1/T\le3-2T`$, giving integral loss at most $`5/48`$ over $`T`$. By Steps 2 and 9 and partial summation against $`\varphi(r)/r`$,
   $`\liminf \mathbb E[X\mid U]\ge 19/(24(\zeta(2)-1))>19/16`$.
   For the [scaled grids](pairs.md), $`R=L'[1,m-1]`$ with $`L'=N\operatorname{lcm}(1,\ldots,m)`$ or $`N^4`$, elected hits are disjoint at distinct centers in $`L't`$ by the denominator spacing. Its conditional law is exactly uniform in the former example, within $`O(N^{-2})`$ in density in the latter by counting preimages on the $`O(N^2)`$ components of $`U`$. Thus $`E=0`$ and $`\mathbb E[X\mid U]\to1/\zeta(2)<1`$. A raw pair count cannot replace $`E`$.

21. **The gcd weight is essential.** With $`B=1`$, let $`A`$ be a product of distinct primes exceeding $`4k/\theta`$ with $`\varphi(A)/A<1/k`$ and $`A/k\to\infty`$, possible by divergence of prime reciprocals. Set $`N=\lfloor A/k\rfloor`$. Every nonunit has $`D\le\theta A/(4k)<m`$ and is blocked, so $`P\le1/k`$ although $`T\to\infty`$. Conversely the finite equality $`d=S`$ cannot be silently dropped on compact scales. At $`A=N=8,\ B=1,\ d=2`$, the conditional overlap is one for $`m=3`$, zero for $`m=4`$. More generally $`N=2A,\ B=1`$ gives $`P=\varphi(A)/A`$ at $`m=A-1`$ and zero at $`m=A`$.

## Attribution, scope and replay

22. The elementary inverse sum above and Step 15 were reconstructed. The relevant pinned card (project file native/claims.jsonl at c87e930c) is **THM_W72E_LIFT_UNIONS** (AUDITED). “For T among n−1 distinct positive integer speeds, integer anchor g≥1, use OBJ_W72E_DIVISOR_UNION. Take prime 2n<p<3n, z real, s>0, i uniform on {0,…,g−1}, x independently uniform on [z−s,z+s] and t=(i+ℓ/p+x/n²)/g.” “Summed over 1≤ℓ<p the probability some v in T has ||vt||≤1/n is O_{z,s}(Δ+p R_p). For a single numerator a coprime to p with bins B≤n/4 the sum is ≥Δ even at fixed x. D(B,2B)∩ℤ)→0, so occupied bins with Σ B=O(n) and minimum B→∞ give Δ=o(n), including EX_W70E_SHARED_DENOMINATORS.” Only the free-standing divisor sentence is needed. See also [the older window argument (project file archive/legacy/progressions/coincidence.md at c87e930c).

23. The earlier Farey calculation (project file native/replays/research_index_notes/fable_wave4_strike.md at c87e930c) identifies the linear-to-quadratic gap and uses the same integer line for $`g=1`$. Step 11 is the unmarked one-grid frame calculation (project file archive/legacy/grid-lines/pairs.md at c87e930c) with a frequency inserted. For comparison, **INPUT_GRID_MEAN** (project file native/claims.jsonl at c87e930c) (AUDITED) has hypotheses “Fixed finitely many separated marked grids, |W|<=N meeting every fixed rational enlargement of each in o(N) labels” and conclusion “The count of winning W centers in bounded scaled phase intervals has constant conditional mean under the limiting grid observations. The same-center contribution vanishes.” Its proof (project file archive/legacy/grid-remainder/moment.md at c87e930c) handles much richer aggregate conditioning. The present pointwise law controls even one speed and one exact gcd, for the unmarked real lattice. It gives no pair independence.

24. Wild §§1–14 treats strict majority prefixes with unrestricted heights. Fresh §§1–4 proposes a two-step alternative at half, conditional in its rational proof on compact reduction. The chair's reconstruction gives another route to that reduction. None is an input here. The next missing implication for this approach is to exclude a near-tiling on the full clear grid when the escaping conditional first moment saturates one, or force the compact scores and actual excess in Step 17 onto a classified list. No claim that a half-prefix occurs in an unrestricted first failure.

25. Exact verifier and output test 434 cases, 1,707 gcd blocks, 11,088 signed matrix identities, 240 interval widths, 6,046 local Euler factorizations, both boundary limits, orbit and energy counts through modulus 80, actual elected centers, ladder and scaled-grid controls. These finite identity tests leave convergence to the proof.
   Fetch, pinned-base check, lint, graph startup and oracle passed. No checkout edits or cutoff.

