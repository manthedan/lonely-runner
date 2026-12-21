# Keeping the residue at five on a grid of length $`5N`$

[Main results and proof index](README.md)

Use the [height-$`9/2`$ hypothesis](../above-four-half/README.md), now with $`C=5`$. We give an exact certificate that $`\rho=\liminf_N |A_N|/N>R`$, $`R=94/125`$. Drop the outliers, pass to a subsequence attaining $`\rho`$, suppose $`\rho\le R`$ and keep all notation from that paper with these new constants.

Take $`L=144`$ bins per unit, $`B=5L`$ bins in total. In the definitions of $`X,\pi,Y`$ use modulus $`360`$ throughout in place of $`72`$. The partition at five is useful both for shifted sampling and for counting reduced fractions.

## 1. Shifts and the sieve

The [shifted test](../rough-grid/transfer.md#1-the-test) still gives the first assertion of [the earlier sampling argument](../above-four-half/sampling.md), namely a selected multiple $`mj`$ for all but $`o(N)`$ indices $`1\le j<N`$, where $`m\le c(j/N)`$. With $`s=j/N`$ write

```math
n=\lfloor5/s\rfloor,\qquad c(s)=\min(n,\lfloor sn/(1-s)\rfloor).
```

Except at $`s=1/2`$, one has $`5\le c(s)\le9`$. Indeed $`s<1/2`$ gives $`5-s<sn\le5`$, and above the midpoint $`c(s)=n`$. Below $`1/6`$ it is exactly five.

The smooth grouping from that argument, using $`1/48<u<1`$ and primes $`2,3,5,7`$, now gives

```math
\frac8{35}\int_{1/48}^1 b(u)\,du
  =\frac{86310817}{240786000}>\delta,\qquad
\delta=\frac{179}{500}.
```

Here $`b(u)`$ is the least size of a set hitting $`\{d,2d,\ldots,c(du)d\}`$ for every positive $`d`$ supported on the four primes with $`du<1`$. For each smooth $`d<48`$ use cuts $`1/d,1/(6d),5/(nd),m/((m+n)d)`$ with $`5\le n\le30`$ and $`5\le m\le10`$. These include every change of the defining sets by the preceding bounds. The checker evaluates the 681 open intervals by the same minimum recursion. The isolated midpoint and its preimages do not affect the integral.

Consequently for $`j\le2N`$ prime to six and $`P\ge293`$ fixed, the same sieved estimate holds with these parameters,

```math
W_j=\frac{\#\{w\in A_N:\gcd(w,j)=1\}}N
  \le R-\delta+\lambda_e\delta
\prod_{\substack{p\le P\\p\mid j}}(1-1/p)+o(1).
```

Here $`\lambda_e=7/6`$ if both five and seven divide $`j`$ and $`\lambda_e=1`$ otherwise. In particular $`\lambda_e=1`$ whenever $`j`$ is prime to 30.

For the [diagonal inequalities](../above-four-half/sampling.md#2-shifted-samples-with-larger-common-factors) retain the same conditions $`g\le10`$ and at most ten primitive directions. Prescribe projective directions $`h_p`$ for **three** primes $`p=2,3,5`$ and use the stated two-case rule for $`D_p`$ at all three, with $`f=v_p(360)`$. The factors $`p^{v_p(g)}`$ for the other primes now begin at seven. Only the prime seven can be saturated among these, so $`T=48/49`$ if saturated and $`T=1`$ otherwise. The proof applies with $`Q=360\prod_{7\le p\le P}p`$. In particular when $`5\mid g`$ the cost factor at five is $`5`$ or $`5/4`$ according as the primitive direction is orthogonal to $`(1,h_5)`$ or not, using $`(0,1)`$ when $`h_5=5`$.

## 2. Reduced fractions in two partitions

Use a partition indexed by $`D=6`$ or $`30`$. Put $`p_0=5`$ or $`7`$ respectively, the first prime not dividing $`D`$. For $`c\mid D`$ define

```math
M_D(b,k,c)=\sum_{m=1}^k\sum_{d\mid360}
\Pr(\gcd(mr,360)=d\mid\gcd(r,D)=c)\,Y_{b,m,d},
```

for uniform $`r`$ modulo $`360`$. This bounds the upper limiting proportion of indices $`j`$ of class $`\gcd(j,D)=c`$ in bin $`b`$ with a selected multiple $`mj`$ for some $`1\le m\le k`$. Indeed $`k\le4`$ throughout and $`mD\mid360`$, so $`\gcd(w,360)`$ detects both $`m\mid w`$ and the class of $`w/m`$.

Apply the [reduced fraction tests](../above-four-half/fractions.md) to both partitions. For $`1\le b<2L`$, write $`s=b/L,t=(b+1)/L`$ and use

```math
\begin{aligned}
  b<L:\quad &n=\lfloor(B-1)/(2L-b-1)\rfloor,\qquad z=s,\\
  b\ge L:\quad &n=\lfloor(B-1)/b\rfloor,\qquad
    z=\max(s/2,t-5(t-1)/(2-t)),
\end{aligned}
```

omitting the final entry of the maximum at $`t=2`$. These choices still satisfy $`1\le n\le4`$. Use only the ordinary first test of (2) in the cited argument, so $`z_0=z`$. Below one $`n\ge2`$, hence the interval for $`a`$ just above $`1/(n+1)`$ can always be taken below $`2/5`$. Above one the separation condition follows from $`5>4`$. Keep the upper, lower and third residue tests there for $`c=1`$, which implies odd $`j`$ in either partition.

For $`c>1`$ let $`U_c`$ be the normalized coprime mass as in the [height-$`9/2`$ definitions](../above-four-half/README.md#1-selection-counts), now allowing all $`c\mid30`$. Define $`\mathcal D_D`$ by the finite product and Markov lower bound of [the reduced fraction tests, §4](../above-four-half/fractions.md#4-the-fraction-of-denominators-passing-a-test), starting with primes $`p_0\le p\le293`$. When $`D=30`$ there is only one threshold, since $`c=1`$ precludes five and the thresholds are already equal when $`c>1`$. The remaining prime decisions are independent of each fixed gcd class under the limiting distribution, and the product above 293 has the same tail estimate. Thus the standard sieve test for $`c=1`$ uses

```math
S_D(Z,E)=
\begin{cases}
  \mathcal D_D\!\left(\dfrac{R-\delta+E}{Z-\delta},
  \dfrac{R-\delta+E}{Z-7\delta/6}\right) &Z>R+E,\ D=6,\\
  \mathcal D_D\!\left(\dfrac{R-\delta+E}{Z-\delta}\right) &Z>R+E,\ D=30,\\
  0 & Z\le R+E.
\end{cases}
```

We write $`\mathcal D_D(r)`$ for equal thresholds. For $`c>1`$ use $`W_j\le (\varphi(c)/c)U_c+o(1)`$ and $`\varphi(j)/j=(\varphi(c)/c)\prod_{p\mid j,\ p\ge p_0}(1-1/p)`$.

## 3. Prices

The file uses signed integer prices in units $`10^{-8}`$, positive except on prefix adjustments. Use the [earlier certificate](../above-four-half/certificate.md) with these modifications.

* A line $`d,a,u,v,h_2,h_3,h_5`$ uses the diagonal inequality from §1 at $`t=u/v`$.
* The 19 prefix masses $`P_i`$ stop at $`i/4`$ for $`1\le i\le19`$. Use the same rounding, step constraints and adjustments $`p,i`$ as before, so the two bounds for $`P_i`$ are $`A(p_i)=(p_i-1)_+/40`$ and $`B(p_i)=p_i/40`$ for $`p_i=\lceil40P_i\rceil\le31`$.
* For $`c>1`$ use $`r_{D,c}=\min(H_D,\lceil H_D U_c\rceil)`$ with $`H_6=20`$, $`H_{30}=24`$. An adjustment with entries $`r,c`$ or $`\mathrm{c},c`$ uses $`D=6`$ or $`30`$ respectively, adding the indicated price times $`U_c`$ to the left and the price times $`(r_{D,c}-1)_+/H_D`$ to the right. Keep the two discretizations separate.
* Lines $`f,b`$ and $`h,b,c`$ use $`D=6`$, with $`c=1`$ on the former. Lines $`a,b,c`$ use $`D=30`$. In every case use $`M_D(b,n,c)`$ on the left, with lower bound $`S_D(z,0)`$ for $`c=1`$ or $`\mathcal D_D(r_{D,c}/(H_Dz))`$ otherwise. At $`r_{D,c}=H_D`$ this last value vanishes as $`z\le1`$.
* Lines $`u,b,k,i`$, $`l,b,k,i`$, $`t,b,k,i`$ use the upper, lower and third residue tests in the table of [the earlier certificate, §2](../above-four-half/certificate.md#2-rows-and-weights) with $`D=6`$. A prefix $`x`$ on any of these three letters gives the same test with $`D=30`$. Use $`M_D,\mathcal D_D,S_D`$ throughout, with the new $`R,\delta,n,z`$ and $`z_0=z`$.

As before, minimize the total right side by taking a separate minimum for each $`(D,c)`$ and combining the prefix terms by the same step recurrence on $`0,\ldots,31`$. These independent minima give a valid lower bound even when both partitions use the same $`U_c`$. The prime probabilities use the integer reciprocal calculation of the earlier certificate for each starting prime separately. With total right side bounded below by $`D_*`$ and weighted left coefficients $`\Lambda_{i,d}`$, we obtain

```math
L\rho\ge D_*-\sum_{i,d}(\Lambda_{i,d}-\pi_d)_+.
```

For the 7,116 prices, [the exact calculation](check_prices.py) gives

```math
D_*\ge\frac{108526406}{10^6},\qquad
\sum_{i,d}(\Lambda_{i,d}-\pi_d)_+<\frac{40401}{10^6}.
```

Thus $`L\rho>108.486005>108.288=LR`$. This contradicts the assumed $`\rho\le R`$. Using the unrounded estimates, the conditional lower bound on $`\rho`$ is at least $`75337504/10^8`$. This last number is used only for the contradiction under that assumption.
