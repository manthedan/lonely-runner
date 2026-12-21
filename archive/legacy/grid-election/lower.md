# Two constructions for the grid estimates

[Statement and proof index](README.md)

Both constructions have $`V=S\sqcup W`$, with $`S`$ on the stated grid and $`W`$ the nonmultiples of its step $`g`$. All defects in $`W`$ are primes at least $`B`$, and there are at most $`N/B`$ labels per such prime.

We use the elementary observation

```math
\Gamma\ge\Delta-4|S|^2/N^2. \tag{10}
```

Indeed each newly won interval can be charged its length except for overlaps with other winning intervals in the election on $`S`$. These overlaps are at distinct centers. For each ordered pair of distinct labels their sum of overlap lengths is at most $`4/N^2`$ by [the distinct-center calculation](../election-loss/README.md#2-the-upper-bound-by-narrowing-the-intervals). Intervals of one speed at different centers are disjoint up to null sets.

## 1. A single product for polynomial grid lengths

Fix $`A\ge0`$, let $`C=B^A`$, $`Y=\log B`$ and take $`0<\delta<1`$. Put

```math
N=4\lceil B\rceil,\qquad
x=(A+2-\delta)Y,\qquad
b=\prod_{p\le x}p,\quad k=\pi(x),\quad
r=\lfloor k/(A+2)\rfloor.
```

Let $`\mathcal D`$ consist of all products $`d`$ of $`k-r`$ distinct primes dividing $`b`$. Thus $`c=b/d`$ has $`r`$ prime factors. By the prime number theorem $`k\sim(A+2-\delta)Y/\log Y`$. Consequently

```math
c\le x^r<B,\qquad d\le x^{k-r}\le B^{A+1}
```

for all sufficiently large $`B`$, using the strict gap given by $`\delta`$ in each exponent.

Choose $`\lceil B\rceil`$ distinct primes $`q`$ from $`[B Y^3,2 B Y^3]`$, possible by the prime number theorem, and let $`g`$ be their product. Use the labels

```math
S=\{g d:d\in\mathcal D\},\qquad
W=\{(g/q)b:q\text{ chosen}\}.
```

They are distinct. We have $`|S|=\binom kr=B^{o(1)}`$ and $`\max S\le g C N`$. Each prime defect occurs once and every deleted speed is smaller than every speed in $`S`$.

At a center $`n/(g d)`$, with $`n`$ uniform modulo $`g d`$, require $`(n,d)=1`$. The only speed in $`S`$ giving this center is $`g d`$, since any other $`d'`$ would have to be divisible by $`d`$ despite having the same number of prime factors. There is a competitor at this center if $`q\mid n`$ for some chosen prime, since $`n b/(dq)`$ is then integral. Those prime conditions are independent of each other and of $`(n,d)=1`$. Their union has probability at least a constant times $`Y^{-3}`$ by summing their reciprocals and the pair products. Also $`\varphi(d)/d\ge 1/(k+1)`$ by bounding the $`j`$th smallest prime below by $`j+1`$. This proves

```math
\Delta\gg\frac{\binom kr}{B\,Y^3(k+1)}.
```

The error in (10) is negligible in comparison. By the factorial asymptotic, writing $`H(t)=-t\log t-(1-t)\log(1-t)`$,

```math
\log\binom kr=\left((A+2-\delta) H(1/(A+2))+o(1)\right)
  \frac{Y}{\log Y}.
```

Since $`(A+2)H(1/(A+2))=f(A)`$, sending $`\delta`$ to zero proves the lower bound in (3).

## 2. When a longer grid needs a different construction

Use $`Y=\log B`$, $`U=e^2+\log(C B^3)`$, $`R=Y/\log U`$. Suppose first that $`R\to\infty`$. To prove the lower bound in (2) pass to any subsequence where $`(\log R)/\log U`$ has a limit, necessarily in $`[0,1]`$. If the limit is one, then $`R\log R\sim Y`$ and §1 with $`A=0`$ suffices by monotonicity in $`C`$.

It remains to treat subsequences on which

```math
R\le U^{1-\omega} \tag{11}
```

for some fixed $`0<\omega<1`$. This includes the other task, showing that a positive lower bound persists whenever $`R`$ is bounded above. In this range $`Y=o(U)`$, so $`\log C\sim U`$. Fix $`0<\eta<\min(1/4,\omega/4)`$ and set

```math
\begin{gathered}
X=(\log C)/3,\qquad h=\log X,\qquad
Q_*=\max(B Y^3,X^2),\\
m=\left\lceil\frac{\log Q_*+2h}{(1-\eta)h}\right\rceil,
  \qquad K=\min\{a\ge m:\binom am\ge h\}.
\end{gathered} \tag{12}
```

Then $`X\to\infty`$. For $`R\to\infty`$ we have $`m\sim R/(1-\eta)`$, while for bounded $`R`$ the integer $`m`$ is bounded. Also

```math
K\le m+\lceil h\rceil,\qquad
h\le J:=\binom Km\le(m+1)h,\qquad
K X^{-1+\eta}=o(1).
```

The middle upper bound uses the ratio of consecutive binomial coefficients, and the last estimate follows from (11).

The construction builds on the [earlier prime exchanges](../election-loss/README.md#3-three-families-of-prime-bands). Here we exchange $`m`$ factors of one family for **one** fresh factor from a second family and one defect prime. Controlling the dependence on $`m`$ will give the coefficient of $`R\log R`$.

## 3. The available divisors

Use three disjoint families of primes.

* $`\mathcal P`$ contains all primes in $`[X^{1-\eta},X]`$.
* For $`0\le j<L=\lfloor h/(8\log16)\rfloor`$ let $`\mathcal R_j`$ contain all primes in $`[X^{1/4}16^j,2X^{1/4}16^j)`$. Use $`\mathcal R`$ for the union of these bands and put $`\ell=\lfloor L/2\rfloor`$.
* $`\mathcal Q`$ is the union of all dyadic prime bands in $`[Q_0,Q_1)`$, where $`Q_0,Q_1`$ are respectively the smallest powers of two at least $`Q_*`$ and $`4X^m`$.

By the prime number theorem the reciprocal sum over $`\mathcal P`$ is bounded above and below by positive constants depending only on $`\eta`$. Each $`\mathcal R_j`$ has reciprocal sum $`\asymp1/h`$. The sum over $`\mathcal Q`$ is $`O_\eta(1)`$ since $`\log Q_1=O_\eta(\log Q_0)`$ by (12). These facts also follow by summing the prime number theorem on dyadic intervals, where the reciprocal sum at scale $`z`$ is $`\asymp1/\log z`$.

Let $`M`$ be the product of the primes in $`\mathcal P,\mathcal R`$, and $`g`$ the product of $`\mathcal Q`$. Then $`M\le C`$ for large $`B`$, since the product of all primes through $`X`$ has logarithm $`(1+o(1))X`$. Use two types of divisors of $`gM`$, always choosing at most one prime from each $`\mathcal R_j`$.

* Type 0 has $`K`$ primes of $`\mathcal P`$ and $`\ell`$ of $`\mathcal R`$.
* Type 1 has $`K-m`$ primes of $`\mathcal P`$, $`\ell+1`$ of $`\mathcal R`$ and one of $`\mathcal Q`$.

Write $`S_i`$ for the total reciprocal mass of divisors of type $`i`$. We claim

```math
S_1/S_0\le C_\eta^m (m+1)! \tag{13}
```

for some $`C_\eta`$ independent of $`B,C,m`$. For $`0\le a\le K`$ write $`e_a`$ for the reciprocal sum of products of $`a`$ distinct primes in $`\mathcal P`$. For $`1\le a\le K`$ we have $`a e_a\ge c_\eta e_{a-1}`$ since after removing up to $`K`$ specified primes the removed mass is at most $`K X^{-1+\eta}=o(1)`$. For the $`\mathcal R`$ products, going from $`\ell`$ to $`\ell+1`$ factors gains a ratio at most $`O(1/h)`$ by the bounded total mass and division by $`\ell+1`$. The extra $`\mathcal Q`$ factor has bounded mass. Together these estimates give

```math
S_1/S_0 \ll_\eta c_\eta^{-m} K(K-1)\cdots(K-m+1)/h,
```

which proves (13) by the bound for $`J`$.

## 4. Many choices for the removed factors

At least half the type 0 reciprocal mass is on divisors $`c`$ having $`\gg_\eta h`$ products of $`m`$ of their $`\mathcal P`$ factors that are pairwise separated by a ratio of at least four. Call such $`c`$ good.

To prove the claim, sample a type 0 divisor with probability proportional to its reciprocal and order the $`K`$ factors of $`\mathcal P`$ uniformly. Conditional on all but one of these factors, the remaining prime has probability proportional to its reciprocal among the unused choices. The normalizing mass is bounded below by the argument of §3. For any two distinct $`m`$-subsets of positions, fix all primes except a prime in the first subset outside the second. If the two products are in the same dyadic interval, that last prime lies in a specified interval of ratio two. Its conditional probability is $`O_\eta(1/h)`$, by the prime number theorem and the lower cutoff $`X^{1-\eta}`$.

Thus the expected number of ordered pairs of subsets with products in a common dyadic interval is at most $`J+O_\eta(J^2/h)=O_\eta(J^2/h)`$. By Markov's inequality, on at least half the mass this count is at most twice its expectation. Cauchy gives $`\gg_\eta h`$ occupied dyadic intervals. Keep one index class modulo three among them and one product per retained interval to obtain the separation.

## 5. Choosing the two speed sets

For dyadic $`D`$, let $`W_D`$ be the reciprocal mass of good type 0 divisors in $`[D,2D)`$, and $`Z_D`$ that of all type 1 divisors in $`[D/2,10D)`$. We have $`\sum_D W_D\ge S_0/2`$ and $`\sum_D Z_D\le6 S_1`$, so for some $`D`$ with $`W_D>0`$,

```math
Z_D\le 12 W_D S_1/S_0.
```

Use all the divisors defining $`W_D`$ in type 0. In type 1 use the following rule. Fix the primes from $`\mathcal P,\mathcal R`$ and one dyadic band of $`\mathcal Q`$. Include every choice from this last band if some such choice gives a divisor in $`[D,5D)`$. Every selected divisor then lies in $`[D/2,10D)`$.

For each selected divisor $`c`$ take the speed $`gM/c`$. The two types give $`S`$ and $`W`$ respectively. For type 0, $`M/c`$ is integral and $`\le C`$. At type 1 the defect is exactly the prime chosen from $`\mathcal Q`$. With $`n_0=|S|`$, $`n_1=|W|`$, (13) gives, enlarging $`C_\eta`$ if necessary,

```math
n_1/n_0\le 10 Z_D/W_D \le C_\eta^m (m+1)!. \tag{14}
```

For a given dyadic band of $`\mathcal Q`$ every prime has the same number of selected labels, and the band contains at least $`B`$ primes for all large $`B`$ by $`Q_0\ge B Y^3`$. Therefore each prime occurs as defect on at most $`n_1/B`$ labels.

## 6. Winning at many centers

Fix a label $`gM/c`$ of type 0. Choose a fresh prime $`r`$ from an unoccupied $`\mathcal R`$ band. For each of the $`\gg_\eta h`$ pairwise separated products $`p_*`$ from §4 use all primes $`q`$ with

```math
2p_*/r\le q<(9/4)p_*/r.
```

These lie in $`\mathcal Q`$ since $`p_*\ge X^{(1-\eta)m}\ge Q_* X^2`$, $`r\le X^{3/8}`$ and $`p_*\le X^m`$. The intervals of primes are disjoint for fixed $`r`$. Each has reciprocal sum $`\gg 1/(m h)`$ by the prime number theorem. The total for that $`r`$ is thus $`\gg_\eta1/m`$.

At a uniform numerator $`n`$ modulo $`gM/c`$, require that the primes of this speed dividing $`n`$ be **exactly** $`r,q`$. These events are disjoint and each has probability at least $`c_\eta/(r q)`$ by independence and the bounded total reciprocal prime mass. All fresh $`r`$ together have reciprocal mass bounded below since at least half the $`\mathcal R`$ bands are available. Thus these events account for a fraction at least $`a_\eta/m`$ of the centers, for some $`a_\eta>0`$.

On each such event the divisor $`c'=c r q/p_*`$ is a selected type 1 divisor, since $`2\le c'/c<9/4`$. It gives a smaller speed with the same center because $`c'\mid nc`$. On the other hand a type 0 divisor giving this center must use precisely the $`\mathcal P`$ factors of $`c`$, and all but one of the $`\mathcal R`$ factors of $`cr`$. Replacing any one factor of $`c`$ by $`r`$ changes its size by a factor of at least eight in one direction, impossible inside $`[D,2D)`$. Thus this center becomes newly won by its unique speed in $`S`$.

Choose

```math
N=\lceil A_\eta m (n_0+n_1)\rceil
```

with $`A_\eta\ge\max(3,4/a_\eta)`$. All size and individual exception bounds in the statement hold. By the preceding count and (10),

```math
\Gamma\ge\frac{2a_\eta n_0}{mN}-\frac{4 n_0^2}{N^2}
  \ge\frac{a_\eta n_0}{mN}.
```

When $`R`$ is bounded the right side has a positive lower bound by (14). When $`R\to\infty`$, (14) gives

```math
\log\Gamma\ge-m\log m-O_\eta(m).
```

Since $`m\sim R/(1-\eta)`$, sending $`\eta`$ to zero proves the lower half of (2). This and §1 complete the proof.
