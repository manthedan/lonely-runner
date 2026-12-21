# A large value from one prime

## 1. Statement

Use [the assignment hypotheses](assignment.md#1-data) on both sets and let $`P=H^{\gamma+o(1)}`$ for sufficiently small fixed $`\gamma>0`$. Keep $`D_{i,p}(t)`$ as defined there, with $`i`$ indexing the set. Write

```math
B_{i,p}(t)=\frac1N\sum_{\substack{v\in V_i\\ p\nmid v}}c_v
\sum_{m:\ p\nmid m}\psi_i(m/M)e(m v t).
```

**Theorem 3.** There is $`\delta>0`$ such that

```math
\sum_{P\le p\le2P}
\big|\{t:\ |D_{1,p}(t)|,\ |B_{2,p}(t)|\ge H^{-\delta}\}\big|
  \ll H^{-\delta} M/N. \tag{1}
```

All sums over $`p`$ use primes. This result needs no third position. Compare [Prime lifts, Theorem 3](../projective-lifts/simultaneous.md#1-statement), which has three positions and allows concentration on translated progressions.

## 2. Shorter sums

Set $`M'=M/P`$ and

```math
D(\alpha,s)=\sum_{n\in\mathbb Z}\psi_1(\alpha n/M')F_1(ns),
  \qquad D_{1,p}(t)=D(p/P,pt),\qquad 1\le\alpha\le2.
```

Then

```math
\int \sup_{1\le\alpha\le2}
(|D(\alpha,s)|^2+|\partial_\alpha D(\alpha,s)|^2)\,ds
  \lesssim M'/N. \tag{2}
```

Indeed Sobolev on $`[1,2]`$ reduces this to the integrated squares of derivatives up to order two. Parseval gives each estimate since the derivative coefficients have size $`\lesssim1/N`$ per pair of indices, and the nonzero frequency $`nv`$ has subpower multiplicity by the divisor bound. Also, for a partition into cells of length comparable to $`1/(Y M')`$, we have

```math
\sum_{\mathcal C}
  \sup_{s\in\mathcal C,\ 1\le\alpha\le2}|D(\alpha,s)|^2
  \lesssim h(M')^2. \tag{3}
```

Use Sobolev in the cell rescaled to unit length as well, since $`(Y M')^{-1}\partial_s`$ costs bounded factors.

## 3. A common rational approximation

Suppose (1) fails for every $`\delta>0`$. By diagonalization we have a sequence with lower bounds $`\gtrsim1`$ on both sums over a total measure $`\gtrsim M/N`$ counted with primes. Change variables

```math
t=(s+j)/p,\qquad 0\le s<1,\quad 0\le j<p.
```

Each lift has measure $`ds/p`$. Thus the number of retained lifts $`(p,j)`$ at $`s`$, divided by $`P^2`$ and integrated over $`s`$, is $`\gtrsim M'/N`$. The normalized count is bounded. By (2) its support has measure $`\lesssim M'/N`$.

For $`B_{2,p}`$ use [Prime lifts, Theorem 2](../projective-lifts/lifts.md#1-setup) with $`\tau=2\gamma/3`$, dividing its coefficients by an upper bound of subpower size if necessary. The scale conditions hold for $`\gamma`$ sufficiently small after $`\epsilon`$. Its exceptional set has measure smaller than $`M'/N`$ by a fixed power, so may be discarded. On a set of remaining $`s`$ of measure $`\gtrsim M'/N`$ the normalized retained count is $`\gtrsim1`$.

By [the rational alternative there](../projective-lifts/lifts.md#4-a-rational-alternative-for-the-original-sums), every such $`s`$ has a reduced approximation $`a/q`$ satisfying

```math
\|s-a/q\|\lesssim1/(Y M'),\qquad
\mu_{2,q}\gtrsim1/M',\qquad q\lesssim h M'.
```

Indeed in that proof the lower bound for the capped lift average is now $`\gtrsim1`$, dominating both the off-line estimate and the $`O(1/P)`$ exceptional lifts. The final displayed decay bound there applies for every fixed exponent with left side $`\gtrsim1`$. This gives the stated subpower losses. In particular $`C_{2,q}\gtrsim1`$ at length $`M'`$. Assign an approximation per point, keeping a common dyadic band $`q\asymp Q`$ at a subpower cost. There are at most $`\lesssim M'`$ possible $`q`$ by $`\sum_q\mu_{2,q}\lesssim1`$, thus at most $`\lesssim h(M')^2/Q`$.

At every retained point $`|D(\alpha,s)|\gtrsim1`$ for some $`\alpha`$. By (2) we may keep this lower bound for one fixed $`\alpha`$, retaining a measure $`\gtrsim M'/N`$. Indeed discard the set where the derivative supremum exceeds a sufficiently large subpower, use a mesh with a subpower number of points in $`\alpha`$ and keep one choice. This gives an ordinary sum at length $`M'`$ with fixed smooth test $`\psi_1(\alpha\,\cdot)`$. Since $`M'\ge H^{\epsilon/2}`$, [Theorem 2](assignment.md#1-data) at this length with $`\epsilon/2`$ in place of $`\epsilon`$ and bounded offsets up to subpowers contradicts the two large tests. This proves (1).
