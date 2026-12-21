# Cutting at the largest prime power

[Main results and proof index](README.md)

We prove [Theorem 2](README.md). From any subsequence take a further one with a [minimal sublist for retained almost coverage](../retained-bands/joint.md#2-a-minimal-retained-sublist) $`U`$. This means that $`d(U)\to0`$ and any further restriction still having missed measure tending to zero removes only $`o(N)`$ labels, even along subsequences. Keep the original masks throughout. We work on any such $`U`$, for which the input bounds on masses still hold.

## 1. Small prime factors

Use the [real tail bound](../retained-bands/joint.md#3-the-simultaneous-theorem) and [exponential prime weights](../retained-bands/weights.md). They give $`v\le R_N B`$ on all but $`o(N)`$ labels in $`U`$ for every $`R_N\to\infty`$, and the following statement. For every $`\eta>0`$ one can omit at most $`\eta N`$ labels and have

```math
\sum_{v\in U':\,p\mid b_v}\exp(\gamma\nu_p(b_v))\le C N/p
  \quad\text{for every }p \tag{9}
```

on the same remaining list $`U'`$, with $`C,\gamma>0`$ independent of $`p,N`$.

Put $`b_v(Y)=\prod_{p\le Y}p^{\nu_p(b_v)}`$. For any $`Y\ge2`$, possibly varying, (9) gives

```math
\sum_{v\in U'}\log b_v(Y)
  \le (C/\gamma)N\sum_{p\le Y}(\log p)/p\ll_\eta N\log Y. \tag{10}
```

We used $`x\le e^x`$ and the [elementary prime bound](../retained-bands/rational.md#2-the-logarithmic-loss). In particular whenever $`\log Y=o(\log X)`$ we have $`b_v(Y)\le\sqrt X`$ for all but $`o(N)`$ labels of $`U`$. Indeed apply (10) and Markov first at fixed $`\eta`$, then send $`\eta`$ to zero.

## 2. An empty strip

Let

```math
P_v=\max\big(\{1\}\cup\{p^{\nu_p(b_v)}:p\mid b_v\}\big).
```

We claim that

```math
\lim_{K\to\infty}\limsup_N
  \frac1N\#\{v\in U:\log P_v>K\mathcal L\}=0. \tag{11}
```

Suppose otherwise. On a further subsequence a positive fraction have $`\log P_v>A_N\mathcal L`$ for some $`A_N\to\infty`$. Take integers $`j\to\infty`$ with $`j^{j+1}\le A_N`$. Choose a least populated strip

```math
j^i\mathcal L<\log P_v\le j^{i+1}\mathcal L,
  \qquad 1\le i\le j.
```

It costs $`o(N)`$ labels. Write its lower and upper endpoints as $`\log Y,\log X`$, respectively. Thus

```math
Y\to\infty,\qquad \log Y=o(\log X),\qquad
\mathcal L=o(\log X).
```

Delete this strip. Delete also the $`o(N)`$ labels with $`v>XB`$ or $`b_v(Y)>\sqrt X`$ as allowed by §1. The remaining labels split into $`S`$ with $`P_v\le Y`$ and $`R`$ with $`P_v>X`$. The latter part still has positive lower density on the scale $`N`$.

Take

```math
L=\operatorname{lcm}(1,\ldots,\lfloor Y\rfloor),\qquad
Q=G/\gcd(G,L).
```

For any label the new denominator satisfies

```math
q_v=Q/\gcd(Q,v)=b_v/\gcd(b_v,L).
```

Hence $`S`$ consists precisely of the multiples of $`Q`$ in the remaining list. On $`S`$, $`b_v=b_v(Y)\le\sqrt X`$, while on $`R`$, $`b_v>X`$. Apply [(7)](overlap.md) with upper bound $`XB`$ on $`S`$ and with the original $`G`$. Since

```math
\log\log(e^e H X^2)\ll\mathcal L+\log\log(e^e X)=o(\log X),
```

it follows that $`C(S,R)\to0`$.

## 3. The individual errors and the conclusion

For each fixed prime $`p`$, the condition $`p\mid q_v`$ requires $`p^{\nu_p(b_v)}>Y`$. By (9) this holds on at most $`o(N)`$ labels of $`U`$ after sending $`\eta`$ to zero. For $`p>K`$ the same count is bounded by $`(\eta+C/K)N`$ for each fixed $`\eta>0`$. Thus $`\delta\to0`$ in (1) for the remaining list. Also

```math
\limsup_N \tau\le \eta+C\sum_{p>K}1/p^2,
```

using the fixed-prime conclusion on $`p\le K`$, charging omitted labels at most one each, and (9) on $`U'`$ for the tail. Letting first $`K\to\infty`$ and then $`\eta\downarrow0`$ gives $`\tau\to0`$.

Deleting $`o(N)`$ labels increases missed measure by at most $`o(1)`$, so $`d(S\cup R)\to0`$. As $`\tau_1\le\tau`$, formula (1) implies $`d(S)\to0`$. This contradicts the positive lower density of $`R`$ and the minimality of $`U`$, and proves (11).

Finally, given any $`\eta>0`$ choose a fixed $`K`$ large enough that at most $`\eta N`$ labels have $`P_v>Y=\exp(K\mathcal L)`$ eventually. On all other labels $`b_v=b_v(Y)`$. By (10) with this $`Y`$, outside another $`2\eta N`$ labels one has $`\log b_v\ll_\eta\mathcal L`$. This proves (3) together with the real tail in §1. On our subsequence (2) now follows by deleting only $`o(N)`$ labels of $`U`$. As every initial subsequence admits such a further subsequence, (2) holds on the original sequence.
