# BARRIER_LIFT_MULTIPLICITY

[BARRIER_LIFT_MULTIPLICITY](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [OBJ_LIFT_MULTIPLICITY].** Let $`V\subset\{1,\dots,Y\}`$ be a set of positive integers, with positive integers $`P,T`$ and $`W>4P,\ T\ge3`$. At $`y\in[0,1)`$ count pairs

```math
(d,j),\quad P\le d<2P,\quad 0\le j<d
```

of integers for which $`t=(y+j)/d`$ admits at least $`T`$ hits $`|vt-n|\le 1/W`$, $`v\in V`$, at distinct real centers $`n/v`$. Denote the count by $`R(y)`$. Write $`S_b(y)`$ for the number of hits

```math
|(v/b)y-k|\le2P/(bW),\quad b\mid v,\quad v\in V
```

after deleting a most populated center $`bk/v`$. Put $`\tau_*=\max_{1\le h\le 2Y^2}\tau(h)`$ with $`\tau`$ the divisor count. Then

```math
R(y)(T-1)(T-2)\ \le\ 2P\tau_* S_1(y)^2. \tag{1}
```

For infinitely many primes $`P`$ the factor $`P`$ is necessary up to divisor losses even on primitive input hits. In fact uniform bounds

```math
R(y) T^2 \ \le\ Y^{o(1)} \sum_{b\le2P} b^{1-\eta} S_b(y)^2
```

fail for every fixed $`\eta>0`$ on lists with a maximal raw hit count at $`y`$. This is a pointwise obstruction.

**Step 2 [1].** Each input hit projects to $`(v,n')=(v,dn-jv)`$ at $`y`$, sending centers injectively to $`d(n/v)-j`$. Delete one largest projected center and retain all ordered pairs of different remaining chosen hits. A given pair $`(v,n'),(w,m')`$ determines $`d`$ up to $`\tau_*`$ choices since $`d\mid vm'-wn'\ne0`$ and the determinant has modulus at most $`2Y^2`$. Allowing all $`d`$ choices of $`j`$ proves (1).

When $`T\ge4\tau_*`$, one also has

```math
R(y)T^2\ \le\ 4\tau_*\sum_{b\le2P} b S_b(y)^2.
```

Indeed for each $`d`$ delete from its $`T`$ chosen hits the centers corresponding to all the largest-center deletions for $`b\mid d`$, losing at most $`\tau_*`$. At least $`T^2/4`$ ordered pairs remain. Put $`b=\gcd(v,w,d)`$ for such a pair. Then $`b\mid n',m'`$ and both divided hits count in $`S_b(y)`$. For any such divided pair multiply back by $`b`$ to recover the determinant. At given $`d`$, the congruences $`vj\equiv-n',\ wj\equiv-m'\pmod d`$ allow at most $`b`$ choices of $`j`$.

**Step 3 [1, EX_PRIME_BRANCHES].** Let $`P\ge5`$ be prime, $`N=2P^{2a}`$ for any fixed integer $`a\ge1`$, $`T=N/P`$, $`W=P^2`$, $`K=W+1`$, $`Y=NPK`$, $`y=1/K`$. Use

```math
V=\{P(mK\pm1):N/2<m\le N/2+T\}
\ \cup\
\{Kz:NP/2<z\le NP/2+N-2T\}.
```

These are $`N`$ distinct labels in $`(Y/2,Y]`$. With $`a=4`$ the ratio $`Y/N`$ is below $`\sqrt N`$ by a power.

**Step 4 [3].** Every $`d=P,\ 0\le j<P`$ works. The first family gives numerators $`n=m+j(mK\pm1)`$ with errors $`\pm1/K`$. Their centers are distinct since $`m/(mK\pm1)`$ are all distinct. Each numerator is coprime to $`mK\pm1`$, and modulo $`P`$ it equals $`(1+j)m\pm j`$. For each sign, at most $`T/P`$ vanish. Thus more than $`T`$ primitive hits remain.

**Step 5 [3–4].** At $`y`$ every label hits. The first family gives numerators $`Pm`$ of content $`\gcd(Pm,v)=P`$, with distinct centers different from $`y`$. The second family gives numerators $`z`$ with center $`y`$. Dividing by $`b`$ requires $`b`$ to divide both entries of the projected hit, by uniqueness of its numerator. Thus $`S_1=S_P=2T`$ and $`S_b=0`$ for all other $`b`$. Indeed at $`b=P`$ the second family still contributes $`2P^{2a-1}-4P^{2a-2}\ge1`$ labels since the interval endpoints are divisible by $`P`$. This proves the claimed obstruction since $`R\ge P`$ and $`Y`$ has polynomial size in $`P`$.

**Step 6 [checks].** The [oracle](../oracle.py) checks every $`j`$ at $`d=P`$ and every divisor test $`1\le b\le2P`$ for $`a=1`$ and primes $`5\le P\le23`$. It also tests the determinant and the two-congruence count for 11,880 compatible data, using exact integer arithmetic.
