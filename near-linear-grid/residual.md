# Saturation for a list inside a given box

[Main results and proof index](README.md)

Use the setting, notation and proof of [Local](../filtered-winners/filter-local.md), including its main and shorter ranges, and replace the exclusion of rank two by **grid exclusion** as [here](geometry.md#1-boxes-grids-and-maps) for this list. Keep Local (1), since it follows from the grid exclusion. Brackets denote limiting exponents to base H. All comparisons $`\lesssim,\gtrsim`$ allow subpower losses uniform within a family. Each fixed exponent tolerance is independent of N. Analytic parameters are as in Local.

## 1. Conclusion

Use any allowed measurable coefficients $`\vartheta_E`$ of subpower Euclidean norm. Then

```math
\mathcal I(|R|^3)\lesssim 1.\tag{1}
```

Suppose a measurable set of angles with $`|R|\ge\delta=H^{-p_B+o(1)}`$ has normalized measure $`\gtrsim\delta^{-3}`$. Then $`0\le p_B\le1`$. If $`p_B=1`$, the set cannot satisfy the small-value condition of Local §1.

If $`p_B<1`$, assume additionally that the list lies inside a given occupied box G at $`Y=Nh`$. At some angle from the set, G has an angular witness in the sense of [geometry (2)](geometry.md#2-angular-hypothesis-and-alignment) with

```math
B_{\mathrm{mult}}=H^{p_B},\qquad L_*=H^{1-p_B}.\tag{2}
```

Here $`B_{\mathrm{mult}}`$ denotes the multiplier scale, distinct from the Local sum B. In particular a set of angles all failing the angular test with some fixed power tolerance in place of the subpower losses cannot have the stated measure. This last formulation permits simultaneous witnesses for finitely many roles on a common level. The auxiliary constants in the estimates are independent of the power tolerance.

If there is no occupied box or even if no box has been specified, (1) and the claims about $`p_B\ge1`$ still hold.

## 2. Reductions for the unsaved estimate

We detail the proof to distinguish between the following tests of the Local argument.

* For (1) by contradiction, a dyadic level $`|R|\asymp\delta_0`$, $`\delta_0=H^{-p_0+o(1)}`$, has measure $`\gtrsim H^{3\lambda}\delta_0^{-3}`$ for some arbitrarily small fixed $`\lambda>0`$. This follows from the polynomial total volume and supremum. Compare to $`\delta=H^{-\lambda}\delta_0`$ with $`p_B=p_0+\lambda`$, retaining the stronger amplitude. Local (5) gives

```math
z+\lambda\le p_B\le1+\eta-z-2\lambda,\qquad z=[Q].
```

* To prove the remaining assertions assume (1) and take $`\lambda=0`$, $`\delta_0=\delta`$, with the level measure hypothesis of §1. Use the specified set of angles throughout. We may take a dyadic level of R retaining the same measure exponent, since (1) rules out all larger amplitudes by any fixed power on this measure.

The order is (1) for the shorter range, the remaining assertions there, then both in that order in the main range. In each range we seek a contradiction in the relevant case, including only $`p_0>1`$, $`p_0=1`$ with small values and $`p_0<1`$ without witnesses in the given box in the second test.

We claim that any of the local assignments in Local §3 at total sample measure $`\gtrsim\delta^{-3}`$ and local residual amplitude $`\gtrsim\delta_0`$ already gives a contradiction. Here use the slack called $`\delta_0`$ in that section as there, independently of our amplitude notation. The current exponent in that section's case 3 may be $`p_B`$ or smaller. All multipliers present in an original small-value condition remain subject to it, as in Local after the exact-gcd expansion.

Indeed Local §§3–6 through the case $`p>0`$ (projected exponent p) only need (1) of that paper, as opposed to its higher-rank exclusion. These sections eliminate the constant projection at small offset, the overlap loss and every $`p>0`$, comparing to $`\delta`$. For clarity, at exact projected exponent p the first norm gives

```math
p\ge e+v_*+\lambda
```

since the local amplitude has its factor $`H^\lambda`$ available. The proof at $`p>0`$ applies at the weaker lower bound $`\delta`$, including selecting local sample measure with exponent $`3p_B`$ by reducing it if necessary. The conductor and $`E`$ choices are made as in Local, retaining the full lower level through the first norm comparison. Thus $`\lambda>0`$ is already impossible in a local assignment.

For $`p=0`$ we have $`\lambda=e=v_*=b=0`$ and $`w=j=p_B`$ in Local §§4–6. At operator length exponent $`\ell=0`$ the proof in Local §6 gives $`p_B=1`$ and a high actual-angle multiplier witness, contradicting the required small-value condition. Thus we need only $`\ell>0`$. We treat it next. The short exceptional case in projected rows §1 with $`C=0`$ and $`0<\ell\le\beta'`$ would give $`t\le\beta'`$ with $`\mu_k\gtrsim1`$, contradicting Local (1). In fact $`C=0`$ never remains by projected rows §2.

## 3. The projected exponent zero

Use [projected rows §§1–2](../filtered-winners/projected-rows.md), and the notation of that note. At the index retained in Local (11) the shortening divisor $`B_0`$ is subpower, permutes the unit residue and leaves the operator length exponent $`\ell=l+f`$ unchanged. In particular the selected operator has size $`\gtrsim1`$ on samples of measure exponent $`\sigma=t-\xi_0-l`$ for each retained index, since its first norm is $`\lesssim1`$. Here $`t=[T]`$, $`T=h/k`$, $`f=[a]`$.

There are at most $`H^{j-z+o(1)}`$ indices per $`k,r`$, by counting d in $`Qd=H^{j+o(1)}`$. Since the k used have $`\mu_k\gtrsim1`$, fix one k retaining at least $`H^{\xi_0+z-o(1)}`$ distinct r, one index per r. This strengthens projected rows §2 by retaining $`H^z`$ in the count. The exceptional-fraction estimates there apply to the whole family at fixed k, hence still here. The count of sampled ordinary Fourier entries in (3) there becomes at least

```math
T H^{f+z+\max(0,-\sigma)-o(1)}.
```

The upper bound $`T H^{o(1)}`$ there is unchanged. Thus $`f=z=0`$ and $`\sigma\ge0`$. In particular

```math
p_B=1-\ell<1,\qquad d=H^{p_B+o(1)},\qquad
L'=Ha/(QdB_0)=L_* H^{o(1)}.\tag{3}
```

We have thereby reduced to the case with a given occupied box G.

We will retain the exact angles and rational lifts in this count. Write the angle as

```math
\theta=c/(kdr)+u/(NH^2),\qquad u'=hu/(QH),\qquad
s_0=B_0 c\bar a/r+u'/(L'NT).
```

The integer $`\bar a`$ inverts a modulo r. For each r use $`H^{\sigma+o(1)}`$ separated samples as in projected rows §2, retaining (1) of that section on each, with residue $`B_0 c\bar a\bmod r`$. Each sample has one of its original lifts $`\theta`$. The product argument in that section and the ordinary spacing estimates show that the pairs consisting of a sample and a unit multiplier $`n\asymp L'`$ give subpower multiplicity for $`n s_0`$ in bins of length $`1/(NT)`$ after deletion of exceptional fractions. More precisely the number of pairs at exceptional fractions costs $`O(EU)H^{o(1)}=o(T H^{-o(1)})`$ by a fixed power.

At each retained sample at least $`L' H^{-o(1)}`$ unit multipliers are available by the high normalized sum, so before deletion we have at least $`T H^{-o(1)}`$ pairs. This use of multiplicity needs no unit permutation beyond $`B_0`$ and $`\bar a`$.

To obtain a return on the labels use the full shortened sum at each sample, as in projected rows §4, expanding the conductor by the **identity (4)** of its §3 instead of arbitrary permutations. First keep only units n by exact conductor. The normalized lower level implies a term after the expansion and divisor expansion of the label restrictions of size $`\gtrsim1`$. Its removed divisor m (called t in (4) there) has $`m\le H^{o(1)}`$ by the factor $`1/\varphi(m)`$, and $`m\mid r`$, $`(m,r/m)=1`$. Its effective phase at a label $`v/k`$ and unit multiplier n is $`n s(v/k)`$ with

```math
s=B_0 c\bar a\bar m/(r/m)+u'/(L'NT),\qquad
am s\equiv am s_0\equiv B_0 d m k\theta\pmod1.
```

Here $`\bar m`$ inverts m modulo $`r/m`$, and one uses (3) and $`u'=hu/(QH)`$ for the real part. The smooth kernel has bounded total variation up to subpowers as in projected rows §4. The only extra restriction on n is $`(n,r)=1`$ alongside the optional ordinary prime interval with its allowed omissions. As in [centered kernel §§3–4](../spectral-rows/kernel.md) one obtains $`N^{1-o(1)}`$ labels v with

```math
\|q_1 s(v/k)\|\lesssim 1/L_*
```

for a common positive $`q_1\le H^{o(1)}`$ at this sample. All factors $`m,a,q_1,B_0`$ may vary across samples. Multiplication by $`am`$ gives

```math
\|q_1 B_0 d m\theta v\|\lesssim1/L_*.
```

We record the filling step explicitly. If $`N^{1-o(1)}`$ labels in G satisfy $`\|xv\|\lesssim1/L_*`$, on each polynomially long axis i a fiber has $`M_i N^{-o(1)}`$ indices. The [filling lemma](../paired-peaks/README.md#5-comparable-steps-and-near-rational-centers) gives $`q_i\le H^{o(1)}`$ with

```math
\|q_i j x u_i\|\lesssim 1/L_*\qquad(1\le j\le M_i)
```

by adding subpower many differences of indices. Consecutive nearest integers give $`\|q_i x u_i\|\lesssim1/(L_* M_i)`$. Take the product of the denominators for the long axes. On a subpower axis use one label with nonzero index there, available by grid exclusion, and include its absolute index in the product. The other axis bound shows the same desired estimate there, since the extra factor $`M_i`$ on the subpower axis costs only a subpower. Thus there is one $`q_2\le H^{o(1)}`$ giving both estimates. The polynomial-axis part also holds if all $`xv`$ are within $`H^{o(1)}/L_*`$ of a fixed nonzero point modulo one.

In the present application put $`q=q_1 q_2`$ and $`b=q B_0 d m=H^{p_B+o(1)}`$. The estimates in geometry (2) hold at $`b\theta`$, leaving only the determinant condition. If this fails, then by geometry (1) and the integer proportionality of the target vector to the primitive step vector there is an integer i with

```math
b\theta=i/g+O(H^{o(1)}/(Nh L_*))\pmod1,
  \qquad g=\gcd(u_1,u_2).
```

Consequently every available pair at this sample satisfies

```math
q a m n s_0=n k i/g+O(H^{o(1)}/(NT))\pmod1.
```

The choices of $`qam`$ are subpower in number and size. Since $`\mu_k\gtrsim1`$ and all labels are divisible by g, grid exclusion gives

```math
[k,g] < h N^{-\kappa},\qquad g/(g,k)<T N^{-\kappa}
```

where here $`[k,g]`$ denotes least common multiple. The right-hand rationals above have at most $`g/(g,k)`$ values modulo one. Including inverse branches, the pairs at all determinant-zero samples thus occupy at most $`T N^{-\kappa+o(1)}`$ bins of length $`1/(NT)`$. This contradicts the preceding count and multiplicity bound if all samples fail the determinant condition. We have obtained a witness at some original angle, proving the local claim.

## 4. Ordinary incidence outside the low assignment

Return to Local §8. If the original central envelope reaches $`\delta_0`$ up to subpowers on the required measure, its assignment is precisely case 3 of Local §3, already excluded. Otherwise we may assume the envelope is smaller by a fixed power on the remaining set, by a subsequence argument as there. Thus $`|B|\asymp\delta_0`$ and by the square bound for B we have $`p_0\le1-z-3\lambda`$. In the shorter range, or in the main range when $`1-p_0\ge\gamma^2`$, assign low eligible fractions as in Local. These fall under the local claim. Run the two passes on the remaining angles, using actual amplitude $`\delta_0`$ and exponent $`p_0`$. Local §8 on the changed central subtractions applies unchanged as it uses this actual exponent. The exact divisor and the unmodified central controls there are thus still available, and either rational assignment would contradict the local claim with $`p_B\ge p_0`$.

For $`\lambda>0`$ the zero-step case of the graph is impossible. Indeed in either pass $`k-k_0\ge 3\lambda`$ in [Single §2](../prime-window/single.md#2-local-arcs-and-graph-parameters), since the cell of width $`1/(NhM)`$ has normalized measure $`QH/h`$, and the retained portions have total measure $`\gtrsim H^{3\lambda}\delta_0^{-3}`$. Take a sufficiently large fixed length j when $`w=0`$. Then $`S>0`$ there by $`(j-1)(k-k_0)`$, since $`E_j\le1`$ for $`j\ge3`$. That case is therefore excluded by the count of distinct slopes. Otherwise [ordinary rows §4](../filtered-winners/ordinary-rows.md#4-where-this-changes-the-original-paths) applies.

For $`\lambda=0`$ the obstruction to either rational assignment is precisely the endpoint from ordinary rows §2, with $`b=p_0`$, $`w=0`$ and $`z=0`$ in its notation. When $`p_0=1`$ the small-value condition excludes it by Local §7. We are left with $`p_B=p_0<1`$ and the given occupied box G.

Use one actual left angle $`\theta`$ in the retained family and the endpoint extraction in ordinary rows §§2–3. Thus some left divisor $`b_0=H^{p_B+o(1)}`$ has

```math
|F(n b_0\theta)|\gtrsim1
```

for $`L_* H^{-o(1)}`$ distinct positive integers $`n\le L_* H^{o(1)}`$. The Fejér argument in [spectral-rows §1](../spectral-rows/README.md#1-statement) gives $`N^{2-o(1)}`$ pairs satisfying

```math
\|b_0\theta(v-v')\|\lesssim1/L_*.
```

Fixing a suitable $`v'`$ leaves $`N^{1-o(1)}`$ labels v. By the polynomial-axis part of the filling argument of §3 we obtain $`b=b_0 H^{o(1)}`$ giving the witness bounds on each polynomially long axis.

If both axes are polynomially long and the determinant vanishes, then $`\theta`$ lies within $`H^{o(1)}/(NhH)`$ of a fraction with denominator dividing $`b g`$. Here $`bL_*=H^{1+o(1)}`$. If there is a short axis, the long one has length $`N^{1+o(1)}`$ and nonzero step u with $`|u|\lesssim h`$. Thus $`\theta`$ lies within $`H^{o(1)}/(NH|u|)`$ of a fraction with denominator dividing $`b|u|`$. In both cases, writing q for the reduced denominator and U for the real offset factor of Single §2, we obtain

```math
q U\lesssim H^{p_B}h,\qquad q^2 U\lesssim H^{2p_B}h^2.
```

For the latter estimate in the short-axis case use $`U\lesssim 1+h/|u|`$. The first bound ensures eligibility since $`[Q]=0`$. The second ensures $`q^2 U\le NhP^{-4\epsilon}`$ in both parameter ranges. Indeed in the shorter range

```math
H^{2p_B} h/N\lesssim H^{-1.99\tau_0}
```

and in the main ordinary range it is at most $`H^{-2\gamma^2+\Delta}`$ by $`1-p_B\ge\gamma^2`$. In either case this is a low assignment at the actual representative angle, excluded before the graph. Thus both axes are long and the determinant is nonzero, proving the required witness without a second saturation argument at this stage.

## 5. Many primes

Finally in the main range $`1-p_0<\gamma^2`$ apply Local §9 at $`\delta_0`$. The many-prime assignment is again case 3 of Local §3 with its permitted slack. In the other case each retained angle has some prime $`\pi\asymp D`$ and a shorter residual at angle $`t=\pi\theta`$, scale $`X=H/D`$ and amplitude $`\gtrsim D\delta_0`$. The center lifting and the support of the inherited coefficients are as in Local §9.

Choose a prime whose set retains at least a $`D^{-1}`$ fraction up to subpowers. Its image under multiplication by $`\pi`$ has at least this ordinary measure, since multiplication preserves Haar measure in the inverse-image direction. Choose measurably one available preimage there, with its own shorter coefficients. The shorter normalized measure is then

```math
\gtrsim \frac{X^2}{H^2D}H^{3\lambda}\delta_0^{-3}
  = H^{3\lambda}(D\delta_0)^{-3}.
```

The shorter version of (1) forces $`\lambda=0`$. The shorter exponent is $`p'=(p_B-\gamma)/(1-\gamma)`$. At $`p_B=1`$ the small-value condition descends to these preimages as in Local §9, giving a contradiction. Below 1 the shorter conclusion gives a witness with $`b'=X^{p'+o(1)}`$ and length scale $`X^{1-p'}`$ in limiting exponents. Lifting to the selected original preimage gives $`b=\pi b'=H^{p_B+o(1)}`$ and $`X^{1-p'}=H^{1-p_B+o(1)}`$ with the same nonzero determinant. The proof of §1 is complete.

## 6. Useful strengthening below the endpoint

At an unsaved level $`p_B<1`$ the list must have $`N^{1-o(1)}`$ labels and **some** centered rank-two box of volume $`N^{1+o(1)}`$ captures $`N^{1-o(1)}`$ of them, even without a given box. Indeed keep a fixed exponent gap against this conclusion along a subsequence and use the proof above. In §3 at positive length use instead the centered conclusion of projected rows §4, multiplied back by k. In §4 use Local §7 including its complementary multiplier graph. Both conclusions at saturation have subpower losses independent of the exponent gap. The other arguments use the original grid parameter $`\kappa`$, so no analytic parameter changes with this new gap. Section 5 transfers to the shorter conclusion on the same labels. This proves the strengthening. In particular, in a role with a given containing box of volume $`N^{1+o(1)}`$, the occupation hypothesis required at §1 follows automatically at any such unsaved level.

## 7. Full small-value conclusion

In fact $`\mathcal I(\mathbf1_{\mathcal A}|R|^3)`$ has a fixed power saving on **all** levels under grid exclusion, for any set satisfying the small-value condition of Local §1. This requires no preassigned box.

Indeed failure would give an unsaved dyadic level with the condition, so repeat the proof of §1. The ordinary endpoint obstruction in §4 is impossible since each available multiplier has $`|F(m\theta)|\le H^{-\zeta}`$, or else its whole list has mass below the threshold and the same bound up to subpowers. In §3 we still get $`f=z=0`$ by the first sampling argument. At the positive length we now return to the **whole** operator (8) of Local at a selected sample. Its magnitude is $`\gtrsim1`$ since $`p=0`$ and $`j=p_B`$. All individual terms have subpower coefficient size, and only $`O(L)`$ multipliers occur for length L. Thus some actual contributing multiplier has a projected Fourier value $`\gtrsim1`$ just as in (2) of projected rows. The exact conductor calculation (4) in that note then gives the same actual-angle witness as for $`\ell=0`$, since $`f=0`$. No bound on the size of n is used in that calculation beyond its fixed polynomial range. Its rational correction denominator divides the removed divisor times a, both subpower. This contradicts the small-value condition. The shorter prime alternative in §5 always inherits that condition, completing the proof.
