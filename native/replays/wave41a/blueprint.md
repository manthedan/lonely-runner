# Wave 41A independent audit and replacement steps

Base `5a10dce83fff97820237d5167186a5e2fdaee17f`. Read with Wave 39A Steps 1–16 (which cite an older pin). The following corrections take precedence. The probability and cutoff in Step 1 survive. The original barrier does not follow in its stated generality.

## Budget and early exits

Write $`l=\log n,J=10^{10000},\gamma=1/J,l_0=10^7J`$. At the endpoint $`e^{l_0/(100J)}>10^{33333}>400J^2l_0`$, and the ratio increases. Hence for every stage

```math
n^{4/5}\le B_j=n^{4/5}(400J^2l)^j\le n^{81/100},\qquad
10^{1000100}l^{10}<n^{1/1000}.
```

The latter follows at the endpoint from $`\log 10<3`$ and then by log differentiation. The same checks work with exponent 100000, multiplier $`10^8`$ and 10000100 replacing 1000100. Since $`e<3`$ and $`3^{l_0}+1<4^{l_0}`$, rounding is harmless. The old base-two logarithm is $`(10^6J_{old})^{12(J_{old}+2)}`$, not its decimal logarithm.

For $`j<J`$, $`r+3\le2J^2l`$. The dimension gap and Hermite construction of pinned Effective Coprime Step 4 apply verbatim. In particular $`\log(r\,r!T^r)\le 500J^4l^2B<n^{0.85}`$. Counting common prime powers by their maximal retained exponent at each prime gives Step 5 by charging its logarithm to at least $`n^{0.4}`$ rows for large primes. Residual neighbors share an unretained power, giving degree below $`40Jl n^{0.4}<n^{0.5}`$ (allow equality in the first bound).

Step 6 costs at most $`12J^2l n^{0.85}<10^{-300}n`$. After the two exits, a line with multiple rows has multipliers divisible by the corresponding speeds by coprimality, hence all such speeds are below $`e^{0.11n}`$. Thus multiplicity $`h<0.51n`$ and $`211/(400h)>1/n`$. Gain55 and merging as in Wave 36A Step 5 give the line cap, and total width at most $`2\rho`$ gives avoidance at least $`10^{-600}`$. For parallel residual rows integrate their common scalar phase over an integer multiple making both slopes integer multiples of their respective speeds by the same factor. Each fixed pair of grid offsets then has the shifted coprime pair estimate by conditioning on the larger speed (grid discrepancy at most two points). Independent rows factor. Hence Step 7 gives variance at most $`3n^{-0.1}`$ and loss $`3n^{-0.06}<\gamma`$, so $`p\ge10^{-1000}`$.

## Repair to Steps 3, 8, 11 and 12

Step 11 as written cannot pay for bad mixed triples because $`Y\subset R`$. Pack instead **all triples in** $`X\cup Y`$ **meeting** $`X`$ with shortest height at most $`n`$. The same weight bound holds as follows.

At weight at least $`16\gamma n^2`$, peel as in Step 3. In the core capture one vertex with a fresh pivot. Until the captured set exceeds $`2\gamma n`$, each member sees weight at least $`6\gamma n`$ with both partners fresh. Orient each such pair once. Averaging the first partner and using pair loads gives at least $`6\gamma|S|`$ distinct second partners for one pivot. Thus within $`\lceil Jl/3\rceil`$ rounds growth by $`1+6\gamma`$ suffices.

If at most $`\gamma n`$ captured vertices belong to $`X`$, freeze a subset of $`\lceil\gamma n\rceil`$ captured Y vertices. For each frozen vertex omit partners in the frozen subset or captured X. Remaining incident weight is at least $`5\gamma n`$ by pair loads. Every remaining pair has a fresh X endpoint. Orient it last. Averaging the first endpoint gives at least $`5\gamma^2 n`$ fresh X vertices by pair loads. Use the first endpoint as pivot even if previously represented. Repeat at most $`\lceil J/5\rceil+1`$ times to exceed $`\gamma n`$ captured X.

Including the seed costs at most $`Jl`$ pivots. Use auxiliary expressions starting at denominator and norm one even for Y, retaining all original R rows separately. Solving with one previous row and one new pivot multiplies the maximum of denominator and norm by at most $`2n`$. Thus denominator at most $`e^{2Jl^2}`$ and final norm after multiplying by D at most $`e^{B+2Jl^2}`$ contradict maximality. This includes the original all-external packing. Saturated pairs cost under $`48\gamma n^2`$.

In Step 8 rescale old rows by P. For each fixed choice of zero, one or two partners append them as pivots simultaneously for all target X rows. Divide only by the absolute target coefficient. Numerator norm is bounded by

```math
rTe^{100B}+2DP e^{4Jl^2}<e^{100(r+3)B}<e^{B_{j+1}}.
```

This covers XY, XYY and XXY including either choice of X target. The individual denominator is at most $`n^{20}`$. For ordinary small relations in Step 11 use the target coefficient modulus, possibly smaller than H. Two independent relations up to $`n^6`$ would eliminate a coordinate contrary to coprimality.

## Smoothing repair

Require joint independence in the graph. Pure tuples use pinned Steps 9–10 with $`L\le e^{12Jl^2}`$ and boundary enlargement $`q_v LPe^B\eta`$, negligible even summed over all grids by the endpoint envelope. Conditional digits are uniform by joint primitivity and CRT.

For mixed tuples insert the nonnegative majorants or the single minorant before expanding. Tail $`2n^{-11}`$ gives the stated means. Modular inversion sums roots of unity selecting exactly $`a_v\equiv b_v\cdot m\pmod{q_v}`$. Integral translations permute residues, including the phase since c is integral. A measurable nearest point can be selected by repeatedly taking the first closed dyadic subcube meeting the compact minimizer set in the closed unit cube (closed intersection tests by compactness), then reducing modulo one. The lift follows since $`2rT\eta<1`$ forces each defining integral equation to vanish, and C spans the saturated lattice.

The printed $`rTe^{-30B}`$ exceeds one even at the first scale. Replace it everywhere by

```math
\tau=\frac{r}{2\lfloor Te^{50B}\rfloor\eta}\le r e^{-40B},\qquad \eta=e^{-10B}/T.
```

For all stages including zero and one, $`\log(1000nr)+12Jl^2<B/2`$ by the envelope. The enlarged Haar boundary costs at most $`24nq_{max}Pe^B\eta<e^{-7B}`$ by uniformity of each nonzero integral phase. Convolving the intermediate boundary indicator as in Step 10 thus costs at most $`(e^{-7B}+\tau)/(1-\tau)<4e^{-7B}`$ on actual time. Off boundary each test is fixed including the test defining F through the grid counts. The two phases together change by at most $`8\pi q_{max}Pe^B\eta`$. Consequently

```math
4L(2\tau+8\pi q_{max}Pe^B\eta+8e^{-7B})\le40e^{8Jl^2-7B}\le e^{-6B}.
```

Only zero external frequencies survive. Nonzero supports are exactly single X, XX, XY, XYY or XXY by total size. Reversing smoothing on the constant term costs another $`e^{-6B}`$. Pure Y comparison times mean at most $`3/n`$ absorbs both errors within $`n^{-8}`$. No external mean error is multiplied by L.

## Moment accounting and conclusion

For each bad ordered pattern there are at most $`\gamma n^3`$ tuples. Heights above n cost at most $`1536/n^3`$ each by the two Fejér bounds. Smaller heights cost at most $`1536/(Hn^2)`$, summed using six orientations of the repaired packing. Thus each pattern costs below $`2\cdot10^5\gamma`$. For all X triples use the independent leading term above $`n^6`$ and the two-pivot count for intermediate heights. Allow **six** mixed orientations and one pure X error, hence total third error below $`2\cdot10^6\gamma`$ including negligible mean, comparison and concentration errors (at most $`10^4n^{-0.02}`$). For degrees through two the ordered edge costs on either side are bounded by $`102\gamma\cdot5`$ each by the pair laws, repeats by $`10n^{-0.1}`$ and other errors by $`10^3 n^{-0.02}`$. This gives Step 12 with the enlarged third error.

Take $`K=10^{3333}, e_*=10^{-3330}`$ exactly, dropping the erroneous cube-root equality. Expected active edges are below $`205\gamma`$ and separated triples below 20. Above K, $`T_*\ge N(N-1)(N-2)-6(N-2)D_*`$ gives Step 13's inequality. Moment loss is at most $`205\gamma(K^2+20)+60/K`$. Zero-event cost including avoidance and discards is at most $`208\gamma+40/K^3<e_*`$ since without edges and above K at least $`K^3/2`$ triples occur. Thus pinned Step 14 holds with error $`e_*`$ including actual versus Haar mass.

Cauchy uses $`p(u-1)+3e_*`$ to allow mass error. Its other factor is below 17, giving $`u-1\ge p/100`$. With $`a=u-1`$ the first cubic has falling coefficients $`(-u^4,u^4,2a^2-2au^2,a^2)`$ of absolute sum below 100. The complement cubic gives $`t_*-pu^3\le(1-p)f(m)+5e_*`$ with increasing $`f(z)=z^3-2z^2+2z`$. Since $`a(1-p)\le p(2-u)+3\gamma`$, expansion yields

```math
pu a(2-u)^2\le116e_*/a+9e_*\le12500e_*/p.
```

Thus $`2-u<10^{-161},1-p<2\cdot10^{-161}`$. The last cubic in Wave 39A costs at most $`4(1-p)+60e_*`$ including the zero atom. Restoring discarded and truncated events gives raw exception below $`10^{-159}`$. Deleting the shared center costs at most $`2(1+l)/n`$ twice, contradicting Displacement.

Run Coprime Profile Steps 2–8 twice at G equal to one, testing strict below $`1/(n+1)`$ and weak below $`1/n`$ respectively, including equality for the latter. An integer upper bound $`2^{2l_0}`$ avoids any need to compute a transcendental ceiling.

## Restricted barrier only

Step 16 reverses the role of a lower bound on p. Also $`\pi(n^{100})`$ is not sublinear, and a gap choice alone does not force worst-case budgeting. Assume explicitly every transition reserves at least $`200B_j`$, $`B_0\ge1,B_J\le n`$, and the numerical test must pass uniformly at certified input $`p=\varepsilon^2`$ with $`\gamma^{1/3}\le p^3 10^{-24}, J=1/\gamma`$. Then $`n\ge200^J`$ by induction and $`J\ge10^{72}\varepsilon^{-18}>10^{1206}`$ for $`0<\varepsilon\le(2\cdot10^6)^{-10}<10^{-63}`$. The latter benchmark is for fixed dimension two only. No universal necessity or asymptotic sharpness follows. Indeed this particular upper-budget check needs $`l\ge100J\log(400J^2l)`$, not a uniform linear bound as J varies.
