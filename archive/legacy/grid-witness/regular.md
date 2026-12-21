# Prime factors at an adjustable scale

[Main results and proof index](README.md)

Use the elementary estimates in [Random divisor logarithms §1](../grid-pairs/entropy.md#elementary-prime-estimates-and-fourier-decay), in particular

```math
\sum_{p\le y}\frac{\log p}{p}=\log y+O(1),\qquad
\sum_{p\le y}\frac1p=\log\log y+c+O(1/\log y)\quad (y\ge 2).
```

Write $`\omega(a)`$ for the number of distinct prime factors of a positive integer and $`\Omega(a)`$ for the count with multiplicity. In a subscript on $`\omega`$ indicate the range of the primes.

## 1. Typical integers

Fix a large constant $`C_0\ge2`$. The scale $`S`$ will tend to infinity. Take constants $`0<\eta\le10^{-5}`$ and $`B\ge1`$ and put $`Z=S^\eta,\ L=\log Z`$. For a large fixed $`W_0`$ define

```math
m_*=\lfloor\log(L/W_0)\rfloor,\quad
\mathcal P_i=\{p:L e^{-i}<\log p\le L e^{1-i}\},\quad
\mathcal P=\bigcup_{1\le i\le m_*}\mathcal P_i.
```

Choose $`W_0`$ as in [the concentration theorem](../grid-pairs/entropy.md#1-random-digits) for lower and upper slopes $`1.7,3`$. The primes below all bins and at most $`Z`$ are bounded by $`\exp(e W_0)`$.

Call $`a`$ regular at $`S`$ if

```math
\begin{aligned}
  \Omega(a)-\omega(a)&\le B, &
  \omega_{Z<p\le C_0 S}(a)&\le B,\\
  \sum_{p\le Z,\ p\mid a}\log p&\le .01\log S,&
  \omega_{p\le C_0 S}(a)&\le B\log\log S,\\
  \omega_{\mathcal P_1\cup\cdots\cup\mathcal P_t}(a)&\ge .9 t-B
  &&(1\le t\le m_*).
\end{aligned} \tag{1}
```

**Lemma 1.** Given $`\varepsilon>0`$, one can fix $`\eta,B`$ so that for $`X\ge X_0\to\infty`$ at most $`\varepsilon X`$ integers $`1\le a\le C_0 X`$ fail regularity at **any** scale

```math
X_0^{1/4}\le S\le X_0^2,\qquad S\le X.
```

To prove this, use the uniform distribution on $`1\le a\le C_0 X`$. For any positive integer $`d`$, the chance of $`d\mid a`$ is at most $`1/d`$. The excess $`\Omega-\omega`$ has bounded expectation by summing over powers of exponent at least two. The factors in $`(X_0^{\eta/4},C_0 X_0^2]`$ have bounded expected count for fixed $`\eta`$. The factors through $`C_0 X_0^2`$ have expected count $`O_{C_0}(\log\log X_0)`$. Finally the sum of the logarithms of the factors through $`X_0^{2\eta}`$, without multiplicity, has expectation at most $`2\eta\log X_0+O(1)`$. Thus Markov's inequality gives the first two rows of (1) with the required small exceptional probability by first choosing $`\eta`$ small and then $`B`$ large.

For the last row take $`L_0=2\eta\log X_0`$, and let $`V_t`$ count the distinct prime factors with $`L_0 e^{-t}<\log p\le L_0`$, for $`1\le t\le\lfloor\log(L_0/W_0)\rfloor`$. The mean is $`t+O(1)`$ by the prime estimate and the rounding error $`O(X_0^{2\eta}/X)`$. The second factorial moment is bounded by the square of the sum of the prime reciprocals, since for two different primes the chance of simultaneous divisibility is at most the product of those reciprocals. In particular $`\operatorname{Var}(V_t)=O(t+1)`$ uniformly. Chebyshev's inequality at integer times obtained by rounding up $`t_0(1.02)^j`$ for $`j\ge0`$ gives $`V_t\ge .96t`$ at the tested times except with probability $`O(1/t_0)`$ for a large fixed $`t_0`$. By monotonicity $`V_t\ge .9t-O(t_0)`$ at all the indicated integer times, including the intermediate ones.

For the scale $`S`$ the upper endpoint $`L`$ lies between $`L_0/8`$ and $`L_0`$. Its first $`t`$ bins contain all factors counted by $`V_t`$ except possibly those with $`L_0/8<\log p\le L_0`$. The expected number of those is bounded. Increasing $`B`$ proves the simultaneous assertion with the desired error, choosing the exceptional probabilities small compared with $`\varepsilon/C_0`$.

## 2. A concentration sum with arbitrary missing primes

For a subset $`T`$ of $`\mathcal P`$ let $`\mathcal C(T)`$ be the maximum over real intervals of length one of the probability that the sum of the logarithms of a uniformly random subset of $`T`$ belongs to the interval. Set $`\mathcal C(\varnothing)=1`$. Call $`T`$ admissible with slack $`b\ge0`$ when

```math
|T\cap(\mathcal P_1\cup\cdots\cup\mathcal P_t)|\ge 1.7 t-b
  \qquad(1\le t\le m_*).
```

For **any** $`\mathcal D\subseteq\mathcal P`$ define

```math
W_{\mathcal D}(T)=\prod_{p\in T}\frac2p
\prod_{p\in\mathcal D\setminus T}(1-1/p)\qquad(T\subseteq\mathcal D).
```

**Lemma 2.** With an absolute constant $`C`$,

```math
\sum_{\substack{T\subseteq\mathcal D\\ T\ {\mathrm{admissible}}}}
W_{\mathcal D}(T)\,\mathcal C(T)\le C e^{C b}. \tag{2}
```

First, adding an omitted prime can only increase the sum. Every previously admissible $`T`$ remains admissible with or without that prime, and $`\mathcal C(T\cup\{p\})\ge\mathcal C(T)/2`$ by asking that the subset omit $`p`$. The contributions have combined factor at least $`(1-1/p)+(2/p)/2=1`$. Thus we need only $`\mathcal D=\mathcal P`$. This comparison removes any dependence on the number or distribution of missing primes.

For clarity, [Random divisor logarithms §1](../grid-pairs/entropy.md#1-random-digits) gives an expected concentration at most $`C e^{C b}/L`$ for independent samples with replacement of primes in the bins with weights $`1/(p-1)`$ and any fixed bin counts obeying the lower profile here and an upper profile of slope three. The upper profile may be **omitted**. In its proof bound each smoothed increment $`F_k`$ separately after using only the first $`\lceil1.7k\rceil`$ samples in increasing bin order, or all samples if there are fewer. The other fair bits convolve the increment with a probability measure and cannot increase its supremum norm. The kept counts still obey the lower profile through time $`k`$, all that is used in the high even moment calculation there. The supporting interval for the kept probability measure has length at most $`\lceil1.7 k\rceil`$. Thus the final mesh bound in that proof uses $`O((1+k)e^{3k})`$ points in place of $`O((1+b)e^{3k})`$. The moment gain $`e^{-5k}`$ still gives a summable estimate for the expected supremum, with the same exponential dependence on $`b`$. This proves the indicated extension.

Now sample independent Poisson counts in the bins with means $`\sum_{p\in\mathcal P_i}2/(p-1)`$ and draw that many independent primes in each bin with the stated weights. Put $`\Lambda=\sum_{p\in\mathcal P}2/(p-1)`$. A particular set $`T`$ drawn with no repetitions has probability

```math
e^{-\Lambda}\prod_{p\in T}2/(p-1).
```

Use the concentration estimate conditional on the counts whenever they satisfy the lower profile. We may include draws with repetitions for this upper bound, giving each occurrence its own fair bit. Multiplying by $`e^\Lambda\prod_{p\in\mathcal P}(1-1/p)\ll L`$ as in [the harmonic sum over patterns](../grid-pairs/entropy.md#2-a-harmonic-sum-over-patterns) proves (2).
