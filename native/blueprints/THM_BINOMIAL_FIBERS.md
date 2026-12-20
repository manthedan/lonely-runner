# Bounded coefficient representations after arbitrary deletions

[THM_BINOMIAL_FIBERS](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [OBJ_BINOMIAL_FIBERS].** Write $`N\ge4`$. Let $`V=\{E\}\cup U`$ have $`N-1`$ pairwise coprime distinct positive speeds, $`E`$ even. For $`S\subseteq U`$, positive integers $`A_u`$ and $`h\in\mathbb Z`$ define

```math
Z(h)=\sum_{\sum_{u\in S}u a_u=h}\prod_{u\in S}\binom{2A_u}{A_u+a_u},
  \qquad \Delta(d)=\sup_{h\in\mathbb Z}\frac{|Z(h+d)-Z(h)|}{Z(0)}
```

using coefficients outside range equal to zero. Fix $`0<\varepsilon<1/2`$. Put

```math
I=[(1/2-3\varepsilon/4)N,(1/2-\varepsilon/2)N]\cap\mathbb Z,\qquad B=\operatorname{lcm}(I).
```

For sufficiently large $`N`$, if $`L(V)<1/N`$, then $`2B\mid E`$, and for every $`|S|\ge(1/2+\varepsilon)N`$ and every $`A_u\ge A(\varepsilon)`$,

```math
\Delta(jE/B)\le\pi |j|/B+2N\,2^{-N}\qquad(j\in\mathbb Z). \tag{1}
```

In particular every such sublist represents all $`jE/B`$, $`|j|\le\sqrt B`$, with exponentially small relative error from the peak count. Here $`B\ge 2^{\varepsilon N/4-2}`$ since any $`l`$ consecutive integers contain a multiple of every number through $`l`$, and $`\operatorname{lcm}(1,\ldots,l)\ge2^{l-1}`$ by [the elementary binomial bound](THM_COPRIME_SHELLS.md).

2. **Step 2 [1].** Fix an integer $`D>2\sum_{u\in S} A_u u+2E`$. On the finite grid $`x\in D^{-1}\mathbb Z/\mathbb Z`$ use probability proportional to

```math
P(x)=\prod_{u\in S}\cos^{2A_u}(\pi u x).
```

By the binomial identity all character coefficients are nonnegative. Deleting any set of factors and restoring them multiplies grid mean by at least the product of their constant coefficients, each $`4^{-A_u}\binom{2A_u}{A_u}\ge1/(2A_u+1)`$. For $`|d|\le E`$, taking $`D`$ larger if needed,

```math
\Delta(d)\le\mathbb E_P|1-\exp(2\pi i d x)|. \tag{2}
```

Indeed the ratio $`Z(h)/Z(0)`$ is a character expectation when $`|h|\le\sum A_u u+E`$, by grid orthogonality. Indices outside the two supports need no test. For larger $`d`$ choose $`D>2\sum A_u u+2|d|`$.

3. **Step 3 [1].** Failure forces $`2r\mid E`$ for every $`r\le N/2`$, by testing $`1/(2r)`$ since an odd speed cannot vanish there. Thus every $`u`$ is a unit modulo $`r`$. For $`x`$ write $`Ex=b+y`$ with $`b`$ integral and $`|y|\le1/2`$. If $`r\nmid b`$, all $`r`$ preimages of $`t=1/2+x`$ under multiplication by $`r`$ clear $`E`$, with distance at least $`1/(2r)`$. Each $`u\in U`$ spoils at most one preimage, since the phases are an $`r`$-grid. To spoil one requires $`\|ut\|<r/N`$, or $`\|ux\|>1/2-r/N`$. Thus at least $`r`$ odd labels satisfy this condition.

4. **Step 4 [2,3].** For $`r\in I`$, at least $`\varepsilon N/4`$ such labels survive in $`S`$. On each of them its factor in $`P(x)`$ is at most $`\cos^{2A_u}(\pi\varepsilon/2)`$. Choose $`A(\varepsilon)`$ so

```math
(2a+1)\cos^{2a}(\pi\varepsilon/2)\le2^{-8/\varepsilon}\qquad(a\ge A(\varepsilon)).
```

Deleting the corresponding factors and summing over at most $`2^N`$ possible sets gives $`\Pr_P(r\nmid b)\le2^{-N}`$. Off a set of probability at most $`N2^{-N}`$ one has $`B\mid b`$, so $`\|(jE/B)x\|\le|j|/(2B)`$. This proves (1) by (2). The proof of (1) works even at finite $`N`$ when $`I`$ is nonempty.

5. **Step 5 [barrier].** Conversely for all sufficiently large $`N`$ there are such pairwise coprime sets with $`E=2\operatorname{lcm}(1,\ldots,\lfloor N/2\rfloor)`$ and $`L(V)\ge1/4`$ for which

```math
\sup_{|d|\le E}\Delta(d)\le \exp(-N/5)
```

simultaneously for every $`|S|\ge N/2`$ and all $`A_u\ge A_0`$, for some absolute $`A_0`$. Hence a qualitative exclusion of exponential near invariance, even after all these deletions and changes of weights, cannot follow from coprimality and the prescribed divisibility alone. This does not treat every fixed small coefficient box.

6. **Step 6 [5].** Set $`T=E^2`$. Then $`2^{N/2-1}\le E\le\exp(2N)`$. For the upper bound round $`N/2`$ up to the next power of two and iterate $`L_{2m}\mid\binom{2m}m L_m`$ for $`L_m=\operatorname{lcm}(1,\ldots,m)`$, comparing new prime powers in $`(m,2m]`$. Draw $`u`$ uniformly from integers in $`[T,2T)`$ prime to $`E`$. There is a fixed $`\eta>0`$ such that for all large $`N`$,

```math
\sup_{1/(16T)\le x\le1/2}\Pr(\|ux\|\le2\eta)\le2^{-80}. \tag{3}
```

7. **Step 7 [6].** Otherwise take a sequence $`N\to\infty,\eta\to0`$ and $`x`$ with probability bounded below. Write $`u=kE+a`$ where $`a`$ is uniform on units modulo $`E`$ and $`k`$ is independently uniform on $`[E,2E)\cap\mathbb Z`$. For some fixed residue at each size a positive fraction of $`k`$ pass. Two such $`k`$ differ by a bounded positive $`l`$, constant on a subsequence, giving $`\omega=\|lEx\|\le4\eta`$. In fact $`E\omega=O(1)`$. Otherwise pass to $`E\omega\to\infty`$ and group $`k`$ modulo $`l`$. Each group gives $`O(E\omega+1)`$ visits to intervals around integers in the lifted progression of step $`\pm\omega`$, each visit lasting at most $`1+4\eta/\omega`$ terms. This yields $`o(E)`$ passing terms. Thus

```math
x=h/(lE)+\xi/T,\qquad h\in\mathbb Z,\quad |\xi|=O(1).
```

8. **Step 8 [7].** Eventually $`l\mid E`$. Divide $`[T,2T)`$ into blocks of length $`lE`$. In each block $`hu/(lE)`$ modulo one is uniform on reduced fractions of denominator $`d=lE/\gcd(h,lE)`$, since every prime of $`lE`$ divides $`E`$ and reduction of units is onto. The other term $`\xi u/T`$ changes by $`o(1)`$ per block. If $`d\to\infty`$ the reduced fractions are uniformly distributed with interval discrepancy $`O(2^{\omega(d)}/\varphi(d))=o(1)`$ by inclusion-exclusion, now writing $`\omega(d)`$ for distinct prime count. The limit follows by the product over prime powers $`p^a`$ of $`2/(p^{a-1}(p-1))`$. If $`d`$ stays bounded, pass to a constant denominator and $`\xi`$ convergent. The distribution tends to a uniform reduced fraction plus an independent uniform real variable on $`[1,2]`$ multiplied by $`\lim\xi`$, by summing the blocks. This law has no atom at zero modulo one except possibly if $`d=1`$ and $`\lim\xi=0`$, excluded by the range in (3). Both cases contradict the positive passing fraction.

9. **Step 9 [6–8].** Draw $`4N`$ labels independently. For each point of a net of mesh $`\eta/(2T)`$ on $`[1/(16T),1/2]`$, the probability of at least $`N/4`$ draws with $`\|ux\|\le2\eta`$ is at most $`2^{4N-80N/4}`$. The net has $`O_\eta(\exp(4N))`$ points. Thus with probability tending to one every $`x`$ in this range has fewer than $`N/4`$ draws with $`\|ux\|\le\eta`$. With the same high probability at least $`3N/2`$ draws have $`\|u/(3E)\|\le1/4`$. Indeed the proportion tends to $`1/2`$ by reduced fraction discrepancy at denominator $`3E`$, and use Chebyshev's inequality.

10. **Step 10 [9].** The expected number of pairs sharing a prime is $`o(N)`$. For each pair use a union bound only over primes $`p>N/2`$. Up to $`N^4`$ take $`\Pr(p\mid u)\le 1/p+1/E`$ by varying $`k`$ in Step 7. Here $`\sum_{p>N/2}p^{-2}=o(1/N)`$ by dyadic summation and the elementary bound of $`O(y/\log y)`$ primes in $`(y,2y]`$, obtained from $`\binom{2\lfloor y\rfloor}{\lfloor y\rfloor}`$ with at most two exceptions. For $`N^4<p\le2T`$, use $`\Pr(p\mid u)\le3N/p`$ by conditioning uniform integers on a set of density $`\varphi(E)/E\ge1/N`$ by the telescoping product over all integers through $`\lfloor N/2\rfloor`$. The sum of squared bounds is $`O(1/N^2)`$ in this latter range.

11. **Step 11 [9,10].** Remove one label from every offending pair and keep $`N-2`$ of the surviving draws satisfying the last test in Step 9. This is possible with probability tending to one, by Markov's inequality. The resulting list clears at radius $`1/4`$ at time $`1/2+1/(3E)`$, and for every eligible $`S`$ at least $`N/4`$ surviving labels have $`\|ux\|>\eta`$ whenever $`\|x\|\ge1/(16T)`$.

12. **Step 12 [2,11].** Write $`A=\min A_u`$, $`A_*=\max A_u`$, $`\gamma=-\log\cos(\pi\eta)/4>0`$, taking $`\eta<1/8`$. Omit one factor with exponent $`2A_*`$. On $`\|x\|\ge1/(16T)`$ the remaining product is at most $`\exp(-\gamma AN)`$, by at least $`N/4-1`$ separated phases. The omitted factor has grid mean $`4^{-A_*}\binom{2A_*}{A_*}\le1/\sqrt{A_*+1}`$ by consecutive ratios. Meanwhile the grid mean of $`P`$ is at least $`c/(T\sqrt{N A_*})`$ for an absolute $`c>0`$, using $`\|x\|\le1/(100T\sqrt{N A_*})`$ on an arbitrarily fine grid. Indeed $`\cos y\ge1-y^2/2`$ and the sum of these quadratic deficits with multiplicity $`2A_u`$ is less than $`1/2`$. Thus for large absolute $`A_0`$ the probability of the former region is at most $`\exp(-N)`$ uniformly when $`A\ge A_0`$. For $`|d|\le E`$, on the remaining region $`\|dx\|\le1/(16E)`$. Applying (2) proves Step 5.

13. **Step 13 [check].** The replay checks 118,300 lift incidences and the small flat example $`E=12`$, $`U=(1,5,7,29,31)`$, $`N=7`$. It has $`L\ge1/4`$, while the six sublists of size at least four with all $`A_u=15`$ have $`\Delta(d)<1/10`$ for every $`|d|\le12`$, by exact binomial convolution.
