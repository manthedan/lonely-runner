# Equal rounded relations at two frequencies

[Statement](README.md) · [Applications](applications.md)

## 1. A finite second moment

Use the labels and primitive relations of [the statement](README.md#1-a-progression-bound). For now assume only $`|b|,|c|\le H`$, and let

```math
W=\sum w,\qquad D_m=\sum_{c/u\,\mid\, m} w\qquad(m\ne0),
```

using sums over records. Take $`1\le T\le X`$ integral and any nonempty $`S\subseteq\{0,\ldots,T-1\}`$. For each $`r\in S`$ choose $`j_r`$ with

```math
j_rY\equiv r\bmod X,\qquad k_r=(j_rY-r)/X. \tag{4}
```

This is possible since $`X,Y`$ are coprime. All choices of the $`j_r`$ are allowed, fixed across records.

For each record separately, group $`S`$ into classes $`A`$ in any way such that within each class the phases

```math
j_r z/x\bmod1
```

belong to a common closed arc of length at most $`\Delta`$, where $`0\le\Delta\le1`$. Define

```math
P=\sum_A \left(\frac{|A|}{|S|}\right)^2,\qquad
K=1+\left\lfloor H\left(\frac{T-1}{X}+\Delta\right)\right\rfloor.
```

Thus $`P`$ depends on the record. The classes need only partition the set of indices and may use overlapping arcs.

**Lemma 2.** We have

```math
\sum w P\le
  K\left(\frac W{|S|}+
  \frac1{|S|^2}\sum_{\substack{r,s\in S\\r\ne s}}D_{r-s}\right). \tag{5}
```

To prove it, fix a record and choose integers $`l_r`$ lifting the phases to the indicated arcs, so $`j_r z/x-l_r`$ lies in an interval of length at most $`\Delta`$ common to the class. The integers

```math
B_r=a j_r+b k_r+c l_r
  =-b r/X-c(j_r z/x-l_r)
```

take at most $`K`$ distinct values in that class. Hence there are at least $`|A|^2/K`$ ordered pairs in the class with $`B_r=B_s`$, including equal indices.

Put $`f=c/u`$. This is integral because $`u\mid c(z/G)`$ and $`(u,z/G)=1`$. At an equality we have

```math
a X+bY=-f(z/G),\qquad
a(j_r-j_s)+b(k_r-k_s)=-c(l_r-l_s).
```

Both right sides vanish modulo $`|f|`$. The determinant of the two rows of coefficients is $`s-r`$ by (4). Thus $`f`$ divides both $`a(s-r)`$ and $`b(s-r)`$. As $`(a,b,f)=1`$, we get

```math
f\mid r-s. \tag{6}
```

For different indices this equality therefore costs at most $`D_{r-s}`$ in weight. The diagonal costs $`|S|W`$. Summing over records gives (5).

Under (1) and (2) in the statement, if $`T`$ is bounded by a fixed power of $`N`$, then

```math
D_m\lesssim 1/H\qquad (1\le |m|\le T).
```

Indeed sum (2) over those divisors of $`|m|`$ that occur as $`|f|`$. There are subpower many, all of size $`\asymp_*H`$. Thus whenever also $`|S|\ge H`$,

```math
\sum wP\lesssim H^{-1}+T/X+\Delta. \tag{7}
```

The polynomial bound concerns the *length of the residue range*. The integers $`j_r`$ and the speeds themselves can have any size.

## 2. Choosing the frequencies for a progression

For Theorem 1 set

```math
\sigma=\delta/(d+2),\qquad \Delta=K_0 N^{-\sigma},\qquad
T=\lceil H V N^{(d+1)\sigma}\rceil,
```

where $`K_0`$ is a sufficiently large constant depending only on $`d`$. For large $`N`$ these parameters satisfy $`0<\Delta\le1`$, $`1\le T\le X`$ and $`T/X\le2 N^{-\sigma}`$. Also $`T`$ is polynomially bounded by the hypotheses.

Set $`L_0=1`$. For all $`0\le r<T`$ use (4) and partition the tuples

```math
(j_r p_i/x\bmod1)_{i=0}^d
```

into boxes of width at most $`\Delta/((d+1)L_i)`$ in direction $`i`$, by equal subdivisions of each unit interval using the ceiling of the reciprocal width. This takes at most

```math
V\left(\frac{2(d+1)}{\Delta}\right)^{d+1}
```

boxes. Choosing $`K_0\ge 2(d+1)`$, some box contains a set $`S`$ of at least $`H`$ indices.

For any $`z\in\mathcal P`$ fix one representation. The phases $`j_r z/x`$ for $`r\in S`$ all lie on an arc of length at most $`\Delta`$ by adding the lifted coordinate intervals with their signed integer coefficients. Take just one class on these records so that $`P=1`$. Equation (7) proves (3).
