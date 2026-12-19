# A process occupying every congruence class

[Main results and proof index](README.md)

## 1. Unit tags

Use [Theorem 1](README.md#2-a-covering-law) and suppose in addition that $`v/A`$ on $`Y`$ lies in a fixed compact range in $`(0,\infty)`$. Suppose that for every fixed $`p\in\mathcal P`$,

```math
\#\{v\in Y:\nu_p(v)\ne b_{p,N}\}=o(N). \tag{11}
```

Thus $`u_p`$ is a unit at almost every fast root, by the first moment bound. Put $`K=\prod_{p\in\mathcal P}\mathbb Z_p`$, with Haar probability $`d\lambda`$.

**Corollary 2.** There is a stationary simple process of points $`(s,x,\lambda)`$ on the real line with marks $`x\in(0,\infty)`$ in the given compact range and $`\lambda\in K`$. Its intensity is $`ds\,\alpha(dx)\,d\lambda`$ for a finite measure $`\alpha`$, and its factorial pair measure is the square of the intensity. For every positive integer $`d`$ supported on $`\mathcal P`$ and every residue $`r\bmod d`$, the following hold.

* Keep the points with $`\lambda\equiv r\bmod d`$, which means $`\lambda-r\in dK`$. Replacing $`(s,x,\lambda)`$ there by $`(s/d,x,(\lambda-r)/d)`$ gives the original law.
* Almost surely the kept points cover the entire real line by the intervals $`[s-d/x,s+d/x]`$, simultaneously over $`d,r`$.

The mean number of such intervals containing a fixed point, the same for all $`d,r`$, is

```math
m=\int\frac{2}{x}\,\alpha(dx)
  =\lim_N\frac2N\sum_{v\in Y}\alpha_v(Y). \tag{12}
```

The limit is taken on the subsequence specifying $`X`$, and $`\alpha_v(Y)`$ is the fraction of numerators for which $`v`$ is the least speed of $`Y`$ at that center. Equally one can use the election in $`H\cup Y`$ and sum over $`Y`$.

## 2. The mark of a cluster

At every fast cluster, almost surely all roots have the same ratios

```math
\lambda_p=a_p/u_p\qquad(p\in\mathcal P).
```

This is first true in the original limit $`X`$. At finite $`N`$ the ratio at the shared rational center $`z`$ is $`p^{b_{p,N}}(\beta_p-z)`$, independent of the root. The assertion passes on compact windows with unit tags by [grouping at equal times](../poisson-separation/arithmetic.md#1-joint-limits), then by exhaustion over the windows and primes. Since the full cluster intensity is unchanged in $`\widetilde X`$, the assertion holds there too.

In $`\widetilde X`$ retain a cluster precisely when it has some root with $`a\in\widehat{\mathbb Z}`$. At the retained cluster let $`x`$ be the **smallest** speed label of such a root, and use the common tuple $`\lambda\in K`$. Integrality at primes of $`\mathcal P`$ holds for all or none of the roots at this time. The retained count has finite mean in bounded real intervals, by the raw intensity bound and the compact speed range. The deterministic projection of the cluster intensity and its product gives the intensity and factorial pair measure of the new process. Real stationarity supplies the Lebesgue factor. The integral shears preserve the selected speed and translate $`\lambda`$. On every finite set of primes this gives the Haar law independent of $`x`$ by uniqueness of translation-invariant measure. Exhausting these sets gives the claimed product.

The mean in (12) counts ordinary hits of distinct clusters. It agrees with the corresponding mean in $`X`$ by equality of cluster intensities. In the original finite lists the mean of the distinct-center count on $`Y`$ is precisely the expression on the right of (12). It converges by the compact grouping and bounded second moments, using the enclosing fixed window and the zero boundary mass of the hit test. To include $`H`$ in the election, first restrict $`H`$ to a compact range at its scale. The widths lost at common centers are at most $`O(B/A)`$ times the total ordinary length on $`H`$. Indeed the shorter of the two largest interval lengths at a common center has at most this ratio to the larger one. Omitted slow labels can cost only $`2/N`$ each in lost winning length from $`Y`$, since that loss is inside their intervals. Increase the compact range to obtain the asserted equality.

## 3. Restriction to a class

Apply the integral shear with parameter $`-r`$ at every prime of $`\mathcal P`$, followed by dilation by $`1/d`$. On the retained process the integral translation of all coordinates preserves its law, by invariance on finite projections. More explicitly, for the shear take first the primes dividing $`d`$ together with any finite set of other primes being read, using zero elsewhere. After dilation a root is integral exactly when it was integral and the original common tuple was $`r\bmod d`$. At primes outside $`\mathcal P`$ the dilation is a unit. No formerly unselected cluster can enter this test. Thus the same smallest speed is used at kept points. The transformation on every finite set of recorded coordinates is the one in the first assertion of the corollary, proving equality in law. The coverage assertion follows by applying this law to ordinary coverage, or directly from (3) and (4). The intersections over $`d,r`$ are countable.

## 4. Simultaneous count constraints

For a modulus and residue as in Corollary 2 let $`N_{d,r}(t)`$ count the kept intervals containing $`t`$. Then $`N_{d,r}(t)\ge1`$ almost surely for **all** $`d,r,t`$ simultaneously. At each fixed $`t`$ its mean and variance are both $`m`$. For another modulus $`e`$ and residue $`r'`$ the exact covariance is

```math
\begin{aligned}
  &\operatorname{Cov}(N_{d,r}(t),N_{e,r'}(u))\\
  &\qquad=\frac{\mathbf1_{\{r\equiv r'\bmod\gcd(d,e)\}}}
    {\operatorname{lcm}(d,e)}
    \int\left|[t-d/x,t+d/x]\cap[u-e/x,u+e/x]\right|\,\alpha(dx).
\end{aligned} \tag{13}
```

Indeed the terms from distinct points cancel by the pair formula, and the same-point term has the stated residue probability by the Chinese remainder theorem. In particular the covariance at a common location is $`m\gcd(d,e)/\max(d,e)`$ for compatible residues and zero otherwise.

For example, suppose $`\mathcal P`$ contains all primes and fix an arbitrary residue $`r_d`$ and location $`t_d`$ for each $`d`$. Then

```math
\mathbb E\left|\frac1L\sum_{d=L+1}^{2L}N_{d,r_d}(t_d)-m\right|^2
  \ll m\,\frac{\log(2L)}{L}. \tag{14}
```

Use (13), take the intersections at most the shorter length, and bound the sum of $`\gcd(d,e)`$ by $`\sum_{j\le2L}j\lfloor2L/j\rfloor^2`$. If $`m<2`$, at least $`(2-m-o(1))L`$ of these prescribed boxes have exactly one point with probability tending to one, using $`\mathbf1_{\{n=1\}}\ge2-n`$ for positive integers and (14). The estimate means the lower bound holds with any sufficiently slowly vanishing error.

When all limiting speed labels equal the same value $`x_0`$, multiply time by $`\alpha(\{x_0\})`$ to normalize the intensity to one. This factor is positive by coverage. The process must then hit every residue modulo $`d`$ in **every** real interval of length $`md`$. At the same time, in expected ordered pairs at distinct points, the two marks have independent Haar probabilities and the two times have product Lebesgue measure.
