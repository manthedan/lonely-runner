# Strict repair at a moving cutoff

**AI-assisted preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

## 1. The obstruction

Let $`N`$ tend to infinity through integers. Give the positive integer speeds an integer cutoff $`B=B_N`$ with $`N\le B=O(N)`$. A strict hit at time $`t\in\mathbb R/\mathbb Z`$ means $`\|vt\|<1/N`$, with distance to the nearest integer. Write $`p_N(V)`$ for the uniform measure of times without a strict hit from $`V`$. This equals the missed probability defined using weak hits.

For $`V\subseteq[1,B]\cap\mathbb Z`$ let $`r_N(V,B)`$ be the minimum number of further speeds up to $`B`$ needed to hit every time strictly. Set $`K=\lceil B/N\rceil`$. Define $`a_N(V,B)`$ by the same minimum testing only the following finite list of times,

```math
\frac lj,\qquad B<j\le KN,\quad 1\le l<j,\quad (l,j)=1. \tag{1}
```

Equivalently for each such pair some selected $`w`$ must satisfy

```math
wl\equiv\pm k\bmod j\quad \text{for some }1\le k\le K-1. \tag{2}
```

Indeed $`w<j`$ and $`K-1<j/N\le K`$. Both minima exist since the first $`N`$ speeds give strict coverage by circular pigeonholing.

**Theorem.** For every sequence as above with $`p_N(V)\to0`$,

```math
r_N(V,B)=a_N(V,B)+o(N).
```

In particular one can repair with $`o(N)`$ additions up to $`B`$ if and only if one can do so on (1). One can also test this last condition by a matching. For each constraint unhit by $`V`$, form the set of all speeds up to $`B`$ satisfying (2). The maximum size of a pairwise disjoint family must be $`o(N)`$, and this suffices since each set has at most $`2(K-1)`$ elements and the union of a maximal disjoint family meets every set.

**Where it can matter.** If $`B/N\to C`$, strict repair always costs $`o(N)`$ unless $`C`$ is an integer at least two and $`B<CN`$ on a subsequence. More precisely this automatic bound holds on every subsequence on which $`B/N\ge C`$, and also when $`C`$ is nonintegral. These conclusions are part of the proof.

The [fixed-cutoff theorem](../primitive-removal/README.md) gives automatic repair at $`B=\lfloor CN\rfloor`$ for any fixed $`C\ge1`$. The distinction at integer multiples occurs even when the cutoff changes by one speed. The theorem gives an additive approximation to the minimum cost, with no assertion about a bounded error or an unchanged cardinality budget.

## 2. Examples

For $`N\ge2`$ take $`B=KN-1`$ for any fixed integer $`K\ge2`$, with $`V=K\{1,\ldots,N-1\}`$. Circular pigeonholing applied to $`0,Kt,\ldots,(N-1)Kt`$ gives a weak hit everywhere, so $`p_N(V)=0`$. No old speed hits strictly at (1), where now $`j=KN`$. Each new speed covers at most $`2\sum_{k=1}^{K-1}k=K(K-1)`$ units. Indeed $`wl\equiv k\bmod KN`$ has either no solutions or $`(w,KN)`$ solutions, and in the latter case this gcd divides $`k`$. Hence

```math
r_N(V,KN-1)\ge\frac{\varphi(KN)}{K(K-1)}.
```

This is linear in $`N`$ along primes $`N>K`$. When $`K=2`$ the exact cost is $`\varphi(2N)/2+1_{2\nmid N}`$. The unhit times of the original list are precisely the times for which $`2t`$ has reduced denominator $`N`$, since equality in circular pigeonholing requires equal spacing. Among them a time of denominator $`N`$ is hit by adding $`N`$ if necessary. A time of denominator $`2N`$ requires one member of the pair $`\{\pm l^{-1}\bmod 2N\}`$.
These pairs partition the units. The times of denominator $`N`$ in question occur only for odd $`N`$, when the additional speed $`N`$ is required and belongs to none of the pairs.

In the other direction, if $`\varphi(N)=o(N)`$ then at this same cutoff **every** almost cover can be repaired with $`o(N)`$ additions. There are only $`\varphi(KN)\le K\varphi(N)`$ tests. This illustrates dependence on arithmetic even with the deficit $`KN-B`$ fixed.

## 3. The counting input

We use [primitive removal, Theorem 2](../primitive-removal/README.md) with one small extension. The bounded nonempty open polygon $`D`$ is fixed and convex. Suppose $`\gg N`$ primitive integral pairs $`(q,r)`$ pass given masks on a fixed nonempty collection of nonzero integral linear forms, with each form taking distinct values across the pairs. We allow the uniform bound

```math
\operatorname{dist}((q/N,r/N),\overline D)=o(1).
```

Then $`\gg N^2`$ primitive pairs pass the same masks in a fixed compact subset of $`D`$ in scaled coordinates.

Here is the full change to the [counting proof](../primitive-removal/sieve.md). Enlarge the integer box in §2 there to accommodate the bounded inputs. The face domination and passage to the limiting product law in §§2–3 are unchanged. In §4, at each fixed cell level $`m`$, move the central scaled output $`z`$ first to a nearest point $`z'`$ of $`\overline D`$ by shifting the free scaled coordinate $`y_0/N`$ by $`z'-z`$. For large $`N`$ this costs at most a quarter of the central margin. Now move toward the center of the fixed interior ball as there, using at most another quarter of the margin. The resulting box occupies a fixed positive fraction of the cell independent of $`m`$. This is precisely (5) there. Section 5 fixes $`m`$ before requiring sufficiently large $`N`$, so the argument applies.

## 4. Reducing to a polygon

Since $`a_N\le r_N`$, it suffices to prove $`r_N=o(N)`$ after a minimizing set of additions for (1). Enlarging the set preserves the almost-cover hypothesis. For the automatic bounds in §1 we start with the original list instead.

Suppose along a subsequence at least $`\epsilon N`$ additions are still needed, for some $`\epsilon>0`$. Pass further so that $`C_N=B/N\to C`$. If $`C_N\ge C`$ along a further subsequence, truncate to $`\lfloor CN\rfloor`$. This loses $`o(N)`$ speeds, so costs $`o(1)`$ in missed probability. The fixed-cutoff result contradicts the assumed cost. Hence take $`C_N<C`$ throughout, with $`C>1`$.

Use [the Farey reduction](../primitive-removal/repair.md) with $`0<\delta<\min(\epsilon/8,1/4)`$. First add all speeds at most $`\delta N`$ and those in $`[(1-\delta)N,N]`$ at total cost below $`\epsilon N/2`$. Call the enlarged list $`V'`$. At each time it still misses, write

```math
t=a/q+s/(qr),\quad 0\le s\le1,\quad bq-ar=1,\quad
X=q/N,\quad Y=r/N
```

in an order-$`N`$ Farey gap $`[a/q,b/r]`$. Then $`\delta<X,Y\le1`$ and $`X+Y>1`$. Every strict hit with positive speed up to $`B`$ has the form

```math
(m,n)=u(q,a)+v(r,b),\qquad
h_p=m/N=uX+vY,\qquad
z_p=N(mt-n)=us/Y-v(1-s)/X,
```

with $`p=(u,v)`$ in the fixed set $`\mathcal P=\{(u,v)\in\mathbb Z_{\ge0}^2:0<u+v\le 2C/\delta\}`$. This set also suffices for $`X,Y>\delta/2`$. Opposite nonzero signs would force $`|z_p|\ge1`$.

Take a maximal family of missed times whose sets of available strict hits up to $`B`$ are pairwise disjoint. Each set is nonempty and of bounded size. Their union would repair all remaining times, so there are $`\gg N`$ members. Pass to a subfamily of size $`\gg N`$ with a common partition of $`\mathcal P`$ into four sets, **testing the vertical coordinate first**.

* $`A`$ has $`z_p\ge1`$ and $`F`$ has $`z_p\le-1`$.
* For $`|z_p|<1`$ put $`p`$ in $`E`$ if $`h_p>C_N`$, and in $`H`$ otherwise.

Here $`H`$ is nonempty. For each $`p\in H`$ the speeds $`uq+vr`$ are absent from $`V'`$ and distinct across the subfamily.

A strict hit is equivalent to $`L_p<s<R_p`$, with $`L_p=(vY-XY)/h_p`$ and $`R_p=(vY+XY)/h_p`$. For $`p\in A`$ and $`p'\in F`$,

```math
R_p\le s\le L_{p'},\qquad
R_p\le L_{p'}\ \Longleftrightarrow\
h_{p+p'}\le\det(p,p'). \tag{3}
```

The two sides of the equivalence have equality simultaneously. Points of $`A`$ have $`u\ge1`$ and points of $`F`$ have $`v\ge1`$.

Consider the open polygon $`D`$ given by

```math
\delta/2<X,Y<1,\quad X+Y>1,\quad
h_e>C\ (e\in E),\quad
h_{p+p'}<\det(p,p')\ (p\in A,\ p'\in F). \tag{4}
```

If it is nonempty, its closure is given by the weak inequalities, by taking segments to an interior point. All input pairs are within $`o(1)`$ of this closure since every limit point passes the weak inequalities. Apply §3 to the forms from $`H`$ with masks $`\mathbb Z\setminus V'`$. The resulting $`\gg N^2`$ primitive pairs correspond to distinct Farey gaps. On the fixed compact interior set the interval

```math
\max(\{0\}\cup\{R_p:p\in A\})
  <s<
  \min(\{1\}\cup\{L_p:p\in F\})
```

has length bounded below. This follows from (3), $`R_p<1`$ for $`p\in A`$ and $`L_p>0`$ for $`p\in F`$. Throughout that interval no speed of $`V'`$ hits strictly. The forms from $`E`$ exceed the cutoff, those from $`H`$ are absent, and the others miss. Each gap contributes $`\gg N^{-2}`$ missed measure, a contradiction.

## 5. The collapsed polygon

Suppose then that $`D`$ is empty. Choose one limit point $`(X,Y,s)`$ of the subfamilies with two properties.

1. It lies on no intersection of nonparallel boundary lines from (4) in the horizontal coordinates.
2. It lies on no line $`h_p=C/d`$ for $`p\in H`$ and $`2\le d\le 2C/\delta`$ integral.

To see existence, take a weak subsequential limit of the uniform measures on the triples. Each $`h_p`$ for $`p\in H`$ has atomless limiting distribution as the observed values are distinct multiples of $`1/N`$ among $`\gg N`$ samples. Thus neither an individual horizontal point nor any of the lines in property 2 carries mass. Take a point of the support outside this finite exceptional union, then a sequence of input triples tending to it.

At this point all weak inequalities hold and any active boundary lines are parallel. Active inequalities must include both lower and upper bounds in this common direction. Otherwise one could perturb to make everything strict. Neither coordinate lower bound can be active. The bound $`X+Y>1`$ cannot be active against a parallel upper bound, since the finite inputs satisfy it strictly and obey every upper bound weakly.

Consequently some $`e\in E`$ has $`h_e=C`$. It is primitive. Indeed if $`e=d e_0`$ for an integer $`d\ge2`$, then along our sequence $`|z_{e_0}|<1`$ and eventually $`h_{e_0}<C_N`$. Thus $`e_0\in H`$, contrary to property 2. The primitive vector $`e`$ has both entries positive since a unit axis vector has height at most one. Hence a parallel active upper bound comes from (3), say

```math
p+p'=d e,\qquad d C=\det(p,p')=d\det(p,e),
```

where $`d`$ is a positive integer. In particular **$`C`$ is an integer**. This proves the remaining automatic assertion of §1.

For the general statement we now use the additions for (1). Eventually $`K=C`$. Write $`e=(u,v)`$ and, at the finite input triples tending to this limit, put

```math
j=uq+vr,\qquad l=ua+vb.
```

Then $`(l,j)=1`$ by unimodularity. We have $`j>B`$ from membership in $`E`$, and $`j\le KN`$ by the finite inequality (3) for this same pair $`p,p'`$. At the limit (3) gives $`s=R_p=L_{p'}`$, so $`z_p=1`$, $`z_{p'}=-1`$ and $`z_e=0`$. Along the sequence, therefore, $`N|jt-l|\to0`$. By (1)–(2), reducing $`l`$ modulo $`j`$ if needed, some $`w\in V'`$ satisfies

```math
N\|wt\|\le\frac{(K-1)N}{j}+\frac wj N|jt-l|
  \le\frac{K-1}{K}+o(1)<1.
```

This contradicts the choice of a missed time and proves the theorem.

## 6. Finite checks

Run the following with Python 3.10 or newer.

```sh
python3 -IB check_cutoff.py
```

The script checks the endpoint costs for the doubled list, the congruence formulation and the collapse identities on finite examples. The limiting claims use the proof above.
