# High counts at a single center in additional roles

[Main results and proof index](README.md)

**Proposition 3.** Keep [Theorem 1](README.md#1-the-result) with a nonempty fixed list of roles $`\mathcal R`$ at common $`M,A`$, $`L=M/A`$. Take further roles $`j`$ in a fixed nonempty list $`\mathcal Z`$, again with at most $`N`$ labels in $`[Nh_j/2,Nh_j]`$ with $`1\le h_j\le N^C`$. Denote the largest center count in role $`j`$ by $`C_j(t)`$. Assume (1) and in addition

```math
C_j(t)\gtrsim N/L\qquad(j\in\mathcal Z,\ t\in E).
```

Then with $`h=\max_{i\in\mathcal R}h_i`$ and $`h_0=\max_{j\in\mathcal Z} h_j`$,

```math
h\gtrsim h_0,\qquad h_j\asymp_* h_0\quad (j\in\mathcal Z).
```

The progression in Theorem 1 can be chosen with $`J\lesssim1`$ and $`a\asymp_*h_0`$, containing $`\gtrsim N`$ labels from each additional role on its axis $`y=0`$. For $`\gtrsim L`$ distinct positive integers $`e\asymp_* L`$, simultaneously in each additional role $`\gtrsim N/L`$ labels are divisible by $`a e`$.

We extend [Axial Counts, Theorem 1](../axial-counts/README.md#1-counts). There are two scale changes in the proof.

## 1. Agreement of the centers

For each additional role the possible reduced denominators $`q`$ of such a center satisfy $`q\lesssim h_j L`$, and number at most $`\lesssim L`$, by divisors. The distances to $`t`$ are $`O(w_j)`$ with $`w_j=1/(N h_j M)`$. As in [the second-center estimate](boxes.md#1-fixed-pieces), the measure of overlap from distinct centers at denominators $`q,r`$ for roles $`i,j`$ is

```math
\ll qr(w_i+w_j)\min(w_i,w_j)\ll qr w_i w_j.
```

Thus over all denominators it is $`\lesssim L^4/(N^2 M^2)`$, negligible against (1). We may assume that all selected centers in the additional roles are identical.

Now use [Axial Counts §§2–3](../axial-counts/README.md#2-the-denominators-at-one-center). Its bound (4) per denominator $`q`$,

```math
\lesssim q/(A N h_0 M), \tag{14}
```

uses only the count of nonzero residues integrated over the offset. Hence we retain $`q\asymp_* h_0L`$ and obtain $`h_j\asymp_*h_0`$ in the additional roles. On every further restriction preserving (1) we still have $`\gtrsim L`$ denominators.

By the [proof of Theorem 1](boxes.md) we have a common progression of steps $`a_*,b`$ with lengths $`I,J`$ in the original roles. The fixed pieces inside it give the required counts on a subset still satisfying (1).

The plane calculation and Parseval argument there and in Axial Counts give witnesses

```math
m\asymp_*L,\qquad I|m a_* t-r|,\ J|m b t-s|\lesssim1/A,\qquad
b r-a_* s\ne0 \tag{15}
```

with integral $`m,r,s`$, $`m>0`$. In detail the plane gives $`m\lesssim L`$ and the event for each $`m`$ has measure $`\lesssim1/(NA^2)`$ by Parseval on the enlarged progression, allowing retention of $`m\asymp_*L`$.

## 2. Counting the two errors in order

Write $`t=z/q+u/(N h_0 M)`$ with $`|u|\le2`$ and set

```math
W_1=\max(1,|a_*|I/(N h_0)),\quad
W_2=\max(1,|b|J/(N h_0)),\quad W=\max(W_1,W_2).
```

We have $`W\asymp_*\max(1,h/h_0)`$ by (3) and the size of a represented label. For fixed $`q,m`$ the first inequality in (15) requires

```math
|m a_* z/q-r|\lesssim W_1/(A I).
```

Thus the case of nonzero error has $`\lesssim q W_1/(A I)`$ pairs $`(z,r)`$ using a complete residue system for $`z`$. This uses the nonzero-grid count, valid even when $`q`$ shares factors with $`m a_*`$.

For each such pair the allowed $`u`$ lie in an interval of length $`\lesssim1/W_1`$ by the slope and $`m\asymp_*L`$. Over just this interval there are

```math
\lesssim 1+W_2/(A J W_1)
```

choices of $`s`$. Each fixes $`u`$ to length $`\lesssim1/W`$. Summing also over $`m`$ and including the Jacobian, the cost relative to (14) is at most

```math
\lesssim \frac{L W_1}{I W}
  \left(1+\frac{W_2}{A J W_1}\right)
  \lesssim L/I+L/(AN).
```

This saves a power since $`I\gtrsim\sqrt N`$. Summing (14) itself costs at most $`\lesssim L/(N A^2)`$.

Thus take $`m a_* z/q=r`$. As in [Axial Counts §§4–5](../axial-counts/README.md#4-the-longer-coordinate), fix $`d=(q,a_*)`$ and use $`e=q/d\mid m`$ to get $`d\asymp_*h_0`$, $`e\asymp_* L`$, with subpower many $`m`$ per $`q`$. The second error is now nonzero, and the same nonzero-grid count bounds the measure by (14) times $`\lesssim1/J`$. Thus $`J\lesssim1`$, $`I\asymp_*N`$ and $`h\gtrsim |a_*|\ge d`$. The first equality forces $`|u|\lesssim h_0/|a_*|`$, giving a further factor $`\lesssim h_0/|a_*|`$ in the second residue count, hence $`|a_*|\asymp_*d`$. The reparametrization there to $`a=d`$ and the divisor count now give all assertions.
