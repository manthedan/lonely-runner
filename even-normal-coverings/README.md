# Normal coverings of the symmetric groups of even degree

**Preprint for independent review, 16 December 2026.** AI-assisted mathematics. The proof is a written argument with no Lean verification at present. Three elementary bounded prime estimates have a short [rational check](primes.py).

**Proposed theorem.** For all sufficiently large even $`n`$ having an odd prime divisor, let $`q`$ be the least such prime. If $`n\ne2q`$, then

```math
                 \gamma(S_n)=\frac{n}4(1-1/q)+2.
```

Here $`\gamma`$ counts the fewest proper subgroups whose conjugates cover the group. This is the even-degree conclusion of [Bubboloni, Praeger and Spiga, Conjecture 1](https://arxiv.org/pdf/1310.2911#page=2) outside finitely many degrees. The upper bound is [their Proposition 3.1](https://arxiv.org/pdf/1310.2911#page=8) or [Eberhard and Mellon, Proposition 2.4](https://arxiv.org/pdf/2410.06999#page=5).

[Bubboloni, Praeger and Spiga, end of Section 2](https://arxiv.org/pdf/1903.05187#page=3) explain that Maróti's counterexamples to their general formula have odd degree, leaving even degree open. For powers of two and twice an odd prime, [Eberhard and Mellon, Proposition 4.1](https://arxiv.org/pdf/2410.06999#page=8) give $`\gamma(S_n)=\lfloor n/4\rfloor+1`$ for $`n>36`$. Combining this input with the theorem gives [formula (1.2)](https://arxiv.org/pdf/1903.05187#page=2) for all sufficiently large even degrees. We give no explicit cutoff.

The main step concerns a set of odd labels in which many pairs must share a prime divisor. For most orders a first and a second moment force concentration on multiples of just one prime. When $`n`$ is a very large prime times a small power of two we exploit the two distinct odd classes modulo four, tracking sums and differences separately.

## 1. Reductions

Suppose to the contrary that there is an unbounded sequence with smaller covers. Use maximal proper subgroups throughout, enlarging members of a minimum cover. Write

```math
  N=n/2,\qquad k=N/q\ge2,\qquad
  \gamma(S_n)\le (N-k)/2+1.
```

Let $`K\subseteq\{1,\ldots,n-1\}`$ be the invariant subset sizes covered by the intransitive members, meaning the two orbit sizes of each such member. Let $`X`$ be the complement in that interval. These are symmetric modulo $`n`$. A maximal intransitive subgroup is the full stabilizer of a subset, by containment. Write $`Y`$ for the odd labels in $`X`$ and $`T`$ for the even labels in $`K`$. Thus $`Y=-Y`$, $`T=-T`$ in $`G=\mathbb Z/n\mathbb Z`$. Write $`m=|Y|`$ and $`h`$ for the number of transitive members. An $`n`$-cycle forces $`h\ge1`$, and $`|K|=N-m+|T|`$ gives

```math
                      m-|T|\ge k+2(h-1). \tag{1}
```

We use [Eberhard and Mellon, Lemmas 3.1 and 3.2](https://arxiv.org/pdf/2410.06999#page=7). The relevant consequences are as follows.

* A partition into three positive parts from $`X`$ requires a transitive member. The corresponding permutation is odd. For parts of common gcd one, a proper primitive member other than $`A_n`$ can supply only $`O((\log n)^2)`$ ordered types, from their Lemma 3.2(3)–(5). In the geometric-series case $`n=1+Q+\cdots+Q^{d-1}`$, the exponent is $`O(\log n)`$, determines the base, and has $`O(\log n)`$ splits.
* For a system of blocks of size $`B`$, every orbit on blocks accounts for whole cycles on points, each of length divisible by that orbit length. For three parts $`x,y,z`$, one orbit implies $`n/B`$ divides all three, and three orbits imply $`B`$ divides all three. With two orbits, renumber so one accounts for $`z`$ alone. Then $`B\mid z,n`$ and $`(x+y)/B`$ divides $`x,y`$. In particular

```math
                    (x+y)/\gcd(x+y,n)\mid x,y. \tag{2}
```

* Two positive relatively prime parts from $`X`$ force a primitive member. The one- and two-orbit options would otherwise give a common divisor. By Lemma 3.2(1)–(2), if neither part is one then only $`A_n`$ can be this member. In particular a sole transitive member could not suffice in this situation, since $`A_n`$ misses the $`n`$-cycles.

Call an ordered pair $`x,y\in Y`$ exceptional if $`\gcd(x,y,n)=1`$ and $`x+y\bmod n\notin T`$. Include the possible zero sums. If their number is $`E`$, then

```math
                           E\le m n^{o(1)}. \tag{3}
```

Indeed remove the at most $`m`$ zero sums. Sign both labels so that their positive representatives add to less than $`n`$, costing multiplicity at most two. The remaining part $`z=n-x-y`$ lies in $`X`$. Apart from the primitive group exceptions, one of the three versions of (2) applies. In the displayed version, fixing $`x`$ shows that $`x+y`$ is a product of a divisor of $`n`$ and a divisor of $`x`$. When $`y`$ is singled out instead, $`n-y`$ is such a product. When $`x`$ is singled out, fix $`y`$ instead. Sum using $`\tau(a)\ll_\epsilon a^\epsilon`$, where $`\tau`$ is the divisor count. This estimate follows by absorbing $`j+1`$ into $`p^{j\epsilon}`$ for all large primes and allowing one constant factor for each of the finitely many smaller primes.

**An imprimitive member forced by even labels.** Whenever $`|T|\le n^{o(1)}`$, one transitive member must preserve a system with block size two or $`N`$. Choose $`b`$ a positive multiple of three below $`n^{1/20}`$ with $`2b\notin T`$. Choose $`d`$ between $`n^{1/10}/2`$ and $`n^{1/10}`$ coprime to $`n`$, with $`d\not\equiv N\bmod3`$ and with $`2(d-b),2(N-d)\notin T`$. There are $`n^{1/10+o(1)}`$ choices before the two exclusions by $`T`$. To see this, impose a nonzero residue other than $`N\bmod3`$ modulo three and sieve by the other primes dividing $`n`$ by inclusion-exclusion. Its error is at most $`\tau(n)`$ and the density is at least $`1/(3\tau(n))`$.

The three parts $`2b,2(d-b),2(N-d)`$ now require a transitive member. Raising the permutation to $`2(N-d)`$ gives a nonidentity permutation supported on at most $`2d`$ letters, since $`3\nmid N-d`$. The original permutation is odd, so [Babai's minimal degree bound](https://link.springer.com/article/10.1007/s00013-023-01905-7), greater than $`(\sqrt n-1)/2`$ for primitive groups not containing $`A_n`$, forces imprimitivity. Two block orbits are impossible. Singling out the large part would require $`d\mid 2b`$. Singling out a small part $`2a`$ would require $`(N-a)/\gcd(a,N)`$ to divide the other small part, which fails by size. Since the common gcd is two, one or three block orbits give exactly the asserted alternatives.

Consequently if $`Y`$ consists of all odd multiples of $`q`$ and $`T`$ is empty, (1) is impossible. It forces $`h=1`$, while the forced member cannot cover the two unequal odd parts $`q,n-q`$. For block size two, unequal odd cycles cannot be paired or put separately into two block orbits. For block size $`N`$, one orbit would require even lengths and two orbits would require equal lengths.

## 2. Elementary prime estimates

Throughout, letters under sums or products over primes refer only to primes. For any odd prime $`q`$ and real $`x\ge6`$ we use

```math
 (q-1)\sum_{p>q}p^{-2}<\tfrac14,\qquad
 x\sum_{p>x}p^{-2}<\tfrac38,\qquad
 \prod_{q<p\le 2q}(1-1/p)\ge\tfrac45. \tag{4}
```

Here are details of verification. Integers coprime to 210 have counting function $`(8/35)t+O(1)`$, with error of absolute value at most two by one period. For $`x\ge7`$ partial summation therefore gives a tail bound $`8/(35x)+4/x^2`$ and a reciprocal sum over $`(x,2x]`$ of at most $`(8/35)\log 2+4/x`$. These estimates suffice respectively for $`q\ge200`$, $`x\ge30`$ and $`q\ge100`$, using $`\log2<7/10`$ and bounding the loss of the product by the reciprocal sum. The short [check](primes.py) verifies the remaining cases by trial division through 210 and the same tail bound at 210. For the real variable it uses the upper endpoint of each unit interval with the prime sum at the lower endpoint.

We also use $`q\sum_{p\ge q}p^{-2}=o(1)`$ as $`q\to\infty`$. Indeed one can replace 210 by any fixed product of initial primes and then send this product to infinity. The corresponding densities tend to zero by comparison of the reciprocal Euler products with harmonic sums.

When $`x\ge2q`$ the function $`x\prod_{q<p\le x}(1-1/p)`$ has its minimum over this range at $`2q`$. It increases on each unit interval and its values at integers are nondecreasing. Thus (4) gives

```math
 \prod_{q<p\le x}(1-1/p)\,
 \left(1-x\sum_{p>x}p^{-2}\right)> q/x . \tag{5}
```

## 3. Orders with $`k`$ at least a fixed power of $`n`$

Pass to a subsequence with $`k\ge n^\epsilon`$ for some $`\epsilon>0`$. Let $`\mathcal P`$ be the set of odd primes dividing $`n`$. Use the uniform probability on the $`N`$ odd labels, under which the divisibility tests at these primes are independent. For $`p\in\mathcal P`$ write

```math
 z_p=k^{-1}\#\{x\in Y:p\mid x\}\le q/p,\qquad
 F(x)=\sum_{p\mid x,\ p\in\mathcal P}z_p .
```

Writing $`E_x`$ for the number of exceptional partners of $`x\in Y`$, (1) gives

```math
 1\le F(x)+E_x/k. \tag{6}
```

Indeed at most $`|T|`$ partners have their sum in $`T`$, and the nonprimitive pairs are covered by the divisibility tests. Summing gives $`mk\le k^2\sum z_p^2+E`$. By (3),

```math
 m/k\le(1+o(1))\sum_{p\in\mathcal P}(q/p)^2
             =O(\log n).
```

In particular $`E/k^2\le n^{-\epsilon+o(1)}`$ and (6) holds with the last term replaced by $`o(1)`$ outside $`o(k)`$ labels.

### 3.1. At most one large component

We select an anchor prime $`P\in\mathcal P`$ so that $`P/q\to1`$ and all other $`z_p`$ are at most $`1/2+o(1)`$ uniformly.

First suppose $`q`$ is fixed. Take $`P=q`$. If another prime had a limiting weight $`z>1/2`$ along a subsequence, it could be taken fixed since $`z_p\le q/p`$. For this $`p>q`$ let $`0<t<1-z`$ and $`x=q/t>2q`$. Conditional on divisibility by $`p`$, the probability that

```math
             \sum_{r\in\mathcal P\setminus\{p\},\ r\mid y} q/r<t
```

is greater than $`(1-1/q)t`$. Indeed avoid all the other primes through $`x`$, and use Markov's inequality on the independent tail, whose mean is at most $`q\sum_{r>x} r^{-2}`$. Apply (5), allowing even the extra factor for avoiding $`p`$ in the lower estimate of the product. On this event $`F(y)\le z_p+t`$, bounded away from one on the subsequence. By (6) only $`o(k)`$ of these labels can belong to $`Y`$. Thus

```math
 z\le \frac q p\left(1-(1-1/q)t\right).
```

Sending $`t`$ up to $`1-z`$ gives $`(p-q+1)z\le1`$, a contradiction.

Now suppose $`q\to\infty`$. For any sequence $`p\in\mathcal P`$ with $`z_p>1/2`$ the conditional mean of $`F-z_p`$ on multiples of $`p`$ is at most $`q\sum_{r\ge q}r^{-2}=o(1)`$. At least half its odd multiples belong to $`Y`$ and their count exceeds $`k/2`$. Thus (6) forces $`z_p\to1`$ and $`p/q\to1`$.

There cannot be two such primes $`p,r`$. Choose independent uniform odd multiples of $`p,r`$ respectively. Each belongs to $`Y`$ with probability tending to one. Their sum is uniform on the even labels since the subgroups of differences generate the even subgroup. The probability of lying in $`T`$ is at most $`m/N=o(1)`$ by the bound for $`m/k`$ and Section 2. The probability of nonprimitivity is at most $`1/p+1/r+\sum_{s\ge q}s^{-2}=o(1)`$. The exceptional pairs have probability $`O(E/k^2)=o(1)`$. This is impossible. Take $`P`$ to be the unique prime with $`z_P>1/2`$ if present, and $`q`$ otherwise. Passing to one of the two regimes for $`q`$ always suffices.

### 3.2. Outliers have small total mass

Use the variables

```math
 U=\{x\in Y:P\nmid x\},\quad d=|U|/k,\quad
 A=\sum_{p\in\mathcal P\setminus\{P\}}p^{-2},\quad
 L=q(1-1/P)A,\quad S=\sum_{p\in\mathcal P\setminus\{P\}}z_p/p .
```

In the fixed regime (4) gives $`L<1/4`$ and in the growing regime $`L=o(1)`$. In this subsection all sums over primes omit $`P`$.

Sum (6) over $`U`$ and divide by $`k`$. Bounding nonnegative terms by summing over all odd labels outside the multiples of $`P`$ gives

```math
                       d\le q(1-1/P)S+o(1).
```

For each $`p`$, let $`v_p=|U\cap pG|/k`$. Similarly, restricting (6) to $`U\cap pG`$ and isolating its $`p`$ term gives

```math
 (1-z_p)v_p\le\frac{q(1-1/P)}p S+\epsilon_p,
 \qquad\sum_p\epsilon_p\le|\mathcal P|E/k^2=o(1).
```

Here the estimate of the remaining terms uses independence of the three distinct divisibility tests. Since $`z_p\le v_p+q/(pP)`$, divide by $`p`$ and sum using $`(1-z_p)^{-1}\le2+o(1)`$. We get

```math
 S\le(q/P)A+(2+o(1))LS+o(1/q),\qquad
 d\le\frac{(q/P)L}{1-2L}+o(1)\le1/2+o(1).
```

For each $`x\in U`$ write $`W(x)=\prod_{p\mid x,\ p\ne P,\ p\in\mathcal P}(1-1/p)`$. Among the $`kq/P`$ odd multiples of $`P`$, exactly $`(kq/P)W(x)`$ give primitive pairs with $`x`$. The number missing from $`Y`$, plus $`|T|`$, is at most

```math
               kq/P-(m-dk)+m-k=k(d-1+q/P). \tag{7}
```

Consequently $`W(x)\le d+o(1)`$ outside $`o(k)`$ outliers by (3), since $`P/q\to1`$.

Over all odd labels not divisible by $`P`$ we have

```math
 \frac1k\sum_{P\nmid x,\ x\ \mathrm{odd}}(W(x)^{-2}-1)
 =q(1-1/P)\left(\prod_p\left(1+\frac{(1-1/p)^{-2}-1}p\right)-1\right)
 \le 3L e^{3A}<6/5. \tag{8}
```

Indeed all primes in this product are at least five, so $`(1-1/p)^{-2}-1\le3/p`$, and $`A\le1/8`$ eventually. For any positive subsequential limit $`D`$ of $`d`$, the left side has lower limit at least $`D(D^{-2}-1)\ge3/2`$, a contradiction. Hence $`d=o(1)`$.

### 3.3. Elimination one label at a time

For $`x\in U`$ use negation to assume $`0<x<N`$. Indeed $`P\mid N`$. Let $`g=\gcd(n,x)`$ and $`l=(n-x)/g>1`$. Both are prime to $`2P`$. Count positive odd multiples $`y<n-x`$ of $`P`$ with $`\gcd(y,g)=1`$ and $`l\nmid y`$. Before the last exclusion the count by inclusion-exclusion is $`(n-x)W(x)/(2P)+O(\tau(n))`$. If $`l`$ and $`g`$ share a prime there are no exclusions. Otherwise the excluded count has the same main term divided by $`l`$, with the same error bound. Thus at least $`k(q/P)W(x)/4-O(\tau(n))`$ choices remain.

The exclusions by missing multiples of $`P`$ and by sums in $`T`$ total at most $`kd`$ by (7). All surviving triples are primitive. Condition (2) singling out $`x`$ has been prevented by $`l\nmid y`$. The other two forms and the primitive subgroup exceptions cost $`n^{o(1)}`$ for this fixed $`x`$, by the counts in Section 1. This proves

```math
                   W(x)\ll d+n^{o(1)}/k
```

uniformly on $`U`$. The right side tends to zero. From (8) we obtain $`d\ll d^2+n^{o(1)}/k^2`$, hence $`|U|=kd\ll n^{o(1)}/k=o(1)`$. So $`Y`$ consists only of multiples of $`P`$. By (1) we must have $`P=q`$, all odd multiples present and $`T`$ empty. Section 1 ruled this out.

## 4. One large odd prime

We are left, after passing to a subsequence, with $`k=n^{o(1)}`$. Then

```math
                 n=2^a q,\qquad a\ge2,\qquad 2^a=2k<q.
```

Indeed a second odd prime factor counted with multiplicity would give $`k\ge q`$, hence $`k\ge\sqrt{n/2}`$.

### 4.1. The odd labels are sparse

If $`m\ge n^\eta`$ for some fixed $`\eta>0`$ on a subsequence, at most $`E+k^2=o(m^2)`$ ordered pairs from $`Y`$ have sum outside $`T`$. Since $`|T|\le m`$ and $`Y,T`$ are symmetric, there is a symmetric $`Y'\subset Y`$ of size $`(1-o(1))m`$ with

```math
                |(Y+y)\triangle T|=o(m)\quad(y\in Y')
```

uniformly, by Markov's inequality. Every difference $`s\in Y'-Y'`$ then satisfies $`|Y\cap(Y+s)|\ge (1-o(1))m`$. Summing over differences gives $`|Y'-Y'|\le(1+o(1))m`$. Moreover $`H=Y'-Y'`$ is a subgroup. For $`s,t\in H`$, both translates of $`Y`$ by these elements agree with $`Y`$ up to $`o(m)`$ exceptions. Hence $`Y'`$ meets $`Y'+s-t`$ in at least $`m-o(m)>0`$ elements, proving $`H-H\subseteq H`$. Some $`y\in Y'`$ is a unit, so by symmetry $`2y\in H`$. Hence $`H`$ is the even subgroup and $`m\sim N`$.

No even $`z\in X`$ other than $`N`$ is then possible. Otherwise take $`0<z<N`$ and choose odd $`x<n-z`$ so $`x,n-z-x`$ are units in $`Y`$. There are at least $`n/4-o(n)`$ choices. Singling out $`z`$ in (2) would require $`l=(n-z)/\gcd(z,n)>1`$ to divide $`x`$. This excludes at most one third of the original odd candidates, up to an additive one. Singling out a unit is impossible since the sum of the other two positive parts would have to divide each of them. The primitive group exceptions cost only $`O((\log n)^2)`$. This leaves a forbidden partition.

It follows that $`|T|\ge N-2`$. By (1) we must have $`k=2,m=N,h=1`$. Then the two parts $`3,n-3`$ force the only transitive member to be $`A_n`$, impossible. We may therefore assume $`m=n^{o(1)}`$. In particular $`|T|\le n^{o(1)}`$, so one transitive member has block size two or $`N`$ by Section 1.

### 4.2. Primitive exceptions and two directions of addition

For these orders a primitive group other than $`A_n`$ can only cover a primitive three-part partition of type $`(1,1,n-2)`$. Indeed in [Lemma 3.2](https://arxiv.org/pdf/2410.06999#page=8) cases (3),(4) have odd degree. In case (5) of that lemma the geometric series has odd base $`Q`$ and even exponent $`d`$. If an odd $`b>1`$ divides $`d`$ then $`n`$ has the two odd factors $`(Q^b-1)/(Q-1)`$ and $`(Q^b+1)/(Q+1)`$, both greater than one, with product dividing $`n`$. If $`8\mid d`$ use $`(Q^2+1)/2`$ and $`(Q^4+1)/2`$ instead. Thus $`d=2`$ or $`4`$. For $`d=4`$, $`Q+1`$ must be a power of two since $`(Q^2+1)/2`$ is odd and greater than one. Then $`2^a\ge Q+1\gg n^{1/3}`$, impossible. The exponent two gives the stated type.

Let $`B`$ be the unit labels in $`Y`$ that are one modulo four. Write $`u=|B|`$ and $`v`$ for the number of odd multiples of $`q`$ in $`Y`$. Then $`m=2u+v`$ and $`v\le k`$. We may assume $`u>0`$, since the other case was excluded in Section 1. A unit and its negative require a primitive member by the two-part condition, so $`h\ge2`$.

We prove

```math
                            |T|\ge2u-2. \tag{9}
```

For $`r\in\mathbb F_q^\times`$, let $`B_r`$ be the fiber of $`B`$ at $`r`$ and $`b_r=|B_r|`$. Separate $`T`$ into $`T_2,T_0`$ by residue modulo four.

**Sums.** Distinct $`x,y\in B`$ with $`x+y\not\equiv0\bmod q`$ force $`x+y\in T_2`$ modulo $`n`$. Otherwise choose simultaneous signs as before for the partition into three parts. The two odd parts are distinct units, so the primitive exception is impossible. Neither unit can be singled out in (2), and their sum has gcd two with $`n`$. Its half would have to divide both, forcing equality.

**Differences.** If $`r\ne s`$, then in the residue $`r-s`$ modulo $`q`$, the set $`T_0`$ has at least $`\max(b_r,b_s)-1`$ labels whenever both fibers are nonempty. If $`r=-s`$ we can omit the subtraction of one. To prove this fix $`x\in B_r`$ and vary $`y\in B_s`$. The two odd parts come from $`x,-y`$, with simultaneous negation if necessary. They are distinct by reduction modulo four. The primitive exception is impossible. A missing difference would therefore require (2) with the even part singled out. The gcd of the sum of the two odd parts with $`n`$ is a power $`D`$ of two, at least four since their sum is zero modulo four, and at most $`2^a`$. The first odd part divided by the sum must be a reduced fraction $`i/D`$ with $`i`$ odd, $`0<i<D`$. Its residue modulo $`q`$ is $`r/(r-s)`$.

There is at most one such fraction, as all these fractions belong to the grid with denominator $`2^a<q`$. If $`r=-s`$ the only grid candidate is $`1/2`$, with the wrong reduced denominator. Otherwise use positive representatives in $`[1,n-1]`$. The possible equations for the fraction are

```math
          x/(n+x-y)=i/D\quad(x<y),\qquad
          (n-x)/(n-x+y)=i/D\quad(x>y).
```

Each determines at most one $`y`$, and both cannot yield candidates. Otherwise $`i`$ would divide both $`x`$ and $`n-x`$, so $`i=1`$. Positivity of the first candidate and the upper bound on the second then give $`(D-1)x<n`$ and $`(D-1)(n-x)<n`$, impossible. Thus at most one difference is lost for fixed $`x`$. Varying $`x`$ instead and using symmetry gives the stated maximum.

### 4.3. Counting the forced labels

Write $`R=\{r:b_r>0\}`$, $`l=|R|`$, $`M=\max b_r`$. All field sumsets below involve sets of size at most $`m=n^{o(1)}`$, so the [Cauchy–Davenport](https://www.sfu.ca/~mdevos/notes/misc/kneser.pdf) and restricted-sum bounds do not truncate at $`q`$.

If $`l=1`$, fixing an entry and summing with all other entries gives $`u-1`$ labels in a single nonzero residue of $`T_2`$, and symmetry doubles the count.

Suppose $`l\ge2,M\ge3`$. Put $`R_j=\{r:b_r\ge j\}`$ for $`1\le j\le M`$. For each residue in $`(R_j+R)\setminus\{0\}`$, the sum rule gives at least $`j`$ elements of $`T_2`$ there, with a possible exception when only an equal-fiber sum $`r+r`$ is available. Inside one fiber of size $`b`$ the sums of distinct entries give at least $`b-1`$ values, and at least $`b`$ if $`b\ge3`$. Indeed if there were just $`b-1`$, the sums with one entry fixed and the others varying would be the same set for every fixed entry. Summing that set shows $`(b-2)(x-y)=0`$ modulo $`n`$ for every two entries in the fiber. For $`b\ge3`$ the kernel has size at most $`b-2`$, a contradiction.

Thus over all levels the loss is at most $`z=\#\{r:1\le b_r\le2\}`$. Cauchy–Davenport gives

```math
 |T_2|\ge\sum_{j=1}^M(|R_j|+l-2)-z=u+(l-2)M-z.
```

Compare a largest fiber to any other in the difference rule. By symmetry $`|T_0|\ge2(M-1)`$. Since $`lM-u\ge z`$, (9) follows.

If $`M=1`$ the [Dias da Silva–Hamidoune restricted sum theorem](https://web.math.princeton.edu/~nalon/PDFS/annr3.pdf#page=5) gives at least $`2u-3`$ sums of distinct residues. If there is no opposite pair, all these residues are nonzero. Negation in $`T_2`$ rounds this lower bound on the residue count up to an even integer. Otherwise we get at least $`2u-4`$ nonzero sum residues, and the opposite pair gives two more labels in $`T_0`$.

It remains to treat $`M=2`$. Put $`j=|R_2|`$, so $`u=l+j`$. For $`l\ge4`$ the previous level count still gives $`|T_2|\ge u+l-4`$. Every nonzero element of $`R_2-R`$ gives a label of $`T_0`$, so $`|T_0|\ge j+l-2=u-2`$ and we are done.

* For $`l=3`$, if there is no opposite pair, the three pair sums are distinct and nonzero. Symmetry gives at least four nonzero residues, at least two with multiplicity two, and all four with that multiplicity if $`j\ge2`$. If there is an opposite pair, adding the third residue to each of these two again gives distinct nonzero residues which are not opposites. By symmetry there are at least four residues, at least two with multiplicity two, and all four with that multiplicity if $`j\ge2`$. Thus $`|T_2|\ge6`$, or at least eight for $`j\ge2`$. Also $`|T_0|\ge2`$, enough in all cases.
* For $`l=2`$ with no opposite pair, the cross sum and its negative give at least four labels in $`T_2`$, and the differences at least two in $`T_0`$. With an opposite pair the differences give at least four in $`T_0`$, and the internal sum of a double fiber and its negative at least two in $`T_2`$.

This proves (9).

### 4.4. End of the argument

Combining (1), (9) and $`h\ge2`$ forces $`h=2`$, $`v=k`$ and $`|T|=2u-2`$. There is exactly one imprimitive member, with block size two or $`N`$, and exactly one primitive member. Every odd multiple of $`q`$ belongs to $`Y`$.

Take any odd unit $`x\in Y`$ and any odd multiple $`y`$ of $`q`$. Their sum modulo $`n`$ must belong to $`T`$. Otherwise, sign both as usual. The three-part partition is primitive since one part is a unit. Its odd parts are unequal and the primitive exception in Section 4.2 cannot apply. In two-point blocks every odd cycle must be paired with an equal odd cycle, so the two unequal odd cycles cannot occur. Two blocks of size $`N`$ would require either all cycles even or a subset of cycles of total size $`N`$. The latter would force a single part of size $`N`$. Neither odd part can have that size, and the even part is nonzero modulo $`q`$.

The forced sums from $`x`$ run over every even label congruent to $`x\bmod q`$. In that residue there are exactly as many even as odd labels. Summing over the residues of the units of $`Y`$ yields $`|T|\ge2u`$, a contradiction. This finishes the last subsequence and proves the proposed theorem. $`\square`$

## Reproduction and credit

Run `python3 -IB primes.py` in this directory. The standard-library script checks the bounded calculations in Section 2 using integers and rational numbers. Its output is `Prime estimates and discrepancy checked exactly.` The rest of the argument is mathematical, including the applications of the permutation-group classification and the restricted sum theorem.

OpenAI Codex and collaborating AI agents produced this argument and its code under human direction. We build on the conjecture and covering constructions of [Bubboloni, Praeger and Spiga](https://arxiv.org/abs/1310.2911) and the connection between normal coverings and coprime sums developed by [Eberhard and Mellon](https://doi.org/10.1112/blms.70154). The references to numbered results use the linked arXiv versions. Independent review is welcome.
