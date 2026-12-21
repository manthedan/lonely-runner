# Recovering the higher anchor by its prime

[Main results and proof index](README.md)

## 1. Pairing two inputs

Use [the selected narrow inputs](truncation.md), with $`|I_z|<P^{1/2}`$. Call the anchors $`a,b`$ for this proof, with $`a`$ the higher anchor at every selected prime of its input or its partner. Thus when $`p\mid X`$ is the chosen case we have $`a=x,b=y`$ and otherwise $`a=y,b=x`$. The letters $`a,b`$ in this chapter denote labels, not normal coordinates.

Use [Lost prime agreements, State](../late-primes/state.md), keeping its $`x,y,X,Y_0,\gamma`$. In the pair deletions keep the first two bullet points and replace the third by the following one.

* No hit at either anchor has both label and numerator divisible by $`r^2`$ at any prime $`r\in\mathcal I`$.

This costs $`O(\sum_{r\ge P}r^{-2})`$ by the [divided pair estimate](../common-factors/projection.md#1-windows-and-pair-integrals), using the label divided by $`r^2`$ and the radius divided by $`r^2`$. All pair deletion costs are $`o(H^{-3})`$. The selection still has mass $`\gg H^{-3}`$.

Use the coordinates $`S,l_0,v`$ and extension indices $`i,j`$ there, including the selected primes $`p_i,p_j`$, labels $`z_i,z_j`$ and the input multipliers $`U_i,U_j`$. Retain the reference measure $`\sigma`$, weights $`w_i/p_i`$ and pairing $`\Pi`$ of [Pairing §1](../late-primes/pairing.md#1-independent-extensions). Estimates (11) and (12) there still give

```math
\sum_{i:p_i=r} w_i\ll H^{O(1)},\qquad
H^{-6}\ll M=\Pi(1)\ll H^{O(1)}.
```

Indeed the rough count and the harmonic normalization there need no restriction on the prime factors of the labels. Delete $`p_i=p_j`$, $`p_i\mid u_j`$ and $`p_j\mid u_i`$. This costs $`O(P^{-1/3})`$ by (3), (11) and symmetry.

Allow the two extension centers to coincide for the moment. Put $`p=p_i`$, $`q=p_j`$. Use $`J'=S p q`$ with the new residue in [State §2](../late-primes/state.md#2-matching-the-residues). Integrality there is unchanged since we kept the condition (10) there. Both extensions have centers distinct from each anchor by the first two determinant identities in [Pairing §2](../late-primes/pairing.md#2-the-output-radius). Every displacement within one of the triangles, with its sign, is the input displacement multiplied by $`p q/U_i`$ or $`p q/U_j`$ according to the extension. In particular $`f_j`$ is unchanged. We have

```math
q\mid D'_{b z_i},\qquad q\mid J',\qquad q^2\nmid J',
  \qquad q\nmid d'_j, \tag{7}
```

where $`d'_j`$ is the common displacement for the triangle using $`z_j`$. Indeed if $`q\nmid U_i`$ it enters by the scaling. Otherwise $`q\mid R_i\mid d_i`$. At input $`j`$, $`q\mid f_j`$ and $`q^2\nmid J_j`$; this gives the last three assertions by the unit scaling at $`q`$.

Use the same output width $`s'=s 2^{-m}`$, time $`t'`$ and comparison (14) as in Pairing §2. In particular $`sY^{-12}\le s'\le s`$, and on each branch

```math
N^{-2}\frac{w_i w_j}{p q}\,d\sigma
  \ll \frac{w_i w_j}{\log Y}(s')^{-2}\,dt'. \tag{8}
```

## 2. Rank and reconstruction

A hit is divisible at $`q`$ if both its label and its numerator are divisible by $`q`$. The output hit at $`a`$ is divisible at $`q`$ by (7), since $`a`$ has higher valuation than $`b`$. At the new center of $`b`$ the label $`b`$ still has rank at most $`K`$. At the new center of $`a`$, say with reduced denominator $`d_a`$, we have $`q d_a\mid a`$ and $`a`$ has rank at most $`K`$ among list labels divisible by $`q d_a`$.

Here is the verification. Compare each output gcd of a label and its numerator with the corresponding gcd on input $`i`$. Only $`q`$ could cause an increase. Indeed the unit comparison for $`r\nmid U_i p q`$ and the disappearance test (8) in [State §1](../late-primes/state.md#1-pair-deletions) at $`r\mid U_i`$, $`r\nmid p q`$ apply without change. At $`p`$ the unit comparison works as well since the exponent of $`p`$ in the multiplier is unchanged. At $`q`$ compare instead with input $`j`$ by the same unit argument. The higher anchor there is divisible and the lower one cannot be, by exclusion of two divisible anchors. The higher gcd has valuation just one by our square test. Thus the old reduced denominator at $`b`$ divides the new one there, and that at $`a`$ divides $`q d_a`$. The input rank bounds give the assertions.

When $`m`$, output time and anchor labels are given, the output numerators and $`J'`$ are fixed, so $`p,q`$ are chosen among the prime factors of $`J'`$ in $`\mathcal I`$. For each such ordered choice the state is fixed and the sum of $`w_i w_j`$ costs $`H^{O(1)}`$ as in [Pairing §3](../late-primes/pairing.md#3-recovery).

## 3. Two divisible centers are rare

For fixed width $`s'`$ let $`X_*`$ count all output centers and let $`D_q^*`$ count the centers with a divisible hit at $`q`$. Write $`d\lambda_*=(s')^{-2}dt'`$. We bound the paired mass where $`D_q^*\ge2`$, with $`q`$ the selected second prime, by a negative power of $`P`$.

We can first restrict to $`\omega_{\mathcal I}(J')\le\log P`$. Indeed at fixed $`m`$ use individual output pairs of anchors without rank restrictions. For each pair the number of prime choices is at most $`\omega_{\mathcal I}(J')^2`$. Under the individual-pair measure the exponential moments of this prime count are bounded at every fixed positive parameter by [the prime comparison (1)](../common-factors/comparison.md#1-counting-prime-factors-on-one-pair) since $`\mathcal I`$ has bounded reciprocal sum. By (8) and reconstruction this restriction loses at most $`H^{O(1)}P^{-2}`$, summing over the $`O(\log Y)`$ widths.

Now fix $`q`$ and $`m`$. The rank bounds leave at most $`K^2 D_q^* X_*`$ choices of output anchor labels. For each the prime $`p`$ has at most $`\log P`$ choices. By [the bound for two divisible hits](../common-factors/projection.md#1-windows-and-pair-integrals),

```math
\int 1_{\{D_q^*\ge2\}}(D_q^*)^2\,d\lambda_*\ll q^{-2}.
```

For $`X_*\le q^{1/2}`$ the analogous integral with $`X_*^2`$ costs $`O(1/q)`$. Above this cutoff apply [Distinct tails, Theorem 1](../distinct-tails/README.md#1-the-bound) with exponent $`1/4`$. Since $`1+\log^+(1/s')\ll \exp(65H)=q^{o(1)}`$,

```math
\int 1_{\{D_q^*\ge2\}} X_*^2\,d\lambda_*
  \ll q^{-1}+q^{-3/8+o(1)}\ll q^{-1/3}.
```

Here one may replace the label count in the mean by $`CN`$ since $`r^2(1+\log^+(1/r))`$ is increasing. By Cauchy the corresponding integral of $`D_q^* X_*`$ is $`O(q^{-1-1/6})`$. Sum (8) with these counts, using

```math
H^{O(1)}(\log P)\sum_{q\ge P} q^{-1-1/6}\ll P^{-1/8}
```

and the bounded total weight of the widths. This proves the deletion.

## 4. A unique divisible center

We now have $`D_q^*=1`$ and $`a`$ is at that one center. At every other center all hits have equal valuation at $`q`$, since unequal levels at one center would give a divisible hit of the higher level. Moreover a pair of hits at different such centers can agree at $`q`$ only at equal levels, and then every choice of labels at these two centers agrees there. Indeed the test at level $`e`$ compares the normalized fractions $`n_v/(v/q^e)\bmod q`$, the same across representatives of the same level and center.

Apply this to $`b,z_i`$ by (7). The center of $`z_j`$ differs from that of $`z_i`$. Otherwise $`z_j`$ agrees with $`b`$ at their common level and agrees with $`a`$ by the latter's higher level and divisible numerator, contradicting $`q\nmid d'_j`$. Thus there are four distinct centers.

At output time and width, first prescribe the two centers of $`b,z_i`$. Taking any one fixed representative at each, (7) gives at most $`U_{s'}`$ choices for $`q`$, where $`U_{s'}`$ is the maximum of $`\omega_{\mathcal I}(D)`$ over individual output hits at different centers. Given $`q`$, the unique divisible center is determined. The rank bounds give at most $`K^2`$ choices of $`a,b`$ and then $`p`$ has at most $`U_{s'}`$ choices. We need no further choices of extension labels in this count, by the weight sum after (8).

Consequently for the retained measure $`\Pi_*`$ and any nonnegative measurable function $`F`$ of output time and width,

```math
\int F\,d\Pi_*
  \ll\frac{H^{O(1)}}{\log Y}
\sum_m \mathcal E_{s'}(U_{s'}^2 F). \tag{9}
```

Also $`\Pi_*(1)\ge M-O(P^{-1/8})`$.

## 5. Conclusion

We now have exactly [the window bound (15)](../late-primes/pairing.md#3-recovery). Use [the window estimates](../late-primes/windows.md) unchanged and then [the contradiction by earlier agreements](../late-primes/finish.md). In that argument all the discarded mass from pairing until (9) costs $`O(P^{-1/8})`$ in place of (13). This substitution is valid because $`|\mathcal A|=P^{o(1)}`$ and $`M\gg H^{-6}`$. The earlier color uses an anchor of minimum level at the earlier prime, independently of which anchor is higher at $`p,q`$. The argument needs only the four distinct centers, their scaled displacements, the two earlier prime-count tests and (9). It gives a contradiction in both choices of the higher anchor, proving Theorem 1.
