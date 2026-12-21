# Counting branches at one angle

[Main results and proof index](README.md)

Use [the hypotheses of Theorem 1](README.md#1-setting), with $`K=NA/P`$ and $`J=N/L=RK`$. A branch at a fixed $`u\in[0,1)`$ is a pair $`(b,j)`$ with $`0\le j<b`$, $`t=(u+j)/b\in S`$ and $`b\in\mathcal D(t)`$.

**Lemma 3.** Fix $`\epsilon>0`$ and an integer $`g\ge1`$. Count branches for which $`\gtrsim K`$ original hits can be taken with $`(v,b)=g`$, using at most $`K N^{-\epsilon}`$ hits at each center. Here $`(v,b)`$ is the greatest common divisor. The number of these branches is

```math
\lesssim\max(g,R). \tag{5}
```

All bounds are uniform. We may pass to subsequences to take exponents, so a violation means exceeding the right side by a fixed power.

## 1. Weights on primitive centers

The projection of an original hit has numerator $`n'=bn-jv`$, with

```math
|vu-n'|\le 2B/L.
```

This map preserves distinct centers. Take all hits at $`u`$ in this last window with $`g\mid v`$ and $`g\mid n'`$. Write the reduced center as $`n'/v=h/w`$ in lowest terms. The weight $`M(w,h)`$ is the number of these hits at the center capped at $`K N^{-\epsilon}`$. Use only positive weights.

For a branch as in the lemma let $`f=b/g`$ and $`z=j\bmod f`$. Use $`(f,z)`$ as its class, losing at most a factor $`g`$ in counting the branches. Every selected hit satisfies

```math
(w,f)=1,\qquad h+z w\equiv0\bmod f. \tag{6}
```

Indeed $`(v/g,f)=1`$ and $`n'+jv`$ is a multiple of $`b`$. Thus each class represented has total matching weight at least $`\gtrsim K`$.

For any $`e\ge1`$ and $`0\le z_0<e`$, take the group of represented classes with

```math
e\mid f,\qquad z\equiv z_0\bmod e.
```

If $`ge\le D/2`$ and the group is nonempty, all vectors with $`(w,e)=1,\ h+z_0w\equiv0\bmod e`$ have total weight at most

```math
\lesssim\max(K,J/(ge)). \tag{7}
```

In fact choose any branch in the group. Put $`c=b/(ge)>1`$. At $`ct=(u+j)/(ge)`$ each hit counted at such a vector has integer numerator $`(n'+jv)/(ge)`$, since $`g\mid(v,n')`$ and $`j\equiv z_0\bmod e`$. Its error is at most $`2B/(Lge)\le2B c/P`$. Distinct centers remain distinct. Restoring at most the cap $`K N^{-\epsilon}`$ at one center in (2) proves (7).

Whenever $`ge\ge R`$, the group contains only $`\lesssim1`$ classes. For $`ge>D/2`$, there are boundedly many $`f/e`$ and residues $`z`$ extending $`z_0`$ per such quotient. Otherwise each class has matching weight $`\gtrsim K`$ out of a total $`\lesssim K`$ by (7). This gives $`\gtrsim K^2`$ ordered pairs of weighted matches at distinct centers in each class by the cap. A pair of distinct vectors can match only subpower many classes. Indeed $`f`$ divides the nonzero determinant of the vectors and $`z`$ is determined by either one. This proves the assertion.

## 2. Choosing a group

Taking $`e=1`$ proves the lemma if $`g\ge R`$. Otherwise suppose on a subsequence that the number of represented classes exceeds $`R/g`$ by a fixed power. Among groups with $`ge<R`$ choose one maximizing $`e m`$, with $`m`$ the number of classes in it. Write

```math
Q=ge,\qquad R_0=R/Q,\qquad D_0=D/Q.
```

Thus $`m/R_0`$ grows by a fixed power. Work only inside this group, using $`e,z_0`$ for its parameters. For any integer $`s\ge1`$ we have

```math
\#\{\text{classes extending a fixed residue modulo }es,\ es\mid f\}
  \lesssim \max(1,m/s). \tag{8}
```

Use maximality when $`Qs<R`$ and §1 otherwise.

Take a common dyadic band of weights $`\asymp_* N^\sigma`$ giving matching weight $`\gtrsim K`$ at each of $`\gtrsim m`$ classes. This follows by two pigeonholes since all weights are at least one once nonempty. Thus

```math
0\le\sigma\le1-\alpha+a-\epsilon.
```

Use the vectors of this band satisfying the group conditions at $`e`$. Their number is $`\lesssim V_0=J/(Q N^\sigma)`$ by (7), and each of those retained classes meets $`\gtrsim V_0/R_0=K/N^\sigma`$ of them. In particular $`V_0/R_0`$ grows by a fixed power.

## 3. Overlaps in a tuple

Use any fixed positive integer $`k`$. In an ordered tuple of $`k`$ classes put

```math
f_i'=f_i/e,\qquad z_i'=(z_i-z_0)/e,\qquad
s_i=\gcd(f_i',\operatorname{lcm}_{j<i} f_j'),
```

with the empty lcm equal to one. Consider only tuples whose classes share at least one vector. Their residues $`z_i'`$ agree on common factors, since (6) imposes

```math
h'+z_i'w\equiv0\bmod f_i',
  \qquad h'=(h+z_0w)/e
```

with $`w`$ a unit. In particular the earlier classes determine $`z_i'`$ modulo $`s_i`$, hence $`z_i`$ modulo $`es_i`$.

Use only tuples with $`Q s_i<R`$ for every $`i`$. For fixed previous classes there are $`\lesssim1`$ choices of $`s_i`$ by the divisor bound. Therefore

```math
\sum_{\text{tuples used}} \prod_{i=1}^k s_i\lesssim m^k \tag{9}
```

by successive counting with (8) and $`m>R_0`$. In contrast, for fixed previous classes, the number of possible next classes with $`Q s_i\ge R`$ matching any common vector is subpower by §1, again summed over divisors.

For each vector its degree is the number of retained classes meeting it. The sum of degrees is $`\gtrsim V_0 m/R_0`$. Discard degrees below a sufficiently small fixed positive power of $`N`$. Their sum is negligible by $`m/R_0`$ growing by a power. At each remaining vector of degree $`r`$, at least $`(r/2)^k`$ tuples as in (9) can be chosen through it for large $`N`$, by the last observation. Convexity and the bound on the number of vectors give at least

```math
\gtrsim V_0(m/R_0)^k
```

incidences between the tuples used and their common vectors. Thus by (9) one tuple has

```math
\gtrsim V_0 R_0^{-k}\prod_i s_i \tag{10}
```

common vectors.

## 4. Comparing areas

Take $`k`$ the least positive integer such that

```math
ka>\mu-1-\sigma-[g].
```

Then $`V_0 R_0^{-k}`$ grows by a power. This holds for $`k=1`$ by §2. For $`k>1`$ we have

```math
k(d-a-[Q])\le\mu-1-\sigma-[g]+d-a-[Q]
  <1-\alpha+d-[Q]-\sigma
```

by $`d\le2a`$ and $`\mu<2-\alpha+a`$.

All the common vectors satisfy

```math
0<w\lesssim\frac{Y}{g N^\sigma},\qquad
|wu-h|\lesssim\frac1{L g N^\sigma}.
```

Indeed the weight is at most the number of distinct multiples of $`(gw,gh)`$ in the defining window. In coordinates $`(w,h')`$ these bounds give a parallelogram of area $`\lesssim Y/(L g Q N^{2\sigma})`$ containing zero. All vectors there lie in one lattice of determinant

```math
\operatorname{lcm}_i f_i'=\frac{\prod_i f_i'}{\prod_i s_i}
\asymp_* \frac{D_0^k}{\prod_i s_i}
```

by the simultaneous congruences of §3. Any two distinct common vectors are independent by primitivity before the invertible change of coordinates. As in [the prime-class argument](../large-divisors/classes.md#1-a-pointwise-count), triangulating with zero gives the upper bound

```math
\lesssim \frac{Y}{L g Q N^{2\sigma}}\,
  \frac{\prod_i s_i}{D_0^k}
```

on their number. Its ratio to (10) is $`\lesssim Y/(g N^{1+\sigma} A^k)`$, saving a fixed power by the choice of $`k`$. This contradiction proves (5).
