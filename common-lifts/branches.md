# Many distinct third winners at narrower prime dilates

[Main results and proof index](README.md)

This chapter uses [the narrow-window criterion](../prime-windows/bridge.md) and [transport of triple scores](../prime-windows/transport.md). It needs the energy bound and persistence of triples in narrow windows. No almost-cover assumption is needed.

Let $`V\subset[1,N^C]`$ consist of at most $`N`$ distinct positive integer speeds, with $`C`$ fixed and $`E(V)\le N^{3-\kappa}`$ for fixed $`0<\kappa<1`$. Use the [counts and definitions](README.md#1-counts-and-assumptions) with uniform time on the circle. Thus $`X_Q`$ counts the winning speeds at radius $`1/(QN)`$, with the least speed at each hit center winning. Write $`(m)_2=m(m-1)`$. Assume there are constants $`c_0,\lambda_0>0`$ with

```math
A(Q)=Q^2\mathbb E[(X_Q)_2\mathbf1_{X_Q\ge3}]\ge c_0
  \qquad (1\le Q\le N^{\lambda_0}).
```

This is one of the equivalent properties in Proposition 1 of the narrow-window criterion. For a prime $`p`$ let $`Y_{p,Q}(s)`$ count winners at time $`ps`$ with

```math
|zps-m_z|\le1/(QN),\qquad p\nmid m_z.
```

Use a real lift of $`s`$ when fixing the numerator at $`ps`$. A change of lift adds a multiple of $`p`$ to it. The ordinary mean of this count is at most $`2/Q`$. At a single source $`s`$ the labels counted for distinct primes $`p,p'`$ are disjoint whenever $`p+p'<QN`$, by the separation of reduced fractions of denominators $`p,p'`$.

For a speed triple $`\mathbf v=(x,y,z)`$ put $`G=\gcd(x,y,z)`$. The first and second minima $`h,h_2`$ are the least sup norm bounds giving respectively one nonzero and two independent integer relations perpendicular to $`\mathbf v`$. A hit with numerator vector $`\mathbf m`$ is central for a relation if the relation also annihilates $`\mathbf m`$. Its determinant gcd is the gcd of the three entries of $`(\mathbf v/G)\times\mathbf m`$.

**Theorem.** There are constants $`\eta,\lambda,c>0`$ and at least $`c\log N`$ dyadic intervals $`[P,2P)\subset[N^\eta,N^{1-\eta}]`$ with the following properties. Each interval contains a set $`\mathcal P`$ of all its primes, with $`|\mathcal P|\ge cP/\log N`$. Use the **same intervals** for every real $`1\le Q\le N^\lambda`$.

Write $`L=PQ`$ and $`X=X_L(s)`$. For each such $`P,Q`$ there is a set $`\mathcal S_{P,Q}`$ with

```math
L^2 \mathbb E[(X)_2\mathbf1_{\mathcal S_{P,Q}}]\ge c.
\tag{1}
```

At every source $`s`$ in this set the following statements hold.

**New winners.** We have $`X\ge2`$ and

```math
\frac1{|\mathcal P|}\sum_{p\in\mathcal P}Y_{p,Q}(s)\ge c(X-1).
\tag{2}
```

All contributing labels are different from the $`X`$ winners at the source, and no such label contributes at two primes.

**Linked returns.** At least $`c(X)_2`$ ordered pairs $`x,y`$ of source winners each have at least $`c|\mathcal P|`$ primes $`p`$ for which both return as winners at $`ps`$ with radius $`1/(QN)`$, along with a third winner $`z`$ counted by $`Y_{p,Q}`$. For each of these witnesses the triple at $`ps`$ is central for a unique shortest relation up to sign

```math
a x + b y + e z=0,\qquad p\mid e,\qquad p\nmid xy.
```

The determinant gcd $`k'`$ at $`ps`$ is prime to $`p`$. All these triples satisfy the height and gcd conclusions of [Proposition 2](../prime-windows/bridge.md). In particular, after shrinking $`\eta`$ we have $`h\le N^{1-\eta}`$ and $`h_2\ge N^{1+\eta}`$.

At polynomial $`Q`$ the required third-winner count in (2) is polynomially larger than its ordinary mean. The conclusion is about ordered pair mass and allows unbounded $`X`$. In particular it does not assume that a typical contributing source has only two winners.

## 1. A prime belonging to a single pair

Take the original scores at radius $`1/N`$ on the retained family in [Proposition 2](../prime-windows/bridge.md#2-selecting-the-central-triples). They have positive constant total integral and three absolute pointwise caps. Write

```math
G=(x,y,z),\qquad u=(x,y)/G,\qquad D=\max(x,y,z)/G,\qquad
H=\max(x,y)/(x,y),\qquad R=H/N.
```

On each original hit let $`k`$ be its determinant gcd and $`a x+b y+e z=0`$ its shortest relation. Its coefficient vector is the primitive part of $`(\mathbf v/G)\times\mathbf m`$ up to sign. Thus

```math
d_{xy}=\frac{|x m_y-y m_x|}{(x,y)}=k e_0,\qquad
e_0=\frac{|e|}{u}\in\mathbb Z_{>0},\qquad
k\le\frac{2D}{Nh}.
\tag{3}
```

Here $`k\ge N^\delta`$ for some fixed $`\delta>0`$, $`h\ge N^{\kappa/2-o(1)}`$, $`h\le L_0 N`$ and $`D/H=N^{o(1)}`$. The integrality of $`e_0`$ follows by reducing the relation divided by $`G`$ modulo $`u`$, since $`(u,z/G)=1`$.

We first remove hits with $`d_{xy}<RN^{-\theta_N}`$, where $`\theta_N\to0`$ slowly enough that $`N^{-\theta_N}\to0`$. Every individual positive displacement costs at most $`4/(RN^2)`$ at fixed $`x,y`$ by the [pair bound](../prime-windows/prime-windows.md#1-the-original-pair-surplus), including both signs. With the cap on the sum over $`z`$, the total loss is $`o(1)`$. On the remaining hits

```math
hN^{-o(1)}\le\frac{d_{xy}Nh}{2D}\le e_0\le h.
```

In particular $`e_0\ge N^{\kappa/4}`$ for all large $`N`$.

We can keep $`h\le N^{1-\eta_0}`$ for some fixed $`\eta_0>0`$ while retaining positive constant mass. In any range $`\log_N h=1+o(1)`$, the divisor $`e_0`$ of $`d_{xy}`$ has exponent in a shrinking interval around one, and its complementary factor is $`k\ge N^\delta`$. Apply the [short exponent interval lemma](../triple-heights/divisors.md) at upper limit $`2R`$ with lower exponent $`\min(\delta/2,1/4)`$ and upper exponent $`C+2`$. The bounds on $`2R`$ required there follow from $`2R\ge d_{xy}\ge k`$ whenever the pair contributes. At each pair this leaves only $`o(R)`$ possible displacements in the shrinking range, of total score integral $`o(1)`$ after summing over pairs. If no fixed saving retained positive mass, a diagonal subsequence would have positive mass in such shrinking ranges since $`h\le L_0N`$. This proves the saving.

Now take $`\eta_1>0`$ sufficiently small. If $`e_0`$ has no prime exceeding $`N^{\eta_1}`$ then the part of $`d_{xy}`$ on these small primes is at least $`N^{\kappa/4}`$. By the logarithmic average in [transport §1](../prime-windows/transport.md#1-a-usable-prime-of-the-common-displacement) this costs $`O((\eta_1+o(1))/\kappa)`$. On the survivors let $`p`$ be the largest prime factor of $`e_0`$, fixed for the whole ordered speed triple.

Discard hits at which $`p\mid xy`$ or $`p^2\mid d_{xy}`$. At fixed $`x,y`$ there are $`O_C(1/\eta_1)`$ large prime factors of $`xy`$ and their multiples cost $`O_C(N^{-\eta_1}/(\eta_1 N^2))`$ by the pair displacement bound. Multiples of any such large prime square, with no restriction concerning $`xy`$, cost at most

```math
O\left(\frac1{N^2}\sum_{n>N^{\eta_1}}\frac1{n^2}\right)
```

at the same pair. Thus these losses are negligible. On the retained hits $`p\mid e`$, $`p\nmid xy`$ and $`p\nmid k`$. Their aggregate integral stays above a fixed positive constant.

## 2. Keep the selected prime while transporting the common divisor

Apply transport afresh to these scores, with the extra exclusion $`r'\ne p`$ in the new prime choices of its §2. This removes at most one choice from an interval containing $`\gg r/(Q\log N)`$ eligible primes, so all pointwise bounds and individual integral identities of that theorem remain valid with changed constants. The old prime $`r\mid k`$ was already different from $`p`$. Hence $`p\nmid k'=r'k/r`$ after transport. Write $`w^*_{xyz}`$ for the surviving input scores, and $`W_{xyz,Q}`$ for the output scores at radius $`1/(QN)`$. The assignment of $`p`$ to triples is independent of $`Q`$, and

```math
Q^2\int W_{xyz,Q}=\int w^*_{xyz},\qquad
\sum_z W_{xyz,Q},\ \sum_y W_{xyz,Q},\ \sum_x W_{xyz,Q}\le C_1
\tag{4}
```

at each respective fixed pair. We can shrink $`\lambda`$ if needed.

At a target hit at time $`t`$ in (4) write the target numerators as $`\mathbf m`$. The transported displacement is $`d'_{xy}=k'e_0`$, so $`p\mid d'_{xy}`$ and $`p\nmid xy`$. There is a unique lift $`s=(t+j)/p`$ modulo one on which $`m_x+jx,m_y+jy`$ are both divisible by $`p`$. These two source labels win at radius $`1/(pQN)`$. The third adjusted numerator $`m_z+jz`$ is coprime to $`p`$, since otherwise $`p`$ would divide every entry of

```math
((x,y,z)/G)\times(\mathbf m+j(x,y,z)),
```

contrary to $`p\nmid k'`$. Thus this third label contributes to $`Y_{p,Q}(s)`$ even if $`p`$ divides the speed $`z`$.

## 3. Averaging the linked hits

For each prime $`p`$ and pair $`x,y`$, let $`U_{p,xy}(s)`$ be $`1/C_1`$ times the sum over $`z`$ of $`W_{xyz,Q}(ps)`$ with assigned prime $`p`$, requiring the chosen pair lift from §2. Then

```math
0\le U_{p,xy}\le1,\qquad
p C_1\int U_{p,xy}
  =\sum_{z:\,\text{assigned }p}\int W_{xyz,Q}.
\tag{5}
```

The factor $`p`$ is the Jacobian of the unique lift. For a dyadic interval $`[P,2P)`$ let $`J_P`$ be the sum of $`\int w^*_{xyz}`$ on triples assigned to its primes, and put $`U(s)=\sum_{p\in\mathcal P,x,y}U_{p,xy}(s)`$. Equations (4) and (5) imply

```math
J_P\le 2C_1 P Q^2\,\mathbb E U,\qquad
U(s)\le|\mathcal P|(X)_2,\qquad
U(s)\le X\sum_{p\in\mathcal P}Y_{p,Q}(s).
\tag{6}
```

For the last bound sum first over $`y`$ at a fixed pair $`x,z`$ and use (4). The pair lifts always have $`x,y`$ among the $`X`$ winners. Also a speed in $`X`$ has $`vps`$ within $`2/(QN)`$ of an integer multiple of $`p`$, so it cannot be counted in $`Y_{p,Q}`$. The disjointness across primes follows from $`2P\le N^{1-\eta}`$ for some fixed $`\eta>0`$, by taking $`\eta<\min(\eta_0,\eta_1)`$ and using large $`N`$.

The pair bound $`\mathbb E (X)_2\le4/L^2`$ gives $`J_P\ll |\mathcal P|/P\ll1/\log N`$ on the possible intervals, all contained in $`[N^\eta,N^{1-\eta}]`$. The $`O(\log N)`$ intervals together have positive total $`J_P`$. Thus $`\gg\log N`$ have $`J_P\gg1/\log N`$ and $`|\mathcal P|\gg P/\log N`$. This choice uses only the surviving input scores.

For each such interval and every permitted $`Q`$, (6) now gives $`L^2\mathbb E U\ge c_1|\mathcal P|`$ with $`c_1>0`$ uniform. Restrict to $`X\ge2`$ and $`U\ge(c_1/8)|\mathcal P|(X)_2`$. The omitted contribution to $`L^2\mathbb E U`$ is at most $`c_1|\mathcal P|/2`$. The two pointwise upper bounds in (6) prove (1) and (2) there. Since $`U_{p,xy}\le1`$, a fixed positive fraction of the pairs have $`U_{p,xy}>0`$ for a fixed positive fraction of the primes. This proves the remaining assertion by §2.
