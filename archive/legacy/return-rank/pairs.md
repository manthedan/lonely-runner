# Two returns at a time

[Main results and proof index](README.md)

Suppose $`M\rho^2\le cN`$ for a sufficiently small constant $`c>0`$, with $`0<\rho\le N^{-1/2}`$. Use [the common cutoff](lattice.md#1-a-common-cutoff). Let $`\mathcal T`$ be a maximal family of return angles separated by more than $`3\rho/(c_0B)`$, as in [the proof at all heights](sampling.md#3-counting-separated-angles). Angles in $`\mathcal T`$ within $`\max(K,1/c_0)\rho/B`$ of $`(KG)^{-1}\mathbb Z`$ contribute only $`O(G)`$ by separation. Drop them.

For each remaining angle $`\theta`$ write $`A(v)=\operatorname{round}(v\theta)`$ on $`U_\theta`$, choosing any one real lift of $`\theta`$. Put

```math
H=\max(2,\lceil\rho/\rho_*\rceil).
```

## 1. Two tests on the good speeds

We use the following consequences of [the fine grid bound (1)](lattice.md#1-a-common-cutoff).

* If $`h`$ is a positive integer not dividing $`L_0`$, more than $`\epsilon N/2`$ speeds $`v\in U_\theta`$ fail $`h\mid u_v`$. Otherwise use (1) at $`t=0`$ with $`x=1/h`$.
* For every $`g\mid L_0`$, integer $`h\ge H`$ and residue $`k\bmod h`$, more than $`\epsilon N/2`$ speeds $`v\in U_\theta`$ fail the joint condition

```math
g\mid u_v,\qquad A(v)\equiv k(u_v/g)\pmod h. \tag{6}
```

Indeed otherwise use (1) with $`x=(q\theta-k/g)/h`$ and $`t=\rho/h`$. Each speed satisfying (6) passes the test. It follows that $`\theta`$ is within $`K\rho/B`$ of $`(KG)^{-1}\mathbb Z`$, since $`qg\mid KG`$ and $`qL_0=KG`$. Such angles were already dropped.

Choose $`b`$ uniformly from $`U_\theta`$. With probability at least $`\delta`$ it satisfies $`b\ge c_0B`$. For any such $`b`$ more than $`\epsilon N/2`$ speeds $`w\in U_\theta`$ have

```math
u_b A(w)-u_w A(b)\ne0. \tag{7}
```

Otherwise the reduced denominator of $`A(b)/u_b`$ divides $`L_0`$ by the first test. Then $`A(b)/b\in(KG)^{-1}\mathbb Z`$ is within $`\rho/b\le \rho/(c_0 B)`$ of $`\theta`$. This is excluded by the initial deletion.

## 2. A sample bounds the common minors

Take an ordered sample of $`2+s`$ speeds, independently and uniformly from $`U_\theta`$, where

```math
s=\lceil C_1(\log H+\log\log N)\rceil
```

for a sufficiently large constant $`C_1`$. With probability bounded below the first two choices $`b,w`$ satisfy $`b\ge c_0B`$ and (7). Fix such choices. Call the full sample $`S`$, allowing repetitions. We claim that with conditional probability $`1-o(1)`$,

```math
\begin{aligned}
  g&=\gcd_{v\in S}u_v\mid L_0,\\
  d_\theta&=\gcd_{v,v'\in S}
    |u_v A(v')-u_{v'}A(v)|\le g H.
\end{aligned} \tag{8}
```

If the first assertion fails, some prime $`p\mid u_b`$ has $`p^{1+\nu_p(L_0)}\mid g`$. There are $`O(\log N)`$ such primes to try, since $`u_b\le D^2 N^{C_0}`$. For each trial all the last $`s`$ speeds pass a divisibility test with failure probability at least $`\epsilon/2`$. The union bound costs $`o(1)`$.

Suppose $`g\mid L_0`$. Dividing the speed column by $`g`$ gives a primitive integer column. For any $`h\mid d_\theta/g`$ there is a residue $`k\bmod h`$ making (6) hold throughout $`S`$. Indeed take integer coefficients giving one as a linear combination of the divided speeds. Use the same coefficients on the rounded column to obtain $`k`$. The congruence follows by the vanishing minors modulo $`h`$.

If $`d_\theta/g>H`$ then either there is a divisor $`h`$ in $`[H,H^2]`$, or there is a prime divisor $`p>H`$. This follows by multiplying prime factors up to the first crossing of $`H`$ if they are all at most $`H`$.

For the first alternative try all $`g\mid L_0`$, all indicated $`h`$ and all $`k\bmod h`$. This costs $`O(H^4)`$ trials and each has success probability at most $`(1-\epsilon/2)^s`$ by (6). In the second alternative $`p`$ divides the nonzero determinant in (7). Its magnitude is at most $`2D^2 M\rho`$, by subtracting $`q\theta`$ times the speed column. There are only $`O(\log N)`$ candidate primes. As some sampled $`u_v/g`$ is nonzero modulo $`p`$, its position determines $`k\bmod p`$ from that one observation. Try all positions, revealing that observation first if necessary. Each trial still needs all of at least $`s-1`$ independent choices to pass (6). The combined cost is

```math
O\left((H^4+(2+s)\log N)(1-\epsilon/2)^{s-1}\right)=o(1)
```

for the specified choice of $`C_1`$. This proves (8).

## 3. A bounded number of directions

Now sample from $`W`$ in place of $`U_\theta`$. For any remaining angle the probability that every sample entry belongs to $`U_\theta`$ is at least $`\delta^{2+s}`$. Conditional on this event, the preceding argument applies. Hence there exists a **single** ordered sample $`S`$ with $`b\ge c_0B`$ for which (7), (8) and $`S\subseteq U_\theta`$ hold on a fraction $`\gg\delta^{2+s}`$ of the remaining angles. Restrict to these angles.

For each of them form the nonzero integer vector on ordered pairs of sample entries

```math
y_\theta(v,v')=u_v A(v')-u_{v'} A(v).
```

We claim that these vectors lie on a bounded number of lines through zero. In fact suppose two such angles $`\theta,\phi`$ have

```math
|U_\theta\cap U_\phi|\ge(\delta^2/2)N.
```

By [the lattice bound (3)](lattice.md#2-an-elementary-rank-bound) with $`j=2`$ and $`M\rho^2\le cN`$, the speed column and the two rounded columns on this intersection are dependent. The relation restricts to $`S`$. Both rounded columns there are independent of the speed column separately by (7). Hence the two vectors of minors are proportional.

Take one angle for each distinct line. If there are $`k`$ lines, each chosen angle has at least $`\delta N`$ good speeds in $`W`$, while any two have fewer than $`(\delta^2/2)N`$ in common. Cauchy's inequality applied to the number of chosen angles at each speed gives

```math
\delta^2 k^2 N\le kN+(\delta^2/2)k(k-1)N,
```

so $`k\le 2/\delta^2`$.

On each line the vectors are integer multiples of a primitive vector with absolute multiplier $`d_\theta\le L_0H`$ by (8). For each fixed vector of minors there are at most $`qg`$ angles in the separated family. Indeed two rounded columns with identical minors differ by an integer multiple of $`u/g`$ on $`S`$, by primitivity. Their values at $`b`$ thus differ by multiples of $`b/(qg)`$. This allows $`qg`$ residues modulo $`b`$, each giving an arc of radius $`\rho/b`$ and therefore at most one angle. Since $`qg\le KG`$, the restricted family has size $`O(GH)`$.

Restoring all the angles costs a factor $`O(\delta^{-2-s})`$ and an additive $`O(G)`$. Thus

```math
|\mathcal T|\ll G (1+\rho/\rho_*)^{O(1)}(\log N)^{O(1)}.
```

Summing the covering arc lengths proves the second upper bound in [Theorem 1](README.md#1-results).
