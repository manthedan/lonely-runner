# THM_RECORD_HEIGHT

[THM_RECORD_HEIGHT](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [uses OBJ_LRC_RECORD].** Use positive distinct integer speeds. Put

```math
d_j=\inf_{1\le |V|\le j}(|V|+1)L(V),\qquad r=d_{n-1},\qquad \lambda=r/n.
```

The union bound and singleton give $`1/2\le d_j\le1`$. The infimum is attained. Indeed take a minimizing sequence of constant size $`k`$, diagonalizing so each integral relation eventually holds or eventually fails. The subgroup of eventual relations has a finite generating set. Hence all late circles $`t\mapsto tV`$ lie in its common kernel $`H\subset\mathbb T^k`$. Their Haar probabilities converge to Haar on $`H`$ by the character test, since the subgroup is the annihilator of $`H`$ by integer diagonal form. Thus maxima of the continuous clearance function converge to its maximum on $`H`$, which bounds each late maximum from above. These lists already attain the infimum. Also $`L(V)`$ has denominator at most $`2\max V`$ because the maximum occurs where two opposite slopes meet, allowing a cusp of one speed.

**Step 2 [uses LEM_LIFT_LOAD, THM_POLYNOMIAL_HEIGHT_MAJORITY].** Take $`n`$ sufficiently large, $`V`$ primitive of size $`n`$, $`L=L(V)<\lambda`$. Then $`p_n(V)=0`$. As in [First Height Steps 6–7](THM_FIRST_HEIGHT.md) we get $`k>51n/100`$ speeds bounded by $`n^C G`$ and divisible by $`G`$, and $`\log G=O(n)`$. Indeed any nonempty proper sublist of size $`i`$ attains clearance at least $`r/(i+1)\ge\lambda>L`$. For any $`Q>1`$ dividing $`G`$ the nonmultiples must therefore cover all $`Q`$ lifts at radius $`L`$. Steps 1–5 there apply at any radius $`\le1/n`$ with unchanged constants, since the estimates use only $`2\delta\le2/n`$.

**Step 3 [uses 2].** Write $`v_1<\cdots<v_n=M`$, $`u=v_{n-1}`$ and $`U=V\setminus\{M\}`$. For $`k\le i\le n-2`$ use the witness for the first $`i`$ on the interval of length $`w=(r/(i+1)-r/n)/v_i`$ centered there. The first $`i`$ speeds clear $`L`$. For $`R_i=\sum_{j>i}v_i/v_j`$,

```math
1\le2L(n-i)+\frac{2L}{w v_i}R_i
  \le 49/50+\frac{2(i+1)}{n-i-1}R_i.
```

Thus $`R_i\ge(n-i-1)/(100n)`$. Telescoping as in First Height Step 7 up to $`n-1`$, with $`1+R_{n-1}\le2`$, gives

```math
u\le e^{O(n)},\qquad 2M\big(L(U)-L\big)\le u.
```

The latter follows by moving a witness for $`U`$ to a half-period of $`M`$ within $`1/(2M)`$. Consequently $`M\le e^{O(n)}`$ whenever $`(n+1)L\le r`$, since $`\lambda-L\ge r/(n(n+1))`$. No smaller-size conjecture is assumed.

**Step 4 [uses 1,3].** Each $`d_n`$ is attained by a primitive list with largest speed $`\le e^{O(n)}`$. Choose a list of least size attaining $`d_n`$ and divide out the gcd. At sufficiently large size apply Step 3 at that size. For the finitely many smaller record indices fix one attaining list each. Thus reduced denominators of $`d_n`$ are $`\le e^{O(n)}`$. Distinct successive records differ by $`\ge e^{-O(n)}`$.

**Step 5 [uses 1–4, LEM_LIFT_LOAD, THM_POLYNOMIAL_HEIGHT_MAJORITY].** Uniformly for all $`n`$-sets, the measure of times clearing $`r/(n+1)`$ strictly is either zero or $`\ge e^{-O(n)}`$ for sufficiently large $`n`$. For the positive case use [First Height Steps 8–9](THM_FIRST_HEIGHT.md), dividing out the gcd first. The radius is smaller, so Steps 1–5 there still work. Each prefix of size $`i<n`$ has a witness at radius $`r/(i+1)`$ by definition. Multiply the test interval length by $`r`$ and the hit radius by $`r`$ to keep the same tail bound. In the positive endpoint case the rational gap is at least $`1/((n+1)\operatorname{den}(r)u_n^2)`$ by the common denominator, where $`u_n`$ denotes the terminal speed in Step 9 there. Use Step 4.

**Step 6 [uses 1,3–4].** Under Step 2, if $`L(U)>\lambda`$ then $`L(U)-\lambda\ge1/(2u\operatorname{den}(\lambda))`$, so $`M\le e^{O(n)}`$. Therefore all primitive lists with $`L<\lambda`$ and $`M`$ above a fixed $`e^{Cn}`$ have $`L(U)=\lambda`$. Also $`U`$ is primitive. Otherwise at its maximizing times translated by multiples of $`1/\gcd U`$, all $`M`$-positions would lie in a single arc of length $`2\lambda<1/2`$ although they form a full grid of order at least two by primitivity of $`V`$.

**Step 7 [direct calculation].** For any fixed list $`U`$ with $`\ell=L(U)<1/2`$, $`u=\max U`$ and $`M>8u^3`$, take all maximizing times $`t`$ modulo one. Write

```math
\theta_t=Mt\bmod1\in(-1/2,1/2],\qquad
A_t=\max\{a\in U:\{at\}=\ell\},\qquad
B_t=\max\{b\in U:\{bt\}=1-\ell\}.
```

If $`|\theta_t|\ge\ell`$ anywhere, $`L(U\cup\{M\})=\ell`$. Otherwise

```math
\ell-L(U\cup\{M\})=\min_t\min\left\{
  \frac{A_t(\ell+\theta_t)}{M+A_t},
  \frac{B_t(\ell-\theta_t)}{M+B_t}\right\}. \tag{1}
```

Indeed all breakpoints of the old lower envelope have denominators at most $`2u`$ by linearity, including cusps and zeros. Any two differ by at least $`1/(4u^2)`$ in time, and any two distinct breakpoint heights have the same separation bound. Hence any value within $`1/(4u^2)`$ strictly of the maximum is on a segment incident to a maximizer. The slopes there are $`A_t`$ on the left and $`-B_t`$ on the right. Moving left by $`(\ell+\theta_t)/(M+A_t)`$ or right by $`(\ell-\theta_t)/(M+B_t)`$ reaches the first contact with the new tent, still on that segment. Before contact the new distance is smaller and cannot exceed the larger of the two contact heights. Indeed $`|\theta_t|`$ itself is smaller than the contact height on the side of its sign and the absolute value is convex before contact. After contact the old envelope falls on that segment. The contact losses are $`<u/M<1/(4u^2)`$, proving (1).

**Step 8 [uses 6–7].** For every sufficiently large $`n`$, the spectrum of $`n`$ speeds strictly below $`\lambda`$ consists of at most $`\exp(O(n^2))`$ exceptional values from primitive lists of height $`\le e^{Cn}`$ and at most $`\exp(O(n^2))`$ full sequences

```math
\lambda-\frac{a}{M+b},\qquad M\equiv j\bmod D,\quad M> e^{Cn},
  \quad a>0,\quad D\le\exp(O(n^2)).
```

Here $`C`$ is one sufficiently large absolute constant. Indeed each primitive $`(n-1)`$-list $`U`$ with $`L(U)=\lambda`$ has $`u\le e^{O(n)}`$ by Step 3 applied at size $`n-1`$ since $`d_{n-1}\le d_{n-2}`$. Take $`D=\operatorname{den}(\lambda)\operatorname{lcm}(U)`$. Every maximizing $`t`$ has denominator dividing $`D`$ by one active speed, so admission and every numerator in (1) are fixed per residue. These numerators are at most $`u`$ with denominators $`\le2u`$ by the breakpoint bound. Hence for $`M>8u^4`$ their minimum divided by $`M+b`$ is achieved by the least numerator and then the greatest corresponding $`b`$, by cross multiplication. Thus (1) gives the listed sequences. Conversely every such progression with all $`|\theta_t|<\lambda`$ is realized. Step 6 and counting the bounded prefixes, residues and small lists give the bounds. In particular there is an infinite sequence iff some $`(n-1)`$-list attains $`d_{n-1}`$ after normalization, since then $`j=0`$ works.

**Step 9 [uses 7].** The signs in (1) matter. In the printed convention of [Kravitz, Lemma 6.9](https://escholarship.org/content/qt3wx931fh/qt3wx931fh.pdf#page=18) the two signs are reversed. With $`U=\{1,4\}`$ the only maximizers are $`2/5,3/5`$ with $`\ell=2/5`$. At $`2/5`$ one has $`(A,B,\theta)=(1,4,1/5)`$ for every $`M\equiv3\bmod5`$. Reflection interchanges $`A,B`$ and negates $`\theta`$. For $`M>512`$ formula (1) gives $`2/5-3/(5(M+1))`$ as the new maximum. The reversed signs predict $`2/5-1/(5(M+1))`$ whose reduced denominator $`5(M+1)`$ exceeds $`2M`$, impossible by Step 1. The [oracle](../oracle.py) checks the peaks and the two signs at $`M=513`$ among other cases.
