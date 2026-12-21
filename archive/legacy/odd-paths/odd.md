# A path from a row to a bin

[Main results and proof index](README.md)

[Main result](README.md) · [Graph data](setup.md)

We use (1) and (2) of [the setup](setup.md), assuming $`f=0`$,
and put $`e=[\ell]\le s`$. We rule out the data if, for some fixed
integer $`k\ge1`$, the following four numbers are negative.

```math
b+e-2ks,\qquad e+(k+1)s-1,\qquad
(2k+1)s-1-b,\qquad b+3e+2s-2. \tag{4}
```

## 1. Counting the paths

Follow [the repeated path rules](../square-root-grid/paths.md#6-repetition-and-recovery)
on the surviving copies in (2) for $`k`$ double steps and one more
forward edge. Use $`\tau_t=R_t t`$ and $`\sigma_w=(w+j_w)/B_w`$.
The number of paths is $`\gtrsim K L^{2k}\ell`$. Indeed each double
step offers $`\gtrsim L^2`$ choices as there, and the last forward
choice offers $`\gtrsim\ell`$, imposing the usual condition that its
label $`u`$ have only subpower gcd with the product of previous
reverse labels.

Each path gives a record of the two endpoint copies $`t,w`$ and
integers $`A,D,C`$ with

```math
A\asymp_* S^{k+1},\qquad D\asymp_* S^k,\qquad
|A\tau_t-D\sigma_w-C|\lesssim R S^{k+1}/X,\qquad
(A,D,C)\lesssim1. \tag{5}
```

Here $`A,D`$ are the forward and reverse products. At the last
step with label $`u`$ and branch $`J`$ we multiply the previous first
coefficient by $`u`$, leave $`D`$ unchanged and update the last
coefficient $`C_0`$ to $`u C_0+D J`$. This keeps the gcd subpower.

For fixed record and reduced labels on all edges, each of the $`k`$
intermediate rows costs $`\lesssim R^2`$ choices. Indeed with
$`A_i,D_i`$ the products through $`i`$ double steps one has

```math
\begin{aligned}
  \|D_i\tau_{t_i}-A_i\tau_t\|&\lesssim D_i R/X ,\\
  \|(A/A_i)\tau_{t_i}-(D/D_i)\sigma_w\|&\lesssim (A/A_i)R/X.
\end{aligned}
```

The product of either error bound with the opposite coefficient
at $`t_i`$ is $`\lesssim R S^{k+1}/X=o(1)`$ by (4),
and $`(D_i,A/A_i)\lesssim1`$. Thus the
[recovery argument](../square-root-grid/paths.md#3-path-rules)
applies as stated. Reduced labels cost subpower by divisors, and
the bin features $`B_w`$ cost only subpower since $`f=0`$. Altogether
there are $`\gtrsim K S^{2k}\ell`$ distinct records.

## 2. The plane case

Write $`J_0=h\ell^2`$ for the bin count bound, ignoring subpowers.
At fixed endpoints use the symmetric window for all integer triples
from (5), with only the upper bounds and no gcd restriction.
Rank at most one costs $`\lesssim1`$ actual records per pair.
Rank three costs $`\lesssim R S^{3k+2}/X`$ by volume as in
[the equal-sided count](../square-root-grid/paths.md#2-the-endpoint-bound).
Their total costs divided by the required count are bounded up
to subpowers by

```math
\frac{h\ell}{S^{2k}},\qquad
  \frac{\ell S^{k+1}}{N},
```

so both are negligible by (4).

In rank two select a dyadic band $`g`$ of the number of points
of the window, retaining the same lower bound on records.
Put $`P=S^{2k+1}/g`$. The number of contributing pairs satisfies

```math
\#\{(t,w)\}\gtrsim K\ell P/S,\qquad
P\lesssim h\ell S. \tag{6}
```

The last inequality uses at most $`\lesssim K J_0`$ pairs.
The projection to $`A,D`$ has rank two, since
$`R S^{2k+2}/X`$ saves a power by (4).
Triangulate in the coordinates

```math
A/S^{k+1},\qquad D/S^k,\qquad (A\tau_t-D\sigma_w-C)X/(R S^{k+1})
```

as in the equal-sided count. One triangle has area $`\lesssim1/g`$.

Use the primitive integer normal to the plane, writing its
relation as $`A a_0-D b_0-C\Delta=0`$, $`\Delta>0`$. Taking the
cross product of the two original triangle differences and
dividing by its content gives, by expanding the three minors,

```math
1\le\Delta\lesssim P,\qquad
|\Delta\tau_t-a_0|\lesssim RP/X,\qquad
|\Delta\sigma_w-b_0|\lesssim R S P/X. \tag{7}
```

These bounds use sides $`S^k`$ and $`S^{k+1}`$ respectively when
estimating the last two errors. In particular $`\|\Delta w\|\lesssim LP/X=P/Y`$ up to the same subpower convention.

Let $`c_d`$ count row copies used by at least one actual record in
these pairs with $`\Delta=d`$. Write $`D_d`$ for the number of bin
copies with $`\|d w\|\lesssim P/Y`$, choosing enough slack in this
bound. We have

```math
\#\{(t,w)\}\le\sum_{d\lesssim P} c_d D_d,\qquad
\sum_{d\lesssim P} c_d^2\lesssim R^2 K P N^{-c}. \tag{8}
```

Indeed $`RP\lesssim K`$ by (6). Group the copies at $`R_t=r`$,
apply Cauchy over $`r\asymp_* R`$ and the divisor bound at $`d r`$,
and then (1) at $`Z\asymp_* RP`$ as in [the compression](setup.md#2-compressing-a-row-divisor).
Decrease $`c>0`$ as necessary.

## 3. The bin discrepancy and the mean

For some nonnegative $`E_d`$ we have

```math
D_d\lesssim J_0 P/Y+E_d,\qquad
\sum_{d\lesssim P} E_d^2\lesssim J_0 P. \tag{9}
```

Indeed $`P/Y\lesssim\ell S/N`$ saves a fixed power. Majorize the
distance condition by a periodic smooth bump of width
$`\eta\asymp_*P/Y`$, dilated from a fixed function. The constant
term costs $`\lesssim J_0 P/Y`$. For the rest put
$`F(n)=\sum_w e^{2\pi i n w}`$ over bin copies. The Fourier
coefficients at nonzero $`j`$ are bounded by
$`O(\eta(1+|j|\eta)^{-4})`$. Thus by weighted Cauchy we may take

```math
E_d^2\ll \eta\sum_{j\ne0}
(1+|j|\eta)^{-4}|F(jd)|^2.
```

The bin representatives come from a partition into $`\asymp_*Y`$
equal cells with subpower copy multiplicity, choosing their centers
as representatives. Consequently
$`\sum_{|n|\le T}|F(n)|^2\lesssim (T+Y)J_0`$ by orthogonality over
a full period of the absolute square. Sum at $`n=jd`$, using the
divisor bound for $`j`$ of polynomial size and the trivial bound
$`|F|\lesssim J_0`$ for the tail past a sufficiently large fixed
power. Since $`d/\eta\lesssim Y`$, dyadic summation proves (9).

By (8), (9) and Cauchy the errors cost
$`\lesssim R\sqrt{K J_0} P N^{-c/2}\lesssim (K\ell P/S)N^{-c/2}`$.

For the means we use the primitive normalization in (7).
At a given row copy count the possible $`d`$ by the pairs
$`(\Delta,a_0)`$ there. If these span two dimensions their number
is $`\lesssim R P^2/X`$ by area. If they span just one, all
fractions $`a_0/\Delta`$ have the same reduced denominator $`q`$.
The relation with any one of the actual records at that pair
implies $`q D b_0\equiv0\bmod\Delta`$. Also
$`(\Delta/q,b_0)=1`$ by primitivity, since $`\Delta/q=(\Delta,a_0)`$.
It follows that $`\Delta/q\mid D`$, so there are $`\lesssim S^k`$
possible $`\Delta`$. This argument needs the nonzero coefficient $`D`$
from (5). Hence the mean cost divided by $`K\ell P/S`$ is at most

```math
\lesssim\frac{\ell S}{N}\left(\frac{R P^2}{X}+S^k\right)
  \lesssim\frac{h\ell^3 S^2}{N^2}
  +\frac{\ell S^{k+1}}{N}.
```

Here we used (6) and $`RS\asymp_* L`$. Both terms save powers by
(4), contradicting (6).
