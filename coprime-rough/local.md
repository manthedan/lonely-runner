# Local structure with selected prime-index subgroups

[Main theorem](README.md)

We adapt the [cyclic middle-third argument](../coprime-middle/local.md).
A tested subgroup may supply an independent label even when
its index divides the cyclic quotient order. We use only the
prime indices at least twenty-nine and one moment estimate.

Use the hypotheses of the main theorem and suppose $`|A|\ge B`$.
Let $`\pi:G\to\mathbf Z/m`$ be a surjection with $`m>1`$.
Write $`m=3k+\epsilon`$, $`\epsilon=1,2`$, and let
$`I=[k+1,m-k-1]`$. Assume

```math
|\pi^{-1}(I)\setminus A|\le n/50.
```

We show that $`|A|=B`$, with the ordinary structure in §1 of
the main theorem.

## 1. Label pairs

Separate the tested primes $`p`$ according to whether $`H_p`$
contains $`\ker\pi`$. For those that do, membership in $`H_p`$ is
divisibility of the quotient label by $`p`$. Let $`m_0`$ be their
product. For each remaining prime choose a homomorphism onto
$`\mathbf Z/p`$ with kernel $`H_p`$. Together these give one further
label $`z`$ modulo their product $`r`$. This label is uniform and
independent of $`\pi`$. Indeed the restriction of each homomorphism
to $`\ker\pi`$ is surjective, and the prime indices are distinct.
We have $`m_0\mid m`$ and $`\gcd(m_0,r)=1`$.

A **lift** is a pair of labels $`(\pi(x),z(x))`$.
Measure mass in each lift by the relative density of $`A`$,
and vacancy by one minus mass. At a quotient label alone
take averages over the further label. Fix a point of $`A`$ with
further label $`z`$ and a relation among three quotient labels,
one the sum of the other two, including the fixed point's label.
Suppose the three labels together are coprime to $`m_0`$.
Pair the remaining two lifts by translation or reflection by
the fixed point. The proportion of these pairs giving a
primitive triple is

```math
\eta(z)=\prod_{p\mid\gcd(z,r)}(1-1/p).
```

Indeed at each prime dividing both $`z`$ and $`r`$ we must avoid
one residue. In each permitted pair the masses sum to at most one,
since the two fibers correspond by a bijection and any two hits
would complete a forbidden triple. Consequently the averaged
vacancies at the two other quotient labels sum to at least $`\eta(z)`$.

Write $`D`$ for the sum of vacancies on $`I`$ and $`L`$ for the sum
of masses outside $`I`$. Thus $`D\le m/50`$. Put $`\delta=L-D`$.
From the hypothesis on $`|A|`$,

```math
\begin{array}{c|c}
  \epsilon=2 &\delta\ge0\\
  \epsilon=1,\ \lambda>0 &\delta\ge1/3\\
  \epsilon=1,\ \lambda=0 &\delta\ge(1-m/n)/3.
\end{array} \tag{1}
```

Indeed $`|I|=k+\epsilon-1`$, and $`\lambda m\ge1`$ in the first
case. If $`L=0`$ then $`D=0`$ and the conclusion follows. In
particular for $`\lambda>0`$ we must then have $`m=l`$.
Suppose henceforth $`L>0`$.

Write $`V_s,V'_s`$ for the vacancies at $`k+1+s,m-k-1-s`$, and
$`u_b,v_b`$ for the masses at $`k-b,m-k+b`$, $`0\le b\le k`$, counting
the coincident label zero only once in $`L`$. Put

```math
g_b=\gcd(3b+\epsilon,m_0)=\gcd(k-b,m_0),\qquad
\rho(g)=\prod_{p\mid g}(1-1/p).
```

For a fixed occupied lift on either side at $`b`$, of further
label $`z`$, the pairing above gives

```math
V_s+V'_t\ge\eta(z)
  \quad\text{when}\quad
s,t\ge0,\quad s+t=b+\epsilon-2,\quad\gcd(k+1+s,g_b)=1. \tag{2}
```

The interior labels differ by $`k-b`$.

We need the counts

```math
\begin{aligned}
  A(b)&=\#\{0\le s<b+\epsilon-1:\gcd(k+1+s,g_b)=1\},\\
  C(b)&=\#\{0\le c\le b:\gcd(3c+\epsilon,g_b)=1\}.
\end{aligned}
```

Writing $`g=g_b`$, we have

```math
\begin{aligned}
  A(b)+2C(b)&=(3b+\epsilon)\rho(g)+\mathbf1_{g=1},\\
  A(b)&\ge0.9 b\rho(g).
\end{aligned} \tag{3}
```

For inclusion-exclusion at $`d\mid g`$, the first divisibility
condition counts $`s\equiv-b-1\bmod d`$, the second counts
$`c\equiv b\bmod d`$. The second count is $`\lfloor b/d\rfloor+1`$.
The first is $`\lfloor b/d\rfloor+\epsilon-1`$ when $`d\equiv1\bmod3`$,
and $`\lfloor b/d\rfloor+2-\epsilon`$ otherwise, by
$`d\mid3b+\epsilon`$. Their combination contributes
$`(3b+\epsilon)/d+1`$. The first count differs from
$`(b+\epsilon/3)/d`$ by $`1/3`$ in absolute value.
For $`g>1`$, writing $`\omega(g)`$ for the number of its prime
factors, we have $`2^{\omega(g)}/\varphi(g)\le1/14`$.
Since $`g\mid3b+\epsilon`$, the total error $`2^{\omega(g)}/3`$
is at most a fourteenth of $`(b+\epsilon/3)\rho(g)`$.
This proves (3), including the immediate case $`g=1`$.


## 2. Bounding the mass at low values of a product

Call a lift good if $`\eta(z)\rho(g_b)\ge0.8`$, and write
$`Z(b,z)=1/(\eta(z)\rho(g_b))`$. By summing (2), allowing each
vacancy to be used twice, (3) gives for every occupied lift

```math
b\le(20/9)D Z(b,z). \tag{4}
```

We claim that the total mass at positive $`b`$ in lifts which are
not good is at most $`D/100`$, counting both sides and averaging over
$`z`$. We also use

```math
J(t):=\Pr_{z\bmod r}[\eta(z)\le t]\le24t^{50}
  \quad(t\ge0). \tag{5}
```

For the independent model, put

```math
P=\prod_{p\in\mathcal P}
  \left(1+\frac{(p/(p-1))^{50}-1}{p}\right).
```

Then $`P<24`$. By the mean value theorem and
$`(1+1/(p-1))^{49}\le\exp(49/28)<7`$, we have

```math
\log P\le 350\cdot\frac{29}{28}
\sum_{p\in\mathcal P}1/p^2
  \le350\cdot\frac{29}{28}\cdot0.00845<3.1<\log24,
```

using [the main proof, (4)](README.md#the-cost-of-a-positive-deficit).
The fiftieth moment of $`1/\eta(z)`$ is at most $`P`$, proving (5).

For $`d\mid m_0`$, the number of $`1\le b\le W`$ with
$`d\mid3b+\epsilon`$ is at most $`4W/d`$. Indeed when $`d>1`$ the least
positive solution is at least $`(d-2)/3\ge d/4`$, and subsequent
solutions are spaced by $`d`$. Expand $`Z^{50}`$ as a product of
the factors $`1+((p/(p-1))^{50}-1)\mathbf1_{\text{prime present}}`$.
Primes of $`r`$ are present when $`p\mid z`$ and have independent
probabilities $`1/p`$. For the entire product of any selected
primes of $`m_0`$ apply the preceding prefix count once. This gives

```math
\sum_{1\le b\le W}\mathbb E_z Z(b,z)^{50}
  \le4PW.
```

By (4), for $`D>0`$ an occupied lift which is not good must have
$`Z\ge\max(5/4,9b/(20D))`$. By summation by parts with this
decreasing inverse fiftieth power as weight, the mass in question
on both sides is at most

```math
2\cdot4P\int_0^\infty\max(5/4,9u/(20D))^{-50}\,du
  =8P\frac{20}{9}D\frac{50}{49}(4/5)^{49}<D/100.
```

Here summation by parts first bounds the weighted sum by
$`4P`$ times the sum of the weights on each side, and that sum is
bounded by the integral. For $`D=0`$ use (4) directly.

## 3. The furthest good lift

Suppose there is a good occupied lift at positive $`b`$.
Maximize $`b=M`$ among these, and then maximize $`\eta=\eta(z)`$
at that distance on both sides. Reflect the quotient if needed
so the chosen point is at $`k-M`$. Put $`g=g_M`$, so
$`\eta\rho(g)\ge0.8`$. Thus

```math
D\le L\le2(M+1)+D/100,\qquad
M\le\frac{2D}{0.9\cdot0.8}\le m/18. \tag{6}
```

In particular $`4M\le k-\epsilon-1`$. This follows directly for
$`m\ge33`$. For smaller orders with $`M\ge1`$ use $`M=1`$ and
$`m=19,23,25,29,31`$.

The pairs in (2) use disjoint positions near the two ends of
$`I`$, through index $`M+\epsilon-2`$. They give $`\eta A(M)`$
vacancies. In further disjoint positions we have

```math
\begin{aligned}
  V'_{M+c+\epsilon-1}&\ge u_c-(1-\eta),\\
  V _{M+c+\epsilon-1}&\ge v_c-(1-\eta)
\end{aligned} \tag{7}
```

for $`0\le c\le M`$ with $`\gcd(3c+\epsilon,g)=1`$. Indeed add
the lower labels, or subtract the chosen lower label from the
upper one. The gcd condition ensures primitivity on $`m_0`$, so
the bounds follow from §1.

For each omitted $`c`$ lose at most two units of mass. At $`c=M`$
both masses are at most $`J(\eta)`$ by maximality. When $`g=1`$
we may use nonnegativity to improve each estimate in (7)
there by at least $`(1-\eta-J(\eta))_+`$. Combining all these
bounds gives

```math
\begin{aligned}
  D&\ge L-D/100+\eta(A(M)+2C(M))-2(M+1)+J_0,\\
  J_0&=2\mathbf1_{g=1}(1-\eta-J(\eta))_+.
\end{aligned}
```

Consequently by (1), (3) and (6),

```math
\eta\big((3M+\epsilon)\rho(g)+\mathbf1_{g=1}\big)+J_0
  \le(200/99)(M+1). \tag{8}
```

If $`g>1`$, then $`3M+\epsilon\ge29`$, so the lower bound
$`0.8(3M+\epsilon)`$ already contradicts (8). For $`g=1`$ the bound
$`0.8(3M+\epsilon+1)`$ suffices except at $`M=\epsilon=1`$.
There use $`\eta\ge0.81`$ directly, or else use
$`J(\eta)\le24(0.81)^{50}<0.001`$ in the term $`J_0`$.
This proves that no good occupied lift occurs at positive distance.

## 4. The endpoints

We have $`D\le L\le u_0+v_0+D/100`$ and $`L>0`$, so at least one
endpoint is occupied. Choose a lift there maximizing $`\eta`$ over
both endpoints. Then

```math
D\le(200/99)J(\eta)\le200/99. \tag{9}
```

If $`\epsilon=2`$, the pair (2) with $`s=t=0`$ gives $`D\ge\eta`$.
For $`\eta\le0.8`$, this contradicts (5) and (9).
For $`\eta>0.8`$ and $`m=5`$ it contradicts $`D\le m/50`$.
In all remaining cases with $`\epsilon=2`$, (7) at $`M=c=0`$
applies in two positions disjoint from that pair, giving

```math
\delta\le D/100+2(1-\eta)-\eta<0,
```

contrary to (1).

For $`\epsilon=1`$, unless $`\lambda=0`$ and $`m=n`$, we have
$`\delta\ge4/15`$ by (1) since every prime of $`n`$ is at least
five. For $`\eta\le0.9`$ use
$`\delta\le u_0+v_0\le2J(\eta)\le48(0.9)^{50}<4/15`$.
For $`\eta>0.9`$, (7) at $`M=c=0`$ gives
$`\delta\le D/100+2(1-\eta)<4/15`$. Again both are impossible.

Finally let $`\lambda=0`$ and $`m=n`$. Here the quotient is an
isomorphism. The mass at positive distances is an integer
bounded by $`D/100<1`$, so $`A`$ lies in $`[k,2k+1]`$ modulo $`n`$.
Every triple in that interval must meet an endpoint since
$`[k+1,2k]`$ is sum-free. Both endpoints are units modulo $`n`$,
so such a triple would be primitive on every chosen subgroup.
Hence $`A`$ is ordinary sum-free. The pairs $`k,2k`$ and $`2k+1,k+1`$
can each supply at most one element by doubling, giving
$`|A|=k=B`$. This completes the proof.
