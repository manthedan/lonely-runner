# From the largest multiplicity to rational centers

[Main results and proof index](README.md)

Use the [record hypotheses](README.md#1-statement) and $`R=N^\mu=NH^\beta`$, with $`\beta>3/2`$. Discard labels absent from the records. Thus all remaining labels are polynomially bounded, and the lists still have small difference sets. We allow factors $`N^{o(1)}`$ in $`\lesssim,\gtrsim,\asymp_*`$.

## 1. The three levels

Take the subpower factor $`D`$ and the count $`E(t)`$ restricted to the absolute values of the selected signed triples in the [bridge lemma](bridge.md). For $`U=X,Y,Z`$ put

```math
B_U(t)=\#\{1\le m\le D H: |F_U(m t)|\ge1/D\}.
```

Thus $`E\le B_X B_Y B_Z`$ and $`\int E\gtrsim H/N`$. Select dyadic sizes of the three $`B_U`$ retaining that integral bound on the portion where $`E>0`$. Relabel the positions as $`1,2,3`$ so that their limiting exponents $`\rho_i`$ to base $`H`$ on a subsequence obey

```math
1\ge \rho_1\ge \rho_2\ge \rho_3\ge0.
```

The retained set $`S`$ has measure

```math
|S|\gtrsim H^{1-\sum_i\rho_i}/N. \tag{C1}
```

We make further restrictions by a fixed finite or polylogarithmic partition, each time keeping $`\int_S E\gtrsim H/N`$ and thus (C1). In particular a portion which cannot satisfy (C1) on any subsequence can be discarded. The conditions and selections in the proof use finitely many measurable tests at each $`N`$.

If $`\rho_1=0`$, the set at every time admits a pair of positive multipliers in $`[H/D,DH]`$ with gcd at most $`D`$ and both Fourier magnitudes at least $`1/D`$. This contradicts the [paired peaks event theorem](../paired-peaks/README.md#1-event-theorem) with multiplier bound $`DH`$ and any fixed $`0<\tau<\min(\alpha,1-\alpha,1/2)`$. That theorem saves a fixed power on $`H/N`$. Thus $`\rho_1>0`$.

Let $`U_i`$ denote the list in position $`i`$, and set

```math
V_i=(U_i-U_i)\cap\mathbb Z_{>0},\qquad h=(4DH)^{-1}.
```

At each time of $`S`$ there are at least $`\gtrsim N H^{\rho_i-1}`$ hits

```math
(v,j),\qquad v\in V_i,\qquad |vt-j|\le h. \tag{C2}
```

Indeed the tent $`K_h(s)=(1-\|s\|/h)_+`$ has Fourier coefficients $`h(\sin\pi m h/(\pi m h))^2`$, with the value at zero interpreted by continuity. They are nonnegative, and at least $`h/2`$ for $`|m|\le D H`$. Thus

```math
\frac{h}{2D^2}B_{U_i}(t)
  \le\frac h2\sum_{1\le m\le DH}|F_{U_i}(mt)|^2
  \le \frac1{N^2}\sum_{u,u'\in U_i} K_h((u-u')t).
```

The diagonal is at most $`1/N`$. Each positive difference of labels gives at most $`2N`$ ordered pairs after allowing both signs. This proves (C2), including when $`\rho_i=0`$.

## 2. Deletion in a position of largest exponent

For every position $`i`$ with $`\rho_i=\rho_1`$, we claim we may require that one center $`j/v`$ carries at least half of the hits in (C2). Use times and hits in a common real lift, so fractions near an endpoint can be compared in that lift. Suppose instead half the hits remain after removing a most populated center on a set satisfying (C1).

By [the raw tail estimate](../raw-center-tail/tail.md#1-statement), the measure of this set is

```math
\lesssim (N/H)^2/(N H^{\rho_1-1})^3
  =H^{1-3\rho_1}/N.
```

Indeed $`|V_i|\lesssim N`$ and the threshold exceeds the mean by a power of $`N`$. By (C1) all three exponents now coincide. For $`0<\rho_1<1`$, take $`A=H^{\rho_1}`$ in the [interior lemma](interior.md). Use any two lists in the peak condition, since $`E(t)>0`$ supplies the multiplier pair, and use $`V_i`$ in the hit condition. This gives a contradiction.

For $`\rho_1=1`$ put $`V=V_i`$, $`U=U_i`$. Use the [two-prime transfer](../joint-large-values/transfer.md#1-target-times) on $`V`$ at radius $`h`$. To specify the scale substitution, take

```math
N_*=\max(N,|V|),\qquad M=1/h,\qquad A_*=M,\qquad L_{\mathrm{in}}=1
```

in place of $`N,M,A,L`$ of that transfer. Here $`N_*\asymp_*N,\ M\asymp_* H`$. The hit threshold after deletion is $`\gtrsim N_*`$ and the input measure is $`\gtrsim 1/(N_* M^2)`$. Choose $`P=H^\zeta`$ with any sufficiently small fixed $`0<\zeta<1/4`$. We get a set of times $`s`$ of measure $`\gtrsim1/N`$ with the following property. At each $`s`$ there are $`p\in[P,2P]`$ prime, $`r\lesssim H/P`$ a second prime, a source time $`t`$ with $`\gtrsim N`$ hits, and an integer $`k`$ with $`s=p r t-k`$.

Here only Lemma 2 of the transfer is used at this step. Its proof needs polynomial label heights and distinctness, the indicated positive exponents for the two disjoint prime ranges, and the variance and raw tail bounds. The height ratio relative to $`N`$, a dyadic label interval, and the later path comparisons do not enter. In particular the transfer radius after projection by $`pr`$ may be subpower and count more than one hit per label.

Take $`Y=\max(N_*,\max V)`$ and select $`\gtrsim Y/N_*`$ points $`s`$ at mutual distances at least $`1/Y`$. At each one,

```math
\|v(s+k)/p\|=\|v r t\|\lesssim 1/P
  \quad\text{for }\gtrsim N_*\text{ labels }v.
```

Apply the [row inverse in the transfer](../joint-large-values/transfer.md#2-a-version-of-the-row-inverse). Its proof uses the [spectral row theorem](../spectral-rows/README.md#1-statement) with polynomial $`Y`$ and multiplier length of fixed positive exponent, which hold here. We obtain a centered progression of rank at most two and volume $`\lesssim N`$ containing $`\gtrsim N`$ labels of $`V`$.

Since $`V\subset U-U`$, a maximal disjoint family of translates of these contained labels by members of $`U`$ has subpower size. Indeed their union lies in $`U+U-U`$, of size $`\lesssim N`$ by small additive growth. Maximality covers $`U`$ by that many translates of the difference of the progression, of volume $`\lesssim N`$. Choose one translate retaining weight $`\gtrsim N^2`$. Write the corresponding labels in position $`U`$ as $`x`$, and use $`y`$ for a complementary position of size $`\asymp_*R`$, after fixing an order of label sizes. Write the equations as $`ax+by+cz=0`$.

There is a fixed $`y,z`$ with weight $`\gtrsim1`$, and then $`\gtrsim H`$ different values of $`|a|`$ by the divisor bound on the weights. We may assume coefficient pair gcds subpower here by imposing [the preparation](../small-dilates/groups.md#1-preparation) before choosing $`y,z`$. Put $`g=(y,z)\lesssim1`$. Changing signs to take $`a>0`$, the congruences

```math
-g c \equiv a (z/g)^{-1} x \pmod {y/g}
```

meet the hypotheses of the [modular fractions theorem](../slope-sieve/README.md#1-statements) with denominators $`a`$, numerator exponent $`\alpha`$ and progression volume exponent at most one. Indeed the same progression multiplied by $`(z/g)^{-1}`$ modulo $`y/g`$ suffices, and $`(a,g c)\lesssim1`$. We get $`\mu\le1+\alpha`$, contradicting $`\beta>1`$. This proves the claim.

## 3. The center in the first position

Write $`\rho=\rho_1>0`$ and let the center from §2 in the first position be $`b/q`$, reduced. Let $`D_1`$ be a dyadic upper bound for the largest label in its hits, at most twice that label. We may take one band on $`S`$. Thus

```math
\|t-b/q\|\le 2h/D_1,\qquad
M_1(q):=|V_1\cap q[1,D_1/q]|\gtrsim N H^{\rho-1}.
```

The first estimate uses circle distance. As usual $`[1,T]`$ denotes the integers in that interval. More generally for any position $`i`$ and upper bound $`D_i`$ the corresponding $`M_i(q)`$ satisfy

```math
\sum_q M_i(q)\lesssim N \tag{C3}
```

by the divisor bound on nonzero differences. In particular the number of possible $`q`$ in the first position is $`\lesssim H^{1-\rho}`$, and $`D_1/q\gtrsim N H^{\rho-1}`$. Restrict to a dyadic band with $`D_1/q\asymp_* L`$.

We will need two estimates with unequal fractions. For positive integers $`q,r`$ and radii $`\Delta,\Delta'>0`$, the total overlap over all residue pairs $`b\bmod q`$, $`a\bmod r`$ with $`b/q\ne a/r`$ modulo one is

```math
\sum\big|\{t:\|t-b/q\|\le\Delta,\ \|t-a/r\|\le\Delta'\}\big|
  \ll qr\Delta\Delta'. \tag{C4}
```

Indeed the homomorphism to the difference of the fractions has equal fibers onto a cyclic subgroup. Outside zero at most fraction $`2(\Delta+\Delta')`$ of that subgroup is within the sum of the radii, and each intersection has measure at most twice their minimum.

If another position $`i`$ uses a center carrying at least half of its hits, take its analogous dyadic band $`D_i`$. The number of denominators there is $`\lesssim H^{1-\rho_i}`$ and $`D_i/r\gtrsim NH^{\rho_i-1}`$. By (C4), the part where the two chosen centers differ has measure

```math
\lesssim H^{2-2\rho-2\rho_i}/N^2,
```

negligible compared to (C1) since the third exponent is at most $`\rho`$ and $`N>H^2`$. In particular any position tied for the greatest exponent can be required to have at least half of its hits at the first center.

Suppose some position $`i=2,3`$ has at least half of its hits away from the first center on a set satisfying (C1). At fixed $`q`$ and label $`v\in V_i`$, apply (C4) with $`r=v`$, $`\Delta=2h/D_1`$ and $`\Delta'=h/v`$. These small radii count circle hits and distinguish equality of the centers in a common lift. Summing over $`q`$ and labels bounds the integral of the off-center count on this set by

```math
\lesssim H^{1-\rho} N /(H^2 L).
```

Since that count is $`\gtrsim N H^{\rho_i-1}`$, the set has measure $`\lesssim H^{-\rho-\rho_i}/L`$. Comparing to (C1), with $`j`$ the remaining position, gives

```math
N H^{\rho-1}\lesssim L\lesssim N H^{\rho_j-1}.
```

Consequently $`\rho_j=\rho`$ and $`L\asymp_* N H^{\rho-1}`$. Both tied positions have the same center as just proved. We can use the larger of their two dyadic bounds in place of $`D_1`$. Indeed on a band with that choice use the corresponding tied position as the first one throughout this comparison, with the same off-center count. Therefore both difference sets in the tied positions have $`\gtrsim NH^{\rho-1}`$ elements in $`q[1,L']`$ with $`L'\asymp_* NH^{\rho-1}`$, for some $`q`$.
This is impossible by [the two-list argument](strips.md#2-two-lists-containing-long-sections) with $`\gamma=1-\rho`$.

## 4. Three positions at one center

It follows that on a set $`S`$ still giving $`\int_S E\gtrsim H/N`$, all three positions have at least half of their hits at the same center. Put

```math
\gamma_i=1-\rho_i,\qquad
0\le\gamma_1\le\gamma_2\le\gamma_3\le1,\qquad
\gamma_1<1.
```

Select a common dyadic band $`D_*`$ for the largest label at that center over all three lists, and a dyadic band for $`q`$. Write $`D_*/q\asymp_* L=N H^\ell`$ on these bands with limiting exponent $`\ell`$. By (C3) in the first position the number of denominators in use is $`\lesssim H^{\gamma_1}`$. Summing the arc lengths $`O(1/(H D_*))`$ over all numerators gives

```math
|S|\lesssim H^{\gamma_1-1-\ell}/N.
```

The bound (C1) and the bound $`\int_S E\gtrsim H/N`$ with (B2) for the third position yield respectively

```math
\ell\le1-\gamma_2-\gamma_3,\qquad
k\ge 2+\ell+\gamma_3-\gamma_1. \tag{C5}
```

Now choose any such center. For each role $`i`$ there are $`\gtrsim N/H^{\gamma_i}`$ members of its difference set in $`q[1,D_*/q]`$. By [the maximal disjoint packing argument](../strip-covers/README.md#1-statement), its list is covered by $`\lesssim H^{\gamma_i}`$ translates of $`q[-D_*/q,D_*/q]`$. The [simultaneous strip bounds](strips.md#1-a-common-step-and-length) thus give, since $`n=1/\alpha>2`$,

```math
\beta-\ell\le1+\gamma_1,\qquad
k\le3-\beta+\ell+\gamma_1+\gamma_2+\gamma_3.
```

Combine the first inequalities here and in (C5), and then the second inequalities. We obtain

```math
\gamma_3\le 2-\beta,\qquad
\beta-1\le2\gamma_1+\gamma_2\le3\gamma_3.
```

Therefore $`\beta\le7/4`$. To finish the proof, [integrate before counting triples](refinement.md). That argument improves this preliminary bound to $`\beta\le3/2`$.
