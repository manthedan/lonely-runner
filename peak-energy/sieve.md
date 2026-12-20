# A count in an interval

[Main results](README.md) · [Fourier estimates](frequencies.md)

**Lemma 3.** Fix $`\theta>0`$ and $`0<\tau<\theta/200`$. In any interval of positive reals of length $`L\gtrsim N^\theta`$ there are $`\gtrsim L`$ integers with no prime factor at most $`z=N^\tau`$.

**Proof.** We include a lower bound with ample room in the exponents. Take $`z_j=z^{2^{-j}}`$ for $`j\ge0`$ and the disjoint sets

```math
\mathcal P_j=\{p\text{ prime}:z_{j+1}<p\le z_j\}
```

for $`z_j\ge2`$. There are $`O(1+\log\log z)`$ such sets. Each has $`\sum_{p\in\mathcal P_j}1/p\le4`$. In fact

```math
\sum_{p\le y}\frac{\log p}p\le2\log y\qquad(y\ge2)
```

by $`y/p\le2\lfloor y/p\rfloor`$ and $`\log(\lfloor y\rfloor!)\le y\log y`$. Consequently

```math
v_j=\prod_{p\in\mathcal P_j}(1-1/p)\ge e^{-8},
```

using $`\log(1-x)\ge-2x`$ on $`[0,1/2]`$.

Let $`\omega_j`$ count the different primes in $`\mathcal P_j`$ dividing an integer $`n`$. With $`k_j=64+2j`$ define

```math
U_j=\sum_{a=0}^{k_j}(-1)^a\binom{\omega_j}{a},
  \qquad E_j=\binom{\omega_j}{k_j+1}.
```

Then $`U_j-E_j\le\mathbf1_{\omega_j=0}\le U_j`$ by the alternating partial sum identity for binomial coefficients. In particular $`U_j\ge0`$. Subtract products by changing one factor at a time to obtain

```math
\prod_j \mathbf1_{\omega_j=0}
\ \ge\ \prod_j U_j-\sum_j E_j\prod_{i\ne j}U_i. \tag{7}
```

In the independent model where each prime divides $`n`$ with probability $`1/p`$, the expectations satisfy

```math
\mathbb E U_j\ge v_j,\qquad
\mathbb E E_j\le 4^{k_j+1}/(k_j+1)!.
```

The sum of these last bounds over all $`j\ge0`$ is below $`e^{-8}/2`$, already by twice the first term. Independence across the blocks therefore makes the expectation of the right side of (7) at least $`\frac12\prod_j v_j\gtrsim1`$.

For each displayed product on the right of (7), expand the binomial coefficients in divisibility indicators. The resulting divisors are distinct within that product, by unique factorization and disjointness of the prime sets. Each coefficient has magnitude one. Every divisor is at most

```math
\prod_j z_j^{k_j+1}
\ \le\ z^{\sum_{j\ge0}(65+2j)2^{-j}}=z^{134}.
```

A divisor $`b`$ contributes $`L/b+O(1)`$ counts in the interval. Thus the total count on the right is $`L`$ times its independent expectation up to $`O((1+\log\log z)z^{134})`$. This error saves a fixed power against $`L`$, proving the lemma.
