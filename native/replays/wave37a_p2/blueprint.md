# Wave 37A Phase 2 · Three speeds and three windows

1. **THM_W37A_SHORT_TRIPLES.** Let $`V`$ consist of $`k\ge4`$ distinct positive integers and put $`N=k+1`$. For each unordered triple $`v<w<z`$ count all nonzero integer vectors $`(a,b,c)`$ with

```math
av+bw+cz=0,\qquad \max(|a|,|b|,|c|)\le2000N.
```

   Count both signs and allow zero coordinates. **If the total is at most $`\binom{k}{3}/30`$, then $`L(V)>1/(k+1)`$.** In fact $`p_N(V)>1/500`$. There is no other hypothesis. This is an effective sufficient condition, with no claim of optimal constants. It uses a finite version of THM_W37A_TWO_TIME, avoiding any appeal to a limiting law.

2. **THM_W37A_CUBIC.** Use the raw number $`X`$ of speeds hitting $`\|vt\|\le1/N`$ at uniform circle time. For any shift let $`Y`$ be the new count, $`A,B`$ the numbers of departing and arriving labels. Write $`u=\mathbb E A=\mathbb E B`$, $`H(j)=1_{j\notin\{1,4\}}`$, and use falling factorials. For $`D=|Y-X|`$,

```math
2(H(X)+H(Y))\ge D(3-D)\ge2(A+B)-(A)_2-(B)_2-4AB.
```

   The first inequality uses the only positive cases, one and two. The second follows from $`D\ge A+B-2AB`$ and $`D^2=(A-B)^2`$. Moreover

```math
P(j)=(j-1)(j-4)(3j-13)=3(j)_3-19(j)_2+52j-52
  \ge8H(j)-60\mathbf1_{j=0}.
```

   Check zero through five, then all factors increase. Thus

```math
60p_N\ge 8u-2\mathbb E[(A)_2+(B)_2+4AB]-\mathbb E P(X).
```

   This also proves a process consequence. With product pairs and a cover as in THM_W37A_CLOCK_BURST, choose exclusive mean one third as there. Then $`\mathbb E P(X)\ge4/3`$. In particular at mean two the third factorial moment is at least $`8+4/9`$, including the infinite case.

3. Choose a shift giving $`u=1/3`$. The continuous sum of exclusive arc lengths starts at zero and averages $`(2k/N)(1-2/N)>1/3`$ over shifts. In each label phase the exclusive regions are single circle arcs since the hit length is below half. For distinct labels let $`h=\max(v,w)/\gcd(v,w)`$. For arcs of lengths at most $`2/N`$ the joint measure differs from product by at most $`2/(Nh)`$. Conditional on the larger label phase, the smaller is uniform on a rotated grid of size $`h`$, by inverse branches.

4. Put $`R=2000N`$. Each pair contributes $`2\lfloor R/h\rfloor`$ vectors to each containing triple with remaining coordinate zero. Thus the pair average of $`\lfloor R/h\rfloor`$ is at most $`1/180`$. The summed ordered-pair error per test is at most

```math
\epsilon=\frac{181}{180000}
```

   by $`1/h\le(1+\lfloor R/h\rfloor)/R`$. Hence $`\mathbb E(X)_2\ge4k(k-1)/N^2-\epsilon`$. Each of the three terms $`\mathbb E(A)_2,\mathbb E(B)_2,\mathbb E AB`$ is at most $`u^2+\epsilon`$ since one label cannot both leave and arrive.

5. **Finite Fourier bound.** Take $`M=1000N`$, $`\delta=1/(250N)`$. Normalize $`|\sum_{r=0}^{M-1}e^{2\pi irt}|^4`$ to integral one, calling it $`K`$. The divisor is $`(2M^3+M)/3`$ by summing squares of triangular coefficients. The geometric sum has modulus at most $`1/(2\|t\|)`$ by the sine chord. Integrating its fourth power outside radius $`\delta`$ gives normalized tail at most $`1/(16M^3\delta^3)=1/1024`$.

6. Convolve the indicator of radius $`1/N+\delta`$ with $`K`$ and multiply by $`1024/1023`$. This nonnegative majorant of the hit indicator has degree below $`R`$ and every Fourier coefficient has modulus at most its mean $`2r/N`$, where $`r=(251/250)(1024/1023)`$. Integrating three majorants at the three label phases retains only the relations in Step 1 and the zero vector. Consequently

```math
\mathbb E(X)_3\le 8r^3(31/30)k(k-1)(k-2)/N^3
  < (8391/1000)k(k-1)(k-2)/N^3.
```

7. With $`s=1/N\le1/5`$ this gives

```math
\mathbb E P(X)\le
  (25173/1000)(1-s)(1-2s)(1-3s)-76(1-s)(1-2s)+104(1-s)-52+19\epsilon
  \le1173/1000+19\epsilon.
```

   After the constant the coefficients are $`-27038,124903,-151038`$ in thousandths, so the linear loss dominates. Step 2 yields $`60p_N\ge4/3-1173/1000-31\epsilon>60/500`$. A miss is strict by definition.

8. **BARRIER_W37A_THREE_WINDOWS.** The Phase 1 threshold is exact for the following relaxation of OPEN_W35A_DIL_EXISTENCE at intensity two. Observe the three unit windows starting at $`0,1/6,1/3`$. Require coverage at these starts, product ordered factorial pairs and constant intensity on their union, identical adjacent region-count laws after translation, and identical one-window count laws. For the latter distributional conditions first use counts of the three regions of an adjacent pair (left-only, right-only, shared) and total count of one window. We detail the spatial extension below. The mean penalty OBJ_W37A_BURST is at least $`1/3`$ by THM_W37A_TWO_TIME on the first pair. This uses the exact pairs supplied by THM_W35A_HARMONIC_COLLAPSE in the full model.

9. In left-to-right order the five atoms have counts $`c,d,e,a,b`$ and lengths $`1/6,1/6,2/3,1/6,1/6`$. Use the following rows in **variable order** $`a,b,c,d,e`$, each with its listed weight and again with $`(d,c,b,a,e)`$ at the same weight, dividing by 108.

```text
00001 19    00013 1    00101 3    00104 3
00113  2    00121 3    00131 1    00201 1
00301  1    01010 7    01013 4    01101 1
01110  1    02201 1    10010 3    10013 3
```

10. Direct summation in verify.py gives mean vector $`(1,1,1,1,4)/3`$, factorial second matrix its outer square, identical histograms of $`(c,a,d+e)`$ and $`(d,b,a+e)`$, positive window counts and penalty mean $`1/3`$ at each. Independent uniform locations within each atom and independent Haar marks give exact spatial product pairs by conditioning on counts. **Only count histograms** are required to agree under shifts. Uniform locations within atoms need not equidistribute conditional on a merged count. This is a sharp barrier for those count tests, not a stationary or dilation-invariant construction. No coverage between sampled starts is claimed.

11. **BARRIER_W37A_COPRIME_B5.** Even pairwise coprime sets with unique unordered five-term sums (repetitions allowed) need not have small Phase 1 penalty. For $`k\ge4`$ take $`v_1=1`$, $`v_{i+1}=N^{10}\prod_{j\le i}v_j+1`$. Coprimality is immediate. The largest nonzero coefficient dominates all smaller terms for coefficients bounded by $`2000N`$, by geometric summation. Thus Step 1 holds with zero relations and cancelling common terms proves the sum property.

12. Their raw hit counts converge to Poisson of mean two, including second moments. For each fixed order $`q`$, integrate any product of $`q`$ distinct hit indicators. The earlier indicators cut the circle into at most $`1+2\sum_{j<i}v_j`$ intervals before inserting the largest chosen speed $`v_i`$. On each interval its hit integral differs from length times $`2/N`$ by at most $`2/v_i`$ by whole periods. Iterating gives absolute error $`O_q(N^{-10})`$, insufficient by itself for large orders. Instead for any fixed order use Steps 5–6 with $`M=N^3,\delta=N^{-2}`$ and tail factor $`1/(1-1/(16N^3))`$. No nonzero frequency relation survives. The normalized kernel mass outside the smaller radius is at most $`1/(16N^3)`$.

13. For a matching lower bound convolve the radius $`1/N-\delta`$ indicator with that kernel. The result lies in the unit interval and exceeds the true bit by at most $`1/(16N^3)`$. Telescope the product against true bits, bounding every other factor by the enlarged majorant (which also dominates the smaller convolution). Each error integrates to $`O_q(N^{-3}N^{1-q})`$ by the same zero-frequency rule. Thus factorial moments tend to $`2^q`$ for every fixed order. Tightness and next-moment bounds pass them to every subsequential limit, whose generating function at $`1+t`$ is $`\exp(2t)`$ by nonnegative expansion for $`t\ge0`$. Pairwise coprimality allows repeated centers only at zero, of probability at most $`2/N`$. Fourth moments control the quadratic penalty there by Cauchy–Schwarz. For the distinct-center count this yields

```math
Q_N\to 2-(34/3)e^{-2}>1/3
```

   by the Phase 1 endpoint expansion corrected at zero, using $`e^2>34/5`$. Thus the arithmetic theorem uses the cover assumption through the cubic inequality, without asserting small unconditional bursts. OPEN_W35A_DIL_EXISTENCE remains open.

14. **THM_W37A_QUADRATIC_FAMILY.** For every integer $`M\ge10^{11}N^2`$, more than half of all $`k`$-subsets of $`[M,2M)`$ satisfy Step 1. Indeed sample three distinct labels in order. For a fixed primitive signed vector of sup norm $`d\le R`$, solve for a coordinate of maximum coefficient. The other two labels must satisfy one congruence modulo $`d`$, with exactly $`d`$ residue pairs by primitivity. Each residue has at most $`2M/d`$ representatives and the solved label is unique. Dividing by $`M(M-1)(M-2)\ge M^3/2`$ gives probability at most $`8/(Md)`$. There are at most $`24d^2+2\le26d^2`$ primitive vectors at this norm, each with at most $`R/d`$ positive multiples counted. Thus the expected count per triple is at most $`208R^2/M<1/60`$. Averaging over subsets and applying Markov proves the claim. In particular for $`M=10^{11}N^2`$ these families cannot be five-term Sidon for large $`k`$ by counting possible sums.
