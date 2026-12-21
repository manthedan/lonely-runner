# THM_SOLENOID_SECTIONS

[THM_SOLENOID_SECTIONS](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses THM_ADELIC_ATLAS, OBJ_SOLENOID_SECTIONS].** Suppose one [Atlas](THM_ADELIC_ATLAS.md) chart $`(f,\pi)`$ misses $`[-1,1]\times K`$ with probability zero. Here $`K=\widehat{\mathbb Z}`$, $`\mathcal A=\mathbb R\times\mathbb A_f`$. Prescribe **any**

```math
c,g\in\mathbb N,\quad (c,g)=1,\quad
\alpha\in cK^\times,\quad\gamma\in gK^\times,\quad s>0,\quad a>g.
```

Draw $`\theta`$ Haar in $`\mathcal A/\mathbb Q`$. For $`q\in\mathbb Q^\times`$ take all lifts $`\omega`$ of $`q\theta`$ with

```math
|a\omega_\infty|<1,\qquad\gamma\omega_f\in K.
```

Read the horizontal profile at

```math
X=q/a+s\omega_\infty>0,\qquad J=q/\gamma+\alpha\omega_f .\tag{1}
```

Omit tests failing positivity. Group $`(q,\omega)`$ proportional over $`\mathbb Q_{>0}`$ on one line. For each line take the probability $`p_i`$ of at least one selection, using $`\pi_{(X,J)}`$ at one member and all the indicated rational multiples. These probabilities are well-defined almost surely and independent of the representative by array consistency.
2. **Step 2 [uses 1].** For almost every $`\theta`$ the sum $`D=\sum_i p_i`$ is finite and, with $`p_*=\max_i p_i`$ (zero on the empty family),

```math
\boxed{\quad p_*=1\quad\text{or}\quad D-p_*\ge1.\quad} \tag{2}
```

In particular $`\sum_{q,\omega} f(X,J)\ge1`$ pointwise almost surely. This keeps the common solenoid variable, all finite units and all frequencies, even with unbounded denominators. [Adelic Farey](THM_ADELIC_FAREY.md) only uses an averaged raw sum.
3. **Step 3 [uses 1].** For nonnegative Borel $`F`$ on $`A_+`$ the expected raw sum is

```math
\int F(X,J)\frac c s
\#\{q\ne0:\ |aX-q|<s,\ \gamma J-q\in cK\}\,dX\,dJ.\tag{3}
```

Indeed $`q\theta`$ is Haar, so summing lifts unfolds to Haar on $`\mathcal A`$. In (1) the real Jacobian contributes $`1/s`$ and the profinite one $`c`$. The finite condition is exactly the displayed congruence. The eligible rationals lie in one coset of $`c\mathbb Z`$, so the density is bounded by $`2+c/s`$. This proves the well-definedness claim, and finiteness by $`D\le\sum f`$.
4. **Step 4 [uses 2].** For any summable line probabilities the sharp lower bound on missing all lines under pairwise independent line arrays is

```math
d=(1-p_*)(1-D+p_*)_+.
```

The finite formula is [Ramachandra and Natarajan, Theorem 2.3](https://arxiv.org/pdf/2006.00516#page=9). For completeness the countable case follows directly. Condition on missing a largest line and use the union bound. To attain it, reduce probabilities off that line proportionally to $`r_i\le p_i`$ summing to $`\min(D-p_*,1)`$. On its miss take a singleton with masses $`r_i`$, otherwise no other hits. Conditional on its hit, with probability $`p_*`$ use independent Bernoulli variables with parameters $`r_i/p_*`$, otherwise zero. This gives joint probabilities $`r_i r_j`$ for two other lines. Restore each reduced probability by independent extra hits on its failures, and sample arrays independently given the indicators, each from its own conditional law. The all-zero case is immediate. This sharpness concerns a single coupling problem at fixed data. It does not assert simultaneous realization by speed lists.
5. **Step 5 [uses 3–4, LEM_ADELIC_ROW].** First unfold at a general primitive column as in [Adelic Row](LEM_ADELIC_ROW.md), Step 1. Write $`\alpha,\gamma`$ for its finite entries, $`\beta,\delta`$ for a completion with $`\alpha\delta-\beta\gamma=1`$. The completion may be taken continuous locally by choosing a unit entry at each prime. Use Haar $`h`$ on $`\mathcal A/\mathbb Q`$. On each off-axis test take a lift $`w`$ of $`qh`$ and use

```math
X=s w_\infty,\quad Y=a w_\infty-q/s,\qquad
J=\alpha w_f-q\beta,\quad W=\gamma w_f-q\delta.\tag{4}
```

Keep $`X>0,|Y|<1,W\in K`$. This is the first column times a rational minus the second times $`q`$, taking $`h`$ represented by the negatives of the real and finite completion shifts. Rational-line grouping is exactly proportionality of $`(q,w)`$. At the prescribed entries, translate $`h`$ by $`-(1/(as),\delta/\gamma)`$ to obtain (1), with the same grouping. Boundary equalities are null by real unfolding.
6. **Step 6 [uses 4–5, THM_ADELIC_FAREY].** Sample $`s,a`$ uniformly on any compact rectangle inside $`s>0,a>g`$ with positive area. Approximate the prescribed valuations by the two cutoffs of Adelic Farey, Steps 2–5, retaining the Haar unit parts. For clarity, prescribe the valuations of $`\alpha`$ through $`B`$ and of $`\gamma`$ through $`P>B`$, and restrict to $`\sum_{p>B,\ p\mid\alpha}1/p\le1/4`$. Each such law is absolutely continuous relative to ordinary unfolding. Given the ordinary data the off-axis arrays are pairwise independent by Atlas Step 4, so $`\mathbb E d`$ on those lines is bounded by the probability of a central hit. By Farey Step 3 choose $`P=P(B)`$ making this tend to zero. Moreover for every nonnegative Borel $`F`$ the expected raw sum on (4) is at most

```math
C_{\text{rectangle},c,g}\int F\,dX\,dJ.
```

Indeed the row calculation and Farey Steps 4–5 bound its integrated kernel uniformly in both cutoffs, without any use there of the particular test $`f`$. The same bound follows from (3) at the prescribed valuations.
7. **Step 7 [uses 3,6].** Approximate $`d`$ uniformly in expectation by finite continuous-data tests. First keep only $`(X,J)`$ in $`[\varepsilon,H]\times (1/H!)K`$ with $`H`$ integral. Changing $`d`$ costs at most three times the removed sum of line probabilities or decreases in them, bounded using the raw tail of $`f`$ in Step 6. On this aperture $`q=aX-sY=\gamma J-\alpha W`$ in the respective places, hence $`q`$ has bounded real size and denominator dividing $`H!`$. Also $`w_f=\delta J-\beta W`$ and $`w_\infty=X/s`$ are bounded on a fixed compact. Taking $`h`$ in $`[0,1)\times K`$ leaves only finitely many lifts. For each possible finite sublist on a line, approximate its hit probability as a function of one representative $`(X,J)`$ in Haar $`L^1`$ on the aperture by continuous functions in $`[0,1]`$. Errors are bounded by Step 6, also on arbitrary subevents. For the continuous approximations, pass to the limit by weak convergence, since all real test boundaries have zero probability and all finite-place cutoffs are clopen. The finite line partition is unchanged in the lift coordinates. Thus $`\mathbb E d=0`$ for uniform unit parts at all prescribed valuations and uniform $`s,a`$ on the rectangle.
8. **Step 8 [uses 3,7].** At these valuations the same approximations hold **uniformly over individual choices of $`s,a,\alpha,\gamma`$** on compact rectangles by (3). The expectation over $`h`$ of each approximation is continuous in those choices by (4) and null real boundaries. Therefore the expectation of $`d`$ is continuous too, hence zero on the whole parameter set by full support. This proves (2).
9. **Step 9 [uses 1–8]. Converse and probability formula.** Let $`\mathcal D`$ on an ordinary frame be the same optimal pairwise void $`d`$ computed using **all** rational columns with $`X>0`$, vertical $`|Y|<1,W\in K`$. Its ordinary mean is the limit as $`H\to\infty`$ of the mean of $`d`$ in Step 1 with $`c=g=1`$, $`s,a`$ independent uniform on $`[H,2H]`$ and $`\alpha,\gamma`$ independent Haar units. In particular the solenoid tests (2) with just $`c=g=1`$ for all $`s,a`$ imply $`\mathcal D=0`$ ordinary almost surely. If the horizontal profile is Boolean, this is equivalent to actual zero miss. The expectation identity needs no almost-cover hypothesis.
10. **Step 10 [uses 5].** Denote by $`\mu_H`$ the law of the unmarked frame under this sampling and the uniform completion in Step 5. These laws converge weakly to ordinary Haar. To see this, take a compactly supported continuous test on a local real frame chart, depending on finitely many residue levels of combined modulus $`M`$. In this chart write the real frame as $`B`$ and the residue frame as $`F`$. By the primitive-column unfolding of Row Step 1, the real chart is integrated against its ordinary law with sum

```math
\frac{\zeta(2)}{H^2}
\sum_{\substack{v\in\mathbb Z^2\text{ primitive}\\ Bv\in[H,2H]^2}}
```

and, for each $`v`$, $`F`$ is uniform among determinant-one matrices modulo $`M`$ for which both entries of $`Fv`$ are units. Indeed a primitive first column can be completed integrally, the finite unit entries are prescribed with Haar unit law and its completion shift is independent of the real shift. In the displayed normalization the primitive $`v\bmod M`$ become uniformly distributed on primitive residue pairs with total mass tending to one. Use Riemann sums imposing primitivity at fixed primes and bound the tail on the compact chart by $`\ll\sum_{p>P}1/p^2`$ via points divisible by $`p`$ in a box of side $`O(H)`$ through $`p=O(H)`$. Averaging over primitive residues gives uniform $`F`$ by its permutation action on that set. This proves convergence on the indicated tests, hence weak convergence since the limit has full probability.
11. **Step 11 [uses 3,7,10].** The expected sum of any nonnegative integrable horizontal test over all gate columns is bounded by three times its integral for $`H\ge2`$, by (3), since the central column and its multiples cannot enter. Under ordinary Haar the factor is two. Indeed on any horizontal aperture use the one-grid lattice limit of [Atlas](THM_ADELIC_ATLAS.md) Step 5, retaining every rational horizontal label in the aperture. There are $`O(N)`$ labels there and the bare gate mean per label is $`2/N`$. Uniform integrability there and the Step 1 Riemann sum give the identity first for continuous compact tests and then for all nonnegative Borel tests by uniqueness of measures. Thus the Step 7 approximation applies to both laws on a compact real chart. Indeed bounded real coordinates and $`J\in(1/L!)K,\ W\in K`$ leave just finitely many rational columns in $`(1/L!)\mathbb Z^2`$ by unimodularity. Use continuous cutoffs to exhaust the real charts at arbitrarily small probability loss by Step 10. After approximation the only discontinuities are ordinary-null gate or aperture boundaries. This proves Step 9 by weak convergence. In the Boolean case membership is determined by the horizontal point for every candidate almost surely, so no dependence information is lost.
12. **Step 12 [uses 5,9, INPUT_RAY_MARKS]. Exact marked version.** The Boolean restriction can be removed by replacing the optimal pairwise void $`d`$ by the following conditional void $`\Delta`$. In a simultaneous integral basis write $`Bv=(X_v,Y_v)`$ and $`Fv=(J_v,W_v)`$ for every primitive $`v\in\mathbb Z^2`$ with $`X_v>0`$. Put

```math
A_v=\{(l,b)\in\mathbb N^2:(l,b)=1,\ b\mid W_v,\ |lY_v|<b\}.
```

Use the conditional functions of [Ray Aperture](THM_RAY_APERTURE.md) Steps 3–4 for the chart. Then

```math
\Delta(B,F)=\int_{\mathcal U}\prod_v H_{A_v}(X_v,J_v,R_v z)\,dz .\tag{5}
```

Take decreasing limits along finite tests, with $`H_\varnothing=1`$. For the prescribed-column sections use precisely the frame in (4), taking $`h`$ uniform in $`[0,1)\times K`$. The expected value of (5) under ordinary Haar is the actual chart miss and equals the limit of the section means as in Step 9. The chart has zero miss **if and only if** the section mean vanishes for every prescribed column in Step 1, equivalently for all just with $`c=g=1`$.
13. **Step 13 [uses 12].** Indeed, for the chart list at integer step $`G=G_N`$, put $`V_b(k)=1`$ when $`k`$ is coprime to $`b`$ and $`G k/b`$ belongs to the list, and zero otherwise. Include all denominators, with inadmissible bits zero. Apply [horizontal transport §1](../../archive/legacy/shifted-diagonal/transport.md#1-reading-a-horizontal-index) simultaneously to finite products $`\prod_{(l,b)\in A}(1-V_b(lk))`$ as in Ray Aperture, without using its zero-miss hypothesis. This yields the coefficient groups, restriction maps, line independence conditional on the ordinary frame and coefficient point $`z`$, and the same $`H_A`$ for all $`v`$. The gate candidates are precisely the rational columns $`(l/b)v`$ in $`A_v`$. The test for such a column uses $`V_b(lk)`$ with $`k`$ the original horizontal index at $`v`$, since $`b\mid W_v`$ forces $`(b,J_v)=1`$. Thus (5) gives the ordinary conditional miss. It is basis-independent by the integral substitution action preserving coefficient Haar in [Nil Marks §1](../../archive/legacy/nil-marks/coefficients.md#1-the-coefficient-group-and-its-lattice), which transports every $`R_v`$ with its column.
14. **Step 14 [uses 3,6,11,13].** The probability of a single bit in (5), averaged over $`z`$, is $`f((l/b)X_v,(l/b)J_v)`$ on its gate. This follows from the horizontal empirical identity (2) of horizontal transport, since $`(x,J)\mapsto(lx/b,lJ/b)`$ has Haar modulus one, and $`J_v`$ is a unit at primes dividing $`b`$. Consequently truncating to the aperture in Step 7 costs at most the same raw tail in expectation. This and the following assertions apply equally to the off-axis version deleting $`q=0`$ under the two-cutoff law of Step 6. For precision concerning null sets, the horizontal marginal at any retained $`(l/b)v`$ is dominated by the bounds of Steps 3, 6 or 11. Pull back by $`b/l`$ to control $`(X_v,J_v)`$, and use the one-variable Haar law of $`R_v z`$ independent of the frame. Thus every asserted almost-everywhere identity applies to all countably many participating members even under prescribed data.
15. **Step 15 [uses 7–8,11,14].** On the finite lists left in Steps 7 and 11 approximate the finitely many nontrivial $`H_A`$ on their compact boxes by continuous functions in $`[0,1]`$ in the product Haar $`L^1`$ norm. Each integrated error, on the event that its factor occurs, is bounded by Step 14 using any participating member and summing over its finitely many choices. Product error is at most the sum of factor errors. This gives exactly the continuity and weak convergence used there. In the zero-miss case the off-axis conditional void in Step 6 has expectation bounded by the central hit probability under the absolutely continuous sampling, and the central axis contributes no gate at the prescribed parameters since $`a>g`$. Hence Steps 6–8 give zero mean section void everywhere. Steps 10–11 give the claimed limiting mean identity without the zero-miss hypothesis and therefore the converse.
