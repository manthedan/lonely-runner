# A modular lifting bound for unequal lists

[Main results and proof index](README.md)

## 1. Hypotheses and normalization

Use [the lifting theorem](../modular-lifts/descent.md#1-statement-and-strategy) for a dense graph of rational ratios modulo an arbitrary integer $`M\ge2`$. Write $`u,v`$ for the two size exponents, $`B`$ for the sum of the numerator and denominator bounds in exponents, and $`\mu=[M]`$. Put

```math
r=\tfrac12\min(B,u+v),\qquad t=(r-\min(u,v))_+,\qquad
H(B,u,v)=2B-1.3r+t/3.
```

Its conclusion holds if

```math
\mu\ge H(B,u,v) \tag{1}
```

for $`r>0`$, with strict inequality required for $`r=0`$. In particular, the balanced threshold is $`2.7`$ when $`B=2,\ u=v=1`$.

The cases $`r=0`$ and $`\mu=+\infty`$ already follow from direct comparison. Otherwise replace the size parameter by $`N^r`$, so that all exponents are divided by $`r`$. Write $`N`$ again for this parameter and reuse the exponent letters in these units. We have

```math
r=1,\quad u+v\ge2,\quad B=2+e,\quad
\nu=\mu-2e\ge 2.7+t/3,\quad e\ge0.
```

If $`\nu\ge2.70419`$, the [five-prime lifting theorem](../three-omissions/modular.md) already applies. Thus we may take $`0\le t\le0.01257`$.

Retain a dense subgraph in dyadic bands with sum of numerator and denominator exponents $`E\le B`$. We can take either orientation by inversion. In a given orientation call $`u`$ the row exponent and $`v`$ the column exponent. Set

```math
L=2E-u-\mu.
```

When $`L<0`$ use [direct comparison](../modular-lifts/descent.md#4-comparing-two-columns). Otherwise we seek projective records with total modulus exponent greater than $`L`$ and cost $`S<v`$.

## 2. Changes to the local estimates

Use the [modular perturbation](../modular-lifts/determinant.md#2-perturbing-the-fractions) in place of the weighted determinant in [the dense proof](triples.md#1-local-equations). The projective class modulo the earlier auxiliary product $`P`$ and the units modulo $`M`$ give the required projective class modulo $`MP`$. Put $`x=\mu+[P]`$, so $`x>E`$. The gradient diagonal is $`\operatorname{diag}(1/b_i^2)`$ for reduced denominators $`b_i`$, and the product labels $`a_i b_i`$ have subpower multiplicity at a fixed column by divisibility and the distinctness of the row residues. The good-column bound, using $`J\le kDn/2`$, is

```math
x w\le kDn E/2+(x-E-\delta)J
  \le kDn(1+e/2)+(x-2-e-\delta)J.
```

Write $`x_*=\nu+[P]`$, so $`x=x_*+2e`$. For all four values of $`k`$ the [exact comparisons](check_constants.py) give

```math
2W_k>k/2+M_k.
```

Thus the same strict lower bounds on $`J/(Dn)`$ from the dense proof apply at the same $`x_*`$ and $`\delta`$. Indeed the coefficient of $`e`$ after substituting $`J/(Dn)=M_k`$ is strictly larger on the left in the large-width limit. On removed columns with $`\ell`$ omissions the required packing condition is now $`\ell\delta<u`$. The exclusions are uniform per column, made before the primes are chosen as in the modular perturbation proof.

The counts on $`m`$ row labels and one column are $`N^{mu+v-o(1)}`$ in place of the full counts in the dense proof. There is just one anchor. We keep all the original fixed positions, so a record as there gives [the projective record conclusions](../modular-lifts/descent.md#2-projective-records) (3) and (4), with $`m_*=m`$ and the corresponding storage bound. Stop at the first nominal cumulative exponent reaching $`L`$, truncating it there, then add the usual small increasing margins to all retained cumulative exponents. When $`L=0`$ keep the first step with its positive margin.

## 3. Producing the records

First suppose there is six-slot concentration in either orientation, passing to a subsequence if needed. This means $`N^{6u-o(1)}`$ ordered row choices, each with a nonzero homogeneous rational equation of bounded degree on its six slopes holding on $`N^{v-o(1)}`$ common columns. Use this orientation. Put $`s=(1-u)_+\le t`$. For $`k=7,8`$, let

```math
f_{k-1}(s)=F(k,(1-s)/3)
  =f_{k-1}+\frac{s M_k}{3(W_k-M_k)}
```

using the notation of [the local estimates](triples.md#1-local-equations). The two slopes in $`s`$ sum to less than $`1/3`$. We have

```math
\nu<f_7(s)<f_6(s)<3.
```

Use the [six-part repetition argument](triples.md#2-six-slot-nonconcentration), with four, three and two recorded residues up to nominal cumulative exponents

```math
f_7(s)-\nu,\qquad f_6(s)-\nu,\qquad L
```

subject to the stopping rule. For the two applications of Section 2 take $`\delta`$ just below $`(1-s)/3`$, so $`3\delta<u`$ as required. This gives before margins

```math
\begin{aligned}
  S_0&\le2L+f_6(s)+f_7(s)-2\nu,\\
  v-S_0&\ge4\nu-5-f_6(s)-f_7(s)+(u-1)\\
  &\ge4\cdot2.7-5-f_6-f_7+4t/3-4s/3>0.00448.
\end{aligned}
```

Here we used $`L\le 4-u-\nu`$ and $`v\ge2-u`$.

Otherwise six-slot nonconcentration holds in both orientations, with a fixed power saving at each fixed degree. Take $`u\ge v`$, so $`u\ge1`$. Apply [the small first prime](triples.md#3-one-small-prime-before-the-ten-slot-determinant), using the local changes in Section 2. In particular $`2\delta<u`$ at the initial nine-slot step and $`4\delta<u`$ on tens. For $`0\le L\le \sigma`$ the first recovery alone suffices and $`5L<v`$. For $`L>\sigma`$ the short-projection success case uses five, four, three and two residues with nominal endpoints

```math
\sigma,\qquad f_7-\nu,\qquad f_6-\nu,\qquad L
```

subject to the stopping rule. In that case

```math
v-S_0\ge4\nu-5-f_6-f_7+(u-1)-\sigma>0.000005.
```

The alternative of a full count of failures is impossible. Indeed [the multiaffine argument](triples.md#4-keeping-the-original-seven-equations) uses seven equations listed independently of $`P`$. We thus retain $`N^{8u-o(1)}`$ eight-tuples with $`N^{v-o(1)}`$ common columns each. The [rational family and minor proof for unequal sides](../dense-endpoint/modular.md#3-otherwise) applies from this point. In detail its counts on $`a`$ rows and $`b'`$ columns have exponent $`au+b'v`$, its common-divisor and simultaneous-minor steps use six-slot nonconcentration with these respective exponents, and the product entry heights are at most $`N^{E+o(1)}`$. Hence

```math
\mu\le \tfrac43 E\le \tfrac43(2+e)<2.7+2e.
```

In every record case we can take $`v-S>10^{-6}`$ by choosing sufficiently small fixed margins.

## 4. Descent with both orientations available

Use [rich groups and column comparison](../modular-lifts/descent.md#3-rich-groups). The uniqueness estimate there holds also for $`u<1`$ since

```math
2(E-u)\le2+2e+2t<\mu.
```

The remaining argument uses $`[Q]>L`$ and the positive storage margin, so the [column reduction](../modular-lifts/descent.md#5-factoring-out-part-of-each-column) produces a dense graph of smaller height. In the current normalized units the height decreases by $`\tau\ge10^{-6}`$, with $`v-\tau\le v'\le v`$ and $`u`$ unchanged. We also have $`B<\mu`$ as needed for uniqueness of the reduced edge value.

Restore the original units, reusing the letters for the current bounds. Thus $`\tau\ge10^{-6}r`$. We can take $`B'=B-\tau`$, allowing slack in a numerator bound since the new total exponent is $`E-\tau\le B'`$. Then

```math
r-\tau/2\le r'=\tfrac12\min(B',u+v')\le r.
```

Writing

```math
H(B,u,v)=2B-(1.3-1/3)r-\min(r,u,v)/3
```

shows $`H(B',u,v')\le H(B,u,v)-1.18\tau`$. Indeed the last minimum can decrease by at most $`\tau`$. Condition (1) therefore persists with increasing margin. We may exchange the lists at any step, since this condition and the rational lift conclusion are symmetric under interchanging the labels and inverting the slopes.

If $`r'=0`$ the margin gives direct comparison. Otherwise, after renormalizing, the ratio $`(\mu-H)/r`$ increases by at least $`1.18\cdot10^{-6}`$ per step, since $`\mu`$ is fixed and $`r`$ cannot increase in the original units. After at most $`4000`$ steps this exceeds $`0.00419`$, implying the five-prime lifting condition. The proof ends earlier if direct comparison or that condition already applies. All steps restore rational lifts on dense subgraphs as in the cited column reduction. The resulting heights are polynomial. In particular the final use of the earlier theorem can take a fixed positive gap in the original units if any reduction was made, by using the normalized criterion $`\nu\ge2.70419`$ and the accumulated margin when $`r`$ is small. Explicitly if $`r`$ has fallen below $`10^{-4}`$ of its initial value, the first step's margin alone exceeds $`0.00419r`$ by a fixed positive amount. Otherwise the fixed separation between $`2.70419`$ and the five-prime exponent suffices.

## 5. Box and order consequences

Use $`\beta=2.7`$, $`\lambda=1.3`$. For [the two-list box argument](../modular-lifts/boxes.md#1-two-lists), write $`B=p+q`$ for the sum of the two ratio bounds. Write $`a=1-\rho_L`$, $`b=1-\rho_R`$ for lower bounds on the two support exponents after the multiplicity selection there. The sufficient strict modulus test is now

```math
[M]>H(B,a,b). \tag{2}
```

Indeed $`H`$ is nonincreasing in either support exponent by Section 4. Thus the lifting step applies, and the rational box argument is unchanged. In particular when $`a=b`$ there is no imbalance term and the full one-list test becomes

```math
M\ge N^{\beta\theta+\lambda(\theta+\rho-1)_++\xi}.
```

All the sharp coefficient and effective-size conclusions in Sections 2–4 there apply with this $`\beta`$, since the enlargement proof only needs $`\beta>2`$.

For [the additive-order test](../modular-lifts/boxes.md#5-arbitrary-additive-orders) the sufficient order bound is $`d_v>N^{\beta+\xi}r_v^\lambda`$ at residue multiplicity $`r_v`$. To check its lifting step use the notation there, with multiplicity exponents $`\rho,\rho'`$ and common-order losses $`s,s'`$. Set

```math
a=1-\rho-s,\quad b=1-\rho'-s',\quad
B=2-s-s',\quad \Delta=\rho-\rho'+s-s'.
```

Then $`r\ge(a+b)/2`$ and $`\min(r,u,v)\ge\min(a,b)`$, even if one of the lower bounds is negative. Thus the required threshold is at most

```math
\beta+0.65(\rho+\rho')-1.35(s+s')+|\Delta|/6.
```

Taking the larger of the two order inequalities gives

```math
[M]\ge\beta+\xi+0.65(\rho+\rho')-(s+s')/2
  +|0.65\Delta-1.15(s-s')|.
```

This suffices since

```math
0.85(s+s')+|0.65\Delta-1.15(s-s')|\ge|\Delta|/6
```

by the triangle inequality. The rest of that argument applies unchanged.

The [three further additive-order applications](../fourth-stage/modular.md#4-consequences) hold with $`\beta=2.7`$ in place of $`b`$ in that table. For both lifting steps of [the harmonic proof](../high-order/harmonics.md#2-the-two-exponent-constraints), take $`a,b`$ as above, with the appropriate multiplicity exponents and order losses at that step. Thus $`u\ge a`$, $`v\ge b`$, $`B=p+q\le a+b`$. The threshold $`H`$ increases with $`B`$ at fixed support exponents by its formula in Section 4. Consequently

```math
H(B,u,v)\le 1.35(a+b)+|a-b|/6
  \le 2.7\max(a,b).
```

Both order tests give $`[M]\ge 2.7\max(a,b)+\xi`$, since for example $`2.7(1-\rho)-s\ge2.7a`$. The slowly growing size case uses a modulus exceeding every fixed power at its rescaled size, as before. All other hypotheses, collinearity tests and losses in transferring multiplicities remain in force.

Finally the [rank-two representation proposition](../level-pairs/collapse.md#1-statement) applies for its $`\mu>2.7`$. The modular box input in its Section 2 has equal support lower bounds, so (2) suffices. This improves that arithmetic proposition alone. Applications requiring separate weighted triple estimates still have to meet those hypotheses.
