# Excluding short lists of coefficients without assuming a factorization

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

In a simultaneous return of three speeds, fix the first two speeds. Suppose the third speed comes from a set of small doubling and the middle coefficient of their relation has few possible values. We give conditions under which these returns have vanishing total probability. The [earlier test](../reciprocal-factors/records.md#1-data-and-result) needs two large factors in a different coefficient. We remove this assumption, including at the transition where the pair height is comparable to the sample size times the coefficient height.

## 1. Actual returns

Let $`N\to\infty`$, $`L=\log N`$. Take at most $`CN`$ distinct positive integer speeds and uniform $`t`$ modulo one. Use hits $`|vt-n_v|\le T/N`$ with integral numerators on a single lift of time. For triples $`x,y,z`$ with distinct centers $`n_v/v`$ and $`x\ge y`$ use the primitive integer normal $`(a,b,c)`$ to both the speeds and the numerators, with $`c>0`$. Write

```math
\begin{aligned}
  H&=\max(|a|,|b|,c),\qquad G=(x,y,z),\qquad g=(x,y),\\
  u&=g/G,\qquad X=x/g,\quad Y=y/g,\quad f=c/u,\\
  D_{xy}&=X n_y-Y n_x,\qquad d=(|D_{xy}|,|D_{yz}|,|D_{zx}|).
\end{aligned} \tag{1}
```

Parentheses denoting common divisors mean gcd, and use the corresponding displacement formula on the other pairs. We have $`f\in\mathbb N`$ and $`|D_{xy}|=df`$ by [the content identity](../common-factors/README.md#1-the-estimates).

Fix $`B,C,T,\rho>0`$. At every ordered pair prescribe a set $`\mathcal B`$ of integers of size $`N^{o(1)}`$, and a list of finite sets $`Z`$ of integers of size $`|Z|\le N^{1+o(1)}`$. They are prescribed independently of time and may depend on the pair. All subpower bounds are uniform. Test

```math
H\le N^B,\qquad z\in Z,\qquad b\in\mathcal B,\qquad
X/(X,b)\ge N^{1+\rho}. \tag{2}
```

**Theorem 1.** The probability that there is any triple passing (2) with any of the prescribed sets tends to zero in either setting below.

* **Small common divisor.** Require $`d\le N^{o(1)}`$ with any prescribed uniform subpower upper bound. Allow $`N^{o(1)}`$ sets per pair, with $`|Z+Z|\le N^{o(1)}|Z|`$. The conclusion also holds if we replace the restriction on $`d`$ by $`X\le NH N^{o(1)}`$.
* **Arbitrary common divisor.** Require $`H\ge\exp(L^\theta)`$. Allow at most $`\exp(L^\xi)`$ sets per pair, with $`|Z+Z|\le\exp(L^\alpha)|Z|`$, for any fixed positive exponents satisfying
  $`\max(\alpha,\xi)<\theta\le1`$, $`2\alpha<1`$ and $`\alpha+\xi<1`$.

The last height test of (2) holds, for example, if $`X\ge N^{1+2\rho}`$ and $`(X,b)\le N^{\rho}`$. The theorem keeps a restriction on the possible middle coefficients. It does not establish the unrestricted single-grid conjecture.

## 2. Weighted relations and concentration in an exponent range

Use one fixed pair $`x,y`$ at each $`N`$, with $`X\le N^A`$ for fixed $`A>0`$. Take the lists and doubling conditions from the small common divisor case. A record consists of an integer $`z`$ in some prescribed $`Z`$, a member $`b\in\mathcal B`$ and a positive integer $`f`$. Use $`G,u,X,Y`$ of (1) and suppose

```math
u\le N^B,\quad N^\epsilon\le f\le N^B,\qquad
bY+f(z/G)\equiv0\bmod X,\qquad X/(X,b)\ge N^{1+\rho} \tag{3}
```

for a fixed $`\epsilon>0`$. No actual hits are needed. Repetitions are allowed. Give the records nonnegative weights with

```math
\sum_{m\mid f} w\le C_1/m\qquad(m\ge1), \tag{4}
```

summing over records whose $`f`$ is divisible by $`m`$, with $`C_1`$ fixed.

**Theorem 2.** Every weak limit of the measures $`\sum w\,\delta_{\log_N f}`$ is bounded above by $`C_1\,dt/t`$ on $`[\epsilon,B]`$. In particular the weight with $`f=N^{\lambda+o(1)}`$ for any fixed $`\lambda>0`$ is $`o(1)`$. This last conclusion holds uniformly for the center $`\lambda`$ in a compact positive range, by taking subsequences. The same argument works for a uniformly bounded number of such bands per pair.

For example, in [the necessary weighted relations for a single grid](../critical-triples/README.md#1-statement) use $`z`$ in the third role with $`c>0`$ by choice of sign. Then (4) holds with $`C_1=1`$.
Suppose we restrict to records with $`H=N^{\lambda+o(1)}`$, $`\lambda>0`$, and $`z`$ in one of the indicated sets, $`b`$ in the indicated list at the first pair. Their total weight is $`o(N^2)`$. Indeed $`f=N^{\lambda+o(1)}`$, $`u=N^{o(1)}`$, and $`N^{1+\delta}<X\le N^3`$ for the $`\delta>0`$ there. Also

```math
(X,b)\le(X,f)(X,z/G),\qquad (X,z/G)\le(x,z)/G=N^{o(1)}.
```

The first bound follows from the congruence and $`(X,Y)=1`$. The weight with $`(X,f)>N^{\delta/3}`$ is $`o(1)`$ per pair by (4) and the divisor bound for $`X`$. Use Theorem 2 with $`\rho=\delta/2`$ and sum over pairs. The constant in (4) matters for Theorem 2. A bound losing an arbitrary subpower factor in (4) need not control the weight carried by primes in a shrinking band.

## 3. Proofs and checks

* [Weighted argument](weights.md) proves the saving for factorizable $`f`$ and the limiting density bound.
* [Application to returns](returns.md) uses two primes in a typical displacement or a height gap from its common factor.
* [Finite checks](checks.md) gives exact tests of the reductions.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
