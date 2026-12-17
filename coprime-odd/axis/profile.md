# The rank profile along a prime direction

[Main results and proof index](../README.md)

## 1. Setup

Let $`G=\mathbf Z/n`$ with every prime factor one modulo three, $`7\mid n`$. Let $`A=-A`$ have no primitive additive triple, where primitivity of the summands $`x,y`$ means $`\gcd(x,y,n)=1`$. Fix a prime factor $`p=3k+1\ge13`$ and write

```math
P\le G,\qquad |P|=p,\qquad H=G/P.
```

Use normalized counting measures. Suppose

```math
\mu(A)\ge1/3,\qquad |\widehat{1_A}(\chi)|\ge .14,\qquad
\chi|_P\ne1. \tag{1}
```

The estimates through §5 also hold in the subsequential limit at fixed $`p`$ if $`7\mid n`$ throughout, three and each fixed prime two modulo three are eventually absent, the inequalities (1) hold in the limit and the restriction on $`\chi`$ holds throughout. In this version $`G`$ may be assumed to have all prime factors at least seven eventually. Pass to a subsequence on which all quantities in the estimates converge. If initially there are $`o(n^2)`$ primitive triples, first remove $`o(n)`$ elements using [uniform primitive removal](../../coprime-finite-primes/primitive-removal.md) and intersect with negatives.

Let $`r(t)`$ count the elements of $`A`$ above $`t\in H`$. We prove

```math
E=\mathbb E(r-k)_+
<\begin{cases}
  1.12 & p=13,\\
  1.43 & p\ge19.
\end{cases} \tag{2}
```

In particular $`\mathbb E(k-r)_+\le E-1/3<1.1`$.

For a primitive zero-sum triple of labels of $`H`$ with nonempty rows, their three sizes sum to at most $`p+2`$. Indeed when $`p\nmid |H|`$ the rows in $`\mathbf F_p`$ avoid all zero-sums except possibly $`0+0+0`$. Deleting zero in one row containing at least two elements and applying Cauchy–Davenport gives the bound, with the all-singleton case immediate. When $`p\mid |H|`$ the three fibers can be coordinatized by $`\mathbf F_p`$ so that the labels must avoid a prescribed sum accounting for any carry. Here the stronger bound $`p+1`$ applies.

Put $`x_i=\Pr(r\ge i+1)`$ for $`0\le i<p`$, and $`x_p=0`$. These form a nonincreasing list with

```math
M=\sum_{i=0}^{p-1}x_i\ge p/3,\qquad
F_p=\sum_{i=0}^{p-1}
x_i\frac{\sin(\pi(i+1)/p)-\sin(\pi i/p)}{p\sin(\pi/p)}
  \ge .14. \tag{3}
```

Indeed on each fiber the character takes a rotation of all $`p`$-th roots of unity, and a sum of $`r`$ of them has greatest possible magnitude on consecutive roots by projecting onto the direction of the sum.

## 2. A rank estimate through seven

Write $`L_Q(x)=\min(Qx-1,(Qx-1)/(Q-1))`$. We claim that

```math
\begin{aligned}
  &0\le a\le b\le c<p,\quad a+b+c\ge p,\quad x_b\ge1/5\\
  &\hspace{2em}\Longrightarrow\quad L_{12}(x_a)+L_{12}(x_b)+L_{12}(x_c)\le1.
\end{aligned}\tag{4}
```

Take the three threshold sets corresponding to $`x_a,x_b,x_c`$. A primitive zero-sum triple across the three would give row sizes summing to at least $`p+3`$, impossible. Condition each threshold on the label modulo seven. The three rows of seven conditional probabilities are nested and symmetric. On every zero-sum triple of labels except $`0,0,0`$, the sum of $`L_{13}`$ of the three corresponding probabilities is at most one. This is [rank averaging](../../coprime-thirds/rank.md) with [the untested version](../../coprime-sparse-seven/rank.md) for higher digits, since all tested primes apart from seven are at least thirteen, and all untested digits are at primes at least seven. All these conditions pass to limits.

Here is a short rational check averaging this last seven. For the three rows $`A,B,C`$ of conditional probabilities form the variables $`z=L_{13}(f)`$ at each probability $`f`$. Fold labels to $`0,1,2,3`$ by symmetry, with multiplicities $`m=(1,2,2,2)`$. At each label partition the three variables into an initial segment of nonnegative and a final segment of nonpositive values. Permuting nonzero labels cyclically by multiplication reduces the sign cases to 96. For each row put

```math
U=\sum_{i=0}^3 m_i d_i z_i,\qquad
d_i=\begin{cases}12&z_i\ge0,\\1&z_i<0.\end{cases}
```

The row mean is $`(7+U)/91`$, so $`-5U_B\le-56`$. For each case the [certificate](rank.dat) supplies a number $`1\le u\le11`$ and nonnegative weights proving

```math
12(U_A+U_B+uU_C)-7(2+u)\le1001.
```

Subtract from the left the weighted sums of the left minus the right sides of the following inequalities. Use the sum-at-most-one conditions for the folded triples, the nesting inequalities and $`-5U_B\le-56`$. The remaining expression is bounded by using only the signed boxes $`[-1,0]`$ and $`[0,1]`$. The [checker](rank.py) enumerates the cases and verifies every bound. Dividing by $`1001=91\cdot11`$ gives (4), because each affine term majorizes the corresponding $`L_{12}`$.

In particular if the indices and median meet (4) then

```math
\begin{array}{ll}
  x_a+x_b+x_c\le 7/6 & (x_c\ge1/12),\\
  x_a+x_b+11x_c\le2 & (x_c\le1/12),\\
  x_a+x_b+(31/6)x_c\le2 & (x_c\le1/5).
\end{array} \tag{5}
```

The third inequality follows directly from the first two.

## 3. Excluding a long initial segment

Let $`l=\#\{i:x_i\ge1/5\}`$. We have $`l\ge k`$. Indeed if $`1\le l\le k-1`$, pair each $`i=1,\ldots,l-1`$ used twice with either $`p-2i`$ or $`p-2i+1`$. By (5) each of those last entries costs at most $`\beta(1-x_i)`$ with $`\beta=12/31`$. Thus

```math
M\le l+(p-3l+2)/5\le k+1/5,
```

impossible. The case $`l=0`$ is immediate.

For $`p\ge31`$ we also have $`l\le2k+1`$. Suppose otherwise. Then (4) holds for every sorted triple of indices summing to $`p`$, since its median is less than $`l`$. Including index $`p`$ poses no problem as $`L_{12}(0)=-1`$.

Put $`z_i=L_{12}(x_i)`$, $`h_i=(z_i)_+`$, $`s_i=1+\min(0,z_i)`$. Linearly interpolate $`x,z,h,s`$ at nodes $`i/p`$ to functions $`X,Z,H_1,S`$ on the unit interval. Thus $`Z=H_1+S-1`$, $`12X=11H_1+S`$, and $`S=1`$ up through $`2/3`$. We have

```math
Z(u)+Z(v)+Z(w)\le1\qquad (u+v+w=1)
```

by affine interpolation, since the plane meets each grid box in a polygon with grid vertices. Write $`\alpha=\int X\ge 1/3-1/(2p)`$, $`F=\int_0^1 X(t)\cos(\pi t)\,dt`$.

The first certificate in [profile.dat](profile.dat) proves that for a number $`0\le a<1.43`$,

```math
F+a(\alpha-1/3)<.095. \tag{6}
```

Here are the details checked in `coarse` of [profile.py](profile.py). Use nine equal bins indexed from zero, denoting interval averages by subscripts. With $`Y=H_1+S`$, for $`i+j+k'=7`$ use

```math
Y_i+Y_j+(Y_{k'}+Y_{k'+1})/2\le4
```

by taking $`u=(i+t)/9`$, $`v=(j+t)/9`$, $`w=(k'+2-2t)/9`$ with uniform $`t\in[0,1]`$. Replace the cosine on each bin by its midpoint value, adding an error at most $`(\pi/4+\pi^2/24)/81`$ overall. The covariance of two bounded functions is at most the product of their oscillations divided by four by Cauchy–Schwarz, so monotonicity of $`X`$ gives the first term. Taylor's formula bounds the error in the mean cosine by the second term.

Constraint zero is the formal penalty $`-\alpha+1/3`$, whose coefficient is $`a`$. Subtract the weighted sums of the other constraints, using the displayed bin inequalities and monotonicity of $`H_1,S`$. Bound the remaining linear expression by the boxes $`[0,1]`$, setting $`S_i=1`$ at $`i<6`$. As in §5, weights are integers scaled by $`10^7`$. For the trigonometric bounds throughout the checker use $`3.1415926<\pi<3.1415927`$ and the alternating Taylor polynomials through terms numbered nine and ten starting at zero, bounding each term separately.

Integration by parts gives

```math
F=\sum_{i=0}^{p-1}(x_i-x_{i+1})
\int_{i/p}^{(i+1)/p}p\frac{\sin(\pi t)}\pi\,dt.
```

The function being averaged, $`\sin(\pi t)/\pi`$, is one-Lipschitz. Replacing each average by the right endpoint value costs at most $`1/(2p)`$ overall. Hence

```math
F_p\le(F+1/(2p))\frac{\pi/p}{\sin(\pi/p)}
  \le\frac{.095+(1+a)/(2p)}{1-(\pi/p)^2/6}<.14
```

for $`p\ge31`$, contradicting (3).

## 4. Truncating to bounded size

For $`k\ge30`$ we improve $`l\le 2k+1`$ to $`l\le k+9`$. Write $`t=l-k`$ and assume $`1\le t\le k+1`$. Put $`b=k+2-t`$ and $`\Delta=\sum_{i=0}^{b-1}(1-x_i)`$. The block of ranks from $`b`$ to $`l-1`$ has length $`2(t-1)`$ and center $`k+1/2`$. Its mean is at most $`7/18`$ when nonempty. Indeed taking three copies of the block, the [even-length permutations](../../coprime-thirds/rank.md#3-packing-when-all-rows-have-long-positive-parts) group them into triples of index sums $`3k+1`$ or $`3k+2`$, so use (5). As in §3, the last $`2(b-1)`$ entries cost at most $`2\beta\Delta`$, and the remaining $`t-1`$ entries beyond the block cost at most $`1/5`$ each. Thus

```math
k+1/3\le M\le k+1-(t-1)/45-(7/31)\Delta.
```

Also for $`b-(t-1)\le i<b`$ among nonnegative indices, (5) gives $`x_i+2x_{l-1}\le7/6`$. Therefore $`\Delta\ge(7/30)\min(t-1,b)`$. This excludes $`t\ge31`$ immediately. For $`10\le t\le30`$ the expression

```math
(t-1)/45+(49/930)\min(t-1,32-t)
```

is greater than $`2/3`$ at both endpoints and is concave. This also contradicts the displayed bounds.

For such $`k\ge30`$ retain only

```math
y_i=x_{o+i},\qquad 0\le i<3K+1,\qquad K=16,\quad o=k-K.
```

The list retains exactly $`L=K+t`$ initial entries at least $`1/5`$, and (5) applies with rank sum $`3K+1`$. Write $`\delta=\sum_{i<o}(1-x_i)`$, $`M'=\sum y_i`$ and $`T`$ for the sum of the final $`2o`$ omitted entries. The two entries in each omitted pair have to be bounded together. For $`1\le t\le9`$ the preceding mass bound gives $`\Delta\le62/21`$. For $`t=0`$ take $`b=k`$ and $`\Delta=\sum_{i<b}(1-x_i)`$. Pairing $`i=1,\ldots,k-1`$ as in §3 leaves three tail entries at most $`1/5`$ apiece. This gives $`M\le k+3/5-(7/31)\Delta`$ and the same bound for $`\Delta`$.

In either case $`b-o\ge9`$, so $`9(1-x_o)\le\Delta`$ and $`x_o>13/24`$. For $`1\le i\le o`$ and $`c=p-2i`$ or $`p-2i+1`$, having $`x_c\ge1/12`$ would force $`2x_i+x_c>7/6`$, contrary to (5). Thus $`x_c<1/12`$ and the stronger branch of (5) gives $`x_c\le(2/11)(1-x_i)`$. Together the pairs give

```math
T\le\frac4{11}\sum_{i=1}^o(1-x_i)\le\beta(\delta+1-y_0),\qquad
M'\ge K+1/3+\delta-T.
```

Consequently

```math
M'\ge K+1/3-\beta(1-y_0),\qquad
E\le\sum_{i\ge K}y_i+\frac{12}{19}(M'-K+2/3-y_0). \tag{7}
```

## 5. Finite bound

Run `python3 -IB rank.py` and `python3 -IB profile.py` using [rank.dat](rank.dat) and [profile.dat](profile.dat) in the same folder. There are 96 rank checks, the continuous estimate of §3 and 310 remaining profile checks.

For $`k<30`$ we have $`p=13,19,31,37,43,61,67,73,79`$. Use $`K=k`$, $`L=l`$, $`y=x`$ and let $`i`$ range from zero through $`3K`$. In these cases use the mass in (3), and also the Fourier restriction for $`p=13,19`$ with each coefficient replaced by its rational upper bound from §3. The objective is $`\sum_{i\ge K} y_i`$. For the truncated cases of §4 instead use the mass and objective given by (7).

For each choice of $`K,L`$ above, the remaining rows of [profile.dat](profile.dat) cover all cases for the count of entries at least $`1/12`$, from $`L`$ through $`3K+1`$. Each line begins with $`K,L`$ and a closed interval $`[u,v]`$ of possible counts. This gives four successive boxes for the variables

```math
[1/5,1],\quad[1/12,1/5],\quad[0,1/5],\quad[0,1/12]
```

of lengths $`L,u-L,v-u,3K+1-v`$. Use monotonicity and (5) on triples of rank sum $`3K+1`$ with median index $`<L`$. Use the first inequality when the largest index is $`<u`$, the second when it is $`\ge v`$, and the third in between.

The rest of each line gives constraint indices and nonnegative integer weights. Subtract from the objective the indicated left minus right sides multiplied by their weights divided by $`10^7`$. Bounding the residual expression by the boxes alone proves (2) in every case.
