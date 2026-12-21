# The mixed count

[Theorems](README.md) · [Exponential estimate](score.md)

## 1. Reduction

Assume (3) of Theorem 2. If along any sequence $`x\to\infty`$ one
has $`H_{\mathcal B}(x)=O(\sqrt{\log\log x})`$, apply
[the prime-count theorem](../prime-counts/README.md#1-statement)
with all primes outside $`\mathcal B`$. Its prime profile condition
holds since restricting to fewer primes only decreases the count.

Thus assume $`L=\log\log x\to\infty`$ and
$`H_{\mathcal B}(x)/\sqrt L\to\infty`$. Fix $`\epsilon>0`$. By
exhaustion and diagonal choice as in
[the prime-count reduction](../prime-counts/application.md#1-profiles-and-the-incidence),
after removing at most $`\epsilon N`$ sparse labels and using a fresh
election we may impose on every remaining label

```math
b_y\le \kappa\log\log y,\qquad
b_{\mathcal B,y}\le \kappa' H_{\mathcal B}(y) \tag{10}
```

with fixed $`\kappa<c_*,\ \kappa'<c_{\mathcal B}`$, from some fixed
large $`y`$ up to a cutoff tending to infinity sufficiently slowly
with $`N`$. We can take $`\kappa,\kappa'`$ positive. Use (10) through
every fixed prime block, taking the limit in $`N`$ first.

Take a bit selection on the layer and fixed intervals on all three
positions, with any sublists of the sparse speeds retaining the
same election. Use
[the real frequency reduction and the test (18)](../prime-counts/application.md#1-profiles-and-the-incidence).
Thus for a contraction $`C`$ commuting with the base multipliers and
the affine substitutions (7) of
[the incidence operator](../prime-levels/incidence.md#2-the-operator),
we are to prove

```math
\langle C f_R,f_L\rangle=0 \tag{11}
```

when the two real frequency bands $`I_R,I_L`$ are disjoint compact
intervals.


## 2. Good and bad primes

Use $`R=\exp(\exp(L^{1/3}))`$ and all primes in $`[R,x]`$. Let
$`B=\mathcal B\cap[R,x]`$ and denote its reciprocal sum by $`H_b`$.
Thus $`H_b/\sqrt L\to\infty`$. Split the horizontal profinite index
by the set $`G`$ of primes in the block at which the limiting
progression value is a unit. It avoids $`B`$, and every other prime
has probability at most $`1/p`$ to be omitted from $`G`$. As in
[the horizontal split](../prime-counts/application.md#2-the-good-primes-on-a-piece),
we may discard pieces where the primes belonging to neither set
have reciprocal sum above one, at norm cost $`o(1)`$ on the original
tests. On each remaining piece

```math
H_g+H_b=L+O(L^{1/3}). \tag{12}
```

Use the test functions and finite variables there. Recall the
real frequency $`\tau`$ and the sparse sequence factor

```math
F_N(\omega,a)=\sum_w \phi(w\omega)
1_{\{wa\in\widehat{\mathbb Z}\}}R_w(wa)
```

in measure $`d\omega\,da/N`$, with bounded compactly supported $`\phi`$
and election masks $`R_w`$. The vertical factor on the block is the
integral indicator at every prime. At the primes in use $`F_N`$
has just the local factors $`h_0,h_1,\ldots`$ since each test there
depends only on the denominator shell. The $`L^1`$ and $`L^\infty`$
bounds are uniform by election, and (4) follows from (10) with

```math
b=\kappa'' H_b,\qquad
\kappa'<\kappa''<c_{\mathcal B}. \tag{13}
```

Indeed $`a_p\notin\mathbb Z_p`$ requires $`p\mid w`$ at a contributing
label. Also $`H_{\mathcal B}(x)=H_b+O(L^{1/3})`$, so the fixed
increase of $`\kappa'`$ suffices.

At $`p\in G`$ conjugate away the vertical coordinate and omit it
as in [the local constructions](../prime-exceptions/blocks.md#3-a-two-dimensional-space-at-each-active-bad-prime).
The necessary invariance under integral translations holds for
these tests at every prime in the block by integrality and the
election. At $`p\in B`$ the progression value belongs to $`p\mathbb Z_p`$.
Use the isometry (9) from the same construction. After all these
operations use the same letter $`C`$ for the resulting contraction,
acting identically on each copy in the direct sum of outcomes.
The two tests become $`F_R,F_L`$ in this direct sum. Their pairing
is unchanged.


In this space use the score $`S(c)`$ from
[the exponential estimate](score.md#1-two-kinds-of-primes).
For (5) use the operators
$`2r_p\operatorname{Re}(e^{ic\log p}U_p)`$ with the actual good
dilations $`U_p`$. The score commutes with $`C`$ since these dilations
do and the matrices (6) act on the added coordinates only.
Also the score commutes with real frequency projections, although
we do not require $`C`$ to do so.

Inequality (7) applies to the sparse part of our two vectors at
fixed frequency. This follows by
[the passage of quadratic inequalities](../prime-exceptions/blocks.md#4-passage-of-quadratic-inequalities).
Indeed the good dilations have local form $`e^{-i\tau\log p} Z_p`$
on the initial vectors up to outside unit rotations. The isometries
at $`B`$ have the phases used in (8), again up to rotations. All
these rotations preserve the inputs since their numerator and
vertical tests are divisibilities and elections. For the exponential
one uses norm approximation by polynomials on the bounded spectrum
at each fixed block. As in [the application of the moment bounds](../prime-counts/application.md#3-using-the-exponential-estimates),
the calculations on the finite sequences are uniform in $`\tau`$
and horizontal data. Hence (7) can be integrated against the
squared scalar frequency weight and with the vertical and horizontal
cutoffs. All spectral cuts below are bounded above by these continuous
functions in the limit.

## 3. The input estimate

Set

```math
\lambda=\log(11/6),\qquad
\alpha=\tfrac12\log(11/36)<0.
```

By the definition of $`c_{\mathcal B}`$ in (2) we may fix a constant
$`\delta>0`$ so that

```math
2\lambda+\alpha\kappa''\ge1+2\delta. \tag{14}
```

Divide $`I_R`$ into equal intervals of length between $`r/2`$ and $`r`$,
with $`r=(L^2\log x)^{-1}`$, assuming positive length of the band.
Write $`c_j`$ for the centers, $`F_j`$ for the corresponding intervals
of $`F_R`$, and use

```math
P_j=1_{\{S(c_j)\ge 2H_g+(1+\delta)H_b\}}.
\tag{15}
```


The replacement of $`F_R`$ by $`\sum_j P_j F_j`$ costs $`o(1)`$ in norm,
summed in squared norm across the orthogonal pieces. In fact on
interval $`j`$ we have $`C_G(\tau-c_j)=H_g+O(L^{-3})`$ and likewise
for $`B`$. At $`v=-u`$ for $`0<u\le v_0`$ the exponent of (7) thus equals

```math
-u(2H_g+2\lambda H_b+\alpha b)+O(u^2 L)+O(1),
```

since $`m(v)+d(v)=(11/6)^v`$ and $`m'(0)=\alpha`$.
Use the bound
$`1-P_j\le\exp(u(2H_g+(1+\delta)H_b-S(c_j)))`$.
With (13)–(14) the total upper bound for the squared loss is

```math
O(1)\exp(-u\delta H_b+O(u^2 L)).
```

Here one integrates and sums as in §2, using disjoint interval
and horizontal pieces. Taking $`u`$ a sufficiently small fixed
positive multiple of $`H_b/L`$ proves the assertion since
$`H_b/\sqrt L\to\infty`$.

## 4. The output estimate

By transferring $`P_j`$ through $`C`$ and applying Cauchy–Schwarz as
in [the sum on the left](../prime-counts/application.md#5-the-sum-on-the-left),
it suffices to show

```math
\sum_j\|P_j F_L\|^2=o(1) \tag{16}
```

with the sum over the retained pieces understood. For each term
use the upper bound on $`P_j`$ by the exponential with parameter one.
Since $`m(1)=1`$ and $`d(1)=5/6`$, (7) bounds the resulting contribution
on the sparse part at $`\tau\in I_L`$ by a constant times

```math
\exp\!\left(-H_g-(1+\delta)H_b+
  2C_G(\tau-c_j)+\tfrac53 C_B(\tau-c_j)\right).
```

The sum of the exponentials of the last two terms over $`j`$ is
$`O((1+L)/r)`$ uniformly in $`\tau`$ and in the pieces. Indeed it is
the weighted geometric mean term by term of
$`\exp(2 C_{G\cup B})`$ and $`\exp(2 C_G)`$, with weights $`5/6`$ and
$`1/6`$. Bound by the weighted arithmetic mean and use
[the endpoint cosine bound](../prime-levels/separation.md#3-joint-integration)
for both subsets.


By (12) and $`\log(1/r)=L+2\log L`$ the logarithm of the bound
after summation is at most
$`-\delta H_b+O(L^{1/3}+\log L)`$, tending to minus infinity.
Integrate against the scalar weights as before to get (16).
Together with §3 and the discarded pieces this proves (11), as
required.
