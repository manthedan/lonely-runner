# Sharp stability near a dilated interval of speeds

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Write $`\ell(x)=\log^*x`$ for the number of iterations of the natural logarithm needed to reach a value at most $`1`$. For a set $`V`$ of at most $`n`$ distinct positive integers and an integer $`g\ge1`$ put

```math
P_g(n)=\{g,2g,\ldots,(n-1)g\},\quad
r=|P_g(n)\setminus V|,\qquad
p_n(V)=\Pr_{t\in\mathbb R/\mathbb Z}
(\|vt\|>1/n\text{ for every }v\in V).
```

Time is uniform and the norm is distance to the nearest integer. The number $`r`$ counts holes in the template. There are at most $`r+1`$ insertions.

## 1. Theorem

There are absolute constants $`\alpha>0`$ and $`C<\infty`$ such that for every $`n\ge2`$, every $`g`$ and every $`V`$ as above,

```math
\boxed{\qquad r\le\alpha n\quad\Longrightarrow\quad
  r\le\ell(n)+C+C n\sqrt{p_n(V)}.\qquad} \tag{1}
```

There is no height restriction on the speeds or on the step. Thus near a full template an almost cover has only $`o(n)`$ holes, and an exact cover by the closed forbidden arcs has at most $`\ell(n)+O(1)`$ holes. In the latter assertion the coefficient of $`\ell(n)`$ is best possible. The power $`1/2`$ in (1) is also best possible. Both examples below use $`n-1`$ speeds.

The [replacement theorem](../bounded-height/replacement.md) classifies the possible matching of the insertions when $`|V|=n-1`$ and $`p_n(V)=0`$. We use its inverse residues and its distinction between zero and nonzero obstructions. Two additional points allow us to count almost all holes quantitatively. First, matched insertions near the end of the template can obstruct only tests attached to holes farther from that end. Second, a large gap in the coprime residues forces divisibility by most primes in two out of three prescribed intervals. This can happen at most once on each of a sequence of scales, with the number of scales bounded by $`\ell(n)+O(1)`$.

The proof uses [inverse residues](inverse.md), [the exceptional scales](scales.md) and [a final sieve](sieve.md). The assumption that the template is already nearly full is essential to this argument. The [grid alternative](../grid-remainder/README.md) by itself supplies a weaker form of concentration. For exact covers with $`n-1`$ speeds we also give [a sharp spacing law](spacing.md) for the holes and the least possible order for a single replacement.

## 2. Sharpness

Normalize $`g=1`$. Start with $`1,\ldots,n-1`$ and replace some $`q=n-d>3n/4`$ by $`2q`$. If $`t`$ misses the new list, a removed speed $`q`$ must hit by the pigeonhole principle applied to $`0,t,\ldots,(n-1)t`$ modulo one. Thus

```math
t=\frac pq+\frac{\sigma x}{qn},\qquad
\sigma\in\{-1,1\},\quad 1/2<x\le1,\quad (p,q)=1.
```

Indeed $`2q`$ forces the lower bound on $`x`$, and any smaller reduced denominator would be at most $`q/2`$ and still in the list. Let $`1\le F<q`$ satisfy $`Fp\equiv-\sigma\bmod q`$. If $`F`$ remains, the miss implies $`xF<d`$ by testing $`F`$ at $`t`$. In particular $`F<2d`$.

For the square root in (1), replace the last $`r<n/4`$ speeds by their doubles. For each removed $`q`$ and each sign there are at most $`2d+r`$ possible values of $`F`$, allowing all removed speeds as exceptions. Each fixes $`p\bmod q`$ and costs at most $`1/(qn)`$ in probability. Thus $`p_n(V)\ll r^2/n^2`$. One may take $`r=\lfloor\sqrt n\rfloor`$.

For the iterated logarithm, take

```math
d_1=4,\qquad d_{i+1}=d_i+(2d_i)!,\qquad n=d_{r+1}.
```

Replace all $`q_i=n-d_i`$ for $`1\le i\le r`$ by their doubles. Each $`q_i`$ is divisible by every integer through $`2d_i`$, and all the $`q_i`$ are even. In the miss argument $`F`$ is a unit and so is odd, hence remains. The only possible $`F<2d_i`$ is $`1`$. But then $`q_i+1`$ remains too, and it hits since

```math
d_i\le x(q_i+1)\le n.
```

This proves $`p_n(V)=0`$. We have $`r\le\ell(n)\le r+\ell(4^3)`$ by iterating $`\log d_{i+1}\ge d_i`$ and $`\log(d_{i+1}^3)\le d_i^3`$. The inequalities follow directly from the factorial bounds $`d_i^{d_i}\le(2d_i)!\le(2d_i)^{2d_i}`$.

## 3. A consequence at height 2.001

For some absolute $`\eta>0`$ the following holds. Suppose all but at most $`\eta n`$ speeds in $`V`$ lie in

```math
\{a+gj:0\le j\le 2.001 n,\ j\in\mathbb Z\},
  \qquad a\ge0,\quad g\ge1
```

with integral $`a,g`$. Then

```math
\min_{s\in\{g,2g\}} |P_s(n)\setminus V|
  \le\ell(n)+C'+C'n\sqrt{p_n(V)} \tag{19}
```

for an absolute $`C'`$. In particular $`n-1-|V|`$ satisfies this upper bound. For an exact cover with $`|V|\le n`$, all but $`\ell(n)+O(1)`$ speeds must be in the corresponding template.

Indeed, for the $`\alpha`$ of (1), some $`\eta>0`$ forces the left side of (19) to be at most $`\alpha n`$ whenever $`p_n(V)\le\eta`$ and $`n`$ is sufficiently large. Otherwise take a sequence of failures with $`\eta\to0`$ and $`n\to\infty`$. Deleting the exceptions costs at most $`2\eta`$ in uncovered measure. Therefore the whole progression of positive terms also almost covers, so the [translation lemma](../bounded-height/replacement.md#9-translation-of-the-progression) gives $`g\mid a`$ and $`a/g=o(n)`$. All but $`o(n)`$ of the original speeds now belong to $`g[2.001 n]`$, where $`[x]=\{1,\ldots,\lfloor x\rfloor\}`$. Delete the outliers, divide by $`g`$ and apply [stability at height 2.001](../bounded-height/height-mill/README.md#1-statement). This contradicts failure of the claim. Apply (1) to the original list, including all exceptions. The case $`p_n(V)>\eta`$ and the bounded values of $`n`$ are covered by increasing $`C'`$.

## 4. Spacing in exact covers

Keep $`r\le\alpha n`$, reducing $`\alpha`$ if necessary. When $`|V|=n-1`$ and $`p_n(V)=0`$, the replacement theorem gives a matching

```math
g(n-d_i)\longmapsto g k_i(n-d_i),\qquad
1\le d_1<\cdots<d_r,\qquad k_i\ge2.
```

Put $`d_{r+1}=n`$. At each hole write $`d=d_i`$, $`k=k_i`$, $`Y=kd`$ and let $`\Pi(d,k)`$ be the product of the primes $`p`$ satisfying $`p\le\sqrt Y`$ or $`d\le p<Y`$. Then

```math
\log(d_{i+1}-d_i)\ge \log\Pi(d,k)-O(\log^3(2Y)).
```

The [spacing theorem](spacing.md#1-statement) gives the same lower bound for the log of the gcd of the two successive missing indices. The bounds can be attained up to this error simultaneously for any prescribed finite list of multipliers. Even with two holes and both multipliers equal to two the loss can be of order at least $`\log^2 d`$. We [determine its maximal order up to constant factors](spacing.md#7-how-large-can-the-logarithmic-loss-be) in this case in terms of primes in short intervals.

For example, replace just $`n-d`$ by $`k(n-d)`$ in $`1,\ldots,n-1`$, requiring $`d,k\ge2`$ and $`k(n-d)\ge n`$. Uniformly for all sufficiently large $`kd`$, the [least order giving an exact cover](spacing.md#6-the-least-order-for-one-replacement) is exactly $`d+\Pi(d,k)`$.

## 5. Checks

The [finite checks](check_template.py) illustrate the sharpness examples, inverse residues, obstruction costs for rational insertions and geometric progression of prime products. They play no role in the proof. With Python 3.10 or newer run

```sh
python3 -IB check_template.py
python3 -IB check_spacing.py
```

The [prime matching check](check_spacing.py) tests the auxiliary minimum product in (10) of the spacing proof for $`2\le d\le10\,000`$ and $`2\le k\le9`$. It verifies $`79\,990`$ minima equal to $`\Pi(d,k)`$ using $`859\,386`$ matched prime pairs. At $`(d,k)=(26,2),(27,2)`$ the minimum is $`\Pi(d,k)/5`$. The check concerns the divisibility condition alone.
