# Simultaneous control of every prime exponent

[Main results and proof index](README.md)

Use any [minimal retained sublist](joint.md#2-a-minimal-retained-sublist) $`U`$. For each $`N`$ choose nonnegative exponents $`m_p`$ of finite support satisfying

```math
\sup_p M\{v\in U:\nu_p(v)<m_p\}\le1+o(1).
```

In particular the original valuation medians qualify. Write

```math
e_p(v)=(m_p-\nu_p(v))_+.
```

**Proposition.** For every $`\eta>0`$ there are $`C<\infty`$, $`\gamma>0`$ and for each sufficiently large $`N`$ a single $`U'\subseteq U`$ omitting at most $`\eta N`$ labels, with

```math
\sum_{v\in U':\,e_p(v)>0}\exp(\gamma e_p(v))
  \le \frac{CN}{p}
  \qquad\text{for every prime }p. \tag{9}
```

Here the constants may depend on the sequence. The same sublist works for all primes, even if the original speeds have no common upper bound.

## 1. The first deficient level

For any nonnegative numbers $`a_p=a_{p,N}`$ supported on primes with $`m_p>0`$ and satisfying $`\sum_p a_p/p=o(1)`$, we have

```math
\sum_{p:e_p(v)>0} a_p\longrightarrow0
  \qquad\text{in normalized counting measure on }U. \tag{10}
```

This convergence means that for every fixed positive threshold the number of exceptions is $`o(N)`$.

Sample each prime independently with probability $`1-\exp(-a_p)`$. The expected reciprocal sum of the sample is $`o(1)`$. By [(6)](joint.md#1-prime-sets-with-vanishing-reciprocal-sum) and minimality, every deterministic sequence of samples of reciprocal sum $`o(1)`$ hits a deficient prime on only $`o(N)`$ labels. Thus the expected fraction hit also tends to zero. Indeed, if it stayed positive on a subsequence, Markov's inequality for the reciprocal sum and the bound $`|U|\le N`$ would yield deterministic samples contradicting that assertion. The hit probability for a label is one minus the exponential of the negative sum in (10). This proves (10).

In particular if $`K_N\to\infty`$ then

```math
\sum_{p>K_N:e_p(v)>0}1/p\to0
  \quad\text{in normalized counting measure}. \tag{11}
```

Use $`a_p=1/p`$ on the indicated prime range, as $`\sum_{p>K_N}1/p^2=o(1)`$. Also

```math
\sup_{p>K_N}\#\{v\in U:e_p(v)>0\}=o(N), \tag{12}
```

by (6) and minimality applied to any one varying prime.

## 2. Random cuts in the exponents

We claim that for every sequence $`\gamma_N\downarrow0`$ and $`a_p`$ as in §1,

```math
\sum_{p:e_p(v)>0} a_p\exp(\gamma_N e_p(v))\longrightarrow0
  \quad\text{in normalized counting measure}. \tag{13}
```

Assume the contrary, so on a subsequence the sum exceeds a fixed positive constant on a positive fraction of labels. At any fixed prime $`e_p(v)`$ has a vanishing tail of normalized counts by [the proof of (8)](joint.md#3-the-simultaneous-theorem). Also $`a_p\to0`$ at each such prime. We can therefore omit $`p\le K_N`$ for some sufficiently slowly increasing $`K_N\to\infty`$ while keeping such a failure of (13). From now on use just $`p>K_N`$ with $`a_p>0`$. Fix any ordering of them.

Independently for each such prime choose a positive integer $`A_p`$ by

```math
\Pr(A_p\le j)=1-\exp(-a_p e^{\gamma_N j})\qquad (j\ge1).
```

For a fixed label $`v`$ call the condition $`e_p(v)\ge A_p+2`$ a failure, and $`e_p(v)=A_p+1`$ a boundary case. If $`e_p(v)\ge3`$, write $`\xi=a_p e^{\gamma_N(e_p(v)-2)}`$. The two probabilities are then

```math
1-e^{-\xi},\qquad
e^{-\xi}\big(1-\exp(-(e^{\gamma_N}-1)\xi)\big)
  \le(e^{\gamma_N}-1)(1-e^{-\xi}).
```

Here $`\xi e^{-\xi}\le1-e^{-\xi}`$. At $`e_p(v)=2`$ the boundary probability is at most $`e^{\gamma_N} a_p`$, and at smaller exponents it is zero.

Ignoring $`e_p(v)\le2`$ leaves a failure of (13) by (10). Thus independence shows that the expected number of labels with some failure is at least $`cN`$ for a fixed $`c>0`$. On the other hand, the expected number encountering any boundary case *before their first failure*, including labels with no failure, is $`o(N)`$. Indeed levels with exponent two cost at most the sum over $`v`$ of

```math
\min\Big(1,e^{\gamma_N}\sum_{p:e_p(v)>0}a_p\Big),
```

which is $`o(N)`$ by (10). For exponents at least three, multiply the two probabilities in the display by the probability of no earlier failure and sum over primes. The probabilities of first failure sum to at most one, so the boundary cost for each label is at most $`e^{\gamma_N}-1`$.

Consequently one can choose deterministic thresholds with at least $`cN/2`$ labels having some failure and only $`o(N)`$ labels encountering a boundary before their first failure. The latter bound holds simultaneously for all prefixes in the following sense. Within any prefix, a label with no failure but a boundary case is one of these $`o(N)`$ labels.

## 3. A contradiction to minimality

Choose a shortest prefix $`A`$ on which the set $`R`$ of labels with some failure has size at least $`cN/4`$. By (12), $`|R|=cN/4+o(N)`$, so $`M(R)\le1+o(1)`$. Discard the $`o(N)`$ labels with no failure but some boundary case on this prefix. Let $`S`$ be the remaining labels in $`U\setminus R`$. The retained intervals on $`R\cup S`$ still almost cover.

Put $`Q=\prod_{p\in A}p^{(m_p-A_p)_+}`$. On $`R`$ each denominator $`Q/\gcd(Q,v)`$ is divisible by some $`p^2`$ with $`p>K_N`$. Thus [condition (5)](comparison.md#2-two-useful-geometries) holds by the union bound.

Every $`v\in S`$ is divisible by $`Q`$. Cap the numerator valuation in its mask at $`\nu_p(v)-\nu_p(Q)`$ for each $`p\mid Q`$. The modified mask is unchanged under translation by $`1/Q`$ since the numerator changes by $`v/Q`$. At $`p`$ the modified and original masks can only differ when the original numerator is divisible by $`p^{\nu_p(v)-\nu_p(Q)+1}`$. When $`e_p(v)=0`$ the exponent here is at least two, because $`A_p\ge1`$. Otherwise it is at least one. Thus the total measure of the change to the retained union is at most

```math
\frac2N\sum_{v\in S}
\min\left(1,\sum_{p>K_N}\frac1{p^2}
  +\sum_{\substack{p>K_N\\e_p(v)>0}}\frac1p\right)
  =o(1)
```

by (11). The [divisor separation test](comparison.md#2-two-useful-geometries) now gives $`d(S)\to0`$, contradicting minimality. This proves (13).

## 4. One sublist for all primes

For every $`\delta>0`$ there are $`\gamma>0`$ and $`L<\infty`$ such that for every sufficiently large $`N`$ and every probability vector $`(\lambda_p)`$ on the finite set $`\{p:m_p>0\}`$,

```math
\sum_{p:e_p(v)>0}\lambda_p p\exp(\gamma e_p(v))\le L
```

outside at most $`\delta N`$ labels. Otherwise take a violating subsequence with $`\gamma=1/i`$, $`L=i`$ and put $`a_p=\lambda_p p/i`$ in (13). The empty prime set needs no argument.

Use finite minimax on the matrix with rows indexed by subsets of $`U`$ omitting at most $`\delta N`$ labels, and columns indexed by these primes. The entry at a subset and a prime is the sum of $`p\exp(\gamma e_p(v))/N`$ over deficient labels of the subset. For every distribution on columns the preceding inequality gives some row of average at most $`L`$. Hence a probability distribution on rows has every column average at most $`L`$. Equivalently one can separate the convex hull of the rows from the box of vectors with every coordinate at most $`L`$. Any strict separator would have nonnegative coefficients, giving a contradictory distribution on columns after normalization.

Take all labels kept with probability at least $`1/2`$. At most $`2\delta N`$ were omitted, and each column sum on those kept is at most $`2L`$. Taking $`\delta=\eta/2`$ proves (9).
