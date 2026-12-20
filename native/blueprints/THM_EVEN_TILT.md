# THM_EVEN_TILT

[THM_EVEN_TILT](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [OBJ_EVEN_TILT].** Write $`e(t)=\exp(2\pi it)`$, $`z=e(x)`$ and let $`V=U\cup\{E\}`$ consist of $`n`$ distinct positive integers with the unique even $`E`$. Set $`\delta=1/(n+1)`$, $`P_S(z)=\prod_{u\in S}|1+z^u|^2`$. For any nonnegative integrable weight $`w`$ on $`\mathbb T`$ of mean one put

```math
A=\int_{\|Ex\|\ge\delta}w(Ex)P_U(z)\,dx,\qquad
B_u=\int w(Ex)P_{U\setminus\{u\}}(z)\,dx.
```

A certificate for $`L(V)\ge\delta`$ is

```math
A>4\sin^2(\pi\delta)\sum_{u\in U}B_u. \tag{1}
```

Indeed at time $`1/2+x`$ an odd speed fails only where its factor is below $`4\sin^2(\pi\delta)`$. The same certificate works with every $`B_u`$ restricted to the safe domain of $`A`$.

**Step 2 [1].** For every sufficiently large $`n`$ there is a pairwise coprime $`V`$ with $`2\operatorname{lcm}(1,\ldots,n)\mid E`$, at least $`7n/10`$ speeds above $`n E`$, and $`L(V)\ge1/7`$, on which **both** the minimum trigonometric degree and the infimum of total variation of a weight satisfying (1) are $`\exp(\Theta(n))`$. More precisely, for some absolute $`c>0`$,

```math
A\le e^{-cn}\max_u B_u \tag{2}
```

if $`\operatorname{Var}w\le e^{cn}`$ or if $`w`$ is nondecreasing in $`\|\theta\|`$ on the circle. Here $`e^{-cn}`$ denotes the real exponential. In particular even arbitrary nonnegative mixtures of powers of $`|1-e(\theta)|^2`$ fail. For the variation test with restricted $`B_u`$, take $`w`$ supported on $`\{\|\theta\|\ge\delta\}`$ and measure its variation after normalization there.

**Step 3 [lock the variable $`x`$].** Put $`m=\lfloor3n/4\rfloor`$, $`f=n-1-m`$, and $`P=\lfloor\exp(\eta n)\rfloor`$ for a sufficiently small absolute $`\eta>0`$. We construct $`f`$ pairwise coprime integers $`a`$ in $`[P,2P)`$, each prime to all integers through $`n`$. For their set $`C`$ and every $`S`$ obtained by at most one deletion, require

```math
\int_{\|x\|>1/(16P)} P_S(e(x))\,dx\ \le\
P^{-2}\int P_S(e(x))\,dx. \tag{3}
```

Choose candidates uniformly among integers in the interval prime to $`M=\prod_{p\le n} p`$ (products indexed by primes).

**Step 4 [3].** Uniformly for $`\|x\|>1/(16P)`$,

```math
\mathbb E_a |1+e(a x)|^2\le4(1-\rho)
```

for an absolute $`\rho>0`$ once $`n`$ is large at fixed $`\eta`$. Indeed choose $`x=A/b+\xi`$ with $`(A,b)=1`$, $`1\le b\le\sqrt P`$, $`b|\xi|\le 2/\sqrt P`$ by pigeonhole. For each $`d\mid M`$ sum $`e(a x)`$ over multiples $`a`$ of $`d`$ in the interval. This is

```math
\frac{\mathbf1_{b\mid d}}{d}\int_P^{2P}e(t\xi)\,dt
  +O(\sqrt P).
```

When $`b\nmid d`$ use the geometric sum bound $`O(b)`$ for the rational part and partial summation at cost $`1+2\pi P|\xi|`$. Otherwise use the same variation bound on the mesh discrepancy.

**Step 5 [4].** Inclusion-exclusion therefore gives

```math
\mathbb E_a e(a x)
  =\frac{\mu(b)\mathbf1_{b\mid M}}{\varphi(b)}
\int_1^2 e(P\xi t)\,dt+o(1).
```

Indeed $`2^{\pi(n)}=P^{o(1)}`$ from the elementary $`O(n/\log n)`$ prime count by dyadic binomial bounds, and $`\varphi(M)/M\ge1/n`$ by telescoping. For $`b\ge3`$ the main term has modulus at most $`1/2`$. For $`b=1,2`$ and $`|P\xi|\ge1/16`$ the integral has modulus bounded away from one by continuity and decay. Otherwise $`b=2`$ and the main term has negative real part. This proves Step 4.

**Step 6 [3–5].** Sample $`f+\lceil n/\sqrt{\log n}\rceil`$ candidates independently. With high probability one may discard down to $`f`$ distinct pairwise coprime entries. Indeed for $`p>n`$ prime the chance $`p\mid a`$ is at most $`1/p+P^{-1+o(1)}`$ by the same inclusion-exclusion. Summing squares to $`2P`$ gives $`O(1/(n\log n))`$ by dyadic prime counts. Delete one per offending pair and use Markov.

For each of $`\exp(o(n))`$ possible remaining index sets $`S`$ of size $`f`$ or $`f-1`$, the expected left side of (3) is at most $`4^{|S|}(1-\rho)^{|S|}`$. The integral on the right before the factor $`P^{-2}`$ is $`\gg4^{|S|}/(P\sqrt n)`$ using $`\|x\|\le1/(100P\sqrt n)`$. Thus (3) holds simultaneously with high probability by Markov if $`3\eta<\rho/5`$. Fix one such choice, with $`\eta<1/100`$.

**Step 7 [6].** Put $`U=C\cup\{u_j=2^j E+1:0\le j<m\}`$. Choose $`E>m+\sum_{a\in C}a`$ divisible by $`2\operatorname{lcm}(1,\ldots,n)`$ and every prime factor of the differences $`2^j-2^k`$ for $`j\ne k`$ except primes dividing members of $`C`$. At these latter primes $`p>n`$, prescribe $`E`$ avoiding $`0`$ and $`-2^{-j}`$ for all $`j`$, possible by the count. The Chinese remainder theorem supplies $`E`$. Then the list is pairwise coprime, since any common prime of two $`u`$'s must divide the difference of powers of two. It has the claimed tail, and time $`1/2+1/(3E)`$ gives clearance at least $`1/6-1/(3E)`$.

**Step 8 [7].** Put $`\theta=E x`$, $`y=e(\theta)`$ and

```math
F(y,z)=\prod_{0\le j<m}(1+z y^{2^j})
  =\sum_{b<2^m} y^b z^{\nu(b)}
```

where $`0\le b`$ and $`\nu(b)`$ counts binary ones. In $`A,B_u`$ we can integrate $`\theta,x`$ **independently** with the corresponding factors $`|F|^2P_C`$ or their deletions. Indeed averaging over $`E x=\theta`$ equals integrating the residual Laurent polynomial in $`z`$ of degree below $`E`$. Divide all integrals by $`\int P_C`$. The resulting probability in $`x`$ has at most $`P^{-2}`$ mass outside the central interval in (3). If a member of $`C`$ is omitted both total and tail bounds persist, since adding a factor at least doubles the mean by nonnegative coefficients.

**Step 9 [8].** Put $`W=\|w\|_\infty`$. The normalized numerator satisfies

```math
A\ll n^2 W(1+2^m m^2/P^2). \tag{4}
```

On the safe domain $`|1-y|\gg1/n`$. Integrate $`|(1-y)F|^2`$ first over all $`\theta`$. The end coefficients have modulus one. The others have modulus $`\le m|1-z|`$ by adjacent binary counts. Under (3), the mean square of $`|1-z|`$ is $`O(P^{-2})`$.

**Step 10 [8].** Write $`F_{-i}`$ for $`F`$ without the factor indexed by $`i`$. For any $`i\ge0`$ with $`2^i\le P^{1/3}`$, whenever

```math
\theta=(2l+1)/2^{i+1}+r,\qquad |r|\le 2^{-m}/100,\quad
\|x\|\le 1/(16P),
```

one has $`|F_{-i}|\gg2^{m-i}`$. Indeed the product before $`i`$ at $`r=x=0`$ has modulus $`2/|1-y|\ge1`$ by binary telescoping there. Perturbing changes it by $`O(2^i(i/P+2^i2^{-m}))=o(1)`$ using the expansion in Step 8. After $`i`$ the factors have moduli $`2|\cos\pi(x+2^j r)|`$. The sum of the squared arguments is bounded and the largest is below $`1/10`$, giving the asserted product.

**Step 11 [9–10].** If $`\operatorname{Var} w\le P^{1/5}`$, then $`W\le1+P^{1/5}`$. Choose $`i`$ with $`P^{1/3}/2<2^i\le P^{1/3}`$. For fixed $`r`$ as in Step 10, the sum of $`w`$ at the $`2^i`$ equally spaced centers with offset $`r`$ is at least $`2^i-\operatorname{Var} w`$, by comparing on each grid interval. Therefore $`B_{u_i}\gg 4^{m-i} 2^{i-m}=2^{m-i}`$. Comparing (4) gives (2). A nonnegative trigonometric polynomial of degree $`d`$ and mean one has variation at most $`2\pi d(d+1)`$ by bounding each coefficient by one, proving the degree lower bound too.

**Step 12 [9–10].** For nondecreasing weights in $`\|\theta\|`$ it suffices by integration of superlevel sets to check the indicator of each interval centered at $`1/2`$, without normalization. For half-length $`\ge 2^{-m}/100`$ use Step 10 at $`i=0`$ to get $`B_{u_0}\gg 2^m`$, sufficient by (4). Otherwise the same lower bound before integrating $`\theta`$ is $`\gg4^m`$. But $`|1+zy|=O(1/P)`$ in that interval at central $`x`$, and elsewhere we use $`|F|\le2^m`$ with (3). Thus the pointwise numerator after $`x`$ integration is $`O(4^m/P^2)`$. In both cases (2) follows using the **same** $`u_0`$.

**Step 13 [upper, uses 8].** Choose $`q`$ a power of three in $`[n^{1/4},3n^{1/4})`$ and $`\theta_*=1/q`$. For $`|\theta-\theta_*|\le 2^{-3m}`$, each $`|1+y^{2^j}|`$ is $`\ge 3/(2q)`$ by odd denominators and the perturbation bound. Also

```math
|F(y,1)|=\left|\frac{1-y^{2^m}}{1-y}\right|\gg1/q.
```

At central $`x`$ all factors thus have modulus $`\ge1/q`$, including those from $`C`$ since $`a<2P`$, and $`|F(y,z)|\gg1/q`$ by relative perturbation $`O(mq/P)`$.

**Step 14 [13].** Uniformly over **all** $`z`$ on the circle and these $`\theta`$, $`|F|`$ and every $`|F_{-i}|`$ are $`\exp(o(n))`$ at most. At $`\theta_*`$, successive powers of two run over all units modulo $`q`$, since $`4^{3^k}-1`$ has exact 3-adic valuation $`k+1`$ by cubing. Each full period of $`2q/3`$ consecutive factors thus gives

```math
\prod_{b\bmod q,\ (b,q)=1}(1+z\,e(b/q))
  =1+(-z)^{q/3}+(-z)^{2q/3}
```

by removing the multiples of three. Bound this by three and the at most two incomplete periods trivially. The allowed perturbation of $`\theta`$ changes the full or deleted products by $`O(m2^{-m})`$ by telescoping.

**Step 15 [8,13–14].** Use $`w`$ proportional to $`(1+\cos(2\pi(\theta-\theta_*)))^{2^{10m}}`$. Its mass outside the Step 13 interval is at most $`\exp(-2^{3m})`$ by the quadratic cosine bound and comparison within $`2^{-5m}`$ of the center. That interval is safe. Thus $`A\gg1/q^2`$. On the central $`x`$ portion of that interval each deletion costs at most a factor $`q^2`$. Outside that $`x`$ portion, Step 14 and (3) cost at most $`P^{-2}\exp(o(n))`$ in any deletion integral, including a deletion in $`C`$. Outside the interval in $`\theta`$ even $`4^m`$ times the mass is negligible. Hence $`B_u\le q^2 A+o(A)`$ uniformly. Since $`n q^2\sin^2(\pi\delta)=o(1)`$, (1) holds. This proves both upper bounds. For the restricted convention cut this weight down to the safe domain and renormalize, retaining at most exponential variation.


**Step 16 [restricted polynomial convention].** The degree lower bound also applies if one starts with a nonnegative polynomial of degree $`d`$ and restricts all integrals to the safe domain. Symmetrize in $`\theta`$ by $`x\mapsto-x`$, preserving every integral. The even weight is $`Q(\cos(2\pi\theta))`$ for a polynomial $`Q`$ on $`[-1,\cos(2\pi\delta)]`$, an interval of length at least one. There $`\|Q'\|_\infty\ll(d+1)^3\|Q\|_\infty`$ by rescaling to $`[-1,1]`$ and expanding in the polynomials $`T_j(\cos v)=\cos(jv)`$. Each coefficient is at most twice the supremum by cosine orthogonality, and $`|T_j'|\le j^2`$ since $`|\sin(jv)|\le j|\sin v|`$. Nonnegativity therefore bounds the supremum by $`O((d+1)^3)`$ times the restricted mean, using $`|d\cos(2\pi\theta)/d\theta|\le2\pi`$. There are $`O(d+1)`$ monotonic pieces. Even after cutting down and renormalizing this gives total variation $`O((d+1)^4)`$ and Step 11 applies.

**Step 17 [checks].** The exact [oracle](../oracle.py) replays 150 projection factors in Step 5, 55 dyadic omission identities at the centers, 84 cyclotomic coefficients through order 81, the CRT constructions at sizes 5 through 16 and 180 independent averaging identities for products with even powers through three, including all single odd-factor deletions.
