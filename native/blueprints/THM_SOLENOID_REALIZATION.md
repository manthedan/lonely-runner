# THM_SOLENOID_REALIZATION

[THM_SOLENOID_REALIZATION](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses OBJ_SOLENOID_TABLE].** Use $`K=\widehat{\mathbb Z}`$ with Haar probability. Allow any countable inverse limit $`(\mathcal U,\mathcal V)`$ of the two-variable and one-variable polynomial coefficient quotients of [Nil Marks §1](../../archive/legacy/nil-marks/coefficients.md#1-the-coefficient-group-and-its-lattice) for finite rational direction lists of positive degrees, including the trivial group. Use compatible continuous surjective projections preserving Haar and commuting with integral substitutions. Write $`R_v`$ for restriction along an integral column $`v`$, $`T_m`$ for substitution $`w\mapsto mw`$, $`\nu`$ for one-variable Haar. Thus $`R_v`$ for primitive $`v`$ has a section at each finite stage, and $`T_m`$ for integer $`m>0`$ preserves Haar. On $`U=(x,J,Z)\in(0,\infty)\times K\times\mathcal V`$ with $`dU=dx\,dJ\,d\nu`$, put $`mU=(mx,mJ,T_m Z)`$. A table consists of an arbitrary measurable probability kernel $`P_U`$ on bits $`B_{l,b}`$, $`l,b\in\mathbb N`$, subject only to

```math
P_{mU}=\operatorname{law}_{P_U}(B_{ml,b})_{l,b},\qquad
B_{l,b}=0\text{ if }(lJ,b)>1,\qquad
\sigma=\int\sum_b P_U(B_{1,b}=1)\,dU\le1 .\tag{1}
```

Require these almost everywhere, for all $`m`$.
2. **Step 2 [uses 1, THM_SOLENOID_SECTIONS].** On an ordinary frame $`(B,F)`$ as in [Solenoid Sections](THM_SOLENOID_SECTIONS.md) Step 12, sample independent Haar $`z`$ on $`\mathcal U`$. For each primitive $`v`$ with $`X_v>0`$ sample one array of law $`P_{(X_v,J_v,R_v z)}`$ independently conditional on this common data. Read every positive bit at $`(l,b)`$ with

```math
b\mid W_v,\qquad |lY_v|<rb\qquad (r>0).
```

Let $`C_r`$ count the **lines** with at least one such hit, $`p(r)=\Pr(C_r=0)`$, $`\kappa=\mathbb E C_1/2`$. The notation distinguishes the frame $`B`$ from the indexed bits. Each rational gate column $`(l/b)v`$ in lowest terms satisfies $`(J_v,b)=1`$. Its mean bit over $`z`$ is the horizontal function

```math
f(x,J)=\int P_{(bx,bJ,Z)}(B_{1,b}=1)\,d\nu(Z),\qquad b=\min\{h>0:hJ\in K,\ h\in\mathbb N\},
```

at $`(lX_v/b,lJ_v/b)`$ by (1). Here $`J`$ in the formula ranges over the finite adèles. Multiplication by $`b`$ on the horizontal pair has modulus one, so $`\int f=\sigma`$. By Solenoid Sections Step 11 with vertical radius $`r`$, the expected **raw** hits equal $`2r\sigma`$. This justifies the almost-everywhere conventions, with the same pullback as there in Step 14. The tests are basis-independent by integral substitution.
3. **Step 3 [uses 2]. Theorem.** The attainable table vectors $`(\sigma,\kappa,p(\cdot))`$ are exactly the limits

```math
\big(|V_N|/N,\ k_{\mathrm{eff}}(V_N)/N,\ \Pr_t(\forall v\in V_N:\|vt\|>r/N)_{r>0}\big)\tag{2}
```

for integer lists $`V_N`$ of at most $`N`$ distinct positive speeds, rationally tight at some positive integer steps $`G_N`$. This means that in $`v/G_N=k/b`$ reduced, the fraction relative to $`N`$ with $`k>DN`$ or $`b>D`$ tends to zero in iterated upper limit as $`D\to\infty`$. Necessity allows subsequences. Sufficiency gives lists for all large $`N`$, even with $`\max V_N\le N T_N`$ for any prescribed $`T_N\to\infty`$ (empty maximum zero).
4. **Step 4 [uses 2, INPUT_RAY_MARKS, THM_ADELIC_ATLAS]. Necessity.** Use Solenoid Sections Step 13 on these lists, with all bits $`V_b(lk)`$ included simultaneously. Their finite joint conditional laws give (1) by [horizontal transport §1](../../archive/legacy/shifted-diagonal/transport.md#1-reading-a-horizontal-index), including consistency by integer substitution. Tightness and the empirical convergence there give the total mass. A hit at time $`t`$ corresponds with $`\Theta=G_N t`$ to

```math
(k,-bi)=l(q,-j),\qquad (q,j)=1,\quad b\mid j,\quad |lN(q\Theta-j)|<rb.
```

Indeed $`i`$ is the closest integer to $`vt`$, $`(k,b)=1`$ and $`l=(k,bi)`$. Conversely the selected bit $`V_b(lq)`$ at such a column gives this hit. Lines are thus precisely the centers seen at $`t`$ (one center per rational value $`j/(G_N q)`$). At radius $`1/N`$ the mean line count is $`2k_{\mathrm{eff}}/N`$ by the largest arc at each center. Convergence of these means and of the misses follows as in [Atlas](THM_ADELIC_ATLAS.md) Step 5 by bounded box truncation and uniform integrability. It suffices to use countably many positive rational radii throughout since miss is $`2`$-Lipschitz by the raw bound, also at finite $`N`$.
5. **Step 5 [uses 1–3]. Sufficiency.** Fix finitely many radii including $`1`$. First restrict to $`b\le D`$ and $`l X_v\le D`$, also cutting the budget (1) at $`b\le D,x\le D`$. By Step 2 the omitted raw mean at radius $`r`$ is $`2r`$ times the budget tail. Write $`G=\operatorname{lcm}(1,\dots,D)`$ and use only candidates $`G k/b`$ with $`k\le DN,\ b\le D,\ (k,b)=1`$. Further retain for observation only $`l\le A`$ in Step 4. For these finite lists the expected neglected hits at $`l>A`$ are

```math
\le \sum_{b\le D}\sum_{l>A}\left\lfloor DN/l\right\rfloor\frac{2r}{Nl}\ll_r D^2/A.
```

Indeed $`l\mid k`$ and $`l\mid i`$ are necessary, and arc centers with numerator divisible by $`l`$ have this total measure as $`l\mid v`$. For the model the tail tends to zero by finite raw mean.
6. **Step 6 [uses 5, INPUT_NIL_COEFFICIENTS].** For every fixed finite stage with direction list $`(Y_i,d_i)`$ choose $`1,\theta_1,\ldots,\theta_s`$ linearly independent over $`\mathbb Q`$. At integer $`k`$ read the one-variable quotient point

```math
Z(k)=\left[w\mapsto\exp\left(\sum_i\theta_i(kw)^{d_i}Y_i\right)\right],\qquad U_N(k)=(k/N,k,Z(k)).
```

Then $`U_N(mk)=mU_N(k)`$. At uniform $`t`$ modulo $`N!`$, use the integral grid $`(q/N,N(q\Theta-j))`$, $`\Theta=G t`$, with its original profinite rows. The joint limit on ordinary local frame charts is the ordinary frame with independent Haar coefficient point $`z`$ at this stage. At any chart column $`v`$, the restriction reads $`Z(q)`$ exactly. This is [Nil Marks §§2–3](../../archive/legacy/nil-marks/coefficients.md#2-the-observation) for one horizontal variable, mesh $`1/N`$, no offsets and scalar polynomials $`\theta_i k^{d_i}`$, which satisfy [independence (1)](../../archive/legacy/nil-marks/reduction.md#2-independent-scalar-coefficients) since each fixed nonzero combination in degree $`d`$ has distance from the integers multiplied by $`N^d`$. The lattice time is uniform on every fixed level. Also $`N^{-1}\sum_{k>0}\delta_{U_N(k)}\to dU`$ on compact boxes at this stage, by the unweighted one-column proof of horizontal transport (2), integrating a compact vertical test of integral one.
7. **Step 7 [uses 5].** Write each integer $`q>0`$ uniquely as $`q=dj`$ where $`d`$ has all prime factors at most $`A`$ and $`j`$ has none there. For $`l\le A`$, $`lq`$ has the same $`j`$. Fix $`M`$ and initially ignore columns for which $`d>M`$. For $`q\le DN`$ their expected number in $`|N(q\Theta-i)|<rD`$ is at most

```math
2rD^2 \sum_{\substack{d>M\\p\mid d\Rightarrow p\le A}}d^{-1},
```

counting all integral $`i`$. This tends to zero by a finite Euler product. The same bound with the vertical factor $`2rD`$ omitted controls the normalized count of $`q`$ so ignored. These deletions need only be made for comparison in the finite list.
8. **Step 8 [uses 6,7].** Approximate the joint law $`P_U`$ on $`l\le AM,\ b\le D`$ over $`0<x\le D`$ by a continuous probability vector $`Q_U`$ at one finite stage, to integrated total variation error $`\eta`$. Continuous functions on the compact product including $`x=0`$ are dense in $`L^1`$ and continuous finite-stage functions uniformly dense among these. Project onto the finite probability simplex and impose the clopen coprimality zeros. For every $`j\le DN`$ rough as in Step 7 sample one array independently with law $`Q_{U_N(j)}`$. For $`k=d'j\le DN`$, $`d'`$ supported on primes at most $`A`$, choose $`G k/b`$ precisely by this array at $`(d',b)`$ if $`d'\le AM`$, and omit otherwise. All representations used for chosen speeds are reduced.
9. **Step 9 [uses 6,8].** For $`q=dj`$, $`d\le M`$, the array read at $`lq`$ up to $`l\le A`$ has the projection of $`Q_{U_N(j)}`$ to $`(ld,b)`$. Compare it to the projection of $`Q_{U_N(q)}`$ to $`(l,b)`$. The total variation error summed over these $`q\le DN`$ and divided by $`N`$ has upper limit at most $`2M\eta`$. Indeed for each $`d`$ the discrepancy is a continuous function of $`U_N(j)`$, since $`U_N(q)=dU_N(j)`$. Use Step 6 and remove the roughness restriction for an upper bound. In the integral lift to the inverse limit and compare both laws with $`P`$, agreeing by (1). The map $`U\mapsto dU`$ sends product measure to its restriction to $`J\in dK`$, by cancellation of real and profinite factors and preservation of coefficient Haar. This proves the bound. It applies to expectations of normalized list size at cost $`D`$ times the error. For the observed bits over the retained columns, integrated over time, the sum of discrepancies costs at most $`2rD`$ times the error by Step 7's one-column mean.
10. **Step 10 [uses 7–9].** On each compact frame chart only finitely many primitive columns can enter the observed box. Two distinct such columns with positive horizontal coordinate have distinct rough parts except on an event of vanishing probability, after the $`d\le M`$ restriction. Indeed equality requires a ratio of horizontal coordinates among the finitely many ratios $`d_1/d_2`$ with $`d_1,d_2\le M`$, a closed linear equality of Haar measure zero since the columns are nonproportional. Consequently we may use independent arrays on the different retained columns and replace their laws by $`Q_{U_N(q)}`$ at Step 9's error cost. Both miss and expected line count change by at most the sum of individual errors. Restore the ignored columns now with independent $`Q`$ arrays, paying Step 7 again. The compact chart restriction itself costs arbitrarily little by tightness and the uniform integrability of the number of integral columns in the box (Atlas Step 5).
11. **Step 11 [uses 6,9,10].** With independent $`Q`$ arrays the expected normalized size converges to the corresponding integral by Step 6. Miss and mean line count converge to the analogues of Step 2 with $`Q`$ on the truncated tests, by the joint convergence in Step 6. The inequalities in the finite real box have Haar-null boundaries and the divisibility tests are clopen. In these integrals replace $`Q`$ back by $`P`$ at cost at most $`D\eta`$ in size and $`2rD\eta`$ for the remaining objectives, by the one-column formula in horizontal transport (2) on the box, summing over all integral columns for an upper bound. Steps 5–11 therefore approximate all the targeted expectations to arbitrary precision, choosing $`D,A,M,\eta^{-1}`$ successively large and then $`N`$ large.
12. **Step 12 [uses 11].** For fixed choices each objective of the sampled list concentrates around its expectation. Changing the array at one rough part changes at most $`AM D`$ speeds. Each insertion or deletion costs at most $`1/N`$ in normalized size or effective count and $`2r/N`$ in miss, since each added center contributes at most its own arc length. Exposing the $`O_D(N)`$ independent arrays gives variance $`O_{A,M,D,r}(1/N)`$ by summing the squares of these martingale bounds. Thus deterministic lists attain the same limits along a slowly growing diagonal over the parameters and radii. Delete any excess over $`N`$, which is $`o(N)`$ since $`\sigma\le1`$. Take the diagonal slowly enough for $`GD\le T_N`$. It also gives rational tightness by including the normalized counts at each fixed inner cutoff $`D_0\le D`$ among the objectives, using Steps 9–11 with $`k\le D_0N,b\le D_0`$. This proves Step 3.
13. **Step 13 [uses 3, THM_ADELIC_FRONTIER, THM_SOLENOID_SECTIONS].** In particular, for $`0<\lambda\le1`$ the unrestricted almost-cover optimum $`c_\lambda`$ of [Adelic Frontier](THM_ADELIC_FRONTIER.md) always satisfies

```math
\min(c_\lambda,0.752)
  =
  \min\Big(0.752,\ \inf_{P:\,p(1)=0}
\{\lambda\sigma+(1-\lambda)\kappa\}\Big).\tag{3}
```

Whenever $`c_\lambda\le0.752`$ the infimum on the right equals $`c_\lambda`$ and is **attained**, including unconditionally every $`0<\lambda\le1/3`$. Indeed sufficiency gives $`c_\lambda`$ at most the table infimum and Frontier Step 2 gives a tight minimizing sequence in the stated range. For a table one may impose $`p(1)=0`$ equivalently by all prescribed section equalities (5) of Solenoid Sections. The proof there applies directly to (1): finite conditional void probabilities are measurable functions of $`U`$, line independence holds by construction and the central bound in Step 6 uses only the single horizontal density $`f`$ (the general central column in the cutoff law uses its ordinary primitive array).
