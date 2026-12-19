# Avoidance on the prime coordinates of a lift

[Main results and proof index](README.md)

Use the [notation of the theorem](README.md). In particular $`S`$ consists of the multiples of $`Q`$ and $`R`$ of the other labels. The ordinary hit by $`v`$ is $`E_v=\{\|vt\|\le1/N\}`$, regardless of any retention mask. Let $`F`$ be the set missed by the retained intervals of $`S`$.

## 1. Coordinates influencing two kinds of hit

Condition on $`x=Qt\bmod1`$. Write

```math
t=(x+j)/Q,\qquad j\ \text{uniform modulo }Q.
```

The coordinates $`j_p=j\bmod p^{m_p}`$ for $`p^{m_p}\Vert Q`$ are independent. For $`w\in R`$ the ordinary hit depends only on those $`j_p`$ with $`p\mid q_w`$, where $`q_w=Q/\gcd(Q,w)`$.

For $`v\in S`$ the ordinary hit is already decided by $`x`$. If it occurs, take its numerator on the real lift,

```math
n_v(j)=n_v(0)+(v/Q) j.
```

Its gcd with $`v`$ is independent of how $`j\bmod Q`$ is lifted. For each $`p\mid Q`$ mark the following subset of the $`j_p`$ coordinate. A value is marked if, for some ordinary hit of $`v\in S`$,

```math
p^{1+\nu_p(v/Q)}\mid n_v(j). \tag{4}
```

This is well defined at $`x`$ using just that coordinate. For each fixed $`v`$ either $`\nu_p(n_v(0))<\nu_p(v/Q)`$ and that valuation never changes, or every unmarked value gives valuation exactly $`\nu_p(v/Q)`$ and any marked value gives at least that valuation. We only consider these valuations up to $`\nu_p(v)`$. At primes outside $`Q`$ there is no change to the gcd.

Consequently changing an unmarked value to a marked value at one prime can only increase each relevant gcd under divisibility. By monotonicity of the retention masks this change can only increase $`1_F`$. Moreover the choice between two unmarked values makes no difference to $`F`$.

For $`w\in R`$ call an ordinary hit clean if $`j_p`$ is unmarked for every $`p\mid q_w`$. Let $`D`$ denote absence of ordinary hits on $`R`$, and $`D'`$ absence of clean hits there. Then $`1_{D'}`$ also can only increase when one value changes from unmarked to marked, and does not depend on the choice between marked values of that coordinate.

## 2. Positive association with clean avoidance

We claim

```math
\Pr(F\cap D'\mid x)\ge\Pr(F\mid x)\Pr(D'\mid x). \tag{5}
```

At a prime $`p`$, choose independent uniform representatives in the marked and unmarked classes, and independently choose a Bernoulli variable of parameter the marked proportion. For a class of size zero omit that representative and always use the other. Generate the digit by using the representative of the indicated class. Use independent random choices at distinct primes.

Fix all representatives. Then $`F`$ and $`D'`$ are increasing in the independent Bernoulli variables. Their conditional covariance is nonnegative, by the two-point covariance identity and induction on the number of variables. Indeed, condition on one variable and note that both conditional means are increasing. After integrating the Bernoulli variables, the two means are independent functions of the representatives. The first uses only the marked representatives, the second only the unmarked ones. This proves (5), including constant indicators.

Set $`f(x)=\Pr(F\mid x)`$ and $`s=\int f`$. As $`D\subset D'`$ and $`F\cap D`$ implies full retained avoidance,

```math
d(V)\ge\mathbb E[f(x)1_D]-\Pr(D'\setminus D). \tag{6}
```

Apply [the finite digit estimate, Theorem 2](../digit-avoidance/README.md#2-weighted-intervals-and-finite-torus-quotients) with the order-$`Q`$ subgroup, intervals $`[-1,1]`$ on $`R`$, and test $`f`$. Its conditional probabilities $`P_w=\Pr(E_w\mid x)`$ have integral $`2/N`$, the coefficients $`c_w`$ are at most $`2\log 2`$, and the error in that theorem is at most $`8(\log 2)b\delta`$. For $`s>0`$, Jensen with weight $`f/s`$ gives

```math
\mathbb E[f(x)1_D]\ge
  s\exp\!\left(-s^{-1}\sum_{w\in R}c_w\mathbb E[f(x)P_w]\right)
  -8(\log 2)b\delta
  \ge s\,2^{-4b/s}-8(\log 2)b\delta.
```

The bound is trivial at $`s=0`$.

## 3. Unclean hits

A hit of $`w\in R`$ using a marked value at $`p\mid q_w`$ is simultaneous with an ordinary hit by some $`v\in S`$ satisfying (4). At equal centers the probability of the union of all such overlaps is at most $`C(S,R)`$, by the definition of that sum of lengths. Consider distinct centers instead. For $`g=\gcd(v,w)`$, $`a=v/g`$ and $`c=w/g`$ we have

```math
k=a n_w-c n_v\ne0,\qquad p\mid k
```

because $`p\mid a`$ and $`p\mid n_v`$.

The probability of this simultaneous hit at some nonzero $`k\in p\mathbb Z`$ is at most $`4/(pN^2)`$. To check it, write $`J(y)`$ for the length of overlap of two intervals on the real line of radii $`1/(Nv),1/(Nw)`$ at separation $`|y|`$. At each $`k`$ there are $`g`$ numerator classes modulo adding $`(v,w)`$ to $`(n_v,n_w)`$, and the center separation is $`|gk|/(vw)`$. Integrating over one period and unfolding yields the bound

```math
g\sum_{j\ne0}J\!\left(\frac{gpj}{vw}\right)
  \le \frac{vw}{p}\int_{\mathbb R}J(y)\,dy=\frac4{pN^2}.
```

The inequality follows by monotonicity on each half-line going away from zero. The same argument with factor one gives the general estimate $`4/N^2`$ for simultaneous hits at distinct centers.

For each $`w`$ sum over at most $`N`$ partners $`v`$, and over $`p\mid q_w`$, or just bound the probability by $`\Pr(E_w)=2/N`$. Summing these bounds over $`w`$ gives at most $`4\tau`$. Thus

```math
\Pr(D'\setminus D)\le C(S,R)+4\tau.
```

Together with (6) this proves (1) with $`\tau`$ in place of $`\tau_1`$. See [the stronger comparison](perspective.md) for the single-prime charge.
