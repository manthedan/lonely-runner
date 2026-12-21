# More congruence inputs in the diagonal test

[Main results and proof index](README.md)

[Diagonal theorem](diagonal.md) · [Exact arithmetic](check_profiles.py)

## 1. A set of primes with positive unit density

Allow all primes from a fixed set $`P`$ in the test assumption of the diagonal theorem, to arbitrary depth. That is, replace the residue in (2) by a residue modulo any fixed integer supported on $`P`$, still allowing this integer to vary with the finite list and accuracy. Assume

```math
H_P=\prod_{p\in P}(1-1/p)>0,
```

which permits infinite sets with summable prime reciprocals. Use the horizontal density $`F`$ on the real coordinate times $`\mathcal A_P=\prod_{p\in P}\mathbb Z_p`$, with the natural Haar probability. Let $`\alpha`$ be uniform on the units of $`\mathcal A_P`$.

**Theorem.** In this setting [the diagonal inequality (4)](diagonal.md#2-diagonal-inequality) still holds. In particular for every $`p\in P`$ the limiting lower fraction exceeds $`.801 H_{P\setminus\{p\}}`$. For example with $`P=\{p,q\}`$ and $`q\ge17`$ it exceeds $`.753`$. If the residue is restricted to a fixed squarefree modulus of two primes of any sizes, the fraction exceeds $`.774`$.

The proof of the diagonal inequality uses the same approximation argument in §§2–3, with $`\mathcal A_P`$ instead of $`\mathbb Z_p`$. For a primitive column, the density on $`\mathcal A_P`$ lies between $`\prod_{p\in P} p/(p+1)`$ and $`\prod_{p\in P}(1-1/p^2)^{-1}`$ by the first-coordinate law for primitive pairs. Both are positive and finite. Multiplication by a fixed positive integer $`m`$ costs at most $`m`$ in the upper density bound and preserves a positive lower bound on its image. This proves all the marginal and chart comparisons of those sections.

In §4 take $`\alpha`$ as above and independently take $`\gamma`$ uniform in $`\prod_{p\in P}p^{L_p}\mathbb Z_p`$, where the $`L_p`$ are nonnegative and finitely supported. Keep all other primes unchanged. This is an absolutely continuous ordinary change since the $`\alpha`$ event has positive measure. For each fixed $`m>0`$, the law of $`m\alpha+n\gamma`$ has density at most $`m/H_P`$ uniformly over the exponents. Its support lies in $`\gcd(m,n)\mathcal A_P`$. In the comparison (10), take the exponents sufficiently large for the modulus used by the chosen approximation. This proves the same comparison once the uniform tail bound below is checked.

### Uniformity in all the exponents

At almost every $`J\in\mathcal A_P`$ the exponents $`e_p=v_p(J)`$ are finite and only finitely many are positive by summability. For $`n=0`$ the condition is $`v_p(m)=e_p`$ for all $`p\in P`$. Put $`d=\prod_{p\in P}p^{e_p}`$. The joint density is at most $`d/H_P`$ and the number of possible $`m\asymp x`$ is at most $`O(x/d)`$. These terms contribute a bounded amount to the double sum of [the tail estimate (11)](diagonal.md#a-uniform-tail-bound), and the same count proves the integrability used at the end of §5 with weights $`1/m`$.

For $`n\ne0`$ fix $`r_p=v_p(n)`$. A necessary condition and a density bound are

```math
b=\prod_{p\in P} p^{\min(e_p,L_p+r_p)}\mid m,
  \qquad
\rho_{m,n}(J)\le b/H_P.
```

Indeed when $`v_p(m)<L_p+r_p`$ one requires $`e_p=v_p(m)`$. Otherwise one requires $`e_p\ge L_p+r_p`$ and has uniform measure on that subgroup. These formulas also hold on the infinite product by the coordinate laws.

For a fixed $`n`$ at most $`O(x/b)`$ possible $`m`$ occur. Summing over $`O(x)`$ nonzero $`n`$, with the weights $`O(1/x^2)`$ in (11), proves a bound $`O(1/H_P)`$. In fact this last counting argument works also for $`n=0`$ with $`v_p(0)=\infty`$. This completes the proof of the diagonal inequality.

## 2. Weights for full prime powers

Use the notation of [the weight calculation](weights.md). For almost every $`J`$ write $`d=\prod_{p\in P}p^{v_p(J)}`$. The coefficient of $`F(x,J)`$ in the weighted integral is

```math
W_P(x/d),\qquad
W_P(y)=\frac1{H_P}\sum_{r:\ p\nmid r\ \forall p\in P}\frac{f(r/y)}r.
```

Indeed the possible multipliers in (4) are $`m=dr`$ and $`m\alpha`$ has density $`d/H_P`$ on its valuation class. For any $`p\in P`$ we have $`W_P\le W_p/H_{P\setminus\{p\}}`$. Scale the one-prime weight by $`H_{P\setminus\{p\}}`$ to obtain the stated bound using the one-prime certificate, whose exact comparisons give strictly more than $`.801`$.

## 3. Two primes to the first power

Let $`Q=pq`$ with $`p,q`$ distinct primes. Suppose (2) only needs residues modulo $`Q`$. By (7) the full horizontal density on $`\mathbb Z_p\times\mathbb Z_q`$ depends just on $`J\bmod Q`$. Indeed it is the $`L^1`$ limit of such functions on every bounded box. The diagonal inequality can therefore be used with $`\alpha`$ a uniform unit modulo $`Q`$.

For $`d\mid Q`$, put $`h=Q/d`$ and $`H(h)=\varphi(h)/h`$, with $`H(1)=1`$. The event $`\gcd(J,Q)=d`$ has probability $`H(h)/d`$. In the weighted integral on this event the coefficient is

```math
W^{(h)}(x/d),\qquad
W^{(h)}(y)=\frac1{H(h)}
\sum_{(r,h)=1}\frac{f(r/y)}r.
```

Here the eligible $`m`$ are $`dr`$ with $`(r,h)=1`$. The congruence $`m\alpha`$ is then uniform on this whole event. Using $`F\le1`$ and changing $`x`$ to $`d y`$ gives the mass lower bound

```math
D-\sum_{h\mid Q} H(h)
\int_0^\infty (W^{(h)}(y)-1)_+\,dy. \tag{1}
```

If either prime is at least 31, §2 already gives more than $`.801\cdot30/31>.774`$. For the remaining 45 pairs use a single test with $`R=2`$, denominator 100 and the following consecutive weights using [the bin convention](weights.md#2-checking-the-weights).

```math
\begin{gathered}
7,10,12,17,18,24,29,30,33,41,45,50,50,56,69,\\
71,73,75,76,78,76,77,71,71,68,67,59,58,48,45.
\end{gathered}
```

The discrepancy in the normalized count through $`u`$ of integers prime to $`h`$ is at most six. For $`h`$ with two primes use inclusion-exclusion and note that the two positive and two negative floor errors have combined absolute value at most two before division by $`H(h)\ge1/3`$. For $`h=1`$ or prime the earlier bound one applies. Use six times the variation in the tail test and the same exact breakpoint sweep with the coprimality condition in the finite range. The [checker](check_profiles.py) verifies that (1) exceeds $`.774`$ in all cases. The smallest result is greater than $`.77466`$, at $`Q=15`$.
