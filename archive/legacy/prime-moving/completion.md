# Completion of the mixed moment

[Statements](README.md) · [Pieces](fixed.md) · [Scores](scores.md) · [Moments](moments.md)

## 1. Output estimates

On each kept piece use the output frequency $`\tau\in I_L`$. For an interval $`J`$ in the stage $`i`$ mesh of $`I_R`$, use its center $`c_J`$ for $`\sigma`$ in the scores and write

```math
w_J=c_J+d_i e^{i\theta}
```

for common real $`\theta`$. Use $`J_{\mathrm{end}}(w)`$ to denote the completed correction in [Scores §3](scores.md#3-the-correction), and $`S_{\mathrm{end}}`$ for the final score. At the finest stage $`i=L`$ take

```math
P_J=\Psi(1+S_{\mathrm{end}}-2V_{\mathrm{end}}-2\sqrt L).
```

This is one on the support of the terminal test for $`J`$. By (22) on the output piece,

```math
\begin{split}
\sum_{J\text{ at }L}\|P_J J_{\mathrm{end}}(w_J)F\|^2
&\ll_K d_L^{-1}
  \sup_J e^{-2V_{\mathrm{end}}-2\sqrt L+W_{\mathrm{end}}+2 Z_{\mathrm{end}}}
\|F\|^2\\
&\ll_K L^3 e^{-2\sqrt L+O_B(1)}\|F\|^2.
\end{split} \tag{28}
```

Indeed use (18) and $`V_{\mathrm{end}},W_{\mathrm{end}}=L+O_B(1)`$. The estimate holds on sequences for the support of [Pieces §4](fixed.md#4-local-functions-and-estimates-on-the-original-sequences).

Consider one group in stage $`i>2B`$ of the subdivision in [Scores §1](scores.md#1-cuts-and-weights). Use the active primes of that group to form

```math
A(w)=\sum_p v_i r_p e^{i(\tau-w)\log p}L_p.
```

Its correction factor is $`\exp(-A(w))`$. We have

```math
\begin{split}
&\|A(w_J)\|\ll_K 1,\\
&\sum_{J\text{ at }i}\|A(w_J)F\|^2\ll_K i^6\|F\|^2.
\end{split} \tag{29}
```

For the operator norm use Cauchy, the group reciprocal sum $`O(i^{-4})`$ and $`\sum_p\|L_p F\|^2\le K b(i)\|F\|^2`$. The complex shift multiplies each term by a factor of modulus at most $`\exp(d_i e^i)`$. For the second bound use [the mesh proof of (21)](../prime-telescope/rows.md#2-the-lowering-in-a-new-block). The integrated square for variable center $`c\in I_R`$ is bounded by a constant times

```math
e^{-i}\sum_p\|L_p F\|^2 \ll_K e^{-i} i^3\|F\|^2
```

because the reciprocal sum on each unit interval of $`\log p`$ is $`O(e^{-i})`$. The squared derivative has the same bound multiplied by $`e^{2i}`$. Sampling at the mesh centers costs $`O(d_i^{-1})`$, since $`d_i e^i\le1`$, giving (29).

Use a minus subscript to indicate the cut just before the group. Put

```math
T(w)=J_-(w)(\exp(-A(w))-I),\qquad
P_J=\Psi(1+S_- -3V_-/2).
```

For all the finest input intervals inside $`J`$, this $`P_J`$ is one on the support of the vector $`f_{\mathrm{new}}`$ from [Moments §4](moments.md#4-the-earlier-restrictions). Operations up to the preceding cut use only the centers through stage $`i`$, identical for these intervals. The exponential series and (29) bound
$`\|(\exp(-A(w_J))-I)F\|\ll_K \|A(w_J)F\|`$ because lowering preserves the support condition. Using (22) at the preceding cut on this changed vector costs in squared norm at most

```math
O_K(1)\exp(-3V_-/2+W_-+2Z_-)
  \ll_K \exp(-v_i i/20)
```

on the support of $`P_J`$, by (18). Hence

```math
\sum_{J\text{ at }i}\|P_J T(w_J)F\|^2
  \ll_K i^6 e^{-v_i i/20}\|F\|^2. \tag{30}
```

Both (28) and (30) are uniform in $`\theta`$ and in the kept piece.

## 2. The form

Apply these estimates to the piece of $`g^{(L)}`$ from [Pieces §4](fixed.md#4-local-functions-and-estimates-on-the-original-sequences). Formula (15), with the projections there, realizes every lowering of this vector used in the estimates. All score bounds on the sequences therefore pass to the Gram space by continuous functional calculus on each finite block.

For each completed or changed product $`T(w)`$ use its finite expansion

```math
T(w)=\sum_D c_D e^{i(\tau-w)\log d_D} L_D,\qquad
c_D=d_D^{-1/2}\prod_{p\in D}(-v_{h(p)})
```

over the subsets in the product or difference. Use on that piece the pairing, linear in its first entry,

```math
\mathcal B(T;h,g')=\sum_D c_D
\langle C D_{1/d_D} h,\ D_{1/d_D} L_D g'\rangle. \tag{31}
```

The real dilations are as in (10). We also use this notation for the sum over pieces with $`h,g'`$ restricted to each.

Take $`h=f_{\mathrm{new}}`$ and $`g'=g^{(L)}`$. Apply [the Cauchy formula (26) for these pairings](../prime-telescope/pairings.md#1-a-finite-expansion-on-each-piece). In detail, the contribution on an interval $`J`$ in the corresponding mesh is the angular mean of

```math
\left\langle C
  \left[\frac{h_J(\sigma)}
  {1-(\sigma-c_J)e^{i\theta}/d_i}\right],
P_J T(c_J+d_i e^{i\theta})g'\right\rangle.
```

Here $`h_J`$ is the frequency part of $`h`$ in $`J`$. We used $`P_J h_J=h_J`$ and commutation of $`P_J`$ with $`C`$ and frequency multipliers. In each term conjugation in the second entry leaves the factor $`e^{-i\tau\log d_D}`$ and the Cauchy formula gives $`e^{i\sigma\log d_D}`$ on the input. The denominator has modulus at least $`1/2`$. By Cauchy–Schwarz over intervals and pieces and the contraction bound for $`C`$, the pairing is bounded by $`2\|h\|\|g'\|`$ times the square root of the corresponding scalar bound in (28) or (30), integrating also in the frequencies.

Telescope by the last changed group, so $`J_{\mathrm{end}}`$ is the sum of the initial product $`J_{\le2B}`$ and the changed products $`T`$ of §1 over all subsequent groups. The bound from (28) tends to zero at fixed $`B`$ as $`L\to\infty`$. The sum of all bounds from (30) tends to zero as $`B\to\infty`$, since

```math
\sum_{i>2B}i^7 e^{-v_i i/40}=o(1).
```

Indeed $`v_i\ge 10^4(\log B)/B`$ by (17). We obtain

```math
\lim_{B\to\infty}\limsup_{L\to\infty}
|\mathcal B(J_{\le2B};f_{\mathrm{new}},g^{(L)})|=0. \tag{32}
```

## 3. The initial product

For $`g'`$ equal to $`g^{(L)}`$, $`g^{(2B)}`$ or their difference, set $`u_0=B/(\log B)^2`$. On any piece the early coefficients in (31) satisfy

```math
\begin{split}
\sum_D |c_D|\|L_Dg'\|
&\le
  \left(\prod_{p:\ B<t(p)\le 2B}(1+\lambda u_0/p)\right)^{1/2}
  \left(\sum_D(\lambda/u_0)^{|D|}\|L_D g'\|^2\right)^{1/2}\\
&\le \exp(C_K\lambda(u_0 B+b(2B)/u_0))\|g'\|\\
&\le \exp(C'_K B/\log B)\|g'\|.
\end{split} \tag{33}
```

Here sum just over early subsets of the active primes. Indeed $`L_D`$ is isometric on its initial subspace. At most $`K b(2B)`$ indices can contribute to $`D`$ on any pattern of positive indices, so the second factor costs at most $`(1+\lambda/u_0)^{K b(2B)/2}`$ times the norm. The same estimate holds on the original unprojected sequence for the early subsets in $`\mathcal Q`$, using the bound on nonintegral coordinates. Summing the pairing over pieces costs the same factor by Cauchy–Schwarz and commutation of the projections with the real dilation.

By (14), (27) and (33), we can replace $`g^{(L)}`$ in (32) by $`g^{(2B)}`$ and $`f_{\mathrm{new}}`$ by $`f_{\mathrm{term}}`$. The bound in (27) absorbs (33) for every fixed $`K`$. Return to the original coordinates in the resulting sum. On the left, for any fixed subset $`D`$ of the early primes in $`\mathcal Q`$, (15) and (16) show that summing the pieces amounts to using

```math
1_{\{v'_p\in\mathbb Z_p^\times\ \forall p\in D\}}\,L_D g^{(2B)}
```

in (31). In fact $`D\subset G`$ requires these unit conditions and $`D\cap A=\varnothing`$. If the second condition fails, projection onto the piece already kills $`L_Dg^{(2B)}`$. On pieces satisfying both conditions the lowered entry is its piece projection in the original coordinates, since conjugation preserves the projected tests on the restored integral indicators. The projections can all be moved to $`f_{\mathrm{term}}`$ by commutation with $`C`$ and real dilations. This vector is supported on the kept pieces.

The resulting fixed finite sum at this $`B`$ tests $`f_{\mathrm{term}}`$ against vectors independent of $`L`$. Apply (26) and divide by $`\beta>0`$. The vector $`P_{B,\infty} f`$ can be replaced by $`f`$ at cost $`O(\exp(C'_K B/\log B)/\sqrt R)`$ by [the discarded-piece bound](fixed.md#3-pieces) and the unprojected (33). We have proved

```math
\sum_{D} (-\lambda)^{|D|}d_D^{-1/2}
  \left\langle C D_{1/d_D} f,\
1_{\{v'_p\in\mathbb Z_p^\times\ \forall p\in D\}}
D_{1/d_D} L_Dg^{(2B)}\right\rangle
\ \longrightarrow\ 0 \tag{34}
```

as $`B\to\infty`$, over all early subsets in $`\mathcal Q`$.

## 4. Two column marks and the conclusion

For the nonempty $`D`$ in (34) use [the physical insertion estimate](../prime-telescope/early.md). We give the changes explicitly. By (33) the smooth truncation of the real tests there to $`|\log|z||\le B^4+1`$ costs $`o(1)`$ in total since their errors are $`O(e^{-c B^2})`$. With $`K_1=\exp(C(1+B^4))`$ the separation of variables there costs $`K_1^{O(1)}`$. Put $`d=d_D`$. By (15) the reduced elected list on the left requires $`\nu_p(w)=k_p+1`$ for $`p\in D`$. Denote the limiting number of labels in this left sublist divided by $`N`$ by $`\mu_D`$, before any numerator restrictions. Both real tests use $`D_{1/d}`$, so with the scalar $`d^{-1/2}`$ included in the replacement, the left sparse window has width $`O(K_1)`$, the right sparse window and the structural window have width $`O(K_1 d)`$, and the amplitude product is at most $`d^{-2}`$. The factors $`(-\lambda)^{|D|}`$ and $`\prod_{p\in D}\sqrt{1-1/p}`$ have modulus at most one.

In [the two-column estimates (31)](../prime-telescope/early.md#2-two-marked-columns) the extra horizontal condition here is read from the ordinary data of each column. The centered mark sum therefore still has second moment $`O(K_1 d)`$ by the two-index law and the proportional-pair estimate there. With the enclosing count of the left reduced labels inserted, this second moment is $`O(K_1^2\mu_D d)`$ by [the height-free conditional single mean](height.md#1-a-single-conditional-mean) with two column marks. The enclosing list uses a fresh election within the reduced sublist, so it dominates the retained counts by (15). Its energy is bounded by the original energy. The conditional bounds for its first and second factorial moments, and the variance bound for the right sparse test, are unchanged by the same [height substitution](height.md#2-the-fixed-power-arguments).

Thus [the summation bound](../prime-telescope/early.md#3-the-bound-and-summation) gives a cost

```math
K_1^{O(1)}\big(\sqrt{\mu_D}/d_D+\mu_D/\sqrt{d_D}\big)
```

per nonempty subset. By (8) we have $`\sum_D\mu_D\le2^{K b(2B)}`$, and $`\sum_{D\ne\varnothing}d_D^{-2}\ll 1/R`$ by the convergent Euler product. By Cauchy–Schwarz and $`d_D>R`$ the total cost is

```math
O(K_1^{O(1)}2^{K b(2B)}/\sqrt R)=o(1).
```

Hence the empty term in (34) tends to zero. By (14) this proves $`\langle C f,g\rangle=0`$ for the separated tests.

As in [the final real dilation argument](../prime-levels/README.md#3-proof), the original pairing on the real rectangle tests with common vertical divisibility is invariant under simultaneous normalized real dilation. Taking the dilation to infinity gives zero by [the physical bound](../marked-annuli/incidence.md#4-a-size-bound-in-the-original-variables). The centered bit has mean zero, and the single terms vanish by the conditional single mean with one column mark. Removing the common centers therefore gives (2), contradicting the discrepancy chosen in [Pieces §1](fixed.md#1-normalizing-a-discrepancy). For arbitrary weights and intervals, structural elections and the deletion assertion, apply [the final passage in the marked progression proof](../marked-annuli/README.md#2-proof) with [the height-free inputs](height.md). This requires just the fixed-interval identity on deterministic sublists with any fixed numerator divisibility, as proved above. This completes Theorem 1.
