# THM_FIRST_HEIGHT

[THM_FIRST_HEIGHT](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [uses OBJ_LIFT_LOAD].** Let $`n`$ be sufficiently large, $`\delta=1/(n+1)`$, $`Q>1`$ integral and $`j`$ uniform modulo $`Q`$. Consider $`m\le49n/100`$ events

```math
E_v=\{\|s_v+j u_v/B_v\|\le\delta\},
  \quad B_v\mid Q,\quad B_v>1,\quad (u_v,B_v)=1,
```

with arbitrary real offsets. Repetition is allowed. We claim that if these events cover all $`j`$, some prime $`p\mid Q`$ satisfies

```math
\sum_{p\mid B_v}\sqrt{p/B_v}\ \ge c\log p \tag{1}
```

with an absolute $`c>0`$. Assume every such sum is smaller. Below, implicit constants are independent of small $`c`$.

**Step 2 [uses 1].** Use the independent base-$`p`$ digits of the Chinese remainder coordinates of $`j`$. If a subset of digits in $`j\bmod B_v`$ is kept uniform while the others are fixed, and in every prime they form a suffix from some digit to the most significant digit (possibly empty), they give a uniform grid of size $`D`$ modulo one after the affine substitution, where $`D`$ is their alphabet product. Indeed fixing the lower digits is a single congruence modulo $`B_v/D`$. Thus the conditional probability of $`E_v`$ is at most $`2\delta+1/D`$.

For small events, those with $`B_v\le 1000n`$, put $`P_v=`$ largest prime divisor of $`B_v`$ and

```math
x_v=5000(B_v/P_v)^{1/4}/B_v.
```

For each prime $`p`$, (1)'s assumed failure implies

```math
\sum_{v:\,p\mid B_v}x_v\le5000 c\frac{\log p}{p},\qquad
\sum_{v:\,p^2\mid B_v}x_v\le5000 c\frac{\log p}{p^{5/4}}, \tag{2}
```

summing over small events. Indeed $`x_v\le(5000/p)(p/B_v)^{3/4}`$. In particular $`x_v\le1/2`$ once $`c`$ is small.

**Step 3 [uses 2].** Join distinct small events sharing a prime. For each such event the sum of its neighbors' $`x`$ is bounded by

```math
5000c\sum_{p\mid B_v}\log(p)/p
  \le5000c(1+\log(B_v/P_v)).
```

Consequently

```math
\Pr(E_v)\le 2001/B_v\le x_v \prod_{w\sim v}(1-x_w)
```

for sufficiently small $`c`$, since $`\log(1-x)\ge-2x`$ for $`0\le x\le1/2`$. Thus all small events can be avoided simultaneously. More precisely, given avoidance of any collection of other small events, $`E_v`$ has probability at most $`x_v`$. Induct on the conditioning size, first checking positivity by adjoining the last event using the preceding bound. Omit neighbors from conditioning to recover the original probability by independence. Restoring them costs at most the reciprocal product by the induction hypothesis applied one at a time.

**Step 4 [uses 2, 3].** Condition on avoiding all small events. For each remaining $`E_v`$, choose suffix digits as in Step 2. If $`\mathcal N`$ consists of small events using any chosen digit, the conditional probability is at most

```math
(2\delta+1/D)\exp(2\sum_{w\in\mathcal N}x_w). \tag{3}
```

Indeed omit $`\mathcal N`$, leaving the chosen digits uniform, then restore it as in Step 3.

Fix $`Y=c_0\log n`$ with $`c_0>0`$ an absolute constant so small that $`\prod_{p\le Y}p\le n^{1/4}`$, by the central binomial coefficient bound $`\sum_{p\le Y}\log p=O(Y)`$. For $`1000n<B_v\le n^{3/2}`$ with a prime divisor $`p\le Y`$, use all digits. The sum in (3) is $`O(c\log n)`$ by (2). These events number at most $`c n^{3/4}\sum_{p\le Y}\log(p)/\sqrt p`$ by failure of (1). Taking $`c`$ small, each conditional probability is $`O(n^{-1+1/8})`$, so their total tends to zero.

**Step 5 [uses 4].** For every other remaining event keep available all its digits except the least significant at each prime $`\le Y`$. Their alphabet product is $`\ge1000n`$, since either no such prime occurs or $`B_v>n^{3/2}`$. Select the available digits prime by prime, taking a whole suffix each time and stopping as soon as $`D\ge1000n`$. A small event using a chosen digit at $`p\le Y`$ has $`p^2\mid B_w`$. Their combined $`x`$ cost is $`O(c)`$ by summability of $`\log p/p^{5/4}`$. For chosen $`p>Y`$, before the last selected prime, the sum of $`\log(p)/p`$ is at most $`\log(1000n)/Y`$, since at least one digit was selected per prime. The last costs at most one. Thus (2) and (3) give a total probability bound over this class of

```math
\frac{49n}{100}\left(\frac{2}{n+1}+\frac1{1000n}\right)\exp(O(c)).
```

Choose $`c`$ small enough that this is $`<99/100`$. The conditional union probability is strictly below one for large $`n`$, proving (1).

**Step 6 [uses 1–5].** Let $`v_1<\cdots<v_n`$ be positive integers with gcd one, $`L(V)\le\delta`$, and assume LRC at every smaller size. If an integer $`G`$ divides more than $`51n/100`$ speeds, then $`\log G=O(n)`$. Indeed for any $`1<Q\mid G`$ the $`Q`$-multiples form a proper sublist, hence have a witness with clearance $`>\delta`$. Vary this time by $`j/Q`$. The other speeds must cover all lifts and have $`B_v=Q/(v,Q)>1`$. Apply (1), remove one factor $`p`$ from $`Q`$, and repeat from $`G`$ down to one. Each speed contributes $`O(1)`$ in total to the left sides. Whenever it contributes, its $`B_v`$ decreases to $`B_v/p`$ and it pays the inverse square root of that new value. These values decrease at least geometrically. Thus $`c\log G=O(n)`$.

**Step 7 [uses 6, THM_POLYNOMIAL_HEIGHT_MAJORITY].** Since $`p_n(V)=0`$, [Polynomial Height, Theorem 1](../../archive/legacy/polynomial-height/README.md#results) at tolerance $`1/2`$ supplies $`k>51n/100`$ speeds divisible by one $`G`$ and $`\le G n^C`$ for absolute $`C`$. Thus $`v_k\le\exp(O(n))`$ by Step 6. For $`k\le i<n`$ put $`m=n-i`$ and $`R_i=\sum_{j>i}v_i/v_j`$. Choose a witness at radius $`1/(i+1)`$ for the first $`i`$ speeds by smaller LRC. Throughout the centered interval of length

```math
w=\frac{1/(i+1)-1/(n+1)}{v_i}
```

the first $`i`$ distances exceed $`\delta`$. On this interval each later speed hits with relative measure at most $`2\delta(1+1/(wv_j))`$, counting full periods and one remainder. Thus

```math
1\le 2\delta m+2(i+1)R_i/m,\qquad R_i\ge m/(100n).
```

Set $`R_n=0`$. Telescoping gives

```math
\frac{v_n}{v_k}=\prod_{i=k}^{n-1}\frac{1+R_{i+1}}{R_i}
  \le \prod_{m=1}^{n-k}\left(1+\frac{100n}{m}\right)
  \le\binom{101n}{n}\le2^{101n}.
```

Hence the largest speed is at most $`\exp(O(n))`$ in every sufficiently large primitive first failure and also in equality cases under the same smaller-size hypothesis. The projection and growth tests are in [verify_first_height_exact](../oracle.py). The use of Polynomial Height is confined to Step 7.


**Step 8 [uses 1–5, 7].** The same hypotheses on $`n`$ and smaller LRC give a stronger dichotomy for arbitrary primitive lists $`V`$ of size $`n`$. There is an absolute $`D_0`$ such that

```math
p_{n+1}(V)\ge e^{-D_0 n}
  \quad\text{or}\quad
p_{n+1}(V)=0,\quad\max V\le e^{D_0n}.
```

It suffices to bound the strictly positive case. If $`p_{n+1}(V)\ge c_*`$, where $`c_*`$ is the threshold from Polynomial Height in Step 7, this is immediate. Otherwise $`p_n(V)\le p_{n+1}(V)<c_*`$, so take the same $`G`$ and core. Starting with $`Q=G`$, remove primes meeting (1) on the list of nonmultiples of $`Q`$, as in Step 6, until there are none or $`Q=1`$. The geometric accounting in Step 6 gives $`G/Q\le\exp(O(n))`$.

Put $`W=\{v/Q:v\in V,\ Q\mid v\}`$ and $`d=|W|`$. It contains $`k>51n/100`$ speeds bounded by $`n^C G/Q`$. For every $`s\in[0,1)`$ avoiding $`W`$ at radius $`\delta`$, use $`t=(s+j)/Q`$ with uniform $`j\bmod Q`$. The $`Q`$-nonmultiples give Step 1's events with offsets $`vs/Q`$. By Steps 3–5 all are avoided with probability at least $`2^{-n}/200`$. Indeed avoiding the small events costs at worst $`\prod_v(1-x_v)\ge2^{-n}`$, and then the conditional probability of a remaining event is less than $`199/200`$ in union for large $`n`$. This includes $`Q=1`$ by the empty case. Integrating yields

```math
p_{n+1}(V)\ge 2^{-n}p_{n+1}(W)/200.
```

Also $`p_{n+1}(W)>0`$ by projection.

**Step 9 [uses 7–8].** Order $`W=\{u_1<\cdots<u_d\}`$ and define $`R_i=\sum_{j>i}u_i/u_j`$. Stop at the first $`i\ge k`$ with $`i=d`$ or $`R_i<(n-i)/(200n)`$. The telescoping calculation of Step 7 through this index has a final factor at most $`1+R_i\le2`$, so $`u_i\le\exp(O(n))`$. If $`i<n`$, the same interval argument with $`v_i=u_i`$ gives

```math
p_{n+1}(W)\ge w\Big(1-2\delta(d-i)-\frac{2(i+1)}{n-i}R_i\Big)
  \ge w/100\ge\exp(-O(n)).
```

Here $`w=(1/(i+1)-1/(n+1))/u_i`$. If $`i=n`$, a positive gap between the finitely many closed forbidden arcs has endpoints of denominators $`(n+1)u_j,(n+1)u_l`$, so its length is at least $`1/((n+1)u_n^2)`$. Step 8 finishes. The positive-gap and prefix tests are in [verify_first_height_mass](../oracle.py).
