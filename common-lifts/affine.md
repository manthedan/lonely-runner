# Consecutive dilates of a displacement-one pair

[Main results and proof index](README.md)

Start with two rational centers separated by the least possible positive displacement for their speeds. After choosing **one common translate**, we obtain a whole interval of consecutive dilates at which the two speeds hit. A bounded test with positive total integral keeps a positive average along this sequence. The transfer below works for any bounded, possibly signed, test supported on hits of a given ordered pair at distinct centers. Two applications use the [one-displacement surplus](../short-relations/moments.md) and the [mixed scores](../triple-heights/central.md).

## 1. Transfer of a pair test

Let $`N\to\infty`$. Let $`V=V_N`$ consist of at most $`N`$ distinct positive integer speeds. Use uniform time on $`\mathbb R/\mathbb Z`$. A hit by speed $`v`$ at radius $`\rho<1/2`$ means $`|vt-m_v|\le\rho`$ for an integer $`m_v`$ in a real lift of time. Its center is $`m_v/v`$ modulo one. For an ordered pair $`x,y`$ of distinct speeds put

```math
g=(x,y),\qquad X=x/g,\quad Y=y/g,\quad M_0=\max(x,y),
  \qquad H=M_0/g,\quad R=H/N.
```

Use a set of pairs on which $`R\to\infty`$ uniformly, taking tests outside this set to be zero. Let $`F_{xy}(t)`$ be measurable real tests of absolute value at most one on the circle. They vanish unless both speeds hit at radius $`1/N`$ with distinct centers. Suppose

```math
\sum_{x,y}\int F_{xy}(t)\,dt\ge c_0>0.
```

**Transfer lemma.** There are constants $`c,C>0`$ depending only on $`c_0`$ with the following property. For every sufficiently large $`N`$ there are a sign $`\sigma=\pm1`$, numbers $`c\le a<b\le2`$ with $`b-a\ge c`$, and a subset of $`[-C,C]`$ of measure at least $`c`$ such that for each $`\xi`$ in this subset at least $`cN^2`$ ordered pairs have the properties below. The numbers $`a,b`$ can be selected from a fixed finite list.

Take **any** adjacent pair of integer numerators

```math
X n_y-Y n_x=\sigma
```

and write $`n_0`$ for the numerator of the larger speed. Set

```math
s=\frac{n_0+\xi/H}{M_0},\qquad
\mathcal I=\{d\in\mathbb Z:aR\le d<bR\}.
```

Then $`|x s-n_x|,|y s-n_y|\le C/H`$. For each residue $`j\bmod g`$ the entire consecutive sequence

```math
t_d=d s+j/g,\qquad d\in\mathcal I,
\tag{1}
```

has simultaneous hits at distinct centers at radius $`1/N`$, with numerators

```math
m_x=d n_x+jX,\qquad m_y=d n_y+jY.
\tag{2}
```

For at least $`cg`$ choices of this single translate,

```math
\frac1{|\mathcal I|}\sum_{d\in\mathcal I} F_{xy}(t_d)\ge c.
\tag{3}
```

The common sign, normalized interval and source parameter need not be chosen separately at different pairs. By averaging in $`\xi`$ again, for at least $`c'N^2`$ pairs the conclusion holds on a set of $`\xi`$ of measure at least $`c'`$. For each such pair, using the $`g`$ possible adjacent lifts modulo a common integer shift of time gives source times of measure at least $`c'/H^2`$ after adjusting the constant.

### Proof

Use real lifts. A pair hit has a signed nonzero displacement $`X m_y-Y m_x`$ of absolute value $`d\le2R`$. Every fixed positive $`d`$ costs at most $`4/(R N^2)`$ in time probability, including both signs, by the $`g`$ translates for each sign and their intersection lengths at most $`2/(N M_0)`$. Thus we can discard $`d<\delta R`$ for a small fixed $`\delta>0`$ and retain total integral at least $`3c_0/4`$. A common sign $`\sigma`$ contributes at least $`3c_0/8`$.

Choose any adjacent numerators for this sign. The integer solutions to $`X m_y-Y m_x=\sigma d`$ are precisely (2) for integer $`j`$, unique modulo $`g`$ up to common integer lifts. On the corresponding hit interval use (1) and the parameter $`\xi`$ in the lemma. The change of variables has derivative $`d/(gH^2)`$. At the larger speed the error is $`d\xi/H`$. The other error is $`d\zeta/H`$, where

```math
\zeta=
\begin{cases}
  (y/x)\xi-\sigma,& x>y,\\
  (x/y)\xi+\sigma,& y>x.
\end{cases}
```

Consequently at fixed $`\xi`$ the admissible $`d`$ in $`[\delta R,2R]`$ are exactly an initial interval cut off by

```math
d\max(|\xi|,|\zeta|)\le R.
\tag{4}
```

This is independent of $`j`$. The two centers differ since $`d>0`$, and for $`N`$ large the two nearby real centers cannot differ by a nonzero integer. Conversely each target hit with the chosen sign and range is counted once modulo the common lift. In particular, $`N^2`$ times the contribution with this sign at the pair equals

```math
\frac1{gR^2}\int_{-1/\delta}^{1/\delta}
\sum_{j\bmod g}\ \sum_{\substack{\delta R\le d\le2R\\(4)}} d F_{xy}(t_d)\,d\xi.
\tag{5}
```

Partition $`[\delta,2)`$ into fixed intervals of equal length $`\eta`$ with $`\eta`$ sufficiently small. At each $`\xi`$ keep a bin $`[a,b)`$ only if $`b\max(|\xi|,|\zeta|)\le1`$. Omitting a possible final partial bin and the endpoint $`2R`$ costs $`O(\eta+1/R)`$ in the normalized integrand of (5), by boundedness of the tests. Replacing $`d/R`$ on a retained bin by $`a`$ costs another $`O(\eta+1/R)`$ across all bins. These estimates concern absolute errors, so signed tests are allowed. Summing (5) with the original $`1/N^2`$ normalization, choose $`\eta`$ small enough in terms of $`c_0,\delta`$ to leave at least $`c_0/4`$ for large $`N`$.

There are a fixed number of bins. On each bin we have $`a|\mathcal I|/R=a\eta+o(1)`$ uniformly over the pairs. Thus the bin's coefficient can be replaced by $`a\eta`$ with an $`o(1)`$ aggregate error even for signed tests. Therefore one fixed bin has positive constant average of

```math
\mathbf1_{\{b\max(|\xi|,|\zeta|)\le1\}}
  \frac1g\sum_{j\bmod g}
  \frac1{|\mathcal I|}\sum_{d\in\mathcal I} F_{xy}(t_d)
\tag{6}
```

over pairs and $`\xi\in[-1/\delta,1/\delta]`$, taking zero outside the tested pairs and using $`1/N^2`$ in the pair average. Since each expression in (6) is at most one, a set of $`\xi`$ of measure bounded below by a positive constant has a positive fraction of pairs on which (6) itself exceeds a positive constant. Indeed, on any probability space a variable bounded above by one with mean at least $`\rho>0`$ is at least $`\rho/2`$ on a set of probability at least $`\rho/2`$. Apply this twice using normalized measure on the parameter interval.

Replacing the adjacent numerators by $`(n_x+\ell X,n_y+\ell Y)`$ changes $`s`$ by $`\ell/g`$. At each $`d`$ it permutes the translates by $`j\mapsto j+d\ell\bmod g`$. Expression (6) is thus invariant even though the permutation varies with $`d`$. For each adjacent choice individually, the average over $`j`$ now gives (3) for at least $`cg`$ translates. Their identities can depend on that choice. Finally the different lifts have source neighborhoods separated by $`1/g`$, each parameterized with derivative $`1/(gH^2)`$. This proves the lemma.

## 2. The surplus on consecutive dilates

Assume now $`V\subset[1,N^{C_0}]`$ for fixed $`C_0`$, $`|V|\le N`$, almost coverage at radius $`1/N`$ and $`E(V)\le N^{3-\kappa}`$ for fixed $`0<\kappa<1`$. This is the polynomial normalization of [the triple-height theorem](../triple-heights/README.md). Let $`W(t)`$ count winners, namely the least speed at each rational center now hit. Write $`M=\mathbb E W\le2`$, $`B=13/2`$ and $`f(n)=\min((n-2)_+,B)`$. The pair-height deletion and [one-displacement surplus](../short-relations/moments.md) give

```math
\mathbb E[(W)_2(f(W)-M)]\ge 8/17-o(1).
```

In fact, as in [Prime windows §1](../prime-windows/prime-windows.md#1-the-original-pair-surplus), for every fixed $`0<\gamma<\kappa`$ there are $`o(N^2)`$ pairs with $`H\le N^{1+\gamma}`$ by Cauchy on the sums of their partners at each fixed first speed and gcd. Each of these pairs costs at most $`4/N^2`$ in distinct-center hit probability.

On the remaining pairs take

```math
F_{xy}(t)=\frac1B\mathbf1_{\{x,y\text{ win and hit at }t\}}(f(W(t))-M).
```

The transfer lemma applies. For each translate satisfying (3), let $`I_j`$ consist of the $`d\in\mathcal I`$ for which both labels win at $`t_d`$. The test is bounded by one and vanishes outside $`I_j`$ on this sequence. Thus $`|I_j|\ge c|\mathcal I|`$ and

```math
\frac1{|I_j|}\sum_{d\in I_j}\min(B,W(t_d)-2)\ \ge M+cB\frac{|\mathcal I|}{|I_j|}\ge M+cB.
```

Both labels hit along the entire consecutive sequence, with centers allowed to vary with $`d`$. On the subset $`I_j`$ both labels are winners. In particular the excess is visible with a fixed translate and on a set of dilates of positive relative density.

## 3. Actual linked triples

Use the same hypotheses as in §2. The following is a second application of the transfer lemma with its own parameters, pairs and source set. Take the surviving reordered hit scores of [The raw surplus §3](../triple-heights/central.md#3-subtracting-the-baseline-once), before multiplying their integrals by a factor proportional to $`N^2`$. Let $`F_{xy}`$ be their sum over third labels divided by 14 to make the pointwise cap one. Their total integral is bounded below by a positive constant, and $`R\ge N^{\kappa-o(1)}`$ on the scored pairs. Thus all the conclusions of the lemma apply.

For every translate satisfying (3), at least $`c|\mathcal I|\gg R`$ of the $`d`$ give a positively scored triple $`x,y,z`$ at $`t_d`$, with three distinct centers. The second and third speeds win and the first is a raw hit. At each such $`d`$ choose one completion $`z`$. Use an integer representative of $`j`$ and the real lift $`t_d=ds+j/g`$. For each selected $`s,j`$ the following hold.

**Distinct third labels.** There is a scale $`L`$ in $`[N^{\kappa/2-o(1)},O(N)]`$ with $`L^2\le H N^{o(1)}`$. At least $`L N^{-o(1)}`$ of the chosen $`d`$ have **distinct** third labels $`z_d`$ and **distinct** reduced denominators $`q_d=L N^{o(1)}`$. Writing $`m_{z_d}`$ for the numerator at $`t_d`$ and $`m'_d/q_d`$ for the reduced fraction, we have

```math
\frac{m'_d}{q_d}=\frac{m_{z_d}-j z_d/g}{d},
  \qquad
  \left|z_d s-\frac{m'_d}{q_d}\right|\le\frac1{dN}\le\frac1{aH}.
\tag{7}
```

**Common coefficients.** For common positive integers $`e_*,u\le N^{o(1)}`$, each of these labels has a primitive relation

```math
A_d x+B_d y=e_* q_d z_d,\qquad
A_d n_x+B_d n_y=e_* m'_d,\qquad
u=\frac{g}{\gcd(x,y,z_d)}.
\tag{8}
```

The height in (8) lies within a subpower factor of the shortest relation height $`h\in[L,2L)`$. These relations are central at the actual times $`t_d`$. If $`R/L`$ exceeds a fixed positive power of $`N`$, each uses its unique shortest direction up to sign.

### Proof of the triple assertions

At $`t_d`$ put $`G=\gcd(x,y,z)`$, $`u=g/G`$ and $`D=\max(x,y,z)/G`$. Each chosen triple has $`D/H=N^{o(1)}`$, so $`u\le N^{o(1)}`$. Orient the primitive direction of

```math
((x,y,z)/G)\times (m_x,m_y,m_z)
```

as $`(A,B,-e)`$ with $`e>0`$, and denote the gcd of this vector's three entries before taking its primitive part by $`k`$. Thus $`A x+B y=e z`$ and $`A m_x+B m_y=e m_z`$. Denote the primitive height by $`h'`$. The height and cross-product bounds in [Simultaneous returns §1](compression.md#1-the-score-and-its-primitive-direction) give

```math
h\le h'\le h N^{o(1)},\quad h^2\le2D,\quad k h'\le2D/N,\quad
d=k E,\qquad E=e/u\in\mathbb Z_{>0}.
```

For the last identity, $`u\mid e`$ follows by dividing the speed relation by $`G`$ and using $`(u,z/G)=1`$, and the third vector entry has magnitude $`u d`$. Since $`d\ge aR`$, we have

```math
E=\frac dk\ge\frac{dNh}{2D}\ge\frac{aHh}{2D}=hN^{-o(1)},\qquad E\le h'\le hN^{o(1)}.
```

Let $`L'=A n_x+B n_y`$. Formula (2) gives

```math
d L'=e(m_z-j z/g).
```

In particular the fraction in (7) equals $`L'/e`$, independent of the representative of $`j`$. Subtracting it from $`zs`$ gives the target error divided by $`d`$, proving (7). Also $`(E,L')=1`$. Indeed $`A X+B Y=E(z/G)`$, so a common prime divisor would divide $`A,B`$ by the determinant $`\sigma=\pm1`$ of the rows $`(X,Y),(n_x,n_y)`$. It would divide $`e`$, contradicting primitivity. Therefore the reduced denominator $`q_d`$ is a multiple of $`E`$ dividing $`e`$, and $`e_*=e/q_d`$ divides $`u`$.

Pigeonhole in dyadic ranges of $`h`$, in $`u`$ and in $`e_*`$ to keep at least $`R N^{-o(1)}`$ different $`d`$ with a common $`L\le h<2L`$ and common integer values. The range of $`L`$ follows from the bounds on $`h`$ in the raw surplus proposition and $`h^2\le2D=HN^{o(1)}`$. At fixed $`q_d`$ this fixes $`E=e_*q_d/u=L N^{o(1)}`$. Since $`E\mid d`$, at most $`(R/L)N^{o(1)}`$ of the chosen $`d`$ share that $`q_d`$. Keep one $`d`$ for each of the resulting $`L N^{-o(1)}`$ or more different denominators.

For a fixed third label $`z`$, the reduced fractions in (7) with different denominators are separated by at least $`L^{-2}N^{-o(1)}`$ in an interval of length $`2/(aH)`$. As $`L^2/H\le N^{o(1)}`$, at most $`N^{o(1)}`$ can use this same $`z`$. Keep one for each $`z`$ to finish (7)–(8). Finally $`k=d/E=(R/L)N^{o(1)}`$. A polynomial lower bound excludes the noncentral class, where $`h>N/4`$ and $`D\le N^2\log N`$ force $`k\le8\log N`$. The second relation minimum is at least $`D/(2h)\ge H/(4L)`$, polynomially larger than $`N`$ in this range, proving uniqueness.

The argument keeps all original winner information at $`d s+j/g`$. At the unshifted times $`q_d s`$ the fractions in (7) give raw approximations, with no assertion of winner status. For winner returns at unshifted times see [Simultaneous returns](compression.md).
