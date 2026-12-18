# Sharp bounds for a squarefree divisor family

[Main results and proof index](README.md)

Use the [prime set, divisor ratios and weights](README.md#1-a-weighted-antichain-estimate) of the main paper. Here we determine the asymptotic maximum average weight under the tests using only proper divisors. We also determine the exact maximum under the election with all smaller labels in the family. The two quantities have different rates of decay.

## 1. A sharp order bound for certificates using only proper divisors

Put $`W(\mathcal F)=2^{-|\mathcal P|}\sum_A w_A`$, with zero weight outside the family, $`s=\sum_{p\in\mathcal P}1/p`$ and $`v=\sum_{p\in\mathcal P}1/p^2<1`$. The last inequality follows from $`\sum_{n\ge2}1/(n(n-1))=1`$.

**Claim.** For every nonempty finite prime set,

```math
W(\mathcal F)\le
  \frac2s\left((1-v/4)^{-1/2}+\frac{\sqrt v}{4}\right)<\frac3s.
```

Uniformly over finite prime sets with $`s\to\infty`$,

```math
\max_{\mathcal F} W(\mathcal F)=\frac{2+o(1)}s.
```

Independently for each prime take $`U_p`$ uniform on $`[0,1]`$. On $`-1/2\le t\le1/2`$ use the descending chain

```math
A_t=\{p:U_p<(1-t/p)/2\}.
```

A jump deletes one prime, almost surely. Count an arrival at its new set $`B=A_t`$ if $`B\in\mathcal F`$ and no strict subset $`C\in\mathcal F`$ of $`B`$ contains the terminal set $`A_{1/2}`$. At most one arrival can count on any path. Indeed any later arrival in $`\mathcal F`$ would itself be such a strict subset. Only actual jumps are considered.

Condition on arrival in $`B`$ upon deleting $`p\notin B`$ at time $`t`$. This conditioning can be read by integrating in the uniform variable $`U_p`$ first. Conditional also on the states of all other primes at $`t`$, the subsequent deletions among $`q\in B`$ are independent with probabilities

```math
\frac{1/2-t}{q-t}\le\frac1q.
```

This follows by restricting each $`U_q`$ to its current interval. The arrival counts exactly when $`B\in\mathcal F`$ and the subsequently deleted set does not contain any $`B\setminus C`$ for a strict subset $`C\in\mathcal F`$ of $`B`$. This event is decreasing in the deletion indicators. Its conditional probability is therefore at least $`w_B`$ by coupling to independent erasures of probabilities $`1/q`$, which are precisely the divisibility indicators of a uniform numerator.

The unconditional density of this arrival in $`B`$ by deleting $`p`$ is

```math
2^{-|\mathcal P|}p^{-1}G_{B,p}(t),\qquad
G_{B,p}(t)=
  \prod_{q\in B}(1-t/q)
\prod_{q\notin B,\ q\ne p}(1+t/q),
```

where products always range over primes in $`\mathcal P`$. This uses the deletion density $`1/(2p)`$ times the probabilities of the other states. Pairing opposite times gives

```math
\frac{G_{B,p}(t)+G_{B,p}(-t)}2
  \ge \prod_{q\ne p}\sqrt{1-t^2/q^2}
  \ge \sqrt{1-v/4}.
```

Sum the contribution of every possible arrival and integrate over the unit interval of times. For $`B`$ now uniform among all subsets, put $`Y_B=\sum_{p\notin B}1/p`$. The one-arrival bound gives

```math
\sqrt{1-v/4}\ \mathbb E_B[w_B Y_B]\le1.
```

Since $`\mathbb E Y_B=s/2`$, $`\operatorname{Var}(Y_B)=v/4`$ and $`\operatorname{Var}(w_B)\le1/4`$, Cauchy–Schwarz proves the claimed bound, using $`2(2/\sqrt3+1/4)<3`$.

For the asymptotic upper bound discard all primes $`\le s`$. Their reciprocal sum is at most $`1+\log s=o(s)`$, and the remaining sum of reciprocal squares is $`o(1)`$. More precisely fix the bits of the discarded primes and consider the family on the remaining primes. Tests from this family are a subset of the original tests, so its winning fraction dominates the original one at each vertex. Average the upper bound over all fixed bits.

## 2. Matching lower bound

Let $`L=\lceil s/2+s^{2/3}\rceil`$ and try the $`L`$ families

```math
\mathcal F_r=\{B:|B|\equiv r\bmod L\},
  \qquad 0\le r<L.
```

For the family containing a given $`B`$, the tests pass exactly when fewer than $`L`$ primes of $`B`$ divide the numerator. Indeed a proper subset in this family drops at least $`L`$ primes, and any $`L`$ erased primes in $`B`$ can be dropped. For uniform $`B`$ independent of the uniform numerator, that number is a sum of independent Bernoulli variables of parameters $`1/(2p)`$, with mean $`s/2`$ and variance at most $`s/2`$. The average of $`W(\mathcal F_r)`$ over $`r`$ is thus at least $`(1-\tfrac12 s^{-1/3})/L`$ by Chebyshev. This proves the matching asymptotic uniformly over the stated prime sets. In particular an exponential bound in $`s`$ for these proper-divisor certificates is impossible.

## 3. All competitors in a divisor cube

For a fixed positive integer $`b`$ consider the actual election in the list $`V_{\mathcal F}=\{b m_A:A\in\mathcal F\}`$. Write $`\omega^{\mathcal F}`$ for the winning fractions internal to this list. Then

```math
2^{-|\mathcal P|}\sum_{A\in\mathcal F}\omega^{\mathcal F}_{b m_A}
  \le \prod_{p\in\mathcal P}\left(1-\frac1{2p}\right)
  \le e^{-s/2}.
```

The product bound is sharp exactly for the full family. In a containing list every individual winning fraction can only decrease.

Indeed for a numerator $`n\bmod b m_A`$ put $`D=m_A/\gcd(n,m_A)`$, the reduced denominator of $`n/m_A`$. A label $`b m_C`$ has the same center $`n/(b m_A)`$ precisely when $`D\mid m_C`$, because the common $`b`$ cancels in testing integrality. For this $`D`$, only the smallest selected $`m_C`$ divisible by $`D`$ can win. Denote it by $`a(D)`$ or take $`a(D)=\infty`$ if absent. When present it contributes $`\varphi(D)/a(D)`$ by uniformity of the numerator modulo $`a(D)`$. Take the contribution to be zero in the absent case. Thus

```math
\sum_{A\in\mathcal F}\omega^{\mathcal F}_{b m_A}
  =\sum_{D\mid M}\frac{\varphi(D)}{a(D)}
  \le\sum_{D\mid M}\frac{\varphi(D)}D
  =\prod_{p\in\mathcal P}(2-1/p).
```

Equality requires $`a(D)=D`$ for every $`D`$. No coprimality between $`b`$ and $`M`$ is assumed. Conditioning on any residue modulo $`Q\mid b`$ with $`\gcd(Q,M)=1`$ has no effect on this calculation.

This stronger estimate uses also incomparable vertices. It gives the analogue of [the window bound](README.md#2-low-winning-fractions-in-one-centered-progression) at much smaller $`s`$ for certificates using ratios $`c/d<1`$, with coprime squarefree $`c,d`$ dividing $`M`$ and smaller label $`(c/d)v`$ in the same window and sublattice. Such a label blocks exactly the numerators divisible by $`d`$. The ordinary proper-divisor certificate requires $`c=1`$, to which §§1–2 apply. For a quantitative comparison of the needed prime sum, $`s>12/(\varepsilon c_0)`$ suffices for the proper-divisor version with density constant $`c_0`$, and $`s>2\log(4/(\varepsilon c_0))`$ suffices in the more general version.

## 4. Checks

The [exact checks](check_sharp.py) enumerate the possible states and jump orders of the chain in §1 for five small prime sets. Each prime has three possible states. It can be always absent, always present, or deleted at a uniform time in the interval. The first two states each have probability $`(2p-1)/(4p)`$ and the third has probability $`1/(2p)`$. Conditional on the states, all deletion orders have equal probability.

The script computes acceptance probabilities from these paths and compares them to direct numerator counts. It checks the local bounds at each arrival, the total bound of one counted arrival in expectation, the residue-class construction of §2 and the sharp maximum of §3. There are 257 paths across these cases, and 66,068 families. These checks illustrate the general proofs.
