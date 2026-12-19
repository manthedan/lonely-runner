# A finite logarithmic moment for the least defect

[Main results and proof index](README.md)

Use the notation of [the main result](README.md). We prove

```math
p(\{v\in V:D_v\le R\})
  \ll_\delta u(P)+(\log R)^{-7/6} \tag{1}
```

when $`Q`$ has at most $`(1-\delta)N/2`$ nonmultiples. We use the [rough modulus estimate](projections.md) with exponent $`1/5`$ and the [prime-power restriction](layers.md).

The proof separates the degrees of functions of the prime coordinates of a uniform lift. Missing all labels with few defective primes gives a Boolean function with a small Fourier tail. Counts from labels with many defective primes have negligible low-degree part apart from their mean. This latter fact uses averaging modulo a random product of prime powers.

## 1. Degree of an avoidance event

On a finite product of probability spaces with finite alphabets, use the orthogonal decomposition

```math
f=\sum_K f_K
```

in which $`f_K`$ depends only on the coordinates in $`K`$ and averages to zero in each of them. It comes from expanding each coordinate identity as the sum of averaging and its complementary projection. For the indicator $`f`$ of avoiding any finite union of cylinders, each constraining at most $`\ell\ge1`$ coordinates to lie in given subsets, we have

```math
\sum_{|K|>D}\|f_K\|_2^2\le 8\exp(-D/(300\ell))
  \qquad (D\ge 1). \tag{2}
```

Here are details of the switching argument. For the uniform Boolean cube take the union, expressed as a disjunction of terms, each term a conjunction of at most $`\ell`$ literals on distinct variables. A random restriction leaves each variable free with probability $`q=1/(64\ell)`$, otherwise setting it to an independent uniform bit. Use a decision tree querying all still-free variables of the first term not falsified by the restrictions and previous answers. Stop if a term is already true or there is no possible term.

The probability of depth at least $`s\ge1`$ is at most $`2\cdot 7^{-s}`$ for integer $`s`$. To see this, fix a path of that length or greater by any deterministic rule, and take the prefix of complete query groups first reaching length $`s`$. Its length $`h`$ satisfies $`s\le h<s+\ell`$. Form a new restriction by setting all $`h`$ free variables queried on this prefix so as to satisfy their own queried term. Record, in query order, the position of each variable in its term, whether the group ends there and its actual answer on the path. This uses at most $`(4\ell)^h`$ records. The original restriction is recoverable. The first queried term is now the first satisfied term. Earlier terms were already falsified, and all free variables in this term belonged to that group. Read the indicated positions and temporarily replace the corresponding values by the recorded answers. The same argument identifies the next group, and continuing identifies all $`h`$ variables, which can be restored to free status. The original probability weight divided by the new one is $`(2q/(1-q))^h`$. Summing the resulting geometric bound gives the stated depth estimate.

A Boolean function of decision-tree depth below $`s`$ has Fourier degree below $`s`$, by expanding the indicators of its leaves. Its complement has the same property. Thus the expected Fourier mass in degrees at least $`s`$ of the restricted avoidance function is at most $`2\cdot 7^{-s}`$. For the uniform Boolean cube the Fourier masses under this random restriction are obtained in expectation by retaining the coordinates of each Fourier subset independently with probability $`q`$. Indeed in the square expansion terms on different subsets vanish, either by orthogonality on the free bits or by averaging the fixed bits.

For general alphabets, first sample two independent values at each coordinate and let an independent uniform bit choose between them. At each fixed set of pairs this gives the Boolean problem above, with terms still of width at most $`\ell`$. In expectation this first restriction retains each Fourier coordinate independently with probability $`1/2`$. Indeed expand in a product orthonormal basis with constant first vector on each factor. For one mean-zero basis element the constant and linear coefficients on the bit are half the sum and half the difference of two independent samples. They have second moments $`1/2`$, and at either output coefficient two distinct input basis elements have zero cross moment. The constant basis element stays constant. Independence proves the assertion for products.

Consequently

```math
\sum_K \|f_K\|_2^2 \Pr(\operatorname{Bin}(|K|,q/2)\ge s)
  \le 2\cdot 7^{-s}.
```

If $`D/(128\ell)\ge4`$, put $`s=\lceil D/(256\ell)\rceil`$. For $`|K|>D`$ the probability is at least $`1-e^{-4/8}>1/4`$ by the binomial lower tail bound at half the mean. This proves (2), and for smaller $`D`$ use $`\|f\|_2^2\le1`$.

## 2. Separating counts by degree

Let $`T=\log R`$ be sufficiently large. Take a set $`\mathcal S`$ of prime factors of $`Q`$ below $`T^{200}`$. Put

```math
M=\prod_{p\in\mathcal S}p^{\nu_p(Q)},\qquad
k(v)=\#\{p\in\mathcal S:p\mid D_v\}.
```

Write $`t=(x+j)/M`$ for uniform independent $`x\in[0,1)`$ and $`j\bmod M`$. We use the decomposition of §1 in the independent prime-power coordinates of $`j`$, with $`x`$ fixed. The norms in this section also integrate over $`x`$, and $`K=\varnothing`$ denotes an arbitrary function of $`x`$ alone.

Let $`F`$ indicate missing any sublist with $`k(v)\le\ell`$, and let $`X`$ count the distinct occupied centers from any sublist with $`k(v)\ge L`$, where

```math
\ell\ge T^{1/100},\qquad L\ge 10^7\ell\log T.
```

We claim

```math
\mathbb E[FX]=\mathbb E[F]\mathbb E[X]+O(T^{-10}). \tag{3}
```

In fact, at fixed $`x`$ each hit in the first sublist is a union of cylinders in the $`\le\ell`$ coordinates supporting $`M/(M,v)`$. Thus for $`D=\lfloor L/16\rfloor`$, (2) bounds the squared norm of the part of $`F`$ in degrees above $`D`$ by $`O(T^{-30})`$.

To handle $`X`$, take a random subset $`U`$ of $`\mathcal S`$ with independent inclusion probability

```math
r=1000(\log T)/L.
```

Averaging over the coordinates in $`U`$ is conditional expectation at $`M_Ut\bmod1`$ where $`M_U=\prod_{p\in U}p^{\nu_p(Q)}`$. Indeed that observation specifies $`x`$ and exactly the remaining coordinates of $`j`$. For $`Z=X-\mathbb E X`$ this gives

```math
\mathbb E_U\|\mathbb E[Z\mid M_Ut]\|_2^2
  =\sum_K (1-r)^{|K|}\|Z_K\|_2^2. \tag{4}
```

In particular the term for $`K=\varnothing`$ on the right includes fluctuations of the conditional mean at $`x`$.

Fix $`d=10^6`$. For a given label of $`X`$ the probability that fewer than $`d`$ prime factors of its defect are selected is at most

```math
2^d(1-r/2)^L\le 2^d T^{-500}
```

by testing the negative exponential with base two. Split the count into these exceptional labels and the rest, keeping the original widest-interval election masks on both sublists.
The squared norm of any such count from $`n`$ labels is $`O(n/N)`$ by the [distinct-center bound](../polynomial-height/denominators.md). Thus the exceptional labels contribute $`O(T^{-500})`$ to the left of (4), using separate centering, the squared triangle inequality and conditional Jensen.

For the remaining labels apply the [projection bound](../center-frequency/support.md) with exponent $`2/5`$ at modulus $`M_U`$. Every defect there has at least $`d`$ distinct primes in $`U`$. The probability $`\tau_U`$ that a uniform residue modulo $`M_U`$ is divisible by some such defect satisfies

```math
\mathbb E_U\tau_U
  \le r^d \sum_{\substack{B\subseteq\mathcal S\\ |B|=d}}
\prod_{p\in B}p^{-1}
  \le (r\sum_{p\in\mathcal S}p^{-1})^d
  \ll T^{-5000}.
```

The last step uses $`r\ll T^{-1/100}`$ and even the harmonic bound $`O(\log T)`$ for the prime sum. Thus the expected projected variance for the remaining part is $`O(T^{-2000})`$ by Jensen.

In (4) the factors for $`|K|\le D`$ are at least

```math
e^{-2rD}\ge T^{-125}
```

for large $`T`$. The part of $`Z`$ in these degrees has squared norm $`O(T^{-375})`$. The estimate for the high degrees of $`F`$ now gives (3) by Cauchy, since $`\|F\|_2\le1`$ and $`\|Z\|_2=O(1)`$.

## 3. Counting defective primes

Take

```math
Y=T^{200},\qquad B=T^{99/100},\qquad
W=\mathcal L(Y^4),\qquad J=\lceil\log T\rceil.
```

Write $`G_s`$ for the product of all full prime-power factors of $`Q`$ at primes $`p\ge s`$. Use the sublist

```math
V^\circ=\{v\in V:G_Y\mid v,\ D_v\mid W^J\}.
```

Let $`P_\infty`$ denote its miss probability. The [prime-power restriction](layers.md) with $`G=G_Y`$ and the [rough modulus bound](projections.md) give

```math
P_\infty\ll_\delta u(P)+T^{-40}.
```

Indeed the other error terms $`Y^{-3/5}`$ and $`(A_\delta/J)^J`$ are $`O_\delta(T^{-40})`$. Use the same prime-power restriction with $`Y,W,J`$ unchanged and with $`G=G_B`$ instead. This satisfies the hypothesis of including all full powers on primes at least $`Y`$. The remaining list $`V^\circ\cap G_B\mathbb Z`$ has miss probability

```math
\ll_\delta u(P)+T^{-99/500}. \tag{5}
```

Use §2 with $`\mathcal S`$ all prime factors of $`Q`$ in $`[B,Y)`$. Put

```math
\ell_0=\lceil T^{1/100}\rceil,\qquad
\ell_{j+1}=\lceil10^7\ell_j\log T\rceil,\qquad
V_j=\{v\in V^\circ:k(v)\le\ell_j\}.
```

Write $`F_j`$ for the indicator of missing $`V_j`$, $`P_j=\mathbb E F_j`$, and $`m_j=2|V_{j+1}\setminus V_j|/N`$. Then $`\sum_j m_j\le1-\delta`$, and $`P_0`$ satisfies the upper bound (5) by inclusion.

At any $`j\ge1`$ the miss of $`V_j`$ either persists on the whole of $`V^\circ`$ or entails a hit from $`V^\circ\setminus V_j`$. For the portion $`V^\circ\setminus V_{j+1}`$ apply (3) against $`F_j`$. For $`V_{j+1}\setminus V_j`$ apply (3) against $`F_{j-1}\ge F_j`$. The two counts can use separate elections. This gives

```math
P_j\le P_\infty+(1-\delta)P_j+m_jP_{j-1}+O(T^{-10}).
```

Hence, for each $`n\ge1`$,

```math
P_n\ll_\delta P_\infty+T^{-10}
  +\left(\frac{1}{\delta n}\right)^n P_0.
```

Indeed the product of any $`i`$ distinct multipliers $`m_j/\delta`$ is at most $`(1/(\delta i))^i`$ by the arithmetic-geometric mean inequality, and these bounds are summable.

Take $`n`$ largest with $`\ell_n\le B`$. Then

```math
n=(.98+o(1))\frac{\log T}{\log\log T},\qquad
(1/(\delta n))^n=T^{-.98+o(1)}.
```

For every $`v\in V_n`$, at most $`B`$ primes below $`B`$ and at most $`\ell_n`$ other primes divide $`D_v`$, and each contributes at most $`4J\log Y`$ to its logarithm. Thus

```math
\log D_v\le 8B J\log Y=o(T).
```

Consequently $`V_n\subseteq\{v:D_v\le R\}`$. The stated bound follows since $`.98+99/500=1.178>7/6`$. Bounded $`T`$ costs only a change of the constant.
