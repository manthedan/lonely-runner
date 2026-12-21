# Intermediate multiplicities and common divisors

[Main results and proof index](README.md)

## 1. Statement

Let $`0<\alpha,\rho<1`$ be fixed and put

```math
H=N^\alpha,\qquad A=H^\rho,\qquad L=H/A,\qquad K=N/L.
```

Use $`\lesssim,\gtrsim,\asymp_*`$ to allow uniform subpower factors in $`N`$. Take two lists $`X,Y`$ of at most $`N`$ positive integers of polynomial height, each with $`|U-U|\lesssim N`$. Put

```math
F_U(t)=N^{-1}\sum_{v\in U}e(vt),\qquad e(t)=\exp(2\pi i t).
```

An extra list $`V`$ has $`\lesssim N`$ distinct positive integers of polynomial height. It may overlap either list.

**Interior lemma.** The following is impossible on any subsequence. There is a measurable set $`E_0`$ of circle measure $`\gtrsim H/(N A^3)=1/(K A^2)`$ on which both conditions hold.

* In each role $`U=X,Y`$ there is a set $`M_U`$ of $`\gtrsim A`$ distinct positive integers $`m\lesssim H`$ with $`|F_U(m t)|\gtrsim1`$. Some $`m\in M_X`$, $`n\in M_Y`$ have $`(m,n)\lesssim1`$.
* At least $`\gtrsim K`$ hits $`(v,l)\in V\times\mathbb Z`$ with $`|vt-l|\lesssim1/H`$ remain after deleting all hits at one most populated center $`l/v`$. Use a real lift of $`t`$ and a common subpower enlargement for the radius.

These are conditions at each $`t\in E_0`$. We can use all positive multipliers in fixed uniform bounds for the first condition. Thus the sets and the choices below can be taken measurable.

The proof projects the angle by primes just below $`A`$. Signed sums of bounded length from a single role supply new large Fourier values with weights on that role. At a typical projected angle all such sums divisible by the projecting prime must have small mutual reduced height after division. Addition in the field of residues then forces a large common divisor in the original multipliers of both roles.

## 2. Addition modulo a prime

For a positive integer $`M`$ write $`[u]_M`$ for reduction modulo $`M`$. The elementary assertion we need is the following. Take any prime $`p`$, a positive integer $`d`$ and $`B\ge1`$. Put

```math
C(w)=\log\frac{pd}{(pd,w)}
  \qquad(w\in\mathbb Z),
```

where $`(pd,0)=pd`$. Let $`f:\mathbb Z/p\to\mathbb Z`$ satisfy

```math
C(f(u)+f(v)-f(u+v))\le \log B
  \qquad\text{for every }u,v. \tag{I1}
```

If an integer $`m`$ satisfies

```math
C(m+f(u)-f(u+[m]_p))\le \log B
  \qquad\text{for every }u, \tag{I2}
```

then

```math
d/(d,m)\le B^7. \tag{I3}
```

To prove this, for each prime power $`\ell^j\mid d`$, $`j\ge1`$, set $`q=\ell^j(p,\ell)`$. Let $`\eta_q`$ be the probability over independent uniform $`u,v`$ that $`f(u)+f(v)-f(u+v)`$ is nonzero modulo $`q`$. All these $`q`$ are distinct prime powers dividing $`pd`$. Consequently

```math
\sum_{\ell^j\mid d}\eta_q\log\ell\le\log B
```

by averaging (I1), with this and the next sum using just prime powers.

For every fixed $`a\in\mathbb Z/p`$,

```math
\Pr_u\{\ell^j\nmid f(u+a)-f(u)\}\le6\eta_q. \tag{I4}
```

Indeed suppose $`\eta_q<1/6`$. For independent uniform $`u,v`$ the differences at inputs $`u`$ and $`u+v`$ are equal modulo $`q`$ except on probability at most $`2\eta_q`$, by applying the test both at $`(u,v)`$ and at $`(u+a,v)`$. Since $`u,u+v`$ are independent, the most frequent difference $`g(a)`$ modulo $`q`$ has probability at least $`1-2\eta_q`$. For $`a,b`$ the three differences for the steps $`a,b,a+b`$, based respectively at $`u,u+a,u`$, all attain their most frequent values simultaneously with positive probability. Thus $`g(a+b)=g(a)+g(b)`$ in $`\mathbb Z/q`$. In particular $`p g(a)=0`$ so $`\ell^j`$ divides $`g(a)`$. This proves (I4), which is trivial for $`\eta_q\ge1/6`$.

With $`a=[m]_p`$, failure of $`\ell^j\mid m`$ requires either the event in (I4) or failure of $`q\mid m+f(u)-f(u+a)`$. Weight by $`\log\ell`$, sum and average. The first contribution is at most $`6\log B`$ and the second at most $`\log B`$ by (I2), proving (I3). This includes every power of the projecting prime that divides $`d`$.

## 3. Good primes at each angle

Suppose we have $`E_0`$ as in §1. Set $`\lambda=\alpha(1-\rho)`$, so $`L=N^\lambda`$. Fix $`0<\epsilon<\min(\lambda/20,(1-\lambda)/4)`$ and let $`\delta>0`$ be the saving in the [paired peaks theorem](../paired-peaks/README.md#1-event-theorem) with $`\tau=\epsilon`$ and a fixed polynomial bound covering both lists. Put $`\omega=\min(\delta,\epsilon)`$ and choose

```math
0<\sigma<\min(\alpha\rho/4,\omega/100).
```

Use primes in

```math
A N^{-\sigma}\le p\le A N^{-\sigma/2}. \tag{I5}
```

Their reciprocal sum tends to a strictly positive constant by Mertens' theorem.

Fix $`t\in E_0`$ and one $`M=M_U`$. Let $`C_p`$ count its ordered pairs equal modulo $`p`$. Then

```math
\sum_p C_p\ll_{\alpha,\rho,\sigma}|M|^2.
```

The diagonal costs at most $`A N^{-\sigma/2}|M|`$, and any nonzero difference has a bounded number of prime factors in (I5). Thus outside primes of reciprocal sum less than one quarter of the total, $`p C_p\ll |M|^2`$, with a fixed implied constant. Call a prime good when this holds in both roles. The good primes have reciprocal sum bounded below uniformly in $`t,N`$.

By Cauchy each $`M_U`$ then occupies at least $`c p`$ residues for a fixed $`c>0`$. By Cauchy–Davenport, for some fixed integer $`k`$ depending only on $`c`$, sums of $`k`$ members cover $`\mathbb Z/p`$. Indeed each further addition increases the size by at least $`c p-1`$ until all residues are reached.

For each good prime form the set $`\mathcal D(t,p)`$ of positive integers $`d`$ such that $`pd`$ is a signed sum, allowing repetitions, of at most $`3k`$ elements of one $`M_U`$. Either role may supply an element of the set, with all its summands from that role. The set is nonempty, since $`|M_U|>p`$ and we can subtract two different elements equal modulo $`p`$. By (I5),

```math
d\le L N^{2\sigma}. \tag{I6}
```

At every good prime at least one of the following must happen.
1. Some $`d\in\mathcal D(t,p)`$ satisfies $`d<L N^{-\epsilon}`$.
2. Some $`d,d'\in\mathcal D(t,p)`$ satisfy $`\max(d,d')/(d,d')\ge N^\epsilon`$.

To see this, if neither holds choose any $`d\in\mathcal D(t,p)`$ and put $`B=N^\epsilon`$. In each role choose $`f(u)`$ to be a sum of $`k`$ members of $`M_U`$ representing $`u\bmod p`$. Every defect in (I1) or (I2), for any $`m\in M_U`$, is a multiple of $`p`$. When nonzero its absolute value is $`pd'`$ with $`d'\in\mathcal D(t,p)`$. Since $`d/(d,d')\le B`$, (I1) and (I2) hold. Therefore (I3) holds for every multiplier in either role, using the same $`d`$. In particular the two specified multipliers have gcd at least $`d/B^{14}\ge L N^{-15\epsilon}`$. This contradicts the subpower hypothesis.

## 4. Small measure after projection

Let $`S`$ be the union of all $`s=pt\bmod1`$ with $`t\in E_0`$ and $`p`$ good at $`t`$. We claim

```math
|S|\lesssim K^{-1}N^{-\omega/2}. \tag{I7}
```

Consider the following random Fourier sum, with its law independent of $`t,p`$. Choose either role $`U`$ and a length $`1\le j\le3k`$ with equal probabilities over the finitely many choices. Choose independent uniform $`h_2,\ldots,h_j`$ in $`U-U`$, put $`h_1=0`$, and take

```math
F^*(z)=\frac1N\sum_{x\in U}e(xz)
\prod_{i=2}^j 1_U(x+h_i).
```

If $`d\in\mathcal D(t,p)`$, choose a representation $`pd=m_1+\cdots+m_j`$ with each $`|m_i|`$ in one $`M_U`$. Conditioning on this $`U,j`$, write $`x_i=x+h_i`$ in the product of $`j`$ sums. It gives

```math
\prod_{i=1}^j F_U(m_i t)
  =\left(\frac{|U-U|}N\right)^{j-1}
\mathbb E_h\left[
  e\left(t\sum_{i=2}^j m_i h_i\right)F^*(ds)\right].
```

The left side has magnitude $`\gtrsim1`$ and the prefactor is $`\lesssim1`$. Since $`|F^*|\le1`$, there is a uniform $`\xi=N^{-o(1)}`$ such that $`|F^*(ds)|\ge\xi`$ with probability at least $`\xi`$, including the random choice of $`U,j`$.

Take two independent copies. For each $`s\in S`$, with probability at least $`\xi^2`$ they witness the first alternative of §3 with a peak for the first sum, or the second alternative with a peak for each sum at its corresponding multiplier. The witnesses in the projection can be chosen arbitrarily, since only the probability of existence of peaks is needed.

For any fixed choices of the sums the measure in the first alternative is $`\lesssim L N^{-1-\epsilon}`$ by Parseval and a union bound. In the second alternative it is at most $`L N^{2\sigma-1-\delta}`$ by (I6) and the paired peaks theorem, since the multiplier limit $`L N^{2\sigma}`$ is between $`N^\epsilon`$ and $`N^{1-\epsilon}`$ and $`\xi\ge N^{-\delta}`$ for large $`N`$. Average over the sums to obtain (I7).

## 5. The opposite measure bound from hits

We adapt the [target argument for raw hits](../raw-center-tail/tail.md#4-a-large-target-set-at-saturation), retaining the fixed small loss in (I5). Write $`r\lesssim1/H`$ for the radius in §1, and take a common lower bound $`K_0\asymp_*K`$ for the residual hits there. For $`s`$ on the circle let $`X_*(s)`$ count all hits on $`V`$ at radius $`r_*=A N^{-\sigma/2}r`$. Let $`T_*(s)`$ be this count after removing one most populated center. Put

```math
S_*=\{s\in S:X_*(s)\ge K_0\}.
```

Every image of interest is in $`S_*`$, since multiplying a hit by $`p`$ preserves its label and multiplies its error by $`p`$.

At each $`t\in E_0`$ there are $`\ge K_0^2`$ ordered pairs of hits at distinct centers, since after the first hit at least $`K_0`$ hits lie outside its center. For each pair discard primes dividing either label. This removes a bounded number and thus leaves good primes of reciprocal sum bounded below. The sum of the primes left is $`\gg A^2 N^{-2\sigma}`$ by (I5).

For each retained prime write $`s=pt-j`$ in $`[0,1)`$ using $`0\le t<1`$ and $`j\in[0,p)`$. A hit $`(v,l)`$ maps to $`(v,pl-jv)`$ at $`s`$. The determinant of the two rows of labels and numerators is multiplied by $`p`$. It remains nonzero and has polynomial size. Hence an image pair fixes $`p`$ up to subpower choices by divisors, and for each $`p`$ fixes $`j`$ by coprimality. This recovers both $`t`$ and the original pair. Integrating with $`ds=p\,dt`$ on each branch and using at most $`2X_*T_*`$ distinct-center pairs at $`s`$ gives

```math
K N^{-2\sigma}
  \lesssim K_0^2 |E_0| A^2 N^{-2\sigma}
  \lesssim \int_{S_*} X_* T_*. \tag{I8}
```

The mean $`2|V|r_*`$ is $`\lesssim K N^{-\sigma/2}`$, hence $`o(K_0)`$. By [the raw variance and tail estimates](../raw-center-tail/tail.md#1-statement),

```math
\int_{S_*} X_*^2\lesssim K,\qquad
\int_{T_*\ge K N^{8\sigma}} T_*^2\lesssim K N^{-8\sigma}.
```

Use the estimates with a list bound $`\asymp_* N`$. The first follows by variance on $`X_*\ge K_0`$. For the second, sum the tail dyadically above $`K N^{8\sigma}`$, using that the squared mean times $`1+\log^+`$ of its reciprocal is $`\lesssim K^2`$. All thresholds are polynomially bounded and the losses with arbitrarily small fixed exponents give the indicated subpower bounds.

On the complementary range $`T_*<K N^{8\sigma}`$ its squared integral over $`S_*`$ is at most $`K^2N^{16\sigma}|S|\lesssim K N^{16\sigma-\omega/2}`$. By Cauchy's inequality the right side of (I8) is therefore $`\lesssim K N^{-4\sigma}`$. This is impossible and proves the interior lemma.
