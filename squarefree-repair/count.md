# Estimating the high hits

[Main results and proof index](README.md)

Use the [row distribution and reservations](choice.md), including its notation and equation numbers. We prove, for the tests (2) in that chapter,

```math
\lim_{J\to\infty}\limsup_{T\to\infty}
\Pr\big(\text{some (2) for }J\le j<J_{\max}\big)=0. \tag{6}
```

The bounds are uniform on original data satisfying the reservations.

## 1. Large moduli and exceptional vectors

First dispose of (1). For a possible $`w`$ in (3) we have $`a\ll H`$ since the original frame family is compact and $`Y\ll H`$. There are $`O(HY)`$ possible $`w`$. For any $`a\mid r`$ of this size the cost by (5) is at most $`O(H/r^{1-o(1)})`$, using $`4^{\omega(r)}=r^{o(1)}`$ by the elementary divisor bound. Even summing over all $`a\mid r`$ still gives at most $`O(H^2Y/r^{1-o(1)})`$ in total per index. As $`\log r>8\max(j,CT)-4BT`$, summation is negligible.

For every other early index with an exceptional possibility, the unique $`w`$ needs a divisor $`f>K\log r`$ of $`r`$ dividing $`J'_w`$. This cannot be a single prime at most $`T^4`$ by the initial changes. Two distinct primes up to this size cannot both divide $`f`$ by paired exclusion. Some prime above $`T^4`$ must divide $`f`$ or some prime above $`T`$ must divide to order at least two. By (5) this costs at most

```math
4\omega(r)T^{-4}+4\sum_{p>T}1/p^2
  \ll_{B,b}1/(T\log T)
```

per index, by $`\log r\le8CT`$ and the [elementary prime counts](../divisor-repair/transversal.md#1-elementary-counts). Summing over the $`O_{B,b}(T)`$ early indices gives $`o(1)`$.

For late exceptional indices consider the ordinary primitive vector $`c`$ on the ray of $`w`$. At primes $`p\mid r`$ the valuations of $`J'_c`$ and $`J'_w`$ agree. A prime above $`j^3`$ dividing $`f`$ costs $`O(j^{-2})`$ per index by (5), since $`\log r\le8j`$. We can omit all these events.

For $`Z\ge2`$ put

```math
U(c,Z)=\prod_{p\le Z,\ p\nmid M,\ p\ {\mathrm{prime}}}
p^{B1_{\{p\mid J'_c\}}}.
```

Writing $`\eta=1/\log Z`$, we have

```math
\mathbb E\,U(c,Z)^\eta
  \le \prod_{p\le Z}\big(1+4(p^{B\eta}-1)/p\big)\ll_B 1. \tag{7}
```

In the product on the right use all primes through $`Z`$. Indeed the expansion uses the bound $`4^{|S|}/\prod_{p\in S}p`$ on joint divisibility for any subset of the displayed primes, by the proof of (5). Then $`p^{B\eta}-1\ll_B\eta\log p`$, and $`\sum_{p\le Z}(\log p)/p=O(\log Z)`$ by the factorial estimate.

If $`x_w>2^{4BT+(\log j)^3}`$, (3) forces $`f>2^{(\log j)^3}/2`$ since $`A_j\le1`$. With $`Z=j^3`$ we have $`f\le U(c,Z)`$ after the omission above. Thus (7) gives a summable cost $`O_B(2^{-(\log j)^2/3})`$ per index. Otherwise $`c`$ belongs to the second exclusion rule by (4) and the bound on $`x_w`$. For $`I\le j<2I`$ in a dyadic block, one fixed $`c`$ suffices for all these indices. By that rule the only remaining possibility requires

```math
U(c,2^{\sqrt{\log(2I)}})>\sqrt I.
```

Indeed every prime of $`f`$ is outside $`M`$, and its exponent in $`f`$ is at most $`B`$. By (7) the cost for the whole block is $`O_B(2^{-\sqrt{\log I}/3})`$. This is summable over dyadic $`I`$ and the sum tends to zero since $`I>CT/2`$.

## 2. Other vectors through polynomially many shells

For $`j\le T^{10}`$ outside (1), consider a fixed divisor $`a\mid r`$ in (3) with $`ea^2\le4YH`$. Recall $`f=r/a`$. Choose a set $`S`$ of primes of $`f`$ by multiplying their full prime powers in $`f`$ until their product $`z`$ first satisfies

```math
z\ge a/(4 Y A_j).
```

This is possible since $`ea^2\le4YH`$, and one can use the empty product when the threshold is at most one.

Under the initial law (after individual exclusions), fix all coordinates outside $`S`$. Then $`w`$ must be annihilated by the specified row modulo $`ef/z`$. Among the original primitive vectors of $`\Lambda_e`$ satisfying (3) there are

```math
O(1+HYz/(a^2 ef))=O(Y A_j z/a)
```

such candidates. Indeed distinct possibilities have determinant a nonzero multiple of $`ef/z`$ by primitivity of the specified row and the single positive representative on a primitive ray of $`\Lambda_e`$. Scale the coordinates by $`1/(2H),1/Y`$ to bound their lengths by $`\sqrt2/a`$ and use angular separation.

For each candidate the remaining conditions cost at most $`2^{|S|}/z`$. The preceding argument also holds after conditioning on avoidance of all pairs outside $`S`$. The further conditioning on the remaining pairs costs at most another $`2^{|S|}`$ by the proof of the paired exclusions. The total probability for this $`a`$ is therefore

```math
\ll (Y A_j/a)\,4^{|S|}
  \ll (Y A_j/a)^{1-\gamma},
  \qquad \gamma=2/\log T.
```

In the last bound use $`p>T`$ and minimality before the last prime, handling an empty set or a bound above one trivially.

Here $`Y=1`$. Uniformly for these $`j`$,

```math
\sum_{a\mid r} a^{-1+\gamma}
  \le\prod_{p\mid r}(1-p^{-1+\gamma})^{-1}=O(1).
```

Indeed for $`T<p\le T^{12}`$ the extra factor $`p^\gamma`$ is bounded, and the sum of reciprocals there is bounded by the Euler products in [the elementary estimates](../divisor-repair/transversal.md#1-elementary-counts). There are $`O(T^{10})`$ larger primes to consider by the bound on $`\log r`$. Consequently by Hölder the total contribution from $`J\le j\le T^{10}`$ is

```math
\ll_{B,b} (b T^{10})^\gamma
  \left(\sum_{j\ge J} A_j\right)^{1-\gamma},
```

sufficient for (6).

## 3. Other vectors at large indices

Suppose $`T^{10}<j<J_{\max}`$ and $`\log d\le8j`$. Scale the coordinates of $`\Lambda_e`$ to $`(x/(2H),y/Y)`$ so it has covolume $`\Delta=e/(2HY)`$. Take a shortest nonzero vector of length $`\lambda`$. It is primitive, so complete to a basis and subtract a multiple of the first vector to leave parallel component at most $`\lambda/2`$ in absolute value. The perpendicular component has magnitude $`\Delta/\lambda`$. By minimality, $`\lambda^2\le2\Delta`$. All columns counted in (2) have coordinates $`(i,b')`$ in this integer basis satisfying

```math
|i|\le A=4/\lambda,\qquad
|b'|\le B'=2\lambda/\Delta,
```

by resolving the two components of a vector of norm at most $`\sqrt2`$. In particular $`A\ge2^{j/3}`$ for large $`T`$.

For $`b'\ne0`$ we may count all columns satisfying (2). In these coordinates the remaining congruence uses a primitive row modulo $`r`$, since the change of integer basis has determinant of absolute value $`e`$ coprime to $`r`$. Condition on every prime at most $`T^4`$. The part $`r_0`$ of $`r`$ supported there has $`\log r_0=O_B(T^4\log T)=o(j)`$. At larger primes we have the independent primitive law with only the individual late exclusions, at most $`O((1+\log p)^2)`$ directions per prime. The change of basis permutes directions and preserves uniform lifts. Hence the [rectangle count](rectangle.md) gives an expectation

```math
O(AB'/r)=O(Y A_j).
```

For $`b'=0`$ only one positive primitive direction of $`\Lambda_e`$ is possible. We still need only the terms $`ea^2\le4YH`$. For them the sum by (5) is at most

```math
\frac{\tau(r)4^{\omega(r)}}r \sqrt{4YH/e}
  \ll Y A_j.
```

Indeed $`\tau(r)4^{\omega(r)}=2^{o(j)}`$ whereas $`YH/e\ge 2^{j-4BT}`$. Thus the answer here is also bounded by a multiple of $`Y A_j`$. The extra weights $`Y=10T^2`$ occur only at $`j\ge D/2`$ and cost at most $`10T^{-2}`$ in the sum by the choice of $`D`$. This completes (6).
