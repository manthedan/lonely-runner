# Extracting the path graphs from large sums

## 1. Sampling and blocks

Use the hypotheses and loss convention of [the path obstruction](paths.md#1-the-obstruction), including $`X=N H/D_0`$ and $`b\asymp_* H`$. For a list of at most $`N`$ distinct positive integers $`x\lesssim X`$ and weights $`|f_x|\lesssim1`$ write

```math
F(\theta)=\frac1N\sum_x f_x e^{2\pi i x\theta},\qquad
\mathcal G(t)=
  \left(\sum_{j\bmod b}
  \left|\sum_m c(m) F(m(t+j)/b)\right|^2\right)^{1/2},
```

with $`c(m)`$ of size $`\lesssim1`$ on $`m\asymp_* H`$, supported on $`(m,b)\lesssim1`$. Use grid-angle samples $`t`$ from the $`K`$ separated points in that obstruction. We require

```math
\mathcal G(t)\gtrsim A_0,\qquad
K A_0^2\asymp_* H^3/D_0. \tag{1}
```

All the arguments allow passage to $`\gtrsim K`$ of the points and simultaneous reversal of signs of the multipliers by conjugation.

For $`1\lesssim P\lesssim H`$, let $`\mathcal V(s)`$ be a sum of the same form as $`\mathcal G`$, with multiplier support on $`e\asymp_* H/P`$ and any weights of size $`\lesssim1`$. Then on a partition of the circle into bins of length comparable to $`P/X`$,

```math
\sum_{\mathrm{bins}}\sup \mathcal V(s)^2
  \lesssim H^3/(D_0 P^2). \tag{2}
```

Indeed on the whole original circle the squared integral of the scalar sum is $`\lesssim H/(P N)`$ by Parseval and the divisor bound on representations of $`e x\ne0`$. Sum all lifts in $`s`$ to multiply the integral by $`b`$. The squared-integral bound for the derivative on lifts has the extra factor $`\lesssim(X/P)^2`$, since $`e x/b\lesssim X/P`$. On each bin bound the supremum over $`s`$ by the sums on the individual lifts, using the mean square plus the squared bin length times the mean square of the derivative, up to absolute constants. This proves (2) as in [the original sampling proof](../one-grid/projected.md#2-sampling). With $`P=1`$ the right side can also include the factor $`\#\operatorname{supp} c/H`$ by the same calculation. The bounds imply the corresponding estimates at the separated samples for $`P=1`$, since each bin contains subpower many such samples.

Suppose that

```math
c(m)=\sum_{d e=m} c_1(d)c_2(e)
```

with coefficients of size $`\lesssim1`$ supported at $`d\asymp_*P`$, $`e\asymp_* H/P`$, and $`(d,b)\lesssim1`$ throughout. Then (1) implies

```math
A_0\lesssim\sum_{d\in\operatorname{supp} c_1}
\mathcal V(dt)
```

using $`c_2`$.

Indeed the lifted arguments use residues $`dj`$ up to a translation, each with subpower multiplicity. Apply the triangle inequality over $`d`$.

Choose a dyadic $`\ell`$ so that $`\gtrsim K`$ points have $`\gtrsim\ell`$ choices of $`d`$ with $`\mathcal V(dt)\gtrsim A_0/\ell`$. This uses only logarithmically many dyadic possibilities by the polynomial upper bounds on magnitudes and the lower bound in (1). The number of bins of (2) required is

```math
\lesssim K\ell^2/P^2.
```

Thus these edges supply a graph of the required type at size $`P`$. For a fixed number of such factorizations of a given sum we may extract all graphs in succession, retaining $`\gtrsim K`$ points. A graph previously selected can simply be restricted to the new points.

## 2. Separating prime supports

Take the first sum with weights

```math
c(m)=\psi(m/H)\,c_0(m)\prod_{p\mid m} c_p.
```

Here $`p`$ runs over primes, $`|c_p|\le2`$, and $`\psi`$ is smooth, supported on $`y\asymp_*1`$ with each fixed derivative $`\lesssim1`$. The weight $`c_0`$ is a subpower sum of divisibility tests $`1_{h\mid m}`$ with coefficients $`\lesssim1`$. As in §1 we require support on $`(m,b)\lesssim1`$.

We show that (1) supplies a fixed finite collection of graphs with pairwise disjoint prime supports, each consisting only of primes or having scale $`\lesssim H^\delta`$, and with product of the scales $`\asymp_*H`$. Here $`\delta`$ is as in [Paths §1](paths.md#1-the-obstruction). Every prime used in the graphs has $`c_p\ne0`$.

We restrict first to divisibility tests $`h\lesssim1`$. Indeed the sum of all tests with $`h`$ above a sufficiently large subpower uses only $`\lesssim H/\min h`$ multipliers, where the losses can be fixed before choosing that subpower. By (2) with its support factor, this part gives negligible total square on the samples compared with $`K A_0^2`$. Similarly remove $`m`$ having $`d^2\mid m`$ for a $`d`$ above a sufficiently large subpower, using $`\sum_{d>M} d^{-2}\ll1/M`$. We can implement this latter removal by discarding $`m`$ for which the largest square divisor has square root above the specified cutoff. Its entire part $`s`$ composed of prime powers with exponent at least two is then subpower, since that part is at most the cube of the square root of the largest square divisor.

Throughout keep an explicit restriction to $`(m,b)\lesssim1`$ using the original support bound. By the triangle inequality and pigeonholing on the points, we can fix one $`h`$, one value of $`(m,b)`$ and one $`s`$ while retaining (1) up to subpowers at $`\gtrsim K`$ points. Thus $`m=s n`$ with $`n`$ squarefree and coprime to $`s`$. The conditions $`h\mid m`$ and $`(m,b)=v`$ first require the squarefree integer

```math
n_0=\frac{\operatorname{lcm}(h,v)}
{(\operatorname{lcm}(h,v),s)}
```

to divide $`n`$, discarding impossible terms. Then $`n=n_0 n'`$, and the remaining condition on $`n'`$ is squarefreeness and coprimality to $`s n_0 b`$. Indeed $`(s n_0,b)=v`$ on any feasible term. The prefactor $`s n_0`$ is subpower. Retain the local weights $`c_p`$ on $`n'`$.

Each prime divisor of $`n'`$ above $`H^{\delta/2}`$ forms a single block. List the other primes increasingly and group them into blocks greedily, ending a block as soon as its product reaches $`H^{\delta/2}`$. Thus each such product is at most $`H^\delta`$, and there may be one final smaller block. There are $`O_\delta(1)`$ blocks. Use the smaller primes first, then the single large primes also in increasing order. Separate into the bounded number of possible block patterns, including whether a final smaller block occurs, and into dyadic ranges of their products.

Here are details ensuring factorization across the blocks. Within a small-prime block the size condition, including the product before its last prime, concerns that block alone. Across adjacent blocks $`u,v`$ impose

```math
P^+(u)<P^-(v)
```

where $`P^+`$ and $`P^-`$ denote largest and smallest prime factors. This is the indicator of a positive difference $`P^-(v)-P^+(u)`$ of two integers. It is a sum of products of factors of modulus one, with sum of absolute coefficients $`O(\log H)`$, by finite Fourier expansion of an interval on a cyclic group of size $`\lceil H^4\rceil`$. Indeed all the primes are at most $`H^2`$ eventually and the normalized coefficients are $`O(1/(1+|j|))`$ at frequencies $`j`$ represented in the central interval, by geometric summation.

Separate $`\psi(m/H)`$ as well by Fourier inversion in $`\log(m/H)`$. The transformed function has integrable norm $`\lesssim1`$, using the bounds on the support and two derivatives. Keep dyadic choices only if the product of the scales, including $`s n_0`$, is $`\asymp_* H`$, since all other terms vanish before separation.

For a chosen pattern of $`r`$ blocks, independently color every prime uniformly by $`1,\dots,r`$. Each block uses only primes of its own color, and we multiply the local weight of each such prime by $`r`$. Averaging recovers the exact ordered sum because its blocks use distinct primes. This identity can be imposed before separating the order indicators. At fixed colors even after separating the indicators the prime supports remain disjoint. All resulting block weights are $`\lesssim1`$, since for fixed $`A`$ and polynomially bounded positive integers $`m`$ we have $`A^{\omega(m)}\lesssim1`$ by the divisor bound, where $`\omega(m)`$ counts distinct primes.

It follows that our sum is an average of sums with product weights across these blocks, with total absolute coefficient mass $`\lesssim1`$ including the dyadic choices and fixed prefactor. Each term after the separations has full integer multiplier weights $`\lesssim1`$, since disjoint prime colors determine the factorization after dividing out $`s n_0`$. Apply the triangle inequality to the sum of the norms over the $`\gtrsim K`$ points with (1). We may fix one term, including the colors, with sum of its norms $`\gtrsim K A_0`$. By (2) at $`P=1`$ its squared norms sum to $`\lesssim K A_0^2`$. By Cauchy there are $`\gtrsim K`$ points where this term has norm $`\gtrsim A_0`$.

Take limits of the exponents of the block sizes on a subsequence. Invoke §1 on this one term for each block of positive exponent, using its product $`d`$ as the first factor of the convolution and all other factors including $`s n_0`$ as the second. These graphs have all the stated properties, since the dropped scales and $`s n_0`$ together are subpower. This proves the assertion.

## 3. A separate prime block

Suppose $`D_0=1`$. Use another sum as in §1 on a second list, with the same lower bound (1) on all the selected points. Its weights are

```math
\psi(n/H)c_0(n)
\sum_{\substack{\pi\in\mathcal P\\\pi\mid n}}
v_\pi,
```

where $`\mathcal P`$ is a set of primes in $`[H^\gamma,H^\delta]`$, $`0<\gamma<\delta`$, with $`|v_\pi|\lesssim1`$ and all $`c_\pi=0`$ in §2 at these primes. Suppose the primes are coprime to $`b`$ and $`c_0(\pi e)=c_0(e)`$ for all these primes. As before take $`|c_0|\lesssim1`$ supported on $`(n,b)\lesssim1`$ and smooth $`\psi`$ as there.

Write $`n=\pi e`$, allowing all indicated representations. Restrict $`\pi`$ to dyadic ranges of size $`\Pi`$. Separate the smooth function by Fourier inversion in the logarithm as before, keeping a range $`e\asymp_* H/\Pi`$ large enough for each dyadic choice. Exactly as in §2, the triangle inequality and (2) with $`P=1`$ give a single choice retaining (1) at $`\gtrsim K`$ points. Indeed each term has subpower weights on integers after summation over the representations, by the divisor bound. Now §1 gives a graph of scale $`\Pi`$ using only primes in $`\mathcal P`$.

## 4. The contradiction

In each of the following cases (1) is impossible on points satisfying the occupancy assumption of [Paths §1](paths.md#1-the-obstruction).

* In §2, take $`D_0`$ growing at least as a fixed power of $`H`$. The graphs of §2 alone have product scale $`\asymp_*H`$ and $`K\lesssim H^2/D_0`$.
* In §§2–3 together, take $`D_0=1`$ and both sums large on a common set of $`\gtrsim K`$ points. The graphs together have product scale $`\asymp_*H\Pi`$ and $`K\lesssim H^2`$.

In each case $`K`$ divided by the square of the product scale saves a fixed power, and the graphs meet all requirements of the obstruction. All selections can use further subfamilies of size $`\asymp_*K`$, since the lower bounds on retained points persist under restriction and the occupancy upper bound also persists.
