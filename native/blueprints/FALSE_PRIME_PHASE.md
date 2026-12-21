# A deletion test on finite phase sets

[FALSE_PRIME_PHASE](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [uses OBJ_PHASE_PROJECTION].** Put $`e(t)=\exp(2\pi it)`$. For $`N-2`$ odd speeds $`U`$ and one even speed $`E`$, let

```math
A_S(y)=\frac1E\sum_{j=0}^{E-1}\prod_{u\in S}|1+e(u(j+y)/E)|^2,\qquad
R(y)=\frac{\sum_{u\in U} A_{U\setminus\{u\}}(y)}{A_U(y)}.
```

If $`\|y\|\ge1/N`$, $`A_U(y)>0`$ and $`4\sin^2(\pi/N)R(y)<1`$, then at some $`t=1/2+(j+y)/E`$ all speeds clear $`1/N`$. Indeed the odd speeds could otherwise each time supply a factor at most $`4\sin^2(\pi/N)`$, forcing the reverse inequality after summation.

Take $`N=26`$, $`E=2\operatorname{lcm}(1,\ldots,26)`$, $`U=\{1+iE:0\le i<24\}`$. The speeds are pairwise coprime, since a prime dividing two odd speeds would divide the index difference and hence $`E`$. The minimum of $`R(y)`$ over reduced denominators $`3`$ through $`26`$ is exactly $`96/5`$, attained at denominator three. Thus no such phase certifies, including every odd prime denominator at most $`N`$. At $`y=1/2`$ one has $`R(y)=288/23`$ and the certificate succeeds.

**Step 2 [uses 1].** At $`y`$ of reduced denominator $`q`$, write $`\omega=e(y)`$, $`z=e((j+y)/E)`$. Then $`A_U(y)`$ is the squared coefficient norm of

```math
P(z)=\prod_{i=0}^{23}(1+\omega^i z).
```

Indeed averaging over $`j`$ kills every nonzero frequency of absolute value below $`E`$. The same holds on deleting a factor.

For $`2\le q\le24`$ put $`b=\lfloor24/q\rfloor`$. Then $`P(z)=B(z)^b L(z)`$ with $`B(z)=1-(-z)^q`$, $`\deg L<q`$. Hence $`A_U(y)=\binom{2b}b\|L\|_2^2`$ by disjoint coefficient ranges. On the unit circle

```math
\sum_{i=0}^{q-1}\left|B(z)/(1+\omega^i z)\right|^2=q^2
```

by expanding each polynomial quotient as a geometric sum of length $`q`$. The cross terms vanish by summation over $`i`$. Thus counting deletions only in the $`b`$ complete blocks gives

```math
R(y)\ge bq^2\binom{2b-2}{b-1}/\binom{2b}b
  =b^2 q^2/(4b-2),
```

with equality when $`q\mid24`$. For $`3\le q\le24`$ the smallest bound is $`96/5`$ at $`q=3`$. For $`q=2`$ it gives $`288/23`$.

**Step 3 [uses 2].** For $`q=25,26`$ average the squared moduli instead at $`z=-\omega^{-j}`$, $`0\le j<q`$. This again gives the squared coefficient norms because the degrees are below $`q`$. At every point where $`P`$ is nonzero the deletion ratio is

```math
\sum_{i=0}^{23}|1-\omega^{i-j}|^{-2}
\ \ge\ \frac{q^2-1}{12}-\frac{q-25}{4\sin^2(\pi/q)}.
```

Indeed the sum over all nontrivial roots is $`(q^2-1)/12`$, obtained as $`f'(1)/f(1)+f''(1)/f(1)-(f'(1)/f(1))^2`$ for $`f(z)=1+\cdots+z^{q-1}`$ by logarithmic differentiation. This proves the same lower bound on $`R`$ by summation, since the deleted terms at zeros are nonnegative. The right side exceeds $`96/5`$ by

```math
4\sin^2(\pi/26)>4(3/26-(3/26)^3/6)^2>5/96.
```

At denominator two use $`4\sin^2(\pi/26)<4(7/52)^2<23/288`$. This proves Step 1.

**Step 4 [checks].** `verify_phase_projections` tests cyclic coefficient rotations, deletion cross terms, coefficient norms, the two chord sums and both rational sine comparisons. The failure is for the specified finite phase family. A general even-phase weight is treated separately in [Even Tilt](THM_EVEN_TILT.md).
