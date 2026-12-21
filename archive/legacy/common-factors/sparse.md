# Starting from one later common prime

[Main results and proof index](README.md)

Use $`A,B,h`$ from [prime comparisons](comparison.md). We prove [Theorem 2](README.md#1-the-estimates). A small power permits simultaneous tests on all the individual returns, even at centers of high multiplicity.

## 1. A penalty for earlier agreements

Use $`\alpha=1/1000`$ and an absolute $`\epsilon>0`$ small enough that

```math
2\epsilon^\alpha<e^{-\alpha}/6.
```

For an ordered triple of individual returns at different centers let $`k=\omega_A(d)`$ and $`a_q(i)=\nu_q(v_i)`$. Assign the weight

```math
w=1_{\{\sum_{q\in A:\ a_q(3)\ge\max(a_q(1),a_q(2))}1/q
\ \ge h/3\}}\,\exp(-(k-\epsilon h)_+).
```

At least one ordering of any triple passes the indicator, by summing the three choices of the third return.

Given a configuration $`Y`$ and an ordered pair of its centers, write $`Z(Y)`$ for the sum of weights over all triples with the first two returns at those centers. Let $`Z_q(Y)`$ impose also $`a_q(3)\ge\max(a_q(1),a_q(2))`$. Both sums increase under addition of returns, and $`0\le Z_q\le Z\le R^3`$ when there are $`R`$ individual returns.

Take any fixed representatives at the two distinguished centers and let $`J_q`$ be their agreement indicator. With the selected configuration from [projection §2](projection.md#2-the-choice-at-a-prime), define

```math
\begin{aligned}
  S&=\sum_{p\in B}\frac1p\,\mathcal E_{T/p} Z(Y)^\alpha,\\
  D&=\sum_{p\in B}\frac1p\,\mathcal E_{T/p}
    \sum_{q\in A} J_q Z(Y^{[q]})^\alpha.
\end{aligned} \tag{1}
```

## 2. Upper bound

At every $`q`$ all triples occurring in $`Y^{[q]}`$ agree pairwise there. Hence

```math
\sum_{q\in A}Z(Y^{[q]})\le\sum_{\mathrm{triples}}k w
  \le 2\epsilon h Z(Y)+O_\epsilon(h e^{-\epsilon h}R^3).
```

The last estimate uses the penalty for $`k>2\epsilon h`$. By concavity, with $`M=\sum_{q\in A}J_q`$,

```math
\sum_{q\in A}J_q Z(Y^{[q]})^\alpha
  \le M^{1-\alpha}
  \left((2\epsilon h)^\alpha Z(Y)^\alpha+
  O_\epsilon(h^\alpha e^{-\alpha\epsilon h}R^{3\alpha})\right).
```

On $`M\le2h`$ the first coefficient is at most $`2\epsilon^\alpha h`$. Control the remaining terms by Cauchy over the pair integral and the later prime sum, using [comparison (2)](comparison.md#1-counting-prime-factors-on-one-pair) on $`M`$ and [windows (5)](windows.md#2-averaging-over-the-later-primes) on $`R`$ since $`6\alpha<1/10`$. Thus for an absolute $`c_1>0`$,

```math
D\le2\epsilon^\alpha h S+O(L^2 e^{-c_1 L}). \tag{2}
```

## 3. Lower bound

Write $`F_q(s)=\mathcal E_s Z_q^\alpha`$. We claim

```math
D\ge e^{-\alpha}
\sum_{p\in B,\ q\in A}\frac{F_q(T/(pq))}{pq}
  -O(e^{-L}). \tag{3}
```

For fixed $`p,q`$ put $`s=T/p`$. Use [projection (5)](projection.md#3-exact-change-of-variables) at $`q`$. In the smaller window of width $`s/q`$ discard the configurations irregular at $`q`$. Their pair integral is $`O(q^{-1/100})`$ by [windows (3)](windows.md#1-rare-level-patterns), since $`1+\log^+(1/s)\ll e^{2L}\le q^{1/1000}`$ with room for the constant for large $`L`$.

For a triple counted by $`Z_q`$ in the remaining configurations, the two distinguished centers have the minimal level. Indeed any third level at least both of theirs would otherwise yield two centers higher than the minimum. Thus every counted triple survives the level cut. Use a nonzero digit for a positive cut and every digit for cut zero. On lifting, no lower return at either distinguished center is possible. Therefore $`J_q=1`$ whichever representatives are used. As in [windows (6)](windows.md#2-averaging-over-the-later-primes) one may first replace $`J_q`$ on a successful selection by the stronger condition of equal maximal levels and either cut zero or nonzero digit. This is determined by the transformed selection and the permissible digit test.

For each retained individual triple all levels and all other agreement tests are unchanged by lifting. The penalty can fall by at most a factor $`e^{-1}`$ from the single changed bit at $`q`$. Nonnegativity of the weights therefore gives the contribution $`e^{-\alpha}Z_q^\alpha`$ as a lower bound from each retained narrower configuration. The use of a smaller test with the regularity restriction is justified after projection, where the whole narrower configuration is available. By Cauchy and [windows (2)](windows.md) the discarded integral before multiplication by $`1/(pq)`$, including the digit restriction, is

```math
\ll q^{-1/200}\big(\mathcal E_{T/(pq)} R^{6\alpha}\big)^{1/2}
  \ll q^{-1/200}e^{.04L}.
```

Here $`q\ge\exp(\exp(L/8))`$. This proves (3).

Now $`s^2 F_q(s)`$ is nondecreasing by inclusion of returns, and $`F_q(Te^{-u})\ll e^{.04L}`$ on the range of [comparison (4)](comparison.md#2-shifting-the-average-over-later-primes) by windows (2). Shift the $`p`$ sum to replace $`T/(pq)`$ by $`T/p`$ at total cost $`O(L e^{-.46L})`$. For each configuration,

```math
\sum_{q\in A}\frac{Z_q^\alpha}{q}
  \ge Z^{\alpha-1}\sum_{q\in A}\frac{Z_q}q
  \ge (h/3) Z^\alpha,
```

with zero in the middle if $`Z=0`$. Thus

```math
D\ge \tfrac13 e^{-\alpha}h S-O(e^{-.4L}).
```

Together with (2) this gives $`S\ll L e^{-c_2 L}`$ for an absolute $`c_2>0`$.

## 4. Return to the original time

At every $`p\in B`$ the weights are unchanged under projection at $`p`$. Deleting returns by the level cut only decreases the sum. Thus

```math
\mathcal E_T\sum_{p\in B} Z(Y^{[p]})^\alpha\le S.
```

The probability that some $`p\in B`$ has divisible returns at two distinct centers is $`O_T(\sum_{p\in B}p^{-2})`$ with the constant also depending on $`C`$, by [the individual pair bound](projection.md#1-windows-and-pair-integrals). Otherwise for any triple with a common $`p\in B`$ all three returns survive the selection at $`p`$ using any two of their centers. Use the ordering passing the weight indicator. If $`k\le\epsilon h`$, this triple contributes weight one. The last displayed estimate multiplied by $`T^2`$, together with the exceptional probability, proves Theorem 2, for example with $`\delta=\epsilon/10`$.
