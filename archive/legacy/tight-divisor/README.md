# How much of a common divisor must be kept?

**AI-assisted preprint for independent review, 17 December 2026.** [Repository index](../../../README.md)

Suppose almost every time is covered by the bad intervals of the Lonely Runner problem, and many speeds share a divisor $`g`$. We can keep almost coverage and divide the speeds we keep by nearly all of $`g`$. The permitted loss can now tend to infinity **arbitrarily slowly**, independently of the speeds. This also bounds the ratio of two canonical divisors by an absolute constant.

Let $`V=V_N`$ consist of at most $`N`$ distinct positive integers. Write

```math
p_N(V)=\Pr_{t\in\mathbb R/\mathbb Z}
(\|vt\|>1/N\text{ for all }v\in V).
```

Here time is uniform, $`\|x\|`$ denotes distance to the nearest integer, and an almost cover has $`p_N(V)\to0`$ as $`N\to\infty`$. We use the original $`N`$ on sublists, with no upper bound on individual speeds. Put $`g:L=g/\gcd(g,L)`$. A sequence $`L_N`$ of positive integers is admissible if each fixed positive integer divides $`L_N`$ eventually.

## 1. Any divergent bound on the loss

**Theorem 1.** Fix $`0<\epsilon<1/2`$. Let $`V`$ almost cover. Let $`Q`$ be the least common multiple of any family of positive integers $`g`$ each having at most $`(1/2-\epsilon)N`$ nonmultiples in $`V`$. Let at most $`(1/2-\epsilon)N`$ speeds exceed $`B`$. For every $`R_N\to\infty`$ and every admissible $`L_N`$,

```math
\boxed{\displaystyle
  p_N(\{v\in V:v\le R_N B,\ (Q:L_N)\mid v\})\longrightarrow0.}
```

For any prescribed $`W_N\to\infty`$, take $`L_N=k_N!`$ with $`k_N`$ maximal subject to $`k_N!\le\sqrt{W_N}`$ for large $`N`$, and take $`R_N=\sqrt{W_N}`$. The list given by the theorem then has

```math
\frac{\max v}{\gcd\{v\}}\le W_N B/Q.
```

For example, if a set $`g\{1,\ldots,\lfloor AN\rfloor\}`$ contains all but $`(1/2-\epsilon)N`$ of the speeds, we get almost coverage at normalized height at most $`W_N AN`$ for **every** such $`W_N`$, by taking $`Q=g`$. The general theorem also permits the exceptions for the size and divisibility conditions to be different.

For just one divisor and no size cutoff the statement has a uniform finite form. For each $`\delta>0`$ there are a fixed integer $`L`$ and $`\eta>0`$ depending only on $`\epsilon,\delta`$ such that for all sufficiently large $`N`$, if $`p_N(V)<\eta`$ then the multiples of $`g:L`$ miss less than $`\delta`$ in measure. Here the same bound on the number of nonmultiples of $`g`$ is required.

## 2. A bounded ratio

**Theorem 2.** Put $`m=\lfloor .51N\rfloor+1`$. Let $`g_*`$ be the largest positive integer dividing at least $`m`$ speeds and $`Q_*`$ the least common multiple of **all** integers dividing at least $`m`$ speeds. There are absolute constants $`C,\eta>0`$ such that for all sufficiently large $`N`$ and $`p_N(V)\le\eta`$ these divisors exist and

```math
\boxed{\displaystyle Q_*/g_*\le C.}
```

This follows from [a more general bound](strength.md#3-bounded-ratios-at-fixed-quantiles) which also compares speed quantiles. With $`\epsilon=.01`$, every divisor counted in $`Q_*`$ qualifies for that bound. The previous [simultaneous theorem](../fixed-height/simultaneous.md) gave a subpower factor in $`N`$.

The constants are ineffective. This does not show that a single fixed $`L`$ retains almost coverage along every sequence, nor does it prove the Lonely Runner conjecture.

## 3. Proofs

* [The single divisor proof](proof.md) proves the uniform finite form. A hit outside the multiples becomes a congruence on the index of a lift. At a small number of centers we impose avoidance of all such congruences. The difficulty is that other denominators may share so many prime factors with the avoided tests that even an upper bound on their conditional probability is hard to obtain.
* Our main change is in [the choice of coordinates](proof.md#4-choosing-coordinates-for-the-other-speeds). Expose the full prime powers below a threshold chosen separately for each group of remaining denominators. The sum of the reciprocals of the prime factors still hidden is now small enough for conditioning. At the same time it has a lower bound that makes many hits at a single center collectively unlikely. We use [Koukoulopoulos, Maynard and Yang, Theorem 2](https://arxiv.org/pdf/2404.14628#page=3) in the [weighted form](../fixed-height/scales.md).

* [Quantitative transfer and simultaneous divisors](strength.md) proves both theorems. For a single divisor and cutoff, if $`s`$ is the uncovered measure after restriction and $`\beta`$ is twice the number of speeds failing at least one original condition divided by $`N`$, then $`p_N(V)\ge s\min(1-\beta,e^{-\beta/s})-o(1)`$, using zero at $`s=0`$.

## 4. Finite checks

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_fibers.py
python3 -IB check_order.py
```

The [fiber check](check_fibers.py) compares the direct hit tests with their projections, checks the change of coordinates and tests conditional probabilities with full prime powers exposed. The [order check](check_order.py) enumerates the first failures in small prime orders and the effect on all prefixes, including primes whose conditions never expire. These tests illustrate the finite identities. They do not verify the asymptotic arguments.
