# Affine pieces of a measurable function

[Statements](README.md) · [Comparing charts](comparison.md)

## 1. Independent inputs

Fix a place of $`\mathbb Q`$, write $`k`$ for the local field and use additive Haar measure. Suppose a measurable $`f:k\to k`$ satisfies

```math
f((1-r)x+r y)=(1-s)f(x)+s f(y) \tag{3}
```

on a set of positive measure in $`k^2`$, where $`r,s\in k\setminus\{0,1\}`$ are constants.

We claim that $`f(x)=c x+d`$ on a set of positive measure, allowing $`c=0`$. Changing the function on a null set does not affect the hypothesis, since all three inputs have null preimages of any Haar null set, locally in product measure.

Choose bounded intervals or compact open balls $`B,C`$ such that (3) holds on more than $`99/100`$ of $`B\times C`$, by differentiation or approximation in measure by finite unions of rectangles. Use independent uniform $`x,y`$ on those sets. For $`h`$ near zero put $`h'=-(1-r)h/r`$. On a sufficiently small open interval or ball $`V`$ about zero, the probability that $`(x+h,y+h')`$ exits the rectangle is below $`1/100`$. The two equations at these inputs and the original inputs hold simultaneously with probability at least $`97/100`$. With $`\Delta_h f(x)=f(x+h)-f(x)`$ they give

```math
(1-s)\Delta_h f(x)=-s\Delta_{h'} f(y).
```

By independence, for each $`h\in V`$ there is a unique $`\lambda(h)`$ with

```math
\Pr(\Delta_h f(x)=\lambda(h))\ge 97/100.
```

Indeed integrate first over $`x`$ or bound by the largest mass of any one value.

If $`h,j,h+j\in V`$, the corresponding three identities for the increments at $`x,x+h,x`$ hold simultaneously on a set of positive probability. For the middle one starting at $`x+h`$ lose at most another $`1/100`$ for leaving $`B`$. Thus $`\lambda(h+j)=\lambda(h)+\lambda(j)`$. Also $`\lambda(h)\to0`$ as $`h\to0`$ by continuity of translation in local convergence in measure. This continuity for measurable functions follows by approximation on compact sets by continuous functions.

It follows that $`\lambda(h)=c h`$ on a neighborhood of zero. On the line use continuity and rational multiples of one small positive number, subdividing it first. On $`\mathbb Q_p`$ use the dense integer multiples of a generator $`p^j`$ of a compact open subgroup $`p^j\mathbb Z_p\subset V`$, in the sense of topological generation. Integrating the increment assertions over small $`h`$ now gives positive product measure of pairs $`(x,x+h)`$ with equal values of $`f(t)-ct`$. Such a value is attained on a set of positive measure by Fubini, proving the claim.

## 2. Random functions with the chart symmetries

Suppose $`f`$ is now random with law unchanged by reanchoring and positive rational dilation,

```math
f(\cdot+a)-f(a), \qquad q f(\cdot/q),
```

using Haar almost every $`a`$ for the first rule. We show that almost surely, if $`f`$ has an affine piece of positive measure then $`f(t)=ct`$ almost everywhere for a scalar $`c`$.

All functions are taken in the space of maps modulo null sets with local convergence in measure, using a bounded compatible translation-invariant metric on the range. Jointly measurable representatives are available by taking approximate values from a countable differentiating sequence, using nested compact open cosets at a finite place. The set of globally linear maps $`t\mapsto ct`$ is closed. Indeed convergence in local measure admits a subsequence converging pointwise almost everywhere, so testing at one nonzero point gives convergence of the coefficients along that subsequence.

Condition on the complement of this closed set if it has positive probability. Its law still has both invariances. Indeed linearity is preserved by dilation in either direction, and a linear map remains linear on reanchoring for almost every anchor. Equality of probabilities before and after reanchoring gives preservation of the indicator almost surely for almost every anchor.

Choose an independent anchor $`a`$ with a probability distribution equivalent to Haar measure. Put $`q_n=n!`$ on the line or $`q_n=1/n!`$ at a finite place. The functions

```math
f_n(t)=q_n(f(a+t/q_n)-f(a))
```

have the same conditional law as $`f`$. Let $`d_n`$ be their distances to the closed set of linear maps in a compatible metric. Each $`d_n`$ has the same distribution supported on positive values, so

```math
\Pr(d_n\to0)\le\Pr(\liminf\nolimits_{n}\{d_n<\epsilon\})
  \le\Pr(d_1<\epsilon)
```

for every $`\epsilon>0`$. Thus this convergence has probability zero.

By Fubini, for almost every sample there is no such convergence for almost every anchor. For that sample take any set on which $`f(t)=ct+d`$ exactly. At almost every point $`a`$ of the set, the proportion of this set in $`a+B/q_n`$ tends to one for every ball $`B`$ in a fixed centered compact exhaustion. This is ordinary differentiation on the line and martingale differentiation through the shrinking cosets at a finite place. Thus $`f_n`$ tends to $`t\mapsto ct`$ in local measure for almost every such $`a`$, forcing the set to be null. This proof avoids any measurability requirement on the choice of piece.
