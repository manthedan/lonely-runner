# The prime scales

[Main results and proof index](README.md)

Suppose [Theorem 1](README.md#1-statement) fails along a subsequence and order $`x\ge y`$. Keep positive probability after imposing $`|D_{xy}|\ge\lambda W`$ with sufficiently small fixed $`\lambda>0`$, as in the proof of the variant. Write

```math
\gamma=(x,y),\qquad X=x/\gamma,\qquad Y_0=y/\gamma.
```

## 1. Simultaneous estimates

Partition $`p\ge P_N`$ using consecutive intervals

```math
P\le p<P^{1+\epsilon/4},\qquad H=\log\log P
```

starting at $`P=P_N`$. Thus $`H`$ grows by a fixed positive increment. For each such $`P`$ let $`H_0`$ be the largest power of two at most $`H`$, and use

```math
\begin{aligned}
  \mathcal P_t&=\{q\text{ prime}:t\le\log\log q<2t\},\\
  h&=H_0/1024,\qquad b=H_0/32,\qquad
    \mathcal A=\mathcal P_h,\quad \mathcal B=\mathcal P_b,\quad
    \mathcal C=\mathcal P_{4H_0},\\
  B&=P^{1/H^{10}}.
\end{aligned}
```

For $`m\ne0`$ let $`[m]_B`$ be the positive part of $`|m|`$ supported on primes at most $`B`$, including multiplicity. Write $`\omega_{\mathcal A}`$ for the distinct prime count in $`\mathcal A`$, and similarly with other subscripts.

By the pair count the probability of some distinct-center pair with $`\log[D_{xy}]_B>(\delta/8)\log P`$ is $`O_\delta(H^{-10})`$. Indeed the expected sum over ordered pairs of these logarithms is $`O(\sum_{q\le B}(\log q)/(q-1))=O(\log B)`$ by Mertens' estimate and the pair count on each prime power. These costs sum to $`o(1)`$ over our intervals. At all primes above the smallest such $`B`$ we may also discard squares in any pair displacement, at a total cost $`O(\sum_{q>\min B} q^{-2})=o(1)`$.

Every surviving witness has $`d/[d]_B\ge p P^{7\delta/8}`$ since $`p\le d^{1-\delta}`$. Thus $`d`$ has a prime factor above $`B`$, of log-log at least $`16b`$ for large $`H`$. By [Common factors, Theorem 1](../common-factors/README.md#1-the-estimates), at further total cost $`o(1)`$ we have

```math
\omega_{\mathcal A}(d)\ge h-2h^{9/10},\qquad
\omega_{\mathcal A}(D_{xy})\le h+2h^{9/10},\qquad
\omega_{\mathcal B}(d)\ge b/2. \tag{3}
```

Indeed the three prime blocks used here and below belong to dyadic sequences, to which the simultaneous assertion there applies. We also impose that if some prime dividing $`d`$ has log-log at least $`64H_0`$, then some prime of $`\mathcal C`$ divides $`d`$. No restrictions on the other primes of $`d`$ are needed. Finally we exclude two hits at distinct centers with both labels and both numerators divisible by any one prime in any of the blocks $`\mathcal B`$, using the summable square estimate in [the divisible pair count](../common-factors/projection.md#1-windows-and-pair-integrals).

For each witness take a divisor $`R`$ of $`d`$ of one of the following types.

1. If no prime divisor of $`d`$ exceeds $`P^4`$, multiply prime factors above $`B`$ until $`R\ge p P^{\delta/2}`$. Thus $`R\le P^7`$ and all its prime factors exceed $`B`$. Use $`Y=P`$.
2. Otherwise take $`R`$ a prime divisor of $`d`$ above $`P^4`$ with $`\log\log R\le64H`$. This is possible by the test on $`\mathcal C`$, whose primes all exceed $`P^4`$. Use $`Y=P^{2^j}`$ with $`j\ge2`$ integral and $`Y\le R<Y^2`$.

There are $`O(H)`$ choices for $`Y`$ and in either type

```math
R\ge pP^{\delta/2},\qquad \log\log Y\le64H. \tag{4}
```

All primes of $`\mathcal A,\mathcal B`$ are below both $`p`$ and the prime factors of $`R`$. Moreover $`pR`$ is squarefree and divides $`D_{xy}`$, by (1) and the square deletion. The factor restriction in (2) implies

```math
\omega((x/G)(y/G)(z/G))\le P^{1-\epsilon/2}.
\tag{5}
```

Since $`\sum_H H^{-2}=o(1)`$ over the intervals starting at $`P_N`$, some $`P`$ has witnesses on probability at least $`H^{-2}`$. Fix one such $`P`$ and then a type and $`Y`$ retaining probability $`\gg H^{-3}`$. All constants may depend on the initial fixed parameters.

## 2. Projection to a narrower window

At radius $`s/N`$ let $`R_s`$ count all hits, $`Z_s`$ their distinct centers and

```math
\mathcal E_s F=s^{-2}\int_0^1\sum_{\xi\ne\zeta} F(t,\xi,\zeta)\,dt
```

over ordered distinct hit centers. For a hit pair write $`J=D_{xy}`$ and $`W_s=sX/N`$. With subscript $`s`$ we always evaluate the numerators and displacements at this radius. Use the pair measure

```math
d\nu_s=s^{-2}\,dt
```

summed over ordered individual hits at distinct centers. By [the pair count](../common-factors/comparison.md#1-counting-prime-factors-on-one-pair), $`\nu_s(1)\ll1`$, and $`\nu_s(m\mid J)\ll1/m`$ for every positive integer $`m`$.

For some $`Q\in\mathcal B`$ at $`s=T/Q`$ there is a set of $`\nu_s`$-measure $`\gg H^{-3}`$ on which $`R_s\le K:=\lceil H^{50}\rceil`$ and the pair has a third hit with the following properties.

* The three centers are distinct, $`x\ge y`$, and $`\lambda_0 W_s\le |J|\le 2W_s`$ where $`\lambda_0=\min(1/2,\lambda/T)`$.
* We have $`p\mid f`$ in the prescribed interval and (5). Also $`R\mid d`$ of the selected type with (4), and $`p R`$ is squarefree and divides $`J`$.
* The two tests at $`\mathcal A`$ in (3) hold.

To see this, use [the exact projection (5)](../common-factors/projection.md#3-exact-change-of-variables) as in [Gcd digits, Narrow windows §1](../gcd-digits/narrow.md#1-choosing-a-narrower-window). At every $`Q\mid d`$ from $`\mathcal B`$ in the original event all three hits survive selection from the first two centers by the exclusion of two divisible hits. Projection divides all three displacements by $`Q`$, so $`f`$ is unchanged and all indicated tests hold on the projected selection. The tests are translation invariant in the required sense since they use only labels and displacements. Success of a distinguished pair, meaning such a triple with first two hits at its two centers, persists on enlargement to the full list.

Hence by (3),

```math
\sum_{Q\in\mathcal B}Q^{-1}\mathcal E_{T/Q}1_{\mathrm{success}}\gg b H^{-3}.
```

By [the averaged estimate (5)](../common-factors/windows.md#2-averaging-over-the-later-primes) the analogous sum with $`R_{T/Q}^{1/10}`$ is $`O(b)`$, so imposing $`R_{T/Q}\le K`$ costs $`O(b H^{-5})`$. Now choose $`Q`$ using $`\sum_{\mathcal B}1/Q=b+o(1)`$ and count all possible first pairs at the successful centers.

For later use call a configuration irregular at $`q`$ if some center carries two different valuations of labels there, or among some three centers the least of their maximal valuations occurs just once. Whenever $`q\in\mathcal A`$ and

```math
c_1 sY^{-12}\le s'\le s
```

for fixed $`c_1>0`$, [the irregularity bound (3)](../common-factors/windows.md#1-rare-level-patterns) gives

```math
\mathcal E_{s'}1_{\{\mathrm{irregular\ at\ }q\}}
  \ll q^{-1/100}. \tag{6}
```

Indeed $`q s'\le T`$, and $`1+\log^+(1/(q s'))\ll 1+\log Q+\log Y\ll\exp(65H)`$ by (4), eventually smaller than $`q^{1/1000}`$ since $`\log q\ge\exp(h)`$.
