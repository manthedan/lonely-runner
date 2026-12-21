# Wave 38D Phase 2 — paying for the noncoprime marks

AI-assisted proof for independent review. Base `2f5b80e11d036dc9e946b8d60220c715ace3fde2`.
The equal constant window is excluded. The finite averaged system still admits mass below one.
No unrestricted closure or actual almost-cover construction is claimed.

## 1. A pure-ray packing (THM_W38D_P2_NONCOPRIME)

Take the actual Case 1 hypotheses of `THM_UNIT_PRESSURE` with $`2<C\le9/4`$.
Use zero extension to $`9/4`$, Lebesgue times Haar measure, total mass $`M\le1`$,
$`a=(3-C)/3`$, and the notation of `THM_W36B_MARGINAL_SATURATION`.
For odd $`r`$ let $`E=\{s:(s,r)\ne1\}`$, $`D=1-\rho(r)=m(E)`$,
and $`B=\int_E\int f(z,s)\,dz\,dm(s)`$. For $`j=r\bmod4`$ and $`2-a<y<2`$ let
$`b`$ be the portion of $`B`$ in $`2y-2<z<2,\ s\equiv j\bmod4`$.

For almost every input $`(x,s)`$ the following pure rows hold:

```math
\sum_{k=1}^{K} f(kx,ks)\ge1,\qquad
K=\begin{cases}2&0<x<3/8,\\
  \lfloor9/(4x)\rfloor&1/2<x<1.\end{cases}
```

Indeed use `THM_ALL_RAYS` Steps 8–9. In the low interval take zero shear and denominator
$`9/4+2x<q<3`$ above two. Only the first two multiples fit. In the other interval take
columns $`(x,0),(z,-1/x)`$ with $`z>0`$ (shear $`-1/x`$), excluding the second direction.
Ignore boundary positions. These are strict cells, with open perturbations, and almost every
mark has positive measure of primitive partners since $`\rho(s)>0`$ almost surely.
The single fused ray is certain and its activation is bounded by the sum.

Integrate these rows only on $`s\in E`$. Multiplication by $`k`$ preserves membership in
$`E`$ in the forward direction. The map $`(x,s)\mapsto(kx,ks)`$ preserves measure onto
its image since the real dilation cancels the index of the mark subgroup.
Allow unit load except half load on odd class $`j`$ in $`(3/2,2)`$.

* Low. Use $`(3/16,3/8)4^{-n}`$ for all integers $`n\ge0`$. These intervals and their doubles
are pairwise disjoint up to endpoints. Their input lengths sum to $`1/4`$. Beyond $`3/8`$
all outputs here are even and below $`3/4`$.
* High. Use $`(3/4,1)`$, length $`1/4`$. Its doubles are even in $`(3/2,2)`$.
* Middle. Use odd inputs in $`(1/2,3/4)`$. The first images are odd, the doubles even in
$`(1,3/2)`$, the triples odd in $`(3/2,9/4)`$ and any fourth images even above two.
Only triples can meet the discounted region. Halve the input weight precisely when
$`x<2/3`$ and $`3s\equiv j\bmod4`$. The contribution divided by $`D`$ when positive is
$`1/8-(1/6)(1/4)(1/2)=5/48`$ by independence from the binary mark.

These image families do not overlap. For $`y<7/4`$ the window can extend below $`3/2`$,
so for the full discount argument restrict first to $`7/4<y<2`$. Then

```math
B-b/2\ge(29/48)D,\qquad
M-B-\rho(r)\ge\tfrac12(\mu_j(y)/4-b)
  \quad\Longrightarrow\quad
\mu_j(y)\le(19/6)D-8(1-M).
```

The second inequality holds for almost every omitted pair by `THM_UNIT_PRESSURE` Step 6 (5).
Consequently $`f_j(y)\ge G(6\mu_j(y)/19)`$ there, meaning almost every position in
$`(7/4,2)`$ after averaging the forced marks, with $`G`$ as in `OBJ_W36B_UNIT_LAW`.
The argument uses the original coprime payment before discarding its noncoprime complement.

## 2. Constant window and nonconstant bands (THM_W38D_P2_STRIP)

Use the fixed half-unit interval $`(3/2,2)`$, contained in every requested strip.
If the average of class $`j`$ on this interval is at least $`u`$, then as $`y\downarrow7/4`$
the integral $`\mu_j(y)`$ tends increasingly to at least $`u/2`$.
Thus $`G(3u/19)>v`$ excludes an essential upper bound $`v`$ on any right neighborhood.
The audited Wave 36B lower DP gives, in millionths rounded down,

```math
\begin{array}{c|rrrr}
  1000u&252&310&327&331\\
  10^6G(3u/19)\ \text{at least}&316613&331363&333234&333471\\
  v&310/1000&327/1000&331/1000&1/3
\end{array}
```

Use upward reciprocal weights at scale 18000 through 4000, downward rounding at
$`10^{40}`$, and the independent first-moment tail of Wave 36B Step 5.
Together with `THM_W36B_STRIP_KILL` this excludes any positive constant through one third
in either class. A zero class throughout the strip contradicts `THM_THIRD_PAYMENT` (1):
choose a smaller open interval inside $`(5/3,2)`$, restrict to the specified odd class,
and pass the positive near-unit mass to the limit by finite truncation as in `THM_UNIT_PRESSURE` Step 1.
This excludes $`(1/2,0)`$ independently. If both half-unit averages are at least $`331/1000`$,
even an odd parity cap of one third near $`7/4`$ fails. A cap alone is unresolved.

## 3. Finite LP barrier (BARRIER_W38D_P2_INTEGRATED)

At $`C=9/4`$ use the 182 numerical Q/D/L rows in `oracle.binary_contact` (nested routine),
the 57 integrated Wave 34B packing rows including both Step 13 prices and the heavy bounds,
the pure rows used above, the Wave 36B and new saturation rows, and Phase 1's conditional price.
The binary-contact forced bins 49–62 require divisor independence, absent here.
The numerical Q/D/L rows are tested even after deleting the extra bin described below.
No assertion that their original averaging proof applies to unrestricted profiles is needed.

`EX_W38D_P2_MASK` uses `mask.json`, two arrays of thousandths for even and odd marks.
On bin $`i=\lfloor112x\rfloor`$, use the bit $`1_{\{U(x)<z_{e,i}\}}`$ where $`z`$ is the array
divided by 1000. Set $`U(x)=\{112x\}`$ above one and $`U(x)=1-U(2x)`$ below one.
This is uniform on each bin by descending induction on positive bins, and on bin zero
by splitting into dyadic preimages of bin one. Bin zero is full anyway.
Additionally fill odd marks prime to three on previously empty bin 225. Thus divisor
independence fails, and the mass is $`(222031/1000+2/3)/224=668093/672000`$.
In particular $`T(f)=\varnothing`$ by integration over one period.

* The pure pairs pass pointwise since each parent threshold plus each even child threshold
is at least one and the phases are complementary. Middle odd inputs are full.
Odd marks are full on bins 186 through 224, covering the third-payment and two-sided
near-unit requirements for sufficiently small constants. Both omitted-pair inequalities
are vacuous there. The Phase 1 strip hypotheses fail and odd means exceed one third near two.
* On every signed affine image the integral is the length-weighted bin average after reflection.
Before the addition only parity matters, so any lift with the indicated binary parity gives
the same integral. The 1139 Q/D/L terms give minimum row sum one.
On the 49 O/M rows the minimum integrated sum is $`7001/7000`$. Below two every parity
cell is binary, hence $`h=k=D=f`$ in Wave 34B Step 13. Thus both integrated prices hold
even at fixed primitive ternary inputs. The eight P rows follow pointwise.
The heavy measures at six and twelve coincide with the mass below two and exceed both bounds.
* This is strictly an averaged barrier. Take $`112x`$ just above 70 and $`112y`$ just above 113,
with $`112(x+y)<184`$. This is a strict O triple, but the even, odd, odd entries in bins
70, 113, 183 are all zero. Thus even the pointwise sum fails, as does four-ray padding.
The example cannot realize an almost-cover. The unrestricted wall and general nonconstant window stay open.
