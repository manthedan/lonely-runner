# Wave 45C — A common binary survivor and a cost of repair

AI-assisted, base 827062d6bb99073b388c0fcd572a280de9407eff. Path B.
Use the Case 1 setting of THM_UNIT_PRESSURE with zero extension.
All six heights below admit the same finite-test survivor. Neither an almost-cover
nor unrestricted feasibility is claimed. THM_W33B_C19_9_CLOSURE requires the
stated transfer of missing mass to near-units and the unit product criterion.

## 1. Pure rows for both parities

For $`2<C\le9/4`$ use THM_ALL_RAYS Steps 8–9. At zero shear take
$`K<z<K+1`$ with $`z>C+Kx`$. Then only the first $`K`$ positive
multiples of the first column occur up to sign. This works with
$`K=2`$ below $`(3-C)/2`$, and with $`K=3`$ on the rest up to
$`1/2`$. In particular the whole gap from three eighths to one half is covered.
For $`1/2<x<1`$ take $`t=-1/x`$ and any positive second coordinate parameter
$`z`$. The vertical coordinate is $`-n/x`$, so exactly
$`K=\lfloor C/x\rfloor`$ multiples occur. This gives two above three quarters.
Ignore endpoints and integral ratios. Strictness persists locally, and almost every mark
has positive Haar measure of primitive partners by positivity of its Euler product
(also for even marks). Fubini and the single-ray union bound give

```math
\sum_{k=1}^K f(kx,ks)\ge1.
```

## 2. Exact feasibility (BARRIER_W45C_PURE)

Use interleaved parity cells of width $`1/112`$, even first, with bits OLD and NEW
in verify.py (each printed as two strings). Each has 223 occupied cells of mass
$`1/224`$ each and fits all heights

```math
C\in\{9/4,11/5,17/8,19/9,21/10,41/20\}.
```

The replay checks pairs everywhere below one except on $`[56,75)/112`$,
where it checks triples. This suffices since $`225/112<41/20`$.
Six subdivisions resolve every image. Thus the rows hold pointwise off boundaries
and under any input integration, including the noncoprime packing giving
$`B-b/2\ge(29/48)D`$ by THM_W38D_P2_NONCOPRIME Step 1.
Odd bins 186 through 224 are full, including a neighborhood of the closed interval
from five thirds to two. Hence the near-unit requirements hold for small constants,
the omitted-pair inequalities there are vacuous and the marginal dominates
$`G(6\mu_j/19)\le1`$. Neither constant-strip antecedent of THM_W38D_ODD_EVEN_PRICE
holds. No linearization of the distribution function is needed.

The parser follows Wave 41C, reading the fixed 182 numerical Q/D/L rows from oracle
and 8 P plus 49 O/M from Wave 34B. Each nonconstant affine term is averaged
by exact reflected interval overlap. P follows from the pointwise pairs.
For O/M the mod-6 means, both lifts, heavy flags and D all equal the bit,
so both Step 13 prices reduce to $`1526S\ge1500`$ and $`1539S\ge1539`$.
Both heavy measures equal occupied mass below two and exceed both floors.
These are numerical tests even where the binary-contact derivation needs extra
hypotheses. No divisor-independent forced bins are imposed. Feasibility below one
settles the contradiction test without determining the minimum mass.

## 3. Adding pointwise O constraints

Use Wave 34B Step 12 with $`x+y<2`$ and $`x+y+\min(x,y)>9/4`$.
At smaller heights use zero extension. For even, odd inputs in bins
$`56\le i<84,\ 100\le j<140`$ split the square by the sum bin
$`i+j+d`$, with $`d\in\{0,1\}`$. Keep triangles with
$`2i+j+d\ge252`$ and $`i+j+d<224`$, ensuring the strict tests inside.
Both masks pass the Wave 41C triple. OLD fails 54 of these 1420 triangles,
including $`(68,116,184)`$. NEW passes all 1420 with a full ray on each.
The next obstruction is outside this band.

## 4. Sharp repair LP (THM_W45C_REPAIR)

For each of the 17 pairs listed in main, interpolate
$`112x=i+t,\ 112y=j+t`$ for $`0<t<1`$. Use even, odd inputs on
the first two lines and odd, odd on the rest. The checked inequalities give strict O
throughout. Write $`u`$ for the actual parity cell means. Average the underlying
full-or-sum-two rule of THM_ALL_RAYS as follows.

At each odd prime sample a nonzero residue pair by assigning probability
$`1/p`$ to each of the three distinct kernel lines of the forms
$`x,y,x+y`$, splitting the remainder equally among the other lines.
Choose uniformly among nonzero points on that line and lift uniformly.
Each form is Haar by scaling symmetry. Take independent primes and independent
binary lifts of the prescribed parities. This law is absolutely continuous relative
to product Haar. Indeed its local total variation distance from Haar is
$`O(p^{-2})`$ by comparison with uniform primitive pairs (kernel probability
$`1/(p+1)`$). Truncations with Haar tails converge in total variation by summability.
Thus the almost-everywhere sum bound averages to one or more. Translate the line
slightly in both coordinates and pass to the limit by local translation continuity
in the integral norm, first trimming endpoints. Therefore, suppressing parities,

```math
u_i+u_j+(u_{i+j}+u_{i+j+1})/2\ge1.
```

All four cells on each line are empty in NEW. Unit dual multipliers have load at
most one, checked by oracle.verify_lp_dual_exact. Selecting the first cell per row
attains 17 in this isolated addition LP. Hence every actual profile adds at least
$`17/224`$ off NEW and must remove at least $`16/224=1/14`$ on NEW,
so its integral distance is at least $`33/224`$. This excludes a neighborhood,
leaving the unrestricted nonconstant problem open.
