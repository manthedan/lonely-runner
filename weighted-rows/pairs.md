# A weighted estimate for two reduced rows

[Main results and proof index](README.md)

## 1. Counting at a specified displacement

Fix positive denominators $`q,r`$ in the support and put

```math
c=(q,r),\quad a=q/c,\quad b=r/c,\quad
\Delta=\max(b\psi(q),a\psi(r)),\qquad
L_t=\sum_{\substack{l\mid ab\\ l>t}}\frac{1}{l}
```

with $`l`$ prime throughout the proof. The displacements of distinct counted terms have

```math
1\le |D|=|a m-b n|\le 2\Delta,\qquad (D,ab)=1.
```

The last condition follows by reduction at each denominator.

Put $`G(h)=h/\varphi(h)`$ for $`h\ge1`$. All solutions for fixed $`D`$ come from one by adding $`(a k,b k)`$ to $`(n,m)`$. The number of allowed $`k\bmod c`$ after testing both coprimality conditions is at most

```math
c\frac{\varphi(q)}q\frac{\varphi(r)}r\,G(ab)G(|D|).
```

In fact at $`l\mid c`$ dividing one of $`a,b`$ only the other shift coefficient is a unit, and the allowable fraction is at most $`1-1/l`$. At $`l\mid c`$ dividing neither, the two exclusions are distinct unless $`l\mid D`$. The fractions are then $`1-2/l`$ and $`1-1/l`$ respectively. At $`l`$ dividing exactly one denominator, the factor $`G(ab)`$ already pays for that totient fraction. Multiply by the Chinese remainder theorem.

For each allowed residue class both centers advance by one for every increment of $`c`$ in $`k`$. Thus integrating over $`[0,1)`$ and summing those translates gives at most $`2\min(\psi(q)/q,\psi(r)/r)`$, even for very large radii.
Hence the contribution in (2) for $`q,r`$ is bounded by a constant times

```math
m_q m_r\,\frac{G(ab)}{\Delta}
\sum_{\substack{1\le h\le2\Delta\\ (h,ab)=1}}
G(h)(1+\omega_P(h))^j. \tag{4}
```

## 2. Removing the weight

For $`Y\ge1`$ and every positive integer $`v`$,

```math
\sum_{\substack{h\le Y\\(h,v)=1}}G(h)
  \ll Y \prod_{\substack{l\le Y\\l\mid v}} (1-1/l). \tag{5}
```

Indeed with an additional weight $`\log h`$ on the left, write $`h=d l^b`$ for each prime power $`l^b\mid h`$, weighted by $`\log l`$. Using $`G(d l^b)\le 2G(d)`$ and the elementary Chebyshev bound for prime powers gives at most

```math
O(Y)\sum_{\substack{d\le Y\\(d,v)=1}}G(d)/d
  \ll Y\prod_{\substack{l\le Y\\l\nmid v}}(1-1/l)^{-1},
```

by the Euler product, since each prime contributes $`1+l/(l-1)^2`$. This proves (5) above $`\sqrt Y`$ by Mertens. Below $`\sqrt Y`$ use $`G(h)\ll\log(2Y)`$ and the same Mertens comparison, treating bounded $`Y`$ directly.

Apply (5) to the constant term of the weight in (4) to get $`O(m_qm_r\exp(L_\Delta))`$. For the rest of the weight it suffices to sum over products $`d`$ of between one and $`j`$ distinct primes of $`[P,2P]`$ dividing $`h`$, with an $`O_j(1)`$ coefficient. Here

```math
\sum_d 1/d\ll_j 1/\log P,\qquad
d\le (2P)^j,\qquad G(d)\le2^j.
```

For $`\Delta>(2P)^{2j}`$ write $`h=d h'`$ and apply (5) at $`Y=2\Delta/d`$ to $`h'`$. This leaves only a constant factor beyond $`\exp(L_\Delta)`$ after cancellation with $`G(ab)`$, since $`Y\ge\sqrt\Delta`$. For smaller $`\Delta\ge1/2`$ use (5) without the coprimality restriction on $`h'`$. Mertens gives $`G(ab)\ll\log(2+\Delta)\exp(L_\Delta)`$ and the logarithm is absorbed by the reciprocal sum over $`d`$. Thus always (4) is at most

```math
O_j(m_q m_r\exp(L_\Delta)). \tag{6}
```

## 3. Summing the exceptions

Use [Koukoulopoulos, Maynard and Yang, Proposition 7.2](https://arxiv.org/pdf/2404.14628#page=10) with their definitions (5.1)–(5.2) on page 7. In our notation $`D(q,r)`$ there is $`\Delta`$, and $`L_t`$ is their sum over primes in the same ratio. Use the proposition as stated for nonnegative $`\psi`$, taking the denominator cutoff at the end of the finite support. With $`y=2u,\ t=u,\ s=2,\ C=8,\ \epsilon=1/2`$ it gives

```math
\sum_{\substack{q,r:\Delta\le 2u\\ L_u>1}}
m_qm_r\ll e^{-4u}\sqrt u\, M^{3/2}
  \qquad(u\ge2). \tag{7}
```

This use of their arithmetic proposition permits widths above $`1/2`$. Our overlap calculation in §§1–2 includes all integer translates for that reason.

Take $`V\ge2`$. On $`L_{\max(V,\Delta)}\le1`$, (6) gives (3) by Mertens. Otherwise choose $`u`$ among $`V,2V,4V,\ldots`$ with $`L_u>1`$ and $`L_{2u}\le1`$. Then $`\Delta\le2u`$ and $`\exp(L_\Delta)\ll\log(2u)`$. Sum (7) with this extra logarithm to obtain the claimed exceptional contribution in Theorem 2. Finally take $`V=2+B_M`$ to obtain (2).

For repeated rows at most $`k`$ per denominator, one can use the same estimate for pairs with distinct denominators by sampling a single row of each denominator uniformly and independently, padding with empty rows. Multiply the resulting upper bound by $`k^2`$. For instance if $`k`$ and the sum of all the means are bounded, for any parameter $`Y\to\infty`$ the accumulated contribution for any selected pairs of denominators, with any tests on the two row identities, is at most a constant times $`\log\log Y`$ times their product mass plus $`O_j(\exp(-(\log Y)^2))`$, by $`V=(\log Y)^2`$. This last assertion concerns distinct denominators only.
