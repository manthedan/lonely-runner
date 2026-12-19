# Counting rays

[Main results and proof index](README.md)

## 1. Candidate means

Fix $`K,\eta`$ and condition on a retained cell, the low residues and the bit as in [the real and finite coordinates](frame.md#2-cells-for-real-and-finite-coordinates). Use the representative windows first, with no margins. Retain only $`k\le K`$ throughout this section. On a primitive ray $`r`$ let $`J_r`$ indicate at least one accepted ordinary candidate, and let $`Z_r`$ count all accepted odd candidates. In the independent model of [the high restrictions](frame.md#3-high-prime-restrictions-on-rays) write

```math
p_r=\mathbb E J_r,\qquad
q_r=\mathbb E[Z_r(1-J_r)].
```

Only $`O_{K,\eta}(1/\alpha)`$ rays can contribute after the low tests. Both individual means are $`O_K(\alpha)`$. Moreover there are bounded numbers $`\lambda_K,\gamma_K`$, allowed to vary with $`N`$ but independent of the conditioning, such that

```math
\sum_r p_r=\lambda_K+o(1),\qquad
\sum_r q_r=\gamma_K+o(1). \tag{7}
```

Here are the counting details. For any nonempty fixed pattern of required candidates on one ray, each prescribing a multiplier $`k\le K`$ and parity $`i`$, the real condition on $`r`$ uses the intersection of $`k^{-1}\mathcal W_i`$ over the pattern, pulled back by (5). Call the area of the intersection before pullback $`A`$. Its pullback has area $`DA`$ and boundary of length $`O_{K,\eta}(\sqrt D)`$ with bounded complexity. The low tests on $`r`$ use the residues of the two rows in [the coordinates](frame.md#1-a-farey-interval-and-its-two-lifts). The proportion $`\beta`$ of primitive residue pairs modulo $`m`$ meeting these tests is independent of the rows. Indeed the two rows together may be completed modulo $`m`$ to an invertible matrix with the prescribed first row and prescribed second row modulo two. Multiplication by this matrix permutes primitive pairs. The first coordinate of a uniform primitive pair has the same local laws as the scalar in the high model. Using just one of the required candidates shows $`\beta\ll_{K,R}1/D_0`$ by ignoring bounded primes and using the $`O_R(1/p^2)`$ discrepancy for $`p>K`$.

The number of primitive rays satisfying the pattern of low and real tests is

```math
c_* D A\beta+O_{K,\eta}(m^2\sqrt D\log(2D)),
  \qquad c_*=\prod_p(1-p^{-2}).
```

Use the residue count of [the sieve](sieve.md#1-counting-with-local-restrictions) on each permitted primitive pair modulo $`m`$, then sum. The same Möbius argument works in this bounded polygonal region at scale $`\sqrt D`$, separated from zero because the horizontal coordinate is positive and bounded away from zero for fixed $`K`$. There are $`m^2\prod_{p\mid m}(1-p^{-2})`$ primitive residue pairs. This gives the claim including its constant. Since $`m=D^{o(1)}`$, the error is $`o(D/D_0)`$, and the single-candidate estimates give the asserted bound on the number of rays.

Expand $`J_r`$ by finite inclusion-exclusion, and expand $`Z_r(1-J_r)`$ the same way. Each nonempty pattern has an acceptance probability in the high model depending just on that pattern and the forbidden sets, bounded by $`O(\alpha)`$. Multiplying these probabilities by the main terms of the primitive counts and summing with the expansion coefficients defines the two numbers in (7). This proves (7) uniformly in the conditioning. They may be made nonnegative by taking their positive parts at cost $`o(1)`$. The same estimates hold with either margin from the cell construction, since the areas in use change by $`O_{K,\eta}(1/T)`$.

## 2. Factorial moments at fixed truncation

Let $`L=\sum_r J_r`$ and $`Z=\sum_r Z_r(1-J_r)`$ now use the actual high tests and the representative windows. For each fixed nonnegative integer $`j`$, with $`(L)_j`$ denoting a falling factorial, their conditional moments satisfy

```math
\mathbb E(L)_j=\lambda_K^j+o(1),\qquad
\mathbb E[Z(L)_j]=\gamma_K\lambda_K^j+o(1). \tag{8}
```

Indeed the first expression uses $`j`$ distinct rays. In the second, the ray of $`Z_r(1-J_r)`$ cannot coincide with any of them. Expand at each participating ray as in §1. Each nonempty pattern on $`h`$ distinct rays has probability within $`o(\alpha^h)`$ of the independent model by (6). The summed error is $`o(1)`$ by the candidate count. In the independent model the sums factor up to $`o(1)`$ by (7), since the individual means are $`O_K(\alpha)=o(1)`$ and the omitted terms repeating a ray have total size $`o(1)`$.

It follows that the conditional law of $`L`$ is within $`o(1)`$ in total variation of Poisson of mean $`\lambda_K`$, and

```math
\mathbb E[1_{\{L=0\}}Z]=
  e^{-\lambda_K}\gamma_K+o(1).
```

Indeed for the mass at a fixed $`i\ge0`$ use the even and odd truncations of

```math
\sum_{j\ge0}(-1)^j\frac{(L)_{i+j}}{i!\,j!}.
```

These are upper and lower bounds by the binomial identity, also after multiplying by $`Z\ge0`$. Apply (8) at fixed truncations and then let them grow, using the bounded means in (7). The first moment bounds the remaining probability tail uniformly. This proves the assertions without assuming convergence of any of the parameters.

The same conclusions, including the two first means, hold using the actual real positions inside the cell. Indeed the number of accepted candidates in the margin strips has conditional expectation $`o(1)`$ by §1 and the one-ray estimate (6). Any change of $`L`$ is bounded by that number, and a change of $`Z`$ by $`K`$ times that number. For the product with the void indicator one may also use Cauchy–Schwarz. The total accepted odd count using the expanded windows has bounded conditional second moment by (6) on two rays, the bound $`K`$ per ray and the candidate count. The probability of any change is $`o(1)`$. This justifies the replacement uniformly.

## 3. Removing the truncations

Use actual positions. For either parity the unconditional expected number of omitted hits with $`k>K`$ is

```math
O(K^{-1/2}+D^{-2}). \tag{9}
```

Indeed $`k=\gcd(v,n)`$ by unimodularity. Dropping parity and requiring just $`d\mid n`$ at a given label with $`d\mid v`$ costs at most $`2C/(Nd)`$ by uniform time in the enclosing window. Hence the expectation is bounded by

```math
\frac{2C}{N}\sum_{d>K}\frac{|V\cap d\mathbb N|}{d}.
```

Use [the divisor count](sieve.md#3-sizes-and-sparsity) through $`D^3`$ with $`\epsilon=1/2`$ and the trivial bound thereafter.

Both raw counts are uniformly integrable. In fact at a fixed cutoff $`K`$ each is at most $`K`$ times the number of distinct centers at the enclosing widths on the labels $`2v`$. The latter has bounded second moment. Its mean is bounded by the raw mean. Its ordered pairs at different centers have probability cost $`O_C(N^{-2})`$ per pair of labels, by summing the overlap kernel on the nonzero center differences over a period. Explicitly for positive speeds $`u,w`$ the center differences have mesh $`1/[u,w]`$ with multiplicity $`\gcd(u,w)`$. The overlap is even and nonincreasing on the positive half-line and has integral $`4C^2/(N^2uw)`$. Omitting zero bounds the mesh sum by $`uw`$ times that integral. The second moment bound follows, and (9) gives uniform integrability by approximation.

The proportion of discarded cells in [the frame construction](frame.md#2-cells-for-real-and-finite-coordinates) is $`O(\eta)+o(1)`$ in probability. For each fixed $`K`$ integrate §2 over the other cells, then let $`\eta`$ tend to zero. The discarded contribution to any of the first moments or to the weighted void is negligible by uniform integrability. Thus without cell restrictions, for the cutoff $`K`$ we have total variation error $`o(1)`$ and

```math
\mathbb E L=\lambda_K+o(1),\qquad
\mathbb E Z=\gamma_K+o(1),\qquad
\mathbb E[1_{\{L=0\}} Z]=e^{-\lambda_K}\gamma_K+o(1).
```

Finally let $`K`$ grow after the limit in $`N`$. The mean difference between $`L`$ and $`X_*`$ is bounded by (9). Also $`Z`$ agrees with $`Y^\circ`$ except where at least one omitted candidate hits, an event of vanishing probability in this order by (9). Both are bounded by $`Y`$, so the difference vanishes in mean by uniform integrability. The same applies to the weighted void since $`1_{\{X=0\}}Y^\circ=1_{\{X=0\}}Y`$. Poisson laws at two means are within their absolute mean difference in total variation, by adding an independent Poisson increment. These observations prove the [theorem](README.md#1-lists-and-theorems).
