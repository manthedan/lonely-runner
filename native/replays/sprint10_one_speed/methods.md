# Two consequences for Lonely Runner

<!-- Sprint 10 (29 December 2026) source file prior/gln/methods.md, copied on import. Links to files outside this package were reduced to their text and replay commands removed. Where it disagrees with blueprint.md, the blueprint is the packaged statement. -->

I inspected the source of `constantterm/gln` at `9924a353`. The estimates below use elementary arguments from two small files that import only Mathlib. I did not run the external Lean code. The deductions for Lonely Runner are independent arguments for review.

Section 1 of the original file, on a different question, is omitted from this copy.

## 2. A grid and one extra speed

The grid resonance question, Idea 4.1 (project file native/replays/research_index_notes/helium_ideas_2026_12_20.md at c87e930c) asks when an extra speed hits the times left by a grid more often than average. The earlier gap (project file native/replays/research_index_notes/fable_wave4_strike.md at c87e930c) includes speeds of order $`N^2`$.

**Proposed result.** Let $`m/N\to\theta\in(0,1)`$, $`U=\{t:\|jt\|>1/N,\ 1\le j\le m\}`$, $`p=|U|`$. Write $`r/g=A/B`$ in lowest terms, $`T=A/N`$, $`S=T+B`$. As $`S\to\infty`$,

```math
P:=\tfrac N2\Pr(gt\in U,\ \|rt\|<1/N)
  = p\Pr_{j\bmod A}(\gcd(j,A)\le S)+o(1).
```

In particular, a fixed positive excess above the average hit rate forces both $`A=O(N)`$ and $`B=O(1)`$. For $`g=1`$ this gives the requested linear cutoff. A union bound gives at least $`(2\kappa-o(1))p`$ clear measure for any subset of $`g[m]`$ plus at most $`(1/2-\kappa)N`$ extra speeds with minimum $`S\to\infty`$. The aggregate corollary also follows from the archived first-moment theorem (project file archive/legacy/grid-remainder/moment.md at c87e930c) by counting the widest hit at each center. Its aggregate error does not give the individual asymptotic here. This is a first-moment result only. The companion [pair counterexample](pairs.md) rules out the proposed raw second-moment prediction.

The gcd factor really can vanish. Take $`B=1`$, integers $`k\to\infty`$, and $`A`$ a product of enough distinct primes above $`4k/\theta`$ that $`\varphi(A)/A<1/k`$, possible by divergence of the prime reciprocal sum. Set $`N=\lfloor A/k\rfloor`$. Any nonunit numerator $`j`$ gives a reduced denominator $`q\le A\theta/(4k)<m`$, so $`q`$ blocks $`(j+u)/A`$ throughout the sampling interval below. Hence $`P\le\varphi(A)/A\to0`$ even though $`A/N\to\infty`$.

**Proof.** By conditioning on a hit of $`r`$, $`P`$ equals the probability that $`(j+u)/A\in U`$ for uniform $`j\bmod A`$ and independent uniform $`u\in[-B/N,B/N]`$. Indeed multiplication by $`B`$ permutes residues. The intervals of $`U`$ are

```math
(a/q+1/(Nq),\ b/v-1/(Nv)),\quad bq-av=1,\quad
1\le q,v\le m,\quad m<q+v<N,\quad (q,v)=1.
```

In each Farey gap the two endpoint errors control all smaller denominators by the unimodular basis. Put $`Q=q/N, R=v/N`$ and $`D=\{0<Q,R\le\theta,\ \theta<Q+R<1\}`$. Primitive Riemann summation of the interval lengths gives $`p\to\zeta(2)^{-1}\int_D (1-Q-R)/(QR)\,dQ\,dR>0`$. The part with $`\min(q,v)<\eta N`$ costs $`O_\theta(\eta)`$ by summing at most $`q`$ intervals of length $`O_\theta(1/(Nq))`$ for each small $`q`$, and reflecting.

**Large scales.** For all nonzero $`|h|\le N^8`$,

```math
|\widehat{1_U}(h)|\ll_\theta N^{-1/5+o(1)}\min(1,N^2/|h|).
```

Indeed the [elementary fourth moment and orbit argument, lines 59–121](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/MaassForms/Automorphic/SpectralGap/Kloosterman.lean#L59-L121) gives

```math
|\textstyle\sum_{z\bmod q}^{*}e((cz+h\bar z)/q)|^5\le 2\tau(q)^2 q^4\gcd(h,q).
```

Here $`e(x)=\exp(2\pi i x)`$. To see the input directly, quadruples with equal sums and equal inverse sums, written $`(a,b,c,d)=(c+s,c+t,c,c+s+t)`$, obey $`st(2c+s+t)=0\bmod q`$. Their count is at most $`2(\sum_s\gcd(s,q))^2\le2(q\tau(q))^2`$. Orthogonality gives the fourth moment, and multiplying the variable by units yields at least $`\varphi(q)/\gcd(h,q)`$ equal absolute values. Use the trivial bound $`\varphi(q)`$ once. No automorphy statement enters.

Completion of an interval of at most $`q`$ residues costs $`O(\log(2q))`$ from the geometric series. When $`q\le v`$, fix $`q`$ and sum over the interval of $`v`$'s. Since $`a=-\bar v\bmod q`$, the residual integral after removing the inverse phase has size and variation $`O_\theta(1/(Nq))`$ because the right limit relative to $`a/q`$ is $`(N-q)/(Nqv)`$. Reflect for $`q>v`$. For the second bound, integrate the exponential exactly and sum the two endpoints separately, fixing their own denominators, with factor $`O(1/|h|)`$. Summing over $`q`$ uses $`\gcd(q,h)^{1/5}\le\sum_{d\mid(q,h)}d^{1/5}`$ and $`\tau(|h|)=N^{o(1)}`$ in the displayed range.

If $`A\ge N^3`$, interval discrepancy gives $`|P-p|\ll N^2/A`$. Otherwise the sampling kills frequencies outside $`A\mathbb Z`$, and frequency $`\ell A`$ gets multiplier of size at most $`\min(1,N/(B|\ell|))`$. For $`S\ge N^{9/10}`$ either this multiplier or the second Fourier factor is $`O(N^{1/10}/|\ell|)`$. Through $`|\ell|\le N^5`$ the errors sum to $`o(1)`$, with the remaining tail $`O(N^{-2})`$ by the trivial endpoint bound $`O(N^2/|h|)`$. Also $`\Pr(\gcd(j,A)>S)\le\tau(A)/S=o(1)`$, using $`S\ge A/N`$ when $`A\ge N^3`$.

**Smaller scales.** Suppose $`S<N^{9/10}`$. Write $`c=T/S`$. For a fixed gap introduce integer coordinates

```math
x=Ab-jv,\qquad y=jq-Aa,\qquad xq+yv=A.
```

Because $`q,v`$ are coprime, the step between successive integer solutions is $`(-v,q)`$. The integer solutions on this line correspond bijectively to $`j\in\mathbb Z`$, allowing all lifts into the unit interval. With $`z=x/S,w=y/S`$, the probability over $`s=Nu/S`$, uniform on $`[-(1-c),1-c]`$, is

```math
W_c=\Pr_s(z>c+sR,\ w>c-sQ).
```

Trim to $`Q,R\ge\eta`$ and let $`D_N`$ be the trimmed $`D`$ with $`\theta`$ replaced by $`m/N`$. On the line $`zQ+wR=c`$, the allowed $`s`$-interval before truncation has length $`c(1-Q-R)/(QR)`$. Thus $`W_c\ll_\eta c`$, with variation $`O_\eta(c)`$ along this line since it is piecewise rational of bounded degree with boundedly many pieces. Also $`|z|,|w|\ll_\eta1`$ on its support.

Group by $`d=\gcd(x,y)\mid A`$. The matrix taking $`(A,j)`$ to $`(x,y)`$ has determinant one, so $`d=\gcd(A,j)`$. Set $`H=S/d`$, $`(x,y)=d(i,j')`$ primitive after division. In the line parameter for $`iq+j'v=A/d`$, each prime dividing $`A/d`$ forbids one residue class if $`(q,v)=1`$ is required. Inclusion-exclusion and partial summation give density $`\varphi(A/d)/(A/d)`$ and error $`O_\eta(c\tau(A/d))`$ per line. After division by $`A`$ the total error is $`O_\eta(S^2 c\tau(A)/A)=o(1)`$. The arclength spacing is $`H\sqrt{z^2+w^2}/N`$. The main term is

```math
\sum_{d\mid A}\frac{\varphi(A/d)}A\,
  \frac1{H^2}\sum_{(i,j')=1}F_{c,N}(i/H,j'/H),\quad
F_{c,N}(z,w)=\int_{D_N\cap\{zQ+wR=c\}}
  \frac{W_c\,d\ell}{c\sqrt{z^2+w^2}}.
```

The inner normalized sum is bounded uniformly in $`H`$, vanishes for sufficiently small $`H`$, and for $`H\to\infty`$ tends to the trimmed limit of $`p`$. Here are details for varying $`c`$. The majorant $`O_\eta(1/\max(|z|,|w|))`$ on bounded support gives $`O_\eta(\rho)`$ contribution within radius $`\rho`$ by square shells, also on the mesh excluding zero. Pass to any subsequence where $`c\to c_0\in[0,1]`$. Off the origin parameterize each line by the coordinate paired with the smaller coefficient. The integrands converge almost everywhere, also along converging mesh points. At $`c_0=0`$ the limit of $`W_c/c`$ is $`(1-Q-R)1_{|z|<R}/(2QR)`$ and at $`c_0=1`$ it is $`1_{z>1,w>1}`$. Boundary coincidences affect a null set of coefficients. Dominated convergence for mesh step functions, then Möbius inversion with summable $`O_\eta(1/e^2)`$ tails for common divisors $`e`$, gives the factor $`1/\zeta(2)`$. For each $`c>0`$, the integral of $`F_{c,N}`$ equals $`\int_{D_N}(1-Q-R)/(QR)`$. Indeed at fixed $`Q,R,s`$ translate $`(z,w)`$ to $`(z-sR,w+sQ)`$ and integrate on the line above the two lower bounds $`c`$, using $`dw`$ elimination with factor $`1/R`$.

The outer weights are exactly the law of $`\gcd(j,A)`$. For each compact interval of positive $`H`$, the weight there tends to zero by Wave 72E, Step 5 (project file native/blueprints/wave72e.md at c87e930c). Indeed such a gcd must divide a uniform residue modulo a common multiple of $`A`$ and all integers in a fixed number of dyadic bins at scale $`S`$. This justifies replacing the inner term by the trimmed limit times $`1_{d\le S}`$.

Finally the omitted small denominators cost $`O_\theta(\eta)+o(1)`$ under the sampling law, too. For $`q<\eta N`$, proximity to the endpoint requires $`T<|qj-Aa+qu|\le C_\theta T`$. Each nonzero $`qj-Aa`$ is a multiple of $`(q,A)`$ of size at most $`C_\theta T+qB/N`$, and occurs for at most $`(q,A)`$ choices of $`a\bmod q`$. Its conditional probability is $`O_\theta(\min(1,A/(qB)))`$, so together these cost $`O_\theta(1/N)`$ per $`q`$. For zero, $`q\mid A`$ and $`d=A/q<B`$, with conditional probability $`O_\theta(d/B)`$. Summing against $`\varphi(A/d)/A`$ gives $`o(1)`$ by splitting at any small fixed fraction of B and using the same dyadic lemma above that fraction if $`B\to\infty`$, and bounded $`B`$ is impossible here as $`T\to\infty`$. Reflect and send $`\eta\downarrow0`$.

**Finite checks.** The local exact oracle agrees with the integer line formula in 288 cases, including $`A<B`$ and $`B>N`$. The simultaneous obstruction passed for $`1\le k\le80`$, including direct numerator counts for the first six. These checks test identities and examples. A second reader checked the limiting argument and found no substantive gap. It remains a research draft.
