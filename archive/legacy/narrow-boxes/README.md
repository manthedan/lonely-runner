# Dense three-term equations in narrower boxes

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We strengthen the [dense-box theorem](../dense-boxes/README.md) for almost covers by integer speeds. In the plane we can take a long side of length $`H^{1+\Delta}`$ for any fixed $`\Delta>0`$, where $`H`$ measures the size of the generators relative to the number of speeds. The other side can have length one. In higher dimensions it suffices that every side have length at least $`H^{2+\Delta}`$. The previous bounds required sides close to the fourth power of $`H`$ in the corresponding positions.

Let $`V`$ be a set of at most $`N`$ distinct positive integers and put

```math
\begin{aligned}
  p_N(V)&=\Pr_t(\|v t\|>1/N \text{ for all }v\in V),\\
  H(v,w)&=\max(v,w)/\gcd(v,w),\\
  E(V)&=\#\{(x,y,z,w)\in V^4:x+y=z+w\}.
\end{aligned}
```

Time is uniform modulo one and $`\|\cdot\|`$ is distance to the nearest integer. We call a sequence with $`p_N(V)\to0`$ as $`N\to\infty`$ an almost cover.

## 1. Theorem

Fix an integer $`d\ge2`$, $`0<\delta<1`$ and $`\Delta>0`$. There are constants $`0<c_*<1`$, $`B_*<\infty`$ and $`N_0`$ depending only on these parameters with the following property.

Suppose $`N\ge N_0`$, $`p_N(V)<c_*`$ and for a primitive vector $`n\in\mathbb Z^d`$ and positive integer half-lengths $`L_1\le\cdots\le L_d`$ we have

```math
V\subseteq\{n\cdot b:b\in\mathbb Z^d,\ |b_i|\le L_i\},\qquad
\prod_i L_i=NK,\qquad \max_i |n_i|L_i=NH.
```

Assume

```math
\log H\ge(\log N)^\delta,\quad K\le H^{c_*},\quad
\begin{cases}
  L_2\ge H^{1+\Delta},&d=2,\\
  L_1\ge H^{2+\Delta},&d\ge3.
\end{cases}
```

Then at least one of the following holds.

1. In dimension two at least $`c_* N`$ labels belong to $`|n_2|\{1,\ldots,L_2\}`$.
2. Some primitive integral triple $`a`$ with nonzero entries and $`\|a\|_\infty\le B_*`$ gives at least $`c_*N^2`$ ordered triples of distinct labels satisfying

```math
\sum_{i=1}^3 a_i v_i=0,\qquad
\min_{i<j} H(v_i,v_j)\ge N\sqrt H.
```

There is no requirement of unique representation in the box. If every nonzero $`\nu\in\mathbb Z^d`$ with $`n\cdot\nu=0`$ satisfies $`\max_i|\nu_i|/L_i>3B_*`$, the second alternative also gives

```math
\sum_{i=1}^3 a_i b_{v_i}=0
```

on the coefficient vectors, with each pair of these vectors independent.

The proof also establishes [the transverse estimate](../dense-boxes/transverse.md#1-setup-and-estimate) with the same new side conditions and its other assumptions unchanged. In particular the estimate assumes $`K=H^{o(1)}`$, with nonzero first coordinates in the plane and the stated kernel bound in higher dimensions. It applies on arbitrary further sublists after a preliminary deletion.

## 2. Consequences

The second alternative implies $`E(V)\ge c_*^2 N^3`$ by [Cauchy–Schwarz on scaled differences](../dense-boxes/README.md#2-consequences).

Suppose $`K\le N^{o(1)}`$ and the side conditions hold with fixed $`\Delta>0`$. An almost cover of energy $`o(N^3)`$ has a common grid of length $`N^{1+o(1)}`$ containing $`\gg N`$ labels, with no lower bound on $`H`$. Indeed use the theorem with $`\delta=1/2`$ when both height and volume hypotheses hold. Then the first alternative gives the grid. If either hypothesis fails then $`H\le N^{o(1)}`$ and all the speeds are in $`[1,dNH]`$. Thus the raw third moment of the number of hits at radius $`1/N`$ is at least $`N^{1-o(1)}`$ by the [common-grid criterion](../grid-inverse/README.md#the-equivalence). One may first divide the speeds by any common factor, since it can be restored by scaling both the grid and the time variable.

For a translated progression take

```math
V\subset A+B_0([-J,J]\cap\mathbb Z),\quad
\gcd(A,B_0)=1,\quad |B_0|\ge2,\quad J=N^{1+o(1)},
  \qquad W=\max(|A|,|B_0|J).
```

Here $`I=1`$, $`K=J/N`$, $`H=W/N`$ and the scaled kernel minimum is $`W/J`$. Fix $`\epsilon>0`$ and assume $`V`$ is an almost cover.

* If $`N^{1+\epsilon}\le W\le N^{2-\epsilon}`$, there is a fixed $`\Delta>0`$ for which all size hypotheses hold eventually. The first alternative is excluded by coprimality and $`|B_0|\ge2`$. Thus one bounded translation-invariant three-term equation has $`\gg N^2`$ solutions on the selected indices, with energy $`\gg N^3`$. Indeed $`W/J\to\infty`$, so the equation holds on rows $`(1,j)`$, forcing $`a_1+a_2+a_3=0`$.
* The same conclusions about equations and energy follow if $`W>12\cdot10^{10} N J`$, by [the theorem for boxes with no short kernel vector](../no-kernel/README.md#1-results). Order the sides decreasingly there and use the rows $`(j,1)`$, with the volume parameter there equal to $`\max(J/N,\log N)`$.

Consequently under $`E(V)=o(N^3)`$, along any subsequence with $`W\ge N^{1+\epsilon}`$ one must have $`W=N^{2+o(1)}`$, and eventually $`W\le12\cdot10^{10}N J`$. This leaves the range near quadratic height open. The results do not settle separation for arbitrary lists of speeds.

## 3. Proof index

We use the [reduction to transverse hit triples](../dense-boxes/argument.md). It leads to a Fourier sum with three multiplier variables and a nonzero vector target in the kernel of the generators. The arguments there on the zero target, including [recovery of one bounded equation](../dense-boxes/vector-recovery.md), still apply.

* [Counting two frequencies](pairs.md) controls the number of multiplier pairs giving two prescribed frequency intervals away from rational approximations. Lifting each pair to three integer coordinates either bounds the count by volume or gives a common rational approximation. This proves the higher-dimensional theorem and the plane when $`J\ge H^{2+\Delta}`$.
* [The planar comparison](plane.md) treats the remaining range with $`J\ge H^{1+\Delta}`$ and $`J\le H^{2+\xi}`$ for small fixed $`\xi>0`$. We can omit all pair gcd restrictions on the multipliers in this range.
* [The central arcs](center.md) give the original real main term. We estimate the rest by clipping the long-coordinate Fourier sums and considering the [remainders on the minor arcs](tail.md) and [on the intermediate rational arcs](rational.md) separately.
* [The progression argument](offdiagonal.md) controls the clipped factors. We average over arithmetic progressions of the multipliers. Averaging the differences over prime steps before squaring saves a power by a congruence in the short angle, even when there is only one short-coordinate value.

## 4. Finite checks

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_incidence.py
python3 -IB check_progressions.py
python3 -IB check_powers.py
```

* [Incidence](check_incidence.py) checks all angular mesh endpoints in five small boxes and recovers 124,914 rational coordinates for the planar lifts.
* [Progressions](check_progressions.py) checks 52,436 frequency groups for the determinant argument, the exact prime-step decompositions and short-angle multiplicities, 657,996 torus samples, and 16,968 rational offsets.
* [Power margins](check_powers.py) tests 1,000 higher-dimensional and 1,000 larger planar choices and 4,000 planar side ranges in the new comparison.

All three scripts use exact arithmetic. The proofs of the asymptotic statements are independent of the checks.
