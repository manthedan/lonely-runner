# Short-path recovery at the weighted threshold

[Main results and proof index](README.md)

**Theorem.** Write

```math
b_*=\frac{5+2.973012+2.820075+2.71739}{5}=2.7020954.
```

The [central-score theorem](../central-unbounded/polynomial.md#1-statement) and the [raw interval theorem](../central-unbounded/README.md#2-a-raw-estimate) hold for $`D>N^{b_*+\xi}`$ for every fixed $`\xi>0`$. In particular one may take $`D\ge N^{2.7021-o(1)}`$. The raw comparison permits arbitrary restrictions on triples at these heights, and no election. Both results allow arbitrary speed sizes.

We use the [seven-row cutoff](../central-unbounded/shorter.md) through its path matrix construction. A refinement of the last comparison allows applying the first schedule of [the weighted determinant argument](../ordered-slots/sparse.md#1-the-initial-schedule-and-the-fixed-graph). The price of sparse incidence is measured on the smaller side of the matrix.

## 1. Parameters

Put $`d=b_*+\xi`$ with $`0<\xi<.001`$ and $`\Delta=3-d<.3`$. Suppose a large light family exists as in [the path alternatives](../central-unbounded/shorter.md#1-the-path-alternatives). Repeat §§1–3 there with this $`d`$. These steps only require $`1-\Delta>1/2`$ for the dichotomy and $`d>2`$ for the initial pair-height comparison. At a one-step matrix choose the moving roles in the order with $`r\ge s`$. The two-step order is unchanged with $`r=s`$. All local bounds in §3 there follow in this order by using either path direction. Thus we have the [matrix hypotheses](../central-unbounded/matrix.md#1-statement) before the displayed obstruction there. Keep the notation

```math
\begin{gathered}
r\ge s\ge 1-\Delta,\quad 2t+1-s\le \Delta,\quad
p\le r-t,\quad q\le s-t,\qquad A=(p+q)/2,\\
m=d-2+2g+R,\qquad m\ge3(1-\Delta),\qquad m-2A\ge1-\Delta.
\end{gathered} \tag{1}
```

The middle inequality on $`t`$ is (5) in the path alternatives. For one step $`R=p+q`$ and $`g\ge t`$. For two steps $`p=q=R\le s-t`$ and $`2g\ge s+t`$, by (4) there and $`\delta_z\le\delta`$. In particular $`0<A\le r-t`$. All limits use the original base $`N`$.

The [denominator load bound](../central-unbounded/matrix.md#2-controlling-denominator-loads) of exponent $`l=r-2t-(2p+q-m)_+`$ applies, followed by the common column degree selection through (5) of that proof. The following useful inequalities hold:

```math
\begin{aligned}
  2p+q-m &\le \Delta-3t,\\
  q-l+2t &\le \max(3t,\Delta)<.45,\\
  4A-m-r+2t &\le (3-d)s-2t.
\end{aligned} \tag{2}
```

For one step the first bound follows from $`p\le1-t`$ and $`g\ge t`$, and for two steps use $`2R\le2s-2t`$ and $`2g\ge s+t`$. The second follows from the first and $`q\le r-t`$, $`2t\le\Delta`$. For the last, (5) in the path argument gives $`4A-m-r+2t\le\Delta-(1-s)-2t`$.

We will compare with the parameters

```math
N'=N^s,\qquad \alpha'=1-t/s,\qquad
\mu'=d,\qquad L'=1+2\alpha'-d. \tag{3}
```

Every local test of [the mixed order calculation](mixed-orders.md#3-the-permissible-local-tests) at threshold $`f`$ transfers as follows. If the cumulative exponent of the earlier primes measured to base $`N'`$ is $`U`$ and $`d+U> f\alpha'`$, then

```math
m+sU-\tfrac1{10}|p-q|>f A \tag{4}
```

for every $`2.6\le f\le3`$ satisfying that hypothesis. In fact put $`e=A-(s-t)`$, so $`e\le(r-s)/2`$ and $`|p-q|\le r-s+2|e|`$. For one step

```math
m\ge ds+(d-2)(1-s)+2e.
```

For two steps $`e\le0`$ and we have the stronger $`m\ge ds+(d-2)(1-s)+e`$. Thus the left side of (4) minus its right side exceeds

```math
(d-2.1)(1-s)+(2-f)e-.2|e|\ge0
```

since $`d>2.70`$ and $`e\le(1-s)/2`$. In particular one can choose a common effective exponent at each step strictly above $`f A`$ and below $`3A`$ for all the local tests with threshold $`f<3`$.

## 2. The missing label comparison

Take a fixed number $`n\ge2`$ of row positions and a common column. Use product weights of the scaled entries $`f_{ij}`$ after selection in [the matrix argument](../central-unbounded/matrix.md#3-a-family-of-columns-with-one-extra-residue). A positive fraction will mean weight $`\gg N_{\mathrm{col}}D_0^n`$ with its notation. Suppose on such a fraction we can omit one row, record data with at most $`N^{S+o(1)}`$ possibilities given the other $`n-1`$ row labels, and recover a bounded list for the missing slope divided by one reference slope modulo a common product $`P`$ of auxiliary primes, $`[P]=u`$. The record must depend only on the other labels and column. Recovery is allowed to use the missing label. Require all slopes involved to be units at $`P`$, and $`(P,M)=1`$ for the block concerned. The modulus one is allowed.

Then

```math
u>4A-m-r+2t\quad\Longrightarrow\quad s\le nt+S. \tag{5}
```

As in [the grouping proof](../central-unbounded/matrix.md#3-a-family-of-columns-with-one-extra-residue), retain one normalized residue for each group and each missing label, at a bounded loss. Here a group specifies the $`n-1`$ nonmissing labels and the record. There are at most $`N^{(n-1)r+S+o(1)}`$ groups and their total reference weight is at most $`N_{\mathrm{col}}(2D_0)^{n-1}`$. Thus one group has reference weights $`c_j\le1`$ of sum

```math
B\ge N^{s-(n-1)t-S-o(1)}
```

and retains pivot weights $`F_{ij}`$ of sum $`\gg D_0`$ in every contributing column. Every pair of columns gives at common retained pivot rows the same prescribed quotient residue modulo $`P`$ as at the reference row.

Now apply the [short quotient estimate](../central-unbounded/matrix.md#4-short-quotients) with $`\theta=1/2`$. Indeed $`r>2t`$, $`q-l+2t<.45`$ and $`.5<m/3`$ by (1)–(2). Its proof uses the strict lower bound on $`u`$ in (5) and the denominator load estimate, with no restriction on $`n`$. For each contributing column $`j`$ let $`R_j`$ be the reduced slope of the **fixed reference row** there. Exclude pivot entries with

```math
(a_{ij} b_{ij},\operatorname{num}(R_j)
\operatorname{den}(R_j))\ge N^\gamma
```

for sufficiently small fixed $`\gamma>0`$. The local bound costs $`o(D_0)`$ at every column. Cauchy on the pivot rows and the short quotient estimate leave weight at least $`B^2 N^{r-2t-o(1)}`$ on row and column pairs $`(i,j,j')`$ with pivot quotient short, counting weight $`c_j c_{j'}F_{ij}F_{ij'}`$.

At every such pair the pivot quotient equals $`R_j/R_{j'}`$ over the rationals. They agree modulo $`M`$, and at $`L>1`$ up to relative error $`O(1/L)`$ in the reals. The cross difference is bounded by $`N^{2A+1/2+o(1)}/L`$ and divisible by $`M`$, forcing zero by (1). Thus knowing $`i,j`$ fixes

```math
(a_{ij}/b_{ij})/R_j=(a_{ij'}/b_{ij'})/R_{j'}.
```

As in [the reference comparison](../central-unbounded/matrix.md#5-comparing-through-one-column), this bounds $`R_{j'}`$ and then $`j'`$ to at most $`N^{2\gamma+o(1)}`$ choices by divisibility, the gcd exclusion and the key condition at the reference row. Therefore

```math
B^2 N^{r-2t-o(1)}\le 2B D_0 N^{2\gamma+o(1)}.
```

Let $`\gamma`$ decrease to zero and use $`[D_0]=r-t+o(1)`$ to prove (5).

In particular $`L'\ge0`$. Otherwise by (2) apply (5) to two arbitrary rows with $`P=1`$, no record, contradicting $`s>2t`$.

## 3. The schedules

Put $`t'=1-\alpha'=t/s`$. If the cumulative exponent of the primes is greater than $`L'`$ to base $`N'`$, and the record costs at most $`S'`$ to that base, (2) and (5) give

```math
1\le nt'+S'. \tag{6}
```

Use the thresholds of [the local tests](mixed-orders.md#3-the-permissible-local-tests) and

```math
c_6=\frac{611844975235}{205569990094},\qquad
c_7=\frac{56309911777265}{19901404710906},\qquad
c_8=\frac{296633}{108417}.
```

In the following table the range applies to $`d/\alpha'`$. Write $`[z]'=z\alpha'-d`$ **only in the table**. Add $`j\epsilon`$ to the $`j`$-th cumulative exponent for a sufficiently small fixed $`\epsilon>0`$. The cost $`S'`$ is the sum of each prime exponent, given by successive differences, times its displayed number of residues.

| Range | Cumulative exponents to base $`N'`$ | Residues | $`n`$ |
| --- | --- | --- | ---: |
| $`\le f_8`$ | $`[f_8]', [f_7]', [f_6]', L'`$ | $`5,4,3,2`$ | 11 |
| $`(f_8,c_8]`$ | $`[f_7]', [f_6]', L'`$ | $`4,3,2`$ | 10 |
| $`(c_8,c_7]`$ | $`[c_7]', [c_6]', L'`$ | $`4,3,2`$ | 9 |
| $`(c_7,c_6]`$ | $`[c_6]', L'`$ | $`3,2`$ | 8 |
| $`(c_6,\infty)`$ | $`L'`$ | 3 | 6 |

Here are the details of the transfer from the [initial schedule](../ordered-slots/sparse.md#1-the-initial-schedule-and-the-fixed-graph). In the first two rows use [the eleven- and ten-label recovery](../simultaneous-roots/lift.md#3-one-fewer-label-at-every-step) with $`f_6,f_7,f_8`$ as here. At the initial test in the first row the nine-position assertion applies since $`d/\alpha'>2.672`$. In the last three rows use [the larger-ratio schedules](../three-omissions/recovery.md#5-larger-ratios-of-exponents). Every test at a later stage has the required strict margin above its threshold from the preceding primes. The conversion (4) thus supplies the corresponding local hypothesis in every case, even if $`d/\alpha'`$ itself is large.

For precision, begin with an arbitrarily long fixed ordered sample of neighboring row labels at one column, with product weights. The total weight summed over columns is comparable to $`N_{\mathrm{col}}D_0^{\text{sample length}}`$. Delete the exceptional tuples for packing and the radial restrictions on all required subtuples, as in [the mixed local tests](mixed-orders.md#3-the-permissible-local-tests). Repeated labels have negligible relative weight since $`D_0`$ grows by a fixed power. At each stage construct all the local lists using the actual earlier projective classes. By averaging choose one prime of the prescribed power, distinct from the previous primes, excluding divisors of the block modulus, slope numerators and denominators and the nonzero evaluations needed for the tests on the sample. Here use the integral representatives of polynomial height as in the cited recoveries. There are boundedly many exclusions per sample at this fixed power, so this costs a negligible fraction. Repeating a fixed number of times gives a common sequence of primes.

Thin to a homogeneous block by finite Ramsey as in the recovery arguments and fix the positions and the finite choices of rules at constant cost. Discarding sample positions outside the required $`n`$ costs at most $`(2D_0)^{\text{sample length}-n}`$ in weight by summing first over those positions. Hence there remains a positive fraction in the sense of §2. Use [the exterior missing convention](../fourth-stage/recovery.md#2-the-record-and-the-missing-position) throughout. In particular the slides and padding in the recoveries allow one final missing label and the record is made from the other labels and the column, after fixing the rule and positions. A reference in the final recovered set is present at every prime. The earlier recovered classes suffice to construct the local lists at each later step. Thus the bounded-list conclusion is precisely the normalized residue hypothesis of (5), by CRT. No estimate requiring a lower bound on individual positive weights has been used.

Finally let $`\epsilon`$ decrease to zero in (6). Put $`C=f_6+f_7+f_8`$ and $`F=f_6+f_7`$. In the first row

```math
1\le 11t'+2L'+C\alpha'-3d
  =1+5(b_*-d)-(C-7)t'<1.
```

In the remaining rows the limiting right sides are bounded respectively by

```math
\begin{gathered}
6+F-4d+(6-F)(1-d/c_8),\\
6+c_6+c_7-4d+(5-c_6-c_7)(1-d/c_8),\\
6+c_6-3d+(4-c_6)(1-d/c_6),\qquad 9-3d.
\end{gathered}
```

These decrease in $`d`$ and are strictly below one already at $`2.70`$, as in [the exact estimates](../ordered-slots/check_bounds.py). This excludes the large light family. The list and entropy conclusions of [the polynomial proof](../central-unbounded/polynomial.md) now apply. The [raw interval comparison](../central-unbounded/charge.md#1-two-charges-on-individual-triples) then gives the other assertion.
