# An excess of returns at prime dilates of a narrow pair

[Main results and proof index](README.md)

Let $`V=V_N\subset[1,N^C]`$ consist of at most $`N`$ distinct positive integers, with $`C`$ fixed. Suppose

```math
p_N(V)=\Pr(\|vt\|>1/N\ \text{for every }v\in V)\longrightarrow0,\qquad
E(V)=\#\{(x,y,z,w)\in V^4:x+y=z+w\}\le N^{3-\kappa}
```

for fixed $`0<\kappa<1`$, with time uniform on the circle. The [fixed-height theorem](../fixed-height/README.md) supplies such a sublist up to scaling from any almost cover satisfying the energy bound. All the counts here refer to the normalized list.

At a rational center $`m/v`$ modulo one, the speeds in $`V`$ having that center are precisely the multiples of $`v/\gcd(m,v)`$. Retain the least of these speeds, called the winner there. Its interval contains all the others at that center. For $`Q\ge1`$ let $`X_Q(s)`$ count the winners with $`|vs-m|\le1/(QN)`$. Put $`X=X_1`$, $`M=\mathbb E X\le2`$, $`(n)_2=n(n-1)`$ and $`B=13/2`$. At a prime $`p`$ let $`Z_p(s)`$ count the winners at time $`ps`$ at the original radius $`1/N`$ whose integer numerator $`m`$ in $`|vps-m|\le1/N`$ satisfies $`p\nmid m`$. Use any real lift of $`s`$ in this test.

**Theorem.** Fix $`0<\alpha<\beta<\kappa`$ with $`\log(\beta/\alpha)`$ sufficiently large absolutely. Set $`b=1+10^{-4}`$. Among the consecutive intervals $`[Q,bQ)`$ inside $`[N^\alpha,N^\beta]`$, starting at $`Q=N^\alpha`$ and increasing geometrically by $`b`$, at least $`c\log N`$ have the following properties. The prime set $`\mathcal P_Q=[Q,bQ)\cap\mathbb P`$ has at least $`cQ/\log N`$ elements, and at least one of the following holds.

**Narrow triples.** A substantial part of the ordered narrow pair count has a third narrow center,

```math
Q^2\,\mathbb E\big[(X_Q)_2\,\mathbf1_{X_Q\ge3}\big]\ \ge\ \frac1{65}.
\tag{1}
```

**Additional winners at prime dilates.** With probability at least $`1/(250Q^2)`$ we have

```math
X_Q(s)=X_{bQ}(s)=2,\qquad
  \frac1{|\mathcal P_Q|}\sum_{p\in\mathcal P_Q}\min(B,Z_p(s))
\ \ge\ M+\frac1{100}.
\tag{2}
```

On this event the two winners persist at $`ps`$ for all but $`O_{C,\alpha}(1)`$ primes in the interval. Every speed counted in the sum is different from these two, and no speed contributes at two different primes.

Here $`c>0`$ may depend on $`\alpha,\beta`$. The ordinary mean of the prime average in (2) is at most $`M`$ since $`Z_p(s)\le X(ps)`$ and $`ps`$ is uniform modulo one. Thus (2) detects a fixed excess over that mean with exactly two narrow winners and many *different* additional speeds. In (1) the normalizing power is two even though three centers are required. That conclusion is about pair weight and does not assert a lower bound on the probability of a triple without a multiplicity hypothesis.

## 1. The original pair surplus

Write $`(x,y)=\gcd(x,y)`$ for a pair of integers and put $`H(x,y)=\max(x,y)/(x,y)`$. For any fixed $`\gamma<\kappa`$, only $`o(N^2)`$ ordered pairs have $`H\le N^{1+\gamma}`$. At fixed $`x`$ the gcd has $`N^{o(1)}`$ possibilities. For each, dividing the possible partners by that gcd puts them in $`[1,N^{1+\gamma}]`$. Cauchy on their sums bounds the number by $`(2N^{1+\gamma}E(V))^{1/4}=O(N^{1-(\kappa-\gamma)/4})`$. See also [the raw surplus argument](../triple-heights/central.md).

Put $`f(n)=\min((n-2)_+,B)`$. The one-displacement inequality and pair estimate of [Triple counts at distinct centers](../short-relations/moments.md) therefore apply. They give

```math
\mathbb E (X)_2=M^2+o(1),\qquad
\mathbb E\big[(X)_2(f(X)-M)\big]\ \ge\ \frac8{17}-o(1).
\tag{3}
```

Write $`I_{xy}(t)`$ for the indicator that distinct winners $`x,y`$ both hit at time $`t`$ at radius $`1/N`$. At such a hit use the positive displacement

```math
d=\frac{|x m_y-y m_x|}{(x,y)},\qquad R=H(x,y)/N.
```

We have $`1\le d\le2R`$. Any particular $`d`$ costs at most $`4/(RN^2)`$ in time probability, by the two signs, $`(x,y)`$ lifts and intersection length at most $`2/(N\max(x,y))`$. At radius $`1/T`$ with $`T=QN`$ the same argument gives $`d\le2H(x,y)/T`$ and probability at most $`4/(TH(x,y))`$ for each positive displacement.

Two further elementary bounds will be useful. For distinct labels the raw pair probability at radius $`1/(QN)`$ counting only distinct centers lies between

```math
\frac4{Q^2N^2}-\frac4{QN H(x,y)}
  \quad\text{and}\quad
  \frac4{Q^2N^2}.
\tag{4}
```

Indeed the overlap of the two intervals at a given signed displacement is even and nonincreasing on the positive half-axis. Sum over nonzero multiples of $`1/\operatorname{lcm}(x,y)`$ with multiplicity $`(x,y)`$. The integral comparison costs at most the zero term on each side. In particular $`\mathbb E(X_Q)_2\le4/Q^2`$. For $`\beta<\gamma<\kappa`$, use the small-height deletion above and (4) on the other pairs to obtain, uniformly for $`bQ\le N^\beta`$,

```math
Q^2\mathbb E\big[(X_Q)_2-(X_{bQ})_2\big]
  \le 4(1-b^{-2})+o(1).
\tag{5}
```

The winner assignment is fixed, so its lost pairs are a subset of the raw distinct-center pairs lost in the same change of radius. The normalized contribution of the small-height pairs is $`o(1)`$. For the other pairs the total error from the lower bound at $`bQ`$ is at most $`4QN^{-\gamma}/b=O(N^{\beta-\gamma})`$.

## 2. Many divisors of a typical active pair

Let $`\mathcal P`$ be the primes from $`N^\alpha`$ through $`N^\beta`$, let $`L_N=\sum_{p\in\mathcal P}1/p`$, and write

```math
\omega_{xy}(d)=\#\{p\in\mathcal P:p\nmid xy,\ p\mid d\}.
```

The reciprocal prime estimate gives $`L_N=\log(\beta/\alpha)+o(1)`$. For example, expanding $`\log(n!)`$ over prime powers and using $`\pi(n)\ll n/\log n`$ for the number of primes gives

```math
n\log n+O(n)=n\sum_{p\le n}\frac{\log p}{p}+O(n).
```

Here the powers of exponent at least two contribute $`O(n)`$ since $`\sum_p(\log p)/(p(p-1))<\infty`$. Partial summation gives the stated estimate for $`L_N`$.

We claim

```math
\sum_{x\ne y}\int I_{xy}(t)\big(\omega_{xy}(d)-L_N\big)^2\,dt
  \le 8L_N+o(1).
\tag{6}
```

For $`H>N^{1+\gamma}`$ first average over a uniform integer from one through $`\lfloor2R\rfloor`$. Its mean count is $`L_N+o(1)`$ by the floor errors $`O(N^{\beta-\gamma})`$ and the bounded number of excluded prime divisors of $`xy`$, each of reciprocal weight at most $`N^{-\alpha}`$. The second falling factorial moment is at most $`L_N^2`$ by divisibility by two distinct primes. Its mean squared deviation is at most $`L_N+o(1)`$. Now apply the individual displacement bound from §1. On the exceptional $`o(N^2)`$ pairs the count at a positive displacement is $`O_{C,\alpha}(1)`$, and each pair costs at most $`4/N^2`$ by (4). This proves (6).

By Cauchy, (3), (6), $`\sum\int I_{xy}\le4`$ and $`|f-M|\le B`$, we obtain

```math
\frac1{L_N}\sum_{x\ne y}\int I_{xy}(t)\omega_{xy}(d)
\big(f(X(t))-M\big)\,dt
\ \ge\ \frac8{17}- B\sqrt{\frac{32}{L_N}}-o(1).
\tag{7}
```

It suffices, for example, to take $`\log(\beta/\alpha)\ge 200000`$ to make the right side greater than $`1/3`$ eventually.

## 3. The prime lifts

Let $`C_p(s)`$ count the winners at radius $`1/(pN)`$ whose speed is prime to $`p`$. For an active target pair at $`t`$ with $`p\nmid xy`$, the two congruences

```math
m_x+jx=m_y+jy=0\pmod p
```

have a common solution exactly when $`p\mid d`$. That solution determines a unique lift $`s=(t+j)/p`$ modulo one. Multiplication by $`p`$ preserves the two winner indicators, because for each speed $`v`$ prime to $`p`$, its gcd with the numerator is unchanged. The lifted errors are divided by $`p`$. Conversely any two labels counted by $`C_p(s)`$ give such a target pair at $`ps`$. The lift identity for any bounded test $`\Phi`$ is therefore

```math
p\int (C_p(s))_2\Phi(ps)\,ds
  =\sum_{x\ne y}\int I_{xy}(t)\mathbf1_{p\nmid xy,\ p\mid d}\Phi(t)\,dt.
```

Taking $`\Phi(t)=f(X(t))-M`$ identifies the left side of (7) with

```math
\frac1{L_N}\sum_{p\in\mathcal P}\frac{T_p}{p},
  \qquad
T_p=p^2\int(C_p(s))_2\big(f(X(ps))-M\big)\,ds.
\tag{8}
```

In particular this prime-weighted excess is at least $`1/3`$.

By (4), $`|T_p|\le4B`$. Divide the prime range into the intervals in the theorem. A final incomplete interval has reciprocal prime mass $`o(1)`$ by $`\pi(X)\ll X/\log X`$. A positive proportion of the reciprocal mass must lie in intervals satisfying

```math
\sum_{p\in\mathcal P_Q}T_p/p
\ \ge\ \frac14\sum_{p\in\mathcal P_Q}1/p.
\tag{9}
```

There are $`O_{\alpha,\beta}(\log N)`$ intervals, each of reciprocal mass $`O_\alpha(1/\log N)`$. Removing intervals below a sufficiently small fixed multiple of $`1/\log N`$ in reciprocal mass leaves $`\gg_{\alpha,\beta}\log N`$ intervals satisfying (9), each with $`\gg_{\alpha,\beta}Q/\log N`$ primes.

## 4. Separating returning and new labels

In a retained interval write $`\langle\cdot\rangle`$ for averaging with weights $`p/\sum_{r\in\mathcal P_Q}r`$. Since $`\sum_{p\in\mathcal P_Q}p\le b^2Q^2\sum_{p\in\mathcal P_Q}1/p`$, (9) gives

```math
Q^2\mathbb E\big\langle (C_p)_2(f(X(ps))-M)\big\rangle
  \ge\frac{1}{4b^2}.
\tag{10}
```

Suppose $`X_Q=X_{bQ}=2`$ and let $`x,y`$ be those speeds. For every prime in the interval except the $`O_{C,\alpha}(1)`$ divisors of $`xy`$, these two and only these two are counted by $`C_p`$. They remain winners at $`ps`$. Any winner at $`ps`$ with numerator divisible by $`p`$ would also win at its divided center at $`s`$. Indeed a slower speed having the latter center would also have the former one. Its radius after division is at most $`1/(QN)`$, so it must be one of $`x,y`$. Thus on these primes $`X(ps)=2+Z_p(s)`$. Even on excluded primes neither of the two speeds can be counted in $`Z_p`$, since its hit numerator at $`ps`$ is a multiple of $`p`$.

No label occurs in $`Z_p,Z_r`$ for distinct primes of the interval. Otherwise $`vs`$ is within $`1/(pN)`$ and $`1/(rN)`$ of two rationals with exact denominators $`p,r`$. Their separation is at least $`1/(pr)`$, while $`p+r<N`$ for large $`N`$. This also shows that the additional speeds in (2) are genuinely distinct.

Write $`A=\{X_Q=X_{bQ}=2\}`$ and $`\bar Z=\langle\min(B,Z_p)\rangle`$. On $`A`$ the integrand after averaging in (10) is $`2(\bar Z-M)+o(1)`$ uniformly. Indeed the excluded primes have combined averaging weight $`O_{C,\alpha,\beta}(\log N/Q)`$, and $`Q^2\Pr(A)\le2`$ by (4). On $`X_Q\ge3`$ it is bounded above by $`B(X_Q)_2`$. On the remaining cases the upper bound $`B((X_Q)_2-(X_{bQ})_2)`$ suffices. Combining (5) and (10) now gives

```math
B Q^2\mathbb E[(X_Q)_2\mathbf1_{X_Q\ge3}]
  +2Q^2\mathbb E[\mathbf1_A(\bar Z-M)]
\ \ge\ \frac1{4b^2}-4B(1-b^{-2})-o(1)>\frac15.
```

If (1) fails, the second expectation times $`Q^2`$ is above $`1/20`$. Replacing the weighted prime average by the unweighted one changes it pointwise by at most $`B(b-1)`$. Outside the event (2) the contribution on $`A`$ to this normalized expectation is at most $`2(1/100+B(b-1))`$. The remaining contribution requires (2) to have probability at least

```math
\frac{1/20-2(1/100+B(b-1))}{B Q^2}>\frac1{250Q^2}.
```

This proves the theorem.
