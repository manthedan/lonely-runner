# Wave 38D — what the forced set costs on three rays

AI-assisted proof for independent review. Base `2f5b80e11d036dc9e946b8d60220c715ace3fde2`.
The four supplied blocks are in `w36b_src`. Its wrapper and hashes are local reconstructions.
Neither the original wrapper nor reference hashes were supplied or present at the pin.

## Audit of Wave 36B

**1. Source and normalization (original Steps 1–4).** Use precisely the Case 1 assumptions and notation
of `THM_UNIT_PRESSURE` Steps 1 and 6. Its (5) reads, for almost every odd $`r`$ with
$`f(y,r)<1`$ in $`2-a<y<2`$ (joint almost everywhere),

```math
Q(r)-1\ \ge\ \tfrac18\int_{2y-2}^{2}
\mathbb E[f(z,s)\mid (s,r)=1,\ s\equiv r\bmod4]\,dz. \tag{5}
```

The event has measure $`\rho(r)/4`$ by independence, positive almost surely since
$`\mathbb E\sum_{p\mid r}1/p=\sum_p p^{-2}<\infty`$. In the source notation multiplying by
$`\rho`$ gives $`I/2`$. The noncoprime window slice of mass $`b`$ lies inside the mass domain
and outside the coprime integral, so $`M\ge\rho Q+b\ge\rho+I/2+b`$.
Substitution of $`I=\mu_j/4-b`$ gives $`8(M-\rho)\ge\mu_j+4b`$.
Fubini gives the forced set and marginal row separately for each odd class. The set is measurable,
generally not a finite cylinder. Both oracle grids have zero odd mass there. Positive window mass
forces a positive set by Step 2 below, so the flat original example fails.

**2. Distribution (original Step 5).** Independent Bernoulli bits give the polynomial factors
$`(p-1+X^{w_p})/p`$. Nonnegative exponents permit truncation to indices strictly below the scaled
threshold, hence exactly its ceiling many bins. For sufficiency use $`1-\rho\le\sum_{p\mid r}1/p`$,
upward weights and downward rounding of both contributions. In each bin the independent tail fails
with probability at most its mean divided by the remaining room, capped at one. Ceilings through
a million and the integral from 999983 bound that mean. Necessity uses
$`\sum_{p\mid r}1/p\le-\log\rho<-\log(1-\tau)\le\tau/(1-\tau)`$,
downward weights and upward rounding. Induction preserves both bounds even at weight zero.
For odd positive integer $`P\ge1/\tau`$, avoiding all odd primes through it costs a probability
factor at least $`P^{-1/2}`$ by squaring the product over all odd integers from three and telescoping.
The remaining mean is bounded by $`\sum_{k\ge1}(P+2k)^{-2}\le1/(2P)`$ by integration.
Independent Markov therefore gives $`G(\tau)\ge1/(2\sqrt P)`$.

**3. Strip (original Step 6).** Strict sublevels increase to the limiting strict sublevel from below.
As $`y\downarrow2-a`$, the lower argument $`t_1(2-y)/4`$ increases to at least $`t_1/16`$.
A strict gap thus holds almost everywhere on an interval, without requiring a trace of the profile.
The five replayed lower bounds rounded down in millionths are
254005, 247886, 237574, 220675 and 157909. The least admissible odd integer for
$`\tau=t/16`$ is at most $`16/t+2`$ and $`64t+8t^2<1`$ through $`1/65`$.
The endpoint $`114/65`$ gives argument $`1/65`$ and lower bound 255102 millionths.
One class suffices. Read all interval conclusions almost everywhere.

**4. Barrier (original Step 7, repaired).** The additional upper DP gives $`G(1/36)<3/10`$,
covering the whole claimed upper interval since $`ta/4<t/12`$. The original rational family
passes the specified marginal tests only. Its sharp frame also fails the four-ray inverse since
$`S+m=2`$ with neither equality model, independently of right saturation.
At $`C=9/4`$ write $`F(t)=G(t/16)`$. The infimum of passing points $`F(t)\le t`$
in $`[63/250,27/100]`$ passes by monotonicity, and is a fixed point by left continuity from failing points.
The endpoint signs are strict by replay, hence this point is interior. Uniqueness is unproved.
For the imbalance the product through 23 is below one half and $`G(0)=0`$. This checks only
the closed row, without certifying any finer frame tests.

**5. Naive repair (original Steps 8–9).** Require positive filling with equal split over the two
nonzero ternary digits and independence from binary refinements and higher ternary digits.
The actual forced set has these symmetries for equal constant marginals. An arbitrary subset of
3-units need not. At the Wave 34B Step 4 midpoint the only rows are the four singletons
by its Step 2, with the last above two. Use the same redistribution throughout the lower interval.
Fix odd binary inputs and ternary first digits zero and nonzero respectively. The means over the
remaining primes are $`u,(3t-u)/2,1-t,0`$ even after full local conditioning.
Since $`(3t-u)/2<1/2`$, the maximum is $`1-t`$ and $`S+m=2-(t-u)/2<2`$.
The strict real cell has positive measure. No necessity of a particular repair follows.

## New result — THM_W38D_ODD_EVEN_PRICE

**6. Forced residues.** Assume $`2<C\le9/4`$ and odd mod-four means on $`(2-2a,2)`$
equal to $`(t,t)`$ for $`63/250<t<1/3`$, or $`(1/2,0)`$ with $`t=1/4`$.
For $`7/4<q<44/25`$ let $`Q_k`$ now denote the odd means at position $`q`$
conditional on residue $`k`$ modulo three. Their sum is $`3t`$.
In the equal case the forced fraction among odds is at least
$`G(3/200)>63/250`$ since $`t(2-q)/4>3/200`$. All forced marks avoid three
and split equally between the two units. Thus both unit means exceed $`189/500`$,
so each entry is below $`1-189/500<5/8`$. In the imbalanced case each is at most
one half by independence of the zero mod-four class from the ternary digit.

**7. Real frame.** Take almost every positive $`x,y`$ with $`q=x+y`$ as above and
$`q+\min(x,y)>9/4`$. At zero shear in `THM_ALL_RAYS` Step 8 use inputs $`x,q`$.
The first coefficient has absolute value below two. For coefficient one the only horizontal
values within height are $`x,-y`$, and for zero only the primitive $`q`$ up to sign.
There are no doubles and the cell is strict. Write $`X_i,Y_j`$ for the odd mean at
$`x`$ and even mean at $`y`$ conditional on ternary residues $`i,j`$.
For every pair except $`(0,0)`$ apply Wave 34B Steps 6–11 (local lemma of
`THM_W34B_MOD6_PRESSURE` using `THM_FOUR_RAYS` and ternary carry).
The forms are the two inputs in the basis $`x,y`$ and their sum, with unit determinants.
Thus with $`H=9999/10000`$,

```math
X_i\ge H\quad\text{or}\quad Y_j\ge H\quad\text{or}\quad X_i+Y_j+Q_{i+j}\ge3/2.
```

**8. Sum the rows.** Assume $`\sum X_i\le1`$. For each nonzero $`j`$ with $`Y_j<H`$,
summing all three inequalities when no $`X_i`$ is heavy gives $`Y_j\ge7/6-t`$.
If one is heavy, the remaining two sum to at most $`1-H`$ and give
$`2Y_j\ge3-(1-H)-3t`$, stronger. At zero use the two nonzero inputs to get
$`Y_0\ge1-3t/2`$ if neither is heavy. With a heavy input the other alone gives
$`Y_0\ge3/2-(1-H)-5/8`$. Heavy outputs meet the desired bounds directly. Consequently

```math
f_{\mathrm{even}}(y)\ge 10/9-7t/6\ge 1-t+1/18.
```

**9. Scope.** An open square around $`x=y=351/400`$ lies inside this cell and
$`(4/5,19/20)^2`$. No rebalancing retaining the Wave 34B parity means there survives,
even allowing arbitrary changes above two. The imbalanced case uses the zero class directly.
The strip alone does not prescribe the middle means. `OPEN_W36B_SATURATED_WINDOW` remains open.
