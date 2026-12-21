# Exchanging a prediction at a pair

[Main results and proof index](README.md)

## 1. Transfer theorem

Use three lists of at most $`N`$ distinct positive integer labels each, without a height bound. Take weighted records

```math
A x+B y+C z=0,\quad ABC\ne0,\qquad |A|,|B|,|C|\le H
```

at integral coefficients, with $`H\ge1`$. Use nonnegative weights $`w`$ and merge identical records. Assume each weight is $`\lesssim 1/H`$ and, uniformly on the support,

```math
\frac{\max(x,y)}{\gcd(x,y)}\gtrsim NH. \tag{7}
```

**Theorem 3.** For each $`y,z`$ prescribe a list of signed integer values of $`C`$, with total number of entries $`V`$ over all these pairs. For each $`R\ge1`$ one can prescribe lists of values of $`A`$ at $`x,y`$ with total size at most $`3 R V`$, such that

```math
\sum_{\substack{C\text{ on its list}\\A\text{ off its list}}} w
  \lesssim N^2/R. \tag{8}
```

If (7) also holds at $`y,z`$, the reverse transfer holds as well.

To prove this, assign every pair $`x,A`$ at a fixed $`y`$ to the class

```math
\left(A x\bmod y,\ \left\lfloor A x/(yH)\right\rfloor\right).
```

We only use pairs occurring at $`y`$ on the support. Each pair $`z,C`$ at $`y`$ has at most three classes to which it can be joined. Its residue must be $`-C z\bmod y`$, and the quotient $`A x/(yH)`$ must be within one of $`-C z/(yH)`$.

Index the classes including $`y`$ in the index. At class $`i`$ let $`k_i`$ count the pairs $`x,A`$, and let $`l_i`$ count the listed pairs $`z,C`$ which can join that class. Thus $`\sum l_i\le3V`$. We claim

```math
\sum_i k_i^2\lesssim N^2 H. \tag{9}
```

Indeed pairs with equal products $`A x=A' x'`$ cost at most $`\lesssim N^2 H`$ in total. For each $`x,x'`$ the number of choices is at most

```math
2H\gcd(x,x')/\max(x,x').
```

Sum by the [gcd kernel bound](../raw-center-tail/tail.md#2-the-variance-and-an-arithmetic-bound) and take all $`y`$.

All other pairs give records

```math
A x-A' x'-b y=0,\qquad 0<|b|\le H,
```

with no multiplicity since the labels and coefficients recover the pairs and their class. The largest label divided by the triple gcd is at least the left side of (7). Apply [Theorem 1, (2)](README.md#1-a-raw-count) to $`x,x',y`$. This proves (9).

At classes with $`k_i\le R l_i`$ include all $`k_i`$ pairs in the new lists. For the other classes, once $`x,A,y,z,C`$ are given the coefficient $`B`$ is determined, so the discarded weight is at most

```math
\lesssim \frac1H\sum_{k_i>R l_i} k_i l_i
  \le\frac1{R H}\sum_i k_i^2\lesssim N^2/R.
```

This proves (8).

## 2. Marginal weights

Write $`m_A(x,y)`$ for the sum of weights at a fixed $`x,y,A`$, and $`n_C(y,z)`$ for the sum at a fixed $`y,z,C`$. Put $`W=\sum w`$. Under (7) we have, on summing over records of positive weight,

```math
\sum w \sqrt{\frac{n_C(y,z)}{m_A(x,y)}}
  \lesssim N\sqrt W. \tag{10}
```

Indeed for records at class $`i`$ one has $`\sum w/m_A(x,y)\le k_i`$ and

```math
\sum w n_C(y,z)\lesssim \frac{k_i}H L_i,
```

where $`L_i`$ is the sum of $`n_C(y,z)`$ over all allowed pairs $`z,C`$ at this class. The last estimate uses the weight cap and uniqueness of $`B`$. We have $`\sum L_i\le 3W`$. By Cauchy within classes and then across classes, the left side of (10) is at most

```math
\lesssim\sum_i k_i\sqrt{L_i/H}\lesssim N\sqrt{W}
```

by (9). In particular, if both pair heights obey (7) and $`W\asymp_*N^2`$, the two marginals agree up to subpowers outside a set of weight $`o(W)`$, by applying (10) in both directions and using Markov with a suitably slowly growing subpower threshold.

## 3. Applying the two incident lists estimate

Use the [three-list assumptions in Incident Lists §2](../incident-lists/README.md#2-consequences-for-weighted-triples), with $`1/2<\alpha\le1`$, $`\mu>1+\alpha`$. In particular the speeds have polynomial bounds, $`|A|,|B|,|C|\asymp_*N^\alpha`$ and all three pair heights are $`\asymp_*N^\mu`$. Each pair has weight $`\lesssim1`$, with the opposite divisor bounds there. Put

```math
\rho=\min(2\alpha-1,\mu-1-\alpha).
```

Suppose on a restriction of weight $`\gtrsim N^2`$ the value of $`C`$ belongs to lists at $`y,z`$ of total size $`\lesssim N^{2+\sigma}`$ for some $`\sigma<\rho/2`$. Then lists of total size $`\lesssim N^{2+\alpha-\epsilon}`$ at $`x,z`$, for fixed $`\epsilon>0`$, capture only power-small weight on this restriction, whether they predict $`C`$ or $`A`$. That is, the weight is at most $`N^{2-\delta}`$ eventually for some $`\delta>0`$ along the sequence. The same holds for $`B`$ at either $`x,y`$ or $`y,z`$.

Indeed use Theorem 3 with $`H`$ the maximum coefficient magnitude on the support, which is $`\asymp_*N^\alpha`$ and gives the weight cap by the opposite divisor bound. Take $`R=N^\eta`$ with $`\eta`$ small enough that $`\sigma+\eta<\rho/2`$. This gives lists for $`A`$ at $`x,y`$, still with exponent below $`2+\rho/2`$, up to a power-small exception. Use [Incident Lists (3)](../incident-lists/README.md#1-a-bound-using-two-lists) as in its Corollary 2 on the respective coefficients $`C`$ and $`A`$ with the shorter list at $`y,z`$ and $`x,y`$ respectively. That estimate uses total list sizes. Its gcd pruning retains a large restriction whenever there is one, so this excludes weight $`\gtrsim N^2`$ on any subsequence for either larger list. Finally a prediction of $`B`$ at $`x,y`$ or $`y,z`$ transfers to $`C`$ or $`A`$, respectively, at $`x,z`$, with $`R=N^{\epsilon/2}`$, giving the last assertion.
