# A modular consequence at 2.708

[Main results and proof index](README.md)

Use the [general lifting theorem](../modular-lifts/descent.md#1-statement-and-strategy) with the updated estimates in [the fourth stage](../fourth-stage/modular.md). Its conclusion holds for

```math
\mu\ge 2B-(4-\beta_*)r,\qquad
\beta_*=2.708,
```

when $`r>0`$. For $`r=0`$ keep a strict inequality as in the previous theorem. In particular all the box and order applications there hold with the smaller exponent, keeping the fixed margins. We give the proof as a separate application of [the dense endpoint argument](triples.md).

## 1. The only difficult range

The cases $`\mu=+\infty`$ and $`r=0`$ are already covered. Use $`N^r`$ as the size parameter, so exponents are all divided by $`r`$. Thus

```math
u\ge v,\qquad u+v\ge2,\qquad B=2+e,\qquad
\nu=\mu-2e\ge2.708,\qquad e\ge0.
```

We may assume $`\nu\le b=2.709974204\ldots`$ by the previous theorem. Retain a dense graph on dyadic bands of reduced numerator and denominator exponents $`p,q`$, with $`E=p+q\le B`$. All slopes are rational units, and row and column labels are distinct units in each list. Put $`L=2E-u-\mu`$. For $`L<0`$ use [direct comparison](../modular-lifts/descent.md#4-comparing-two-columns).

Let

```math
S(t)=2t+\sum_{k=6}^8\min\{t,(c_k-\nu)_+\}\quad(t\ge0).
```

The [old descent invariant](../fourth-stage/modular.md#3-descent) holds if $`u\ge1.01`$. Indeed $`L\le3-\nu-(u-1)`$ and

```math
v-S(L)\ge u-S(3-\nu)
  =u-1-5(b-\nu)>0.0001.
```

The local estimates continue to hold since $`\nu>2416/893`$ and $`\nu+1/2>(9/8)\rho_7`$, with $`\rho_7=82418/29689`$. This checks the first threshold as in the [old determinant calculation](../fourth-stage/modular.md#2-local-equations). All subsequent thresholds are unchanged, including the packing requirements since $`u\ge1`$. The invariant persists through descent. Thus we can assume

```math
0.99\le v\le u\le1.01.
```

## 2. If a six-slot relation concentrates

If necessary pass to subsequences and interchange the two sides, inverting the rational slopes. Thus $`u,v`$ now denote the exponents in this orientation and may occur in either order, and $`L`$ is computed in this orientation. Suppose at some fixed bounded degree there are $`N^{6u-o(1)}`$ ordered row tuples each with a nonzero homogeneous equation on the six slopes valid on $`N^{v-o(1)}`$ common columns. We produce the required lift.

As in [the repetition argument](triples.md#2-no-concentration-on-six-slots), choose active supports with bounded lists depending only on the six labels, and enlarge the tuple to $`m=6H`$ for a large fixed $`H`$. We obtain $`N^{mu+v-o(1)}`$ incidences with an entire partite grid of active equations. Prepare [the projective records](../modular-lifts/descent.md#2-projective-records), as follows. Again $`L<0`$ allows direct comparison. Thus take $`L\ge0`$.

Put $`t=1-u`$ in this orientation, so $`|t|\le0.01`$ and $`v\ge1+t`$. Use four, three and two recorded residues in the successive stages, with the usual small increasing margins. Stop at the first nominal cutoff reaching $`L`$. Take nominal cumulative exponents

```math
\min\{L,c'_7-\nu\},\qquad \min\{L,c'_6-\nu\},\qquad L,
  \qquad c'_7=2.8338,\quad c'_6=2.9815.
```

Indeed for the two-omission step on $`k=7,6`$, use $`\delta=0.4949`$ and keep the original $`E\le 2+e`$. The packing inequality $`2\delta<u`$ holds in both orientations. With the width-160 determinant counts of [the fourth stage](../fourth-stage/recovery.md#1-two-omitted-positions-on-six-rows) the new threshold required is

```math
\frac{kDn-(2+0.4949)M_k}{w-M_k}
  =c_k+0.0051\frac{M_k}{w-M_k}<c'_k.
```

The coefficient of $`e`$ uses $`2w>kDn/2+M_k`$ as in the previous determinant. These thresholds suffice since the local proof takes simultaneous systems on a whole fixed block.

For $`L\ge0`$ the new cost including sufficiently small margins is less than

```math
6+c'_6+c'_7-4\nu+2t+0.00005\le0.9834+2t.
```

As in the repetition proof, the first step recovers an arbitrarily long fixed subblock in the participating parts. For each later step use the [modular two-omission result](../fourth-stage/modular.md#2-local-equations) with the modified constants above, and slide on the previously recovered subblock. Thus we have (3),(4) of the projective-record proof with $`m_*=m`$ and the indicated storage. Use [the rich groups and column comparison](../modular-lifts/descent.md#3-rich-groups). The quotient is unique since $`2(E-u)\le2.02+2e`$. Thus the first descent works with $`\tau\ge v-0.9834-2t\ge0.0166-t>0`$. The new column exponent is $`v_1\ge v-\tau`$, the new total coefficient exponent is $`E_1=E-\tau`$, and the row exponent remains $`u`$. If $`L_1=L-2\tau\ge0`$ put

```math
a=\max(t,0),\qquad r'=1-a,\qquad e'=e+(2a-\tau)_+,
  \qquad \nu'=\mu-2e'=\nu-2(2a-\tau)_+.
```

Then $`E_1\le2r'+e'`$, $`u\ge r'`$ and $`\nu'/r'>2.707`$. Indeed for $`a\in[0,0.01]`$,

```math
\nu'-2.707r'\ge0.001+2.707a-2(3a-0.0166)_+>0,
```

by the two endpoints. Thus the old local determinants all apply.

Write $`C=c_6+c_7+c_8`$. For $`x\ge0`$ the old storage function with parameters $`r',\nu'`$ satisfies

```math
S'(x)=2x+\sum_{k=6}^8\min\{x,(c_k r'-\nu')_+\}
  \le 2x+C r'-3\nu'+0.001,
```

using $`0.99c_8-b>-0.001`$ and $`0.99c_7>b`$. By $`L_1\le3-\nu+t-2\tau`$,

```math
v_1-S'(L_1)
  \ge -0.011-t+3\tau+C a-6(2a-\tau)_+>0.003.
```

For $`2a\le\tau`$, use $`Ca\ge t`$ and $`\tau\ge0.0066`$. Otherwise use $`a=t>0`$, $`C>8.5`$ and $`\tau\ge0.0066`$, giving at least $`-0.011-4.5\cdot0.01+9\cdot0.0066=0.0034`$. This supplies the invariant for all further steps. Its use after the first descent requires only the bounds on $`u,E_1,\mu`$ just checked and the positive invariant itself. There is no new requirement on $`u+v_1`$. A negative $`L_1`$ gives a direct lift. The polynomial height costs are uniform by the fixed savings and bounded number of steps, with the size parameter $`N^r`$ restored.

## 3. Otherwise

If the preceding case does not occur even on a subsequence, we have six-slot nonconcentration in both orientations. For each fixed degree bound there is $`\eta>0`$ such that, outside at most $`N^{6u-\eta}`$ ordered row choices, each nonzero homogeneous equation of that degree on the six slopes holds on at most $`N^{v-\eta}`$ common columns. The transposed statement holds with $`u,v`$ exchanged, since slopes invert and the degree bound can be increased. Keep the original orientation $`u\ge v`$.

Use Sections 3–5 of [the dense endpoint proof](triples.md#3-equations-on-seven-coordinates). The following are the changes.

* We have only one anchor. In the dense counts allow distinct exponents for the two parts, writing $`N^{au+b'v-o(1)}`$ for full counts on $`a`$ rows and $`b'`$ columns. All power-mean, exceptional-tuple and pigeonhole arguments have these counts. In particular $`K`$-tuples have $`N^{v-o(1)}`$ common columns on $`N^{Ku-o(1)}`$ choices, and the resulting rational function family has $`N^{u-o(1)}`$ members. The same replacement works in the common-divisor lemma, bounding exceptional residual multiplicities by the opposite side size with a fixed power saving. The count on one parameter and $`K`$ functions there is $`N^{v+Ku-o(1)}`$, with the indicated savings. The final tensor-block count is $`N^{rs(u+v)-o(1)}`$ for the ranks $`r,s`$ in that lemma.
* Use the [modular determinant](../modular-lifts/determinant.md#2-perturbing-the-fractions) for all local estimates. The transformed gradient diagonal is $`\operatorname{diag}(1/b_i^2)`$ for reduced denominators $`b_i`$, and the signed product labels are $`a_i b_i`$ at the common column. Their individual multiplicities are subpower since the factorization of a given product leaves only subpower many reduced slopes, each determining the row at a fixed column. Thus packing works with exponent $`u\ge1`$.

* For $`e\ge1/4`$ use the order-zero determinant on every seven positions since

```math
\mu\ge2.708+2e>\rho_7(1+e/2)\ge \rho_7 E/2.
```

  Active reduction either gives a forbidden shorter support or supplies the required seven equations. For $`e<1/4`$ use the same eight-position removal and packing step as in the dense proof with $`\delta_0=0.98`$. Indeed a nonempty good collection would give

```math
\begin{aligned}
  \mu w
  &\le4Dn E+(\mu-E-\delta_0)J\\
  &\le4Dn(2+e)+(\nu+e-2-\delta_0)J
    \le4Dn(2+e)
\end{aligned}
```

  since $`J\le4Dn`$ and $`\nu\le b`$. This contradicts the large-width estimate $`\mu>(2416/893)(1+e/2)`$.
* On ten positions let $`\delta=0.2499`$. A nonempty good collection gives

```math
(\nu+2e)w\le 5Dn(2+e)+(\nu+e-2-\delta)J
```

  using $`J\le5Dn`$. As $`2W>5+0.859`$ in [the conjugate calculation](conjugates.md), this still forces $`J>0.859Dn`$ for sufficiently large fixed width. Thus the seven equations are multiaffine as before.
* In [the modular minor lemma](minors.md), the row and column labels are already units at the modulus as required. An entry of the product matrix has magnitude at most $`N^{E+o(1)}`$ instead of $`N^{2+o(1)}`$. Thus with one rank $`r\ge4`$, the other rank at least one and their sum seven, the same divisibility requires

```math
\mu\le\frac r{r-1} E\le\frac43(2+e).
```

  This contradicts $`\mu\ge2.708+2e`$.

This excludes the nonconcentration case, completing the proof.
