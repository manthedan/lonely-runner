# Fourier sampling across a grid and a list outside its translates

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Take two normalized Fourier sums. The frequencies of the second lie on one grid, and no translate on this grid, with a small power enlargement, contains many frequencies of the first. We bound the first absolute moment of the second sum over many multipliers at angles where the first sum has a large value. After omitting an exceptional set of angles, the estimate gains a fixed power. The two sums may have different frequency scales.

## 1. Statement

Let $`H\to\infty`$, $`H^{3-o(1)}\le N\le H^C`$ for a fixed C. Let $`1\le a\le H^C`$ be an integer and $`1\le h\le H^C`$. Take $`O(N)`$ distinct integer labels W in $`[-Nh,Nh]`$. Use two Fourier sums

```math
F(s)=N^{-1}\sum_{v\in W} f(v)e(vs),\qquad
P(t)=N^{-1}\sum_{|n|\le N H^{o(1)}}p(n)e(nt),
```

where $`e(t)=\exp(2\pi i t)`$, and coefficients are bounded in absolute value by $`H^{o(1)}`$. Take a subpower bound in H uniformly on each family of inputs. The phases may be reversed. Suppose for some fixed $`0<\rho<.01`$ we have

```math
\sup_{x\in\mathbb Z}
|W\cap\{x+a j: j\in\mathbb Z,\ |j|\le N H^\rho\}|
  \le N H^{-\rho}. \tag{1}
```

In particular if $`W\subset b[-N H^{o(1)},N H^{o(1)}]`$ for a positive integer b with $`\max(a,b)/(a,b)\ge H^{3\rho}`$, then (1) holds by counting a congruence class either in the coordinate at a or in the coordinate at b.

Set $`\delta=\rho/50`$, $`\zeta=\delta/1000`$. Write

```math
\mathcal A=\{\theta\in\mathbb R/\mathbb Z:
|F(k\theta)|\ge H^{-\zeta}
\text{ for some integer }H^{1-\zeta}\le k\le H^{1+\zeta}\}.
```

Use circle measure of total mass one.

**Theorem.** There is a measurable $`\mathcal E`$ with $`|\mathcal E|\le H^{1-c}/N`$, $`c=\delta/30`$, such that

```math
\frac NH\int_{\mathcal A\setminus\mathcal E}
\sum_{1\le m\le H^{1+\zeta}} |P(m a\theta)|\,d\theta
  \le H^{-c}. \tag{2}
```

In particular the exceptional measure bound and the integral estimate involve fixed power savings with no relation needed between the scale h of the first list and the grid step a.

## 2. Bins and their exceptional sets

Put $`L=\max(a,h)`$. Partition the circle into $`\lceil NL\rceil`$ equal bins. Call a bin high if it contains a point with $`|F|\ge H^{-\zeta}`$. The number of high bins is at most $`L H^{3\zeta+o(1)}`$. Indeed the derivative is $`O(Nh)H^{o(1)}`$, so within each such bin a proportion at least $`H^{-\zeta-o(1)}`$ has $`|F|\ge H^{-\zeta}/2`$. Use $`\int|F|^2\le H^{o(1)}/N`$.

For any $`q\le H^{3\delta}`$, $`q`$ a positive integer, and any $`t_0\in\mathbb R/\mathbb Z`$ we have

```math
\int_{\|qa s-t_0\|\le 2H^{3\delta}/N}|F(s)|^2\,ds
  \le H^{3\delta-\rho+o(1)}/N.
```

Indeed majorize the indicator by a constant times the Fejér kernel of order $`\lfloor N/(10H^{3\delta})\rfloor`$ at $`qa s-t_0`$, divided by this order. Its Fourier coefficients have size $`O(H^{3\delta}/N)`$ and supported differences of labels are $`qa j`$ with $`|j|\le N/H^{3\delta}`$.
Apply (1). Consequently at most

```math
L H^{3\delta+3\zeta-\rho+o(1)} \tag{3}
```

high bins have their center s with $`\|qa s-t_0\|\le H^{3\delta}/N`$, since the containing bins lie in the displayed integral.

For P use $`\lceil N\rceil`$ equal bins of centers t and set

```math
M_t=\sup_{\|x-t\|\le 5 H^{2\zeta}/N}|P(x)|.
```

We have

```math
\sum_t M_t^2\le H^{2\zeta+o(1)}. \tag{4}
```

Indeed the sum of the suprema of $`|P|^2`$ on the original bins is at most

```math
\lceil N\rceil\int|P|^2+2\|P\|_2\|P'\|_2
  \le H^{o(1)}
```

by integrating the derivative on each bin and using the degree and Parseval. Each original bin occurs in only $`O(H^{2\zeta})`$ enlarged bins.

Discard from the high bins of F all those satisfying either condition below at their center s.

1. For some $`1\le q\le H^{2\delta}`$, $`\|qa s\|\le H^{3\delta}/N`$.
2. For some $`1\le r,n\le H^{2\delta}`$ and some t with $`M_t\ge H^{-5\delta}`$, $`\|n a s-r t\|\le H^{3\delta}/N`$.

By (3)–(4) the number discarded is at most $`L H^{17\delta+5\zeta-\rho+o(1)}`$. Define $`\mathcal E`$ as the union of the following preimages, for all k in §1.

* $`k\theta`$ belongs to a discarded high bin.
* $`k\theta`$ belongs to any high bin and $`(k,a)>H^{\delta/10}`$.

At most $`H^{1+\zeta-\delta/10+o(1)}`$ integers k meet this gcd condition, by summing over divisors of a. Each preimage preserves the measure of the union of bins. Thus

```math
|\mathcal E|\le N^{-1}H^{1+4\zeta-\delta/10+o(1)}
  \le H^{1-c}/N.
```

## 3. A collision estimate

Fix one undiscarded high bin with center s. Write $`X=H^{1+\zeta}`$, and take all

```math
H^{1-\zeta}\le k\le X,\quad (k,a)\le H^{\delta/10},
  \qquad 1\le m\le X,\qquad 0\le j<k
```

with integer variables. Write $`k=dr,m=dn`$ with $`(r,n)=1`$. Assign the sample

```math
\frac{n a(s+j)}r
```

to its P bin, of center t. When $`k\theta`$ lies in the original F bin on the branch j, $`|P(m a\theta)|\le M_t`$ since $`m a/(kNL)\le H^{2\zeta}/N`$. For a dyadic band $`D\le d<2D`$ put $`R=X/D`$, so $`n,r\le R`$. Write $`A_t`$ for the number of samples from this band in bin t, counting all choices of $`k,m,j`$.

Suppose $`R\ge H^{2\delta}`$. The number of nonzero integers K with

```math
|K|\le R^2,\qquad
\|K a s\|\le R^2/N \tag{5}
```

is $`O(R^2 H^{-\delta})`$. If at least $`R^2 H^{-\delta}`$ positive integers satisfy (5), use [the filling lemma](../paired-peaks/README.md#5-comparable-steps-and-near-rational-centers) on them.
This gives $`1\le q\ll H^\delta`$ with $`\|u q a s\|\ll H^\delta R^2/N=o(1)`$ for every $`1\le u\le R^2`$. Consecutive nearest integers give $`\|q a s\|\ll H^\delta/N`$, contrary to the first discarded condition.

A collision in a bin between two samples gives $`K=nr'-n'r`$ satisfying (5) or equal to zero. The integer

```math
a(n j r'-n' j' r)
```

is fixed modulo $`rr'`$ by $`K,s,r,r'`$: it is congruent to the nearest integer to $`-K a s`$, since $`rr'/N=o(1)`$. At fixed $`n,r,n',r'`$ the number of possible pairs $`j\bmod r,j'\bmod r'`$ is at most

```math
(r,r')(a,r)(a,r')\le (r,r') H^{\delta/5}.
```

Indeed the two summands separately have these latter gcds as kernel sizes on their residue variables by coprimality. The two images in the cyclic group modulo $`rr'`$ lie in subgroups of sizes r and $`r'`$, whose intersection has size $`(r,r')`$. Choosing d and $`d'`$ and lifting j and $`j'`$ costs $`O(D^4)`$ more.

For each nonzero K the sum of $`(r,r')`$ over compatible $`n,r,n',r'`$ is $`\ll R^2 H^{o(1)}`$. Write $`g=(r,r')`$, $`r=g u`$, $`r'=g u'`$, so $`g\mid K`$ and $`(u,u')=1`$. For each choice of $`u,u'`$ the equation $`nu'-n'u=K/g`$ has at most $`1+R/\max(u,u')`$ solutions in $`n,n'\le R`$. Sum over all $`u,u'\le R/g`$, then multiply by g, getting $`O(R^2)`$ for each g. The divisor count suffices.

At $`K=0`$ coprimality forces $`r=r'`$, $`n=n'`$, giving a sum at most $`R^3`$. We conclude

```math
\sum_t A_t^2\le D^4 H^{\delta/5+o(1)}(R^3+R^4 H^{-\delta})
  \le H^{4+4\zeta-4\delta/5+o(1)}. \tag{6}
```

By (4), (6) and Cauchy,

```math
\sum_t A_t M_t\le H^{2+3\zeta-2\delta/5+o(1)}.
```

If instead $`R<H^{2\delta}`$, each occupied t must have $`M_t<H^{-5\delta}`$ by the second discarded condition. Indeed $`\|n a s-r t\|\le r/N`$. For each k there are at most $`H^{4\delta}`$ possible m, by counting the reduced ratios, and at most X choices for j. This gives $`\sum_t A_t M_t\le H^{2+2\zeta-\delta}`$ for that band. Thus the preceding weaker bound works uniformly, also after summing over dyadic D by absorbing subpower losses.

## 4. Integration

The preimage in any one branch has measure at most $`H^{-1+\zeta}/(NL)`$. Every angle of $`\mathcal A\setminus\mathcal E`$ occurs in the preceding calculation, since at any witnessing k it has $`(k,a)\le H^{\delta/10}`$ and $`k\theta`$ in an undiscarded high bin. Thus the left side of (2) is at most

```math
\frac NH L H^{3\zeta+o(1)}
  \frac{H^{-1+\zeta}}{NL}H^{2+3\zeta-2\delta/5+o(1)}
  =H^{7\zeta-2\delta/5+o(1)}\le H^{-c}.
```

This completes the proof.

## 5. A second grid returning to zero

Let $`1\le b\le H^{1+o(1)}`$ be an integer with $`\max(a,b)/(a,b)\ge H^{3\rho}`$. In (2) one may take $`\mathcal A`$ to be the set where, for some $`H^{1-\zeta}\le k\le H^{1+\zeta}`$,

```math
\|k b\theta\|\le H^{\zeta/2}/N.
```

Indeed take W to consist of $`b n`$ with $`1\le n\le N/(20 H^{\zeta/2})`$, with $`h=b`$ and all coefficients one. Condition (1) holds and $`|F(k\theta)|\gg H^{-\zeta/2}`$ at every such return.

Both (2) and this variant permit taking unions over up to $`H^{c/2}`$ different high tests with a common set of target multipliers, retaining power savings e.g. $`c/3`$. In particular the tests may involve arbitrary divisor restrictions or phase twists with subpower coefficients, provided their support still obeys (1).

## 6. Finite checks

Run the [checker](check.py) with assertions enabled on Python 3.10 or later.

```sh
python3 -IB check.py
```

It checks the residue multiplicity bound in 285,068 cases and the determinant bounds on 1,497,100 ordered pairs. In 122,030 frequency collisions it checks the required approximation and the nearest-integer congruence. These are finite checks of the identities and inequalities used in the proof.
