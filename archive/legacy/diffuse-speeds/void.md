# Counts on a diffuse list

[Main results and proof index](README.md)

Use [the notation of the theorems](README.md#1-definitions). We first allow lists of size at most $`A N`$ for any fixed $`A>0`$. All widths use the original $`N`$.

## 1. Three estimates

At each center of a list keep just one label giving it. Assume the choice depends only on the reduced denominator. We may omit a center altogether, by the same rule. Use centered intervals of radii at most $`K/(Nv)`$ at centers labelled $`v`$, with the radius depending only on the reduced denominator as well. Write $`X`$ for the sum of their indicators.

First, $`\mathbb E X^2=O_{A,K}(1)`$. Indeed $`\mathbb E X\le2KA`$ and the contribution to the second factorial moment from any ordered pair of labels at different centers is at most $`4K^2/N^2`$. More generally for centered radii $`a/(Nv),b/(Nw)`$, with $`a,b\le K`$, the contribution is at most

```math
\frac{4ab}{N^2}. \tag{8}
```

To see this drop the selection and count distinct centers. Differences of all centers have mesh $`1/\operatorname{lcm}(v,w)`$ and multiplicity $`\gcd(v,w)`$. The overlap length of the two intervals as a function of signed displacement is even and decreasing on the positive half of its support. Omitting zero, bound the sum by its integral times the reciprocal mesh and the multiplicity. The integral is $`4ab/(N^2vw)`$. These comparisons apply on the circle for large $`N`$, using signed representatives of displacements. For the same label there are no hits at two distinct centers.

Second, suppose all counted labels have $`v\ge RB`$, where $`B\ge1`$, $`R\to\infty`$. For any union of arcs $`F`$ with at most $`O(N B)`$ boundary points,

```math
\int_F X=|F|\int X+o(1). \tag{9}
```

Indeed enlarge every interval by $`L=\min(\sqrt R,\sqrt N)`$ about its center and give each weight $`1/L`$. Its radius is still at most $`1/(2q)`$ at reduced denominator $`q`$ when $`N`$ is large. The enlarged sum has the same integral and variance $`o(1)`$ by the [weighted variance bound](../fixed-height/scales.md). Its integral over the outer $`2KL/(NRB)`$ neighborhood of $`F`$ bounds $`\int_F X`$ from above. The analogous integral on the inner neighborhood bounds it from below. The two neighborhoods have measure $`|F|+O_K(L/R)`$, proving (9). The conclusion holds for any translate of the count, uniformly, by translating $`F`$ in the opposite direction.

Third, for two lists of speeds $`S_0,S_1`$ such that

```math
\nu_p(s)<h\ (s\in S_0),\qquad \nu_p(s)\ge h\ (s\in S_1)
```

at a prime power $`p^h`$, one has

```math
0\le m(S_0)+m(S_1)-m(S_0\cup S_1)\le \frac{2|S_1|}{Np}. \tag{10}
```

At any common center the numerator of every speed from $`S_1`$ there must be divisible by $`p`$. The loss is at most the length of its interval, summed over these numerators. The left inequality follows by taking the maximum separately at each center. For arbitrary sets we will also use

```math
0\le m(S)-m(T)\le 2|S\setminus T|/N\qquad(T\subseteq S).
```

## 2. The void probability

For any diffuse list $`S`$ in the sense of (3), we have

```math
p_N(S)=\exp(-m(S))+o(1). \tag{11}
```

Here and below the estimates hold along every sequence satisfying the indicated bounds.

Fix a positive integer $`J`$. Sort $`S`$ and divide it into $`J`$ successive pieces with at most $`A N/J+1`$ speeds each. Empty pieces are allowed. Cut at the last label $`B`$ of each nonfinal nonempty piece. At every cut remove labels in $`[B/R,RB]`$, where $`R=R_N\to\infty`$ sufficiently slowly that this removes $`o_J(N)`$ labels, by diffuseness. Each remaining piece is separated from all earlier ones by a factor at least $`R`$. These deletions cost $`o_J(1)`$ in both the void probability and $`m(S)`$. For the remaining list, elect the least label at each center and let $`X_i`$ count the intervals won by piece $`i`$. Write $`m_i=\mathbb E X_i`$. In particular

```math
m_i\le 2A/J+O(1/N),\qquad \sum_i m_i=m(S)+o_J(1).
```

Here and below $`o_J(1)`$ tends to zero as $`N\to\infty`$ at fixed $`J`$.

Let $`F`$ be the event that all previous counts are zero. If there are previous labels and $`B`$ is their maximum, its boundary has at most $`2AN B`$ points. Estimate (9) gives $`\mathbb E X_i\mathbf1_F=m_i\Pr(F)+o_J(1)`$, also true with empty past. Since $`0\le X_i-\mathbf1_{X_i>0}\le X_i(X_i-1)/2`$, (8) gives

```math
\Pr(F,\ X_i=0)=(1-m_i)\Pr(F)+O_A(J^{-2})+o_J(1).
```

Iterate for $`J>4A`$. The result differs from $`\exp(-\sum_i m_i)`$ by $`O_A(1/J)+o_J(1)`$, using $`\sum_i m_i^2=O_A(1/J)+o_J(1)`$. Sending $`J`$ to infinity proves (11).

The same argument gives a Poisson law for the number of occupied distinct centers, with its current mean $`m(S)`$. Indeed, instead of $`\mathbf1_F`$ use $`z^{\sum_{l<i} X_l}`$ with $`0\le z\le1`$ and $`0^0=1`$. Each of its upper level sets has the same boundary bound, so (9) applies by integration over levels. For $`x\in\mathbb N_0`$,

```math
0\le z^x-1+(1-z)x\le x(x-1)/2.
```

This gives the generating function $`\exp((z-1)m(S))+o(1)`$. For the count of the original list the deletion is harmless. At a center whose winner changes, the old winning interval belonged to a removed label and contains the new winning interval there, if any. The probability of any such change at the sampled time is $`o_J(1)`$. One can pass to subsequences with convergent means to conclude convergence in law.

## 3. A count on the missed set

Suppose $`S`$ is diffuse, and let $`X`$ be an arbitrary count as in §1 on at most $`A N`$ speeds, with no separation requirement between the lists. Then

```math
\mathbb E X F_S\le e^{-m(S)}\mathbb E X+o(1). \tag{12}
```

We record the details to allow comparisons between parts of an almost cover whose speed ranges interleave.

Fix $`J`$. Make the same ordered division of $`S`$ as in §2. Use its cuts before deletion to partition the positive real axis into at most $`J`$ intervals, taking the first to start at zero and the last to extend to infinity. Thus the number of $`S`$ labels per interval is at most $`A N/J+1`$. In the case of fewer than $`J`$ labels one can instead use one interval containing all speeds. Refine the cuts as in §2 by removing $`o_J(N)`$ labels of $`S`$ in their $`R`$-neighborhoods. Keep the original count $`X`$ unchanged and split it by these intervals, writing $`X_i`$ for the part in interval $`i`$ in this paragraph only.

For one interval $`i`$ discard all of its $`S`$ labels for an upper bound. The earlier $`S`$ labels are slower than every label of $`X_i`$ by a factor at least $`R`$, and each later $`S`$ block is faster by at least that factor. Elect winners in the earlier and later list combined. The earlier winner count misses on an event $`F`$ with $`\mathbb E X_i\mathbf1_F=\Pr(F)\mathbb E X_i+o_J(1)`$ by (9). Its miss probability is given by (11) on the earlier list alone, since faster speeds cannot take a center from any of those labels.

For a fixed truncation $`M>0`$ start with $`\min(X_i,M)\mathbf1_F`$. Carry this bounded weight through the subsequent blocks as in §2, multiplying at each step by the missed-block indicator. Every superlevel event for the current weight has $`O_A(N B)`$ boundary points when all labels seen so far are at most $`B`$. Thus (9) holds with this weight by integration, with error $`o_{J,M}(1)`$. The error in replacing the next hit indicator by its count is $`O_A(M/J^2)+o_{J,M}(1)`$ per block. To bound the sum over $`i`$ without a factor $`J`$ in this error, do the following for each fixed $`J`$ at the outset. Within each of the finitely many intervals split its $`S`$ part further into $`L`$ pieces of size at most $`A N/L+1`$ and delete $`o_{J,L}(N)`$ more $`S`$ labels at the new cuts to achieve the same separation. For fixed $`i`$, use these smaller pieces in all later blocks. They remain separated from the labels of $`X_i`$ because only later intervals are used. The sum of the squared sizes divided by $`N^2`$ of the later pieces is $`O_A(1/L)+o_{J,L}(1)`$. This gives error $`O_A(M/L)+o_{J,L,M}(1)`$ at that $`i`$.

The total winning mass on the earlier and later list is at least $`m(S)-2A/J-o_{J,L}(1)`$. Multiplying the factors, which are at most the corresponding exponentials, gives

```math
\mathbb E[\min(X_i,M)F_S]
  \le e^{-m(S)+2A/J}\mathbb E X_i
  + O_A(M/L)+o_{J,L,M}(1).
```

Use first $`N\to\infty`$ and then $`L\to\infty`$. The error summed over $`i`$ in removing the truncations is at most $`\mathbb E X^2/M=O_{A,K}(1/M)`$. Send $`M`$ and then $`J`$ to infinity to obtain (12).

## 4. Averaging over a prime power

For a fixed prime $`p`$ let $`h\ge1`$ vary arbitrarily with $`N`$. Suppose $`S`$ is diffuse and $`\nu_p(s)<h`$ throughout $`S`$. Then

```math
\limsup_{N\to\infty}
  \left\|\frac1{p^h}\sum_{a=0}^{p^h-1} F_S(t+a/p^h)
  -e^{-m(S)}\right\|_2^2\le \frac1p. \tag{13}
```

To prove it, expand the square before centering. A difference of two independent shifts is uniform modulo $`p^h`$. For the shifts $`a`$ divisible by $`p`$ use the trivial upper bound one. For the others we claim

```math
\mathbb E_{a:\,p\nmid a}\int F_S(t)F_S(t+a/p^h)\,dt
  =e^{-2m(S)}+o(1).
```

Run §2 for two copies, using the same speed blocks and the original winners separately in each copy. The first moments conditional on earlier misses follow from (9) uniformly in the shift. The within-block cost for pairs of different copies is averaged over the shifts. In fact, for $`s,s'\in S`$ put $`d=\operatorname{lcm}(s,s')`$ and $`m_0=p^h/\gcd(p^h,d)\ge p`$. Before the shift the differences of all centers have mesh $`1/d`$. The shift gives a uniform offset through the unit classes modulo $`m_0`$ in the grid of mesh $`1/(d m_0)`$, since $`m_0`$ is a power of $`p`$ and $`d/\gcd(p^h,d)`$ is a unit modulo $`m_0`$. Zero is absent. The averaged sum of overlaps is at most $`p/(p-1)`$ times the bound (8), by using all nonzero grid distances with weight $`1/\varphi(m_0)`$. This includes $`s=s'`$. Consequently the averaged error per block is still $`O_A(J^{-2})+o_J(1)`$. The recursion has deterministic means $`2m_i`$ and proves the claim. Combine with (11) to obtain (13).
