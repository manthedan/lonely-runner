# Retained intervals at two times

[Main results and proof index](README.md)

We prove [Theorem 2](README.md#2-simultaneous-restrictions-by-winning-mass). Throughout, the retained centers have masks $`f_v(n)\in\{0,1\}`$ depending on $`\gcd(n,v)`$ and nonincreasing under divisibility of that gcd. At most one speed is retained per center. The intervals at those centers have radii $`1/(Nv)`$ and together cover all but $`o(1)`$ in measure. The original smallest-speed election has these properties in any almost cover, by the [mask observation](../uniform-turnover/weighted.md).

Write $`\alpha_v`$ for the average of $`f_v`$ and $`M(W)=(2/N)\sum_{v\in W}\alpha_v`$. By the [common-start measure bound](../torus-lines/README.md#the-direction-that-almost-covers), fix an absolute $`p_*>0`$ such that any sublist of at most $`.51N`$ speeds misses a set of measure at least $`p_*`$ for $`N`$ sufficiently large.

## 1. A comparison

Partition the speeds into a core $`C`$, a set $`W`$ with $`m=M(W)\le1+\delta`$, and $`o(N)`$ discarded speeds. Use the **ordinary** misses of $`C`$ as the set $`F`$, and write $`F_u=F\cap(F-u)`$. Let $`Z_u`$ denote the event that some retained interval of $`W`$ contains both $`t`$ and $`t+u`$, using a single real lift for its center. Suppose uniformly for $`u\ge0`$ that

```math
\begin{aligned}
  \Pr(F_u\cap Z_u)&\le(m-S(u))\Pr(F_u)+o(1),\\
  S(u)&=\sum_{v\in W}\alpha_v\min(vu,2/N).
\end{aligned} \tag{11}
```

We show that for a sufficiently small absolute $`\delta>0`$, this forces $`|C|>.51N`$ eventually.

Otherwise pass to a subsequence with $`\Pr(F)\ge p_*`$. The discarded labels cost $`o(1)`$ in coverage. On $`F`$ there is a retained hit from $`W`$ with exceptional measure $`o(1)`$, so (11) at zero gives $`m\ge1-o(1)`$. Similarly on $`F_u`$ we have such a hit at each time except on an exceptional set of measure $`o(1)`$, uniformly in $`u`$.

Let $`K_u`$ count retained intervals of $`W`$ containing exactly one of the two times. When both times have hits but $`Z_u`$ fails we have $`K_u\ge2`$. Consequently

```math
(S(u)-\delta)\Pr(F_u)
  \le\tfrac12\mathbb E_t K_u(K_u-1)+o(1).
```

We use the [product estimate for changes](../uniform-turnover/product.md) with $`\gamma=1/10000`$. It asserts for every $`b>0`$ that

```math
\mathbb E_{u\in[b,2b]}\mathbb E_t K_u(K_u-1)
  \ll S(b)\big(S(b)^\gamma+N^{-\gamma}\big).
```

The original masks restricted to $`W`$ meet its hypotheses. In particular we do not need to bound the corresponding unweighted change sum.

Fix an integer $`J>2/p_*`$. For $`0<\delta<1/4`$ choose $`h>0`$ with $`S(h)=2\delta`$, using continuity and eventual saturation at $`m`$. For $`1\le j<J`$, monotonicity and concavity give $`2\delta\le S(jh)\le 2J\delta`$. Apply the last two bounds with displacement $`ju`$ for $`u`$ uniform in $`[h,2h]`$. Since $`S(ju)-\delta\ge S(jh)/2`$,

```math
\mathbb E_{u\in[h,2h]}\Pr(F_{ju})
  \ll (2J\delta)^\gamma+o(1).
```

Here $`\delta`$ and $`J`$ are fixed before sending $`N\to\infty`$. But $`L=\sum_{j=0}^{J-1}1_F(t+ju)`$ satisfies $`L(L-1)\ge2(L-1)`$. Averaging and using translation invariance gives

```math
2(Jp_*-1)\le2\sum_{j=1}^{J-1}(J-j)\mathbb E_u\Pr(F_{ju})
  \ll J^2 (2J\delta)^\gamma+o(1).
```

The implied constant on the first term is absolute. This is impossible for a sufficiently small fixed $`\delta`$, as claimed.

## 2. A speed cutoff

Choose an integer $`j\to\infty`$ so slowly that $`j^j\le\sqrt{R_N}`$. Of the $`j`$ disjoint bands $`(j^kB,j^{k+1}B]`$, $`0\le k<j`$, discard the least populated. Its size is $`o(N)`$. Write $`B'=j^k B`$ for its left endpoint. Take $`C`$ to be the speeds at most $`B'`$ and $`W`$ those exceeding $`j B'`$. Then $`M(W)\le1+\delta`$.

We adapt the [speed separation argument](../uniform-turnover/transfer.md#2-a-speed-cutoff). For $`v\in W`$ test at the midpoint $`t+u/2`$ using retained intervals of length $`(2/(Nv)-u)_+`$, omitting zero lengths. This gives $`Z_u`$ up to a null set. Their total length per period is $`m-S(u)`$. Enlarge each about its center by $`K=\min(\sqrt j,\sqrt N)`$ and give it weight $`1/K`$. The mean is unchanged. All choices depend only on the reduced denominator of the center since the masks depend only on the gcd. At denominator $`q\mid v`$ the new radius is at most $`K/(Nv)\le1/(2q)`$ for large $`N`$. Thus [(4)](scales.md#1-symmetric-intervals-and-triangles) gives variance $`o(1)`$ uniformly.

The midpoint set $`F_u+u/2`$ has at most $`4NB'`$ boundary points. Its $`2K/(Nj B')`$ neighborhood has measure at most $`\Pr(F_u)+O(K/j)`$. This neighborhood contains every enlarged interval whose original midpoint interval met the set. Integrating the enlarged weighted count over it thus bounds $`\Pr(F_u\cap Z_u)`$ from above. Using the mean and variance proves (11). In particular more than $`.51N`$ speeds are at most $`\sqrt{R_N} B`$ eventually.

## 3. One prime power

Suppose the core consists of all multiples of $`G=p^b`$ in $`V`$, where $`p`$ is prime and $`b>0`$. Besides possible discards, the other speeds form $`W`$ with $`M(W)\le1+\delta`$. If their reduced denominators $`d_v=G/\gcd(G,v)`$ are all at least $`D\to\infty`$, then $`\omega\le1/D`$ on $`W`$ since the $`d_v`$ are powers of one prime.

To check (11), test again for the same retained interval covering both times. In the notation of Theorem 1 this uses the original masks on $`W`$ with

```math
I_{v,n}=[-1,1]\cap([-1,1]-Nvu).
```

The count has mean $`m-S(u)`$ and dominates the indicator of $`Z_u`$. Both ordinary core tests in $`F_u`$ depend only on $`Gt`$ modulo one. Thus (11) follows immediately by conditioning, Theorem 1 and Cauchy–Schwarz, with uniform errors.

Call a sequence $`A_N`$ admissible if eventually each fixed integer divides it. Write $`q:A=q/\gcd(q,A)`$. We claim that for every admissible $`A_N`$, each prime power $`q=p^e`$ with

```math
M(\{v:q\nmid v\})\le1+\delta
```

has more than $`.51N`$ multiples of $`q:A_N`$ in $`V`$, uniformly for sufficiently large $`N`$.

Otherwise choose a failing sequence of prime powers. Pass to a subsequence where $`p\to\infty`$ or $`p`$ is fixed. In the first case take $`G=q`$ above with no discards and $`D=p`$. In the second let $`a=\nu_p(A_N)\to\infty`$. If $`e\le a`$, all speeds qualify and $`|V|>.51N`$ by the common-start bound. Otherwise put $`l=\lfloor\sqrt a\rfloor`$. Among the disjoint strips of valuations

```math
[e-(i+1)l,e-il),\qquad 0\le i<\lfloor a/l\rfloor,
```

discard the speeds in a least populated one, costing $`o(N)`$. Use $`G=p^{e-il}`$ for this $`i`$. Every remaining nonmultiple has $`d_v\ge p^l`$ and fails divisibility by $`q`$, so the preceding comparison again applies. In either case the resulting core contains more than $`.51N`$ speeds and $`q:A_N`$ divides $`G`$. This proves the claim by contradiction.

## 4. All conditions together

Choose $`A_N`$ admissible with $`A_N^2\mid L_N`$, for instance by halving the prime exponents and rounding down. Each maximal prime power in $`Q`$ divides at least one original condition $`q`$ and so satisfies the same upper bound on the mass of its nonmultiples. By §3, after relaxation by $`A_N`$ each such prime power has fewer than $`.49N`$ nonmultiples. Their lcm is $`Q:A_N`$. By §2 fewer than $`.49N`$ speeds exceed $`\sqrt{R_N}B`$.

Apply [the simultaneous raw count theorem](../uniform-turnover/README.md#1-simultaneous-restrictions) to these relaxed conditions and this new cutoff, allowing losses $`A_N`$ and $`\sqrt{R_N}`$. Its hypothesis of ordinary almost coverage follows from retained almost coverage. The conclusion gives an almost cover on speeds at most $`R_N B`$ divisible by

```math
(Q:A_N):A_N=Q:A_N^2.
```

Since $`Q:L_N`$ divides $`Q:A_N^2`$, this proves [(2)](README.md#2-simultaneous-restrictions-by-winning-mass).
