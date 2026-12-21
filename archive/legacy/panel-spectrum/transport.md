# A window at a moving prime is approximated by an affine subspace

[Arithmetic setup](windows.md) · [Affine rows](latent.md) · [The discrepancy estimate](discrepancy.md)

## 1. Statement

Use the notation of [Arithmetic windows](windows.md), so $`b`$ is a fixed prime at which all speeds are units. Write $`K=(0,1,R)`$, $`K'=(0,1,S)`$ with $`S=bR`$. Apply [Affine rows](latent.md) to the marked record there, with a countable test list including all cylinders we use. Denote by $`C`$ one of the four rows seen under $`\rho_n`$ and by $`A,m`$ its $`K`$ points and their count. On any event in those experiments we may choose an affine subspace $`P`$ of the row with

```math
c_* m\le |P|\le C_*m,\qquad m>0 \tag{1}
```

for fixed positive constants. We can use all four rows and their joint records to make this choice. Write $`|U|_P=|U|/|P|`$ for subsets of $`P`$.

Use primes $`p\ne b`$ at distance from powers of two as in [the index obstruction](../panel-fourier/primes.md#1-divergence), with relative gap $`10^{-3}`$. Use brackets for the averages

```math
[g_p]_Y=\frac1{H_Y}\sum_{p\le Y}\frac{g_p}{p},
  \qquad H_Y=\sum_{p\le Y}\frac1p\to\infty
```

on this set. We may omit sets of primes of finite reciprocal sum. Fix a block parameter $`j`$ as in [the setup](windows.md#1-ordinary-records-and-a-choice-of-prime) and one large level index, using a zero test when it is unavailable. Omit also the exceptional primes in (1) of that setup. Write $`e`$ for the chosen level and $`B`$ for its offset. Use the limiting tags on the hit at $`x=n_0/v`$ to define, for $`0\le c<p`$,

```math
D_c=\{x\in A\cap P:\ \nu_p(v)\ge e,\
n_0+c vB\equiv0\bmod p\}. \tag{2}
```

The congruence uses the stabilized unit $`p^eB\bmod p`$, which we can retain by subsequence. At level $`e`$ this selects exactly one $`c`$. At higher levels it requires $`p\mid n_0`$ for all $`c`$.

**Proposition.** For any $`\epsilon>0`$, after subsequences in $`n`$ if necessary, one can use affine subspaces $`L_c\subseteq P`$, possibly empty, for which

```math
\limsup_{Y\to\infty}\left[
  \limsup_{n\to\infty}\int
\sum_{c=0}^{p-1}|D_c\triangle(A\cap L_c)|_P\,d\rho_n
\right]_Y
  \le\epsilon. \tag{3}
```

The integral is on the event of (1). This also holds simultaneously for finitely many indices or rows, so one may select the large index and row using the records. Bounds below permit the inner limit superior to be taken along any further subsequence.

For the proof set $`k=b^h`$ with $`p<k<bp`$, and use

```math
y=T_{c,l}x=(k/p)(x+cB)+l,\qquad 0\le l<k. \tag{4}
```

Here the superscript $`h`$ denotes the least exponent giving $`b^h>p`$. Use uniform $`l`$, independently for each test if desired. All integrated estimates allow this averaging. At the end one can choose minimizers of the discrepancies in (3).

Viewed as a change of marks, (4) is (2) of [Arithmetic windows](windows.md#2-a-countable-group-of-windows). It leaves the row coordinates unchanged. In particular (2) implies that $`y`$ is present in $`K'`$ with the same vector, even if a smaller label wins there. We compare records before and after (4) for each fixed $`p,c,l`$ before making prime averages.

There is a useful uniqueness in reverse. For any given terminal point $`y`$, the condition $`T_{c,l}^{-1}y\in K`$ determines at most one $`l`$ even when $`c`$ varies. Indeed $`x=n_0/v`$ and $`B`$ are integral at $`b`$, so $`y-l`$ must be divisible by $`k`$ there. This uses only the center and is independent of a choice of representative. As with the other arithmetic tests below, this is a finite identity before passage to limits. For each fixed $`p`$ the admissible choices are detected by occurrences in finitely many windows, so it holds in the limit.

## 2. The image of (2)

Use the [covering construction](latent.md#5-covering-by-affine-subspaces) for $`K'`$ with tolerance $`\epsilon_0`$. Write $`B'`$ for its exceptional set and $`U'`$ for the union of its selected subspaces in the terminal row. Thus

```math
\limsup_n\int |B'|\,d\widetilde P_n\le\epsilon_0,
  \qquad |U'|\le C_0 |A_{K'}| \tag{5}
```

for a fixed $`C_0`$. For $`L_c`$ use the intersection with $`P`$ of the one selected terminal subspace with largest intersection, taking the empty set if necessary.

Here are the details of transferring estimates. For an upper bound on the normalized cost in a single row use

```math
\int |F|_P\,d\rho_n\le
  \mu(K)^2 c_*^{-1}\int |F_0|\,d\widetilde P_n \tag{6}
```

whenever $`F`$ is a subset of a set $`F_0`$ determined by the row alone. This follows from the marginal bound in [Affine rows §4](latent.md#4-rows-seen-by-circuits) and (1). When the bound uses the transported row, (3) of that chapter changes variables with an $`o(1)`$ error for each fixed transform whenever the test is bounded by a fixed constant times the count in the relevant window. The formula applies to every fixed window, including its translates.

By [the two-window comparison](latent.md#6-comparing-two-windows), the integrated loss of points in $`D_c`$ outside $`L_c`$, apart from those in $`B'`$, tends to zero for each fixed $`p,c,l`$. Indeed we compare $`K`$ with $`T_{c,l}^{-1}K'`$. In (6) one may take the maximum of the two-window loss over all $`P`$ of (1). On comparable counts the argument in (5)–(6) of that chapter bounds this maximum after removing $`B'`$, with the chosen largest intersection. The two tails have cost tending to zero as the fixed comparison constant increases. This proves the assertion without any uniformity in $`p`$.

For points going into $`B'`$, apply (6) and change variables to the terminal row, retaining the requirement $`T_{c,l}^{-1}y\in K`$. Summing over $`c`$ and averaging over $`l`$ costs at most $`p/k`$ times the integral of $`|B'|`$, before the fixed factor of (6), by reverse uniqueness. This is at most $`\epsilon_0`$ in upper limit.

## 3. Additional points in the selected subspace

Bound the other discrepancy by counting $`x\in A\setminus D_c`$ from $`P`$ that go into $`U'`$. Again use (6), marking $`y`$ by the test on its preimage and changing variables.

For $`\nu_p(v)<e`$ the terminal center determines also at most one $`c`$. Indeed $`e\ge1`$ and multiplying

```math
(p/k)(y-l)=x+cB
```

by $`p^e`$ shows that the right side is congruent to $`c p^e B\bmod p`$. Thus these entries cost at most $`1/k`$ times the integrated size of $`U'`$ before the fixed factor, tending to zero by (5).

For the other entries $`v`$ supplies the center with denominator $`p`$ in the sense that

```math
p v y\in\mathbb Z,\qquad
|Nv(t'-y)|\le S, \tag{7}
```

where $`t'=T_{c,l}t`$. Define $`K'_d=(0,d,S)`$ for every positive integer $`d`$. By (7) the image belongs to $`K'_p`$, regardless of election there. Put $`\mathcal B_D=\bigcup_{d\le D}K'_d`$. By (5) we can pass to a subsequence on which

```math
\int |U'\cap\mathcal B_D|\,d\widetilde P_n
```

has a limit for each positive integer $`D`$, with these limits increasing to a finite value. Choose $`D`$ so the remaining increase is at most $`\epsilon_0`$. For **each fixed** $`p`$ this bounds in upper limit the same integral with $`U'\cap(K'_p\setminus\mathcal B_D)`$. As in §2 the reverse uniqueness gives a factor at most $`p/k`$ on summing the preimage tests over $`c`$ and averaging over $`l`$. Thus it suffices to count the extra points going into the fixed $`\mathcal B_D`$.

## 4. Losses under multiplication by $`p`$

We give the arithmetic bound first. At the input the elected speed is $`v`$ and its level is at least $`e`$. Failure of (2) gives $`\nu_p(y)=-\nu_p(v)-1`$ by (4), since $`n_0+c vB`$ is integral and a unit at $`p`$.

If $`y\in K'`$ let $`w`$ be its ordinary elected speed. Necessarily $`\nu_p(w)\ge\nu_p(v)+1`$. Thus $`wB`$ is integral. Also $`w(y-l)`$ is an integer divisible by $`k`$, since $`y-l`$ is divisible by $`k`$ at $`b`$. Hence

```math
wx=(p/k)w(y-l)-c wB
```

is integral. If $`w\le v`$ it would supply the center at the input, contradicting election there since $`w=v`$ is impossible. Therefore $`w>v`$. By (7), the ordinary mask $`r_w`$ with value one at $`wy`$ has value zero at $`pwy`$, since $`v`$ is smaller and supplies that center after multiplication.

If $`y\in K'_d`$ but $`y\notin K'`$, take an elected entry at speed $`w`$ with numerator $`a=dwy`$ and error $`s=Nw(t'-y)`$. Use the mask

```math
F_{d,w,s}(a)=
  \mathbf1_{\{\text{there is no speed }u
\text{ with }dw\mid ua\ \text{and } |s|u/w\le S\}}.
```

It is one because $`y\notin K'`$, and it vanishes at $`pa`$ by (7). This mask depends on $`\gcd(a,dw)`$ and is nonincreasing in its divisibility order.

In either case we charge a loss depending only on the terminal occurrence and $`p`$. The integrated number of points of $`\mathcal B_D`$ causing any such loss tends to zero in prime average. To verify this at finite speed lists, include all raw terminal occurrences in the charge. For each speed and denominator $`d`$ the raw mean in $`ds`$ is $`d\,ds/N`$ on $`[-S,S]`$ with uniform numerator modulo $`dw`$ for sufficiently long common periods (or integrate a full number of periods at the fixed denominator). More explicitly, at this speed there are $`dw`$ centers per unit period, and the length per center is $`ds/(Nw)`$. Use the ordinary mask when $`d=1`$ and the displayed mask otherwise.

For either mask $`F`$, using a uniform residue $`a`$ modulo $`dw`$, the nonnegative loss $`\mathbb E[F(a)-F(pa)]`$ has harmonic average at most $`H_Y^{-1/2}`$. Indeed lift the period also through the tested primes. Then $`\mathbb E F(pa)=\mathbb E[F(a)\mid p\mid a]`$, and $`\sum_{p\le Y}1_{p\mid a}`$ has variance at most $`H_Y`$. Apply Cauchy–Schwarz to its covariance with $`F`$. This is the [prime averaging argument](../divisibility-panels/transport.md#1-source-mass). Integrate in $`s`$ and sum over the fixed denominators and speeds. The bound is $`O_{D,S}(H_Y^{-1/2})`$.

For clarity, the test at a terminal point that **some** preimage giving the discrepancy exists is a finite window test at fixed $`p`$. The preceding charge bounds its intensity by taking limits of the finite inequalities. One need not include the masks themselves among the limiting marks. By (1) of [Affine rows](latent.md#2-rows), the integrated count of these terminal points under $`\widetilde P_n`$ is their intensity. Again reverse uniqueness costs at most $`p/k`$ in the sum over $`c`$ with averaged $`l`$. This proves the required negligible cost on the fixed collection. Choose $`\epsilon_0`$ small enough in (5), accounting for the fixed factor in (6), to conclude (3).
