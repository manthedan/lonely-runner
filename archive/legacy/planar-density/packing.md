# Counting frequent projective directions

[Main results and proof index](README.md)

All logarithms are natural. Use a finite set $`V`$ of at most $`N`$ nonzero rational vectors in two dimensions with pairwise distinct projective directions. Fix a probability $`P`$ on $`V`$ with $`\max_x P(x)\le C/N`$. Write

```math
x=t_x u_x,\qquad t_x\in\mathbb Q_{>0},\quad u_x\in\mathbb Z^2\ \text{primitive}.
```

These are coordinates in a rational basis. A separate matrix $`S\in\mathrm{SL}_2(\mathbb R)`$ defines squared sizes

```math
B_x=\|S u_x\|^2\le N^{1+o(1)}.
```

Put $`T=1+\mathbf E_P\log^+(B_x/N)`$, so $`T=o(\log N)`$. All bounds below are uniform over the choice of basis and $`S`$ with this size hypothesis. Constants may depend on $`C`$.

## 1. Cylinders

At a prime $`p`$ take the successive partitions by primitive direction modulo $`p^k`$ up to multiplication by a unit, $`k\ge1`$. Two points lie in one cell exactly when $`p^k`$ divides their determinant $`\det(u_x,u_y)`$. Indeed the first primitive vector can be completed to a unimodular basis. At the real place divide the circle of directions of $`S u_x`$ of period $`\pi`$, measured in turns of length one, into dyadic intervals of length $`2^{-k}`$ with a common choice of origin. Put $`q_p=p`$, $`q_\infty=2`$. Write $`m_v(x,y)`$ for shared depth at place $`v`$, the largest $`k`$ at which the cells agree, starting at zero for the full space.

If finitely many cells are specified with depths $`k_v`$ and

```math
d=\prod_p p^{k_p},\qquad a=2^{-k_\infty},
```

then the number of points in their intersection with $`B_y\le B`$ is at most

```math
1+\pi B a/d. \tag{1}
```

In fact every two such points have nonzero determinant divisible by $`d`$, and that determinant in absolute value is bounded by $`\pi B`$ times their angular distance. This also applies within any angular interval of length $`a`$.

In particular

```math
\mathbf E_P\log^-(B_x/N)=O(1). \tag{2}
```

Every $`B_x`$ is at least $`1/\max B_y`$ by pairing with any other point. Integrate the bound $`O(1/N+e^{-s})`$ for $`P(B_x<N e^{-s})`$ up to $`O(\log N)`$.

## 2. An estimate centered at one point

With $`x`$ fixed write $`P_x`$ for $`P`$ conditioned on $`y\ne x`$, and put

```math
b_{v,k}(x)=P_x(m_v(x,y)\ge k).
```

For any finite collection of nondecreasing functions $`F_v\ge1`$ of nonnegative integer depth, constant past a finite cutoff, let $`\mathbf E_{0,v}`$ use the geometric law with tails $`q_v^{-k}`$. Then

```math
\sum_v\bigg(\mathbf E_{P_x}\log F_v(m_v)-\log\mathbf E_{0,v}F_v\bigg)
  \le O(T)+\log^+(B_x/N). \tag{3}
```

To prove this, use classes $`J(y)=\lceil\log^+(B_y/N)\rceil=j`$. Test the cells from §1 containing $`x`$. If any $`y\ne x`$ in class $`j`$ passes the test then

```math
d\le|\det(u_x,u_y)|\le\pi\sqrt{B_x N e^j}\,a.
```

Thus (1) with $`B=N e^j`$, including its first term, gives

```math
P_x(J=j,\ m_v\ge k_v\ \text{for all tested }v)
  \ll \max(1,B_x/N)e^j a/d.
```

Expand each $`F_v`$ by its nonnegative increments. The geometric probability of the same joint test on independent depths is $`a/d`$, so

```math
\mathbf E_{P_x}\left[\frac{e^{-J}}{(1+J)^2}\prod_v F_v(m_v)\right]
  \ll \max(1,B_x/N)\prod_v\mathbf E_{0,v}F_v.
```

Jensen's inequality and $`\mathbf E_{P_x}J\ll T`$ give (3).

Define $`K_v(x)=1`$ if $`b_{v,1}(x)\ge q_v^{-3/4}`$, and $`K_v(x)=2`$ otherwise. Then

```math
\mathbf E_P\sum_v(\log q_v)\sum_{k\ge K_v(x)} b_{v,k}(x)\ll T. \tag{4}
```

Indeed use $`F_v(r)=q_v^{(r-K_v(x)+1)_+/8}`$ in (3), first truncating. Its geometric expectation is at most $`1+O(q_v^{-K_v(x)+1/8})`$. When $`K_v(x)=2`$ the errors are summable. When $`K_v(x)=1`$ and $`q_v`$ is large they are at most $`b_{v,1}(x)(\log q_v)/16`$. This proves (4) by absorption and increasing finite tests.

## 3. Rare cells and frequent cells

For a fixed $`0<\epsilon<1/4`$ call a cell $`A`$ at positive depth frequent if $`P(A)>\epsilon`$, rare otherwise. Sums count each depth separately. From (4)

```math
\sum_v(\log q_v)\#\{A\text{ frequent at }v\}\ll_\epsilon T. \tag{5}
```

Indeed $`b_{v,k}(x)\ge\epsilon/2`$ throughout each such cell for large $`N`$. Omissions at depth one arise only for bounded $`q_v`$ depending on $`\epsilon`$.

If a probability $`E`$ on distinct ordered triples is dominated by $`C' P^3`$, then

```math
\sum_v(\log q_v)\sum_{A\text{ rare at }v} E(A^3)
  \ll C'(1+\epsilon T), \tag{6}
```

with the implied constant independent of $`\epsilon`$. To see this, condition the independent test on $`x`$, retaining the requirement that neither other point equals $`x`$. Each depth contributes at most $`C'b_{v,k}(x)^2`$ when its cell is rare. There $`b_{v,k}(x)\le\epsilon`$. For the depths in (4) use one factor of this bound, and for excluded depths sum $`q_v^{-3/2}\log q_v`$.

We need the following estimate with leading constant as close to one as desired. For any fixed $`\eta>0`$,

```math
S_\epsilon:=\sum_v(\log q_v)\sum_{A\text{ frequent at }v}P(A)
  \le (1+\eta)T+O_{\epsilon,\eta}(1). \tag{7}
```

For each $`x`$, keep only the deepest frequent cell containing it at each place, allowing depth zero. Denote this profile by $`L(x)`$, with depths $`k_v(x)`$. Write $`h_v`$ for the maximum frequent depth. By (5)

```math
\sum_v h_v\log q_v\ll_\epsilon T=o(\log N).
```

For any $`\gamma>0`$, the logarithm of the number of profiles is bounded by

```math
\sum_v \log(1+h_v/\epsilon)
  \le\gamma\sum_v h_v\log q_v+O_{\epsilon,\gamma}(1),
```

since the termwise inequality without additive constant holds for all sufficiently large $`q_v`$ by $`\log(1+h/\epsilon)\le h\log(1+1/\epsilon)`$. For each of the finitely many other places the left side grows sublinearly in $`h_v`$.

With the preceding class $`J`$, (1) bounds the probability of any given values $`L,J`$ by

```math
O(1)\exp\left(J-\sum_v k_v\log q_v\right).
```

Here the first term of (1) causes no loss since $`\sum_v k_v\log q_v=o(\log N)`$. Taking logarithms and expectations gives

```math
S_\epsilon=\mathbf E_P\sum_v k_v(x)\log q_v
  \le H(L,J)+\mathbf E_P J+O(1).
```

The entropy on the right is bounded by the log profile count plus $`H(J)\le 1+\log(1+\mathbf E_P J)`$, by comparison with a geometric law of that mean. Use $`\mathbf E_P J\le T`$ and choose $`\gamma`$ sufficiently small for (7).
