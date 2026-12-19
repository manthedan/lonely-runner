# Exterior scores

[Main statements](README.md)

We prove [Theorem 1](README.md#2-exterior-score-estimate). All losses denoted by $`\lesssim`$ are subpowers of $`P`$. We will obtain multiplier scales $`H`$ between fixed positive powers of $`P`$, so this agrees with the convention of the preceding chapters.

## 1. Cuts using pairs

Fix a common $`K>1`$ with all interval tests in $`[-K,K]`$. For any labels $`v,w`$, the expected number of simultaneous hits with different centers is $`O_K(1/N^2)`$. Indeed with $`g=(v,w)`$ we need

```math
0<|v m_w-wm_v|/g\le 2K\max(v,w)/(Ng),
```

and each possible signed integer there permits at most $`g`$ numerator classes and time measure $`O_K(g/(N\max(v,w)))`$. Classes are taken modulo adding $`(v,w)`$ as a vector. Thus in any product one may discard $`L`$ pairs between two positions at score cost $`O_K(L/N^2)`$ by the fixed pair cap. That cap is used before the scores are replaced by any uncapped count.

Round the intervals outwards on a fixed sufficiently fine mesh, and choose smooth nonnegative majorants with compact support in $`[-K-1,K+1]`$ and integrals at most the respective original lengths plus $`\varepsilon`$, for any fixed $`0<\varepsilon<1`$. A fixed finite menu suffices. Split the roles according to these majorants. We do not change the scores yet. The number of resulting products is subpower and $`\sum_U|U|=O(N^3)`$ as before.

Choose a large fixed $`B>10^4(C+2)`$ and discard the exceptional labels of [masks §§1–2](masks.md) with $`A=200`$, taking the truncated divisor bounds for all fixed exponents. Discard also labels below $`N/P`$, and pairs whose gcd exceeds $`P^B`$. The pair observation, masks (2) and the subpower number of products give a total score loss $`o(1)`$.
In fact each relevant pair gcd is at most $`P^C`$ by the pair height hypothesis. In each product split each role into $`O(\log P)`$ bands $`(N B_i/2,N B_i]`$ with $`B_i\le P^C`$. For configuration 2 split further by the subpower denominator of a chosen representation in the assigned rational enlargement, separately for each label. Write $`V_i`$ for the resulting lists. For $`e\le P^C`$ put

```math
\mu_{i,e}=\#\{v\in V_i:e\mid v\}/N.
```

In each role $`\sum_e\mu_{i,e}\lesssim1`$. Fix $`Z=P^{o(1)}`$ so large that the following deletion costs $`o(1)`$ in total. At each pair of positions $`i,j`$ discard pairs sharing any $`e\le P^C`$ with $`\min(\mu_{i,e},\mu_{j,e})<1/Z`$. Indeed each product loses at most $`O_K(1)\sum_e\mu_{i,e}\mu_{j,e}`$ restricted to those $`e`$, hence $`\lesssim1/Z`$ with losses independent of $`Z`$.

Every remaining triple of positive score has fixed integer data

```math
g=(v_1,v_2,v_3),\qquad e_{ij}=(v_i,v_j)\quad(i<j)
```

among subpower many possibilities since each of these divisors has frequency at least $`1/Z`$ at every incident role. Require

```math
\max(B_i,B_j)/e_{ij}>P^\lambda
\tag{1}
```

at all pairs, which is necessary for such a score. Keep just the frequency tests on these fixed divisors and (1) from now on. We call the resulting label triples admissible. Earlier pair deletions involving other divisors need not be imposed again. All retained tests for admissibility depend only on the original labels, irrespective of any later mark expansion.

## 2. Exact determinant and divisor filter

Set $`H_0=\max_i B_i/g`$. Choose $`\tau>0`$ sufficiently small with $`C\tau<\delta/2`$, decreasing it further as in §3. Write

```math
\mathbf A^0=(\mathbf v/g)\times\mathbf m,\qquad
J=H_0^{1-\tau},\qquad
\mathcal U=\mathbf1_{(A^0_1,A^0_2,A^0_3)<J}.
```

Every score under consideration has nonzero $`A_i^0`$ by distinctness of centers and $`|A_i^0|\le 2K H_0`$. If $`\mathcal U=0`$, dividing $`\mathbf A^0`$ by its gcd gives a primitive vector of height $`\le 2K H_0^\tau\le P^\delta`$ annihilating both $`\mathbf v`$ and $`\mathbf m`$, contrary to the hypothesis. Thus the score is bounded by the uncapped count weighted by $`\mathcal U`$, the smooth interval majorants $`\chi_i`$, and the nonnegative majorants of masks (1), still with all centers distinct and labels admissible.

Expand those majorants. At fixed mask divisors $`a_i\mid v_i`$, $`a_i\le D^2`$ with $`D=\exp((\log\log P)^2)`$, use

```math
\begin{gathered}
v'_i=v_i/a_i,\qquad m_i=a_i n_i,\qquad
g'=(v'_1,v'_2,v'_3),\qquad w_i=v'_i/g',\\
\beta=g/g',\qquad C_i'=a_j a_k,\qquad
h_i=B_i/(a_i g'),\quad H=\max_i h_i,\quad
\mathbf x=\mathbf w/(NH),\quad\mathbf A=\mathbf w\times\mathbf n.
\end{gathered}
```

Here and below $`\{i,j,k\}=\{1,2,3\}`$.
Then $`\beta`$ divides $`\operatorname{lcm}(a_1,a_2,a_3)`$ prime by prime, so $`g'`$ has subpower many choices. We have exactly

```math
\beta A_i^0=C_i' A_i,\qquad
\mathcal U=\mathbf1_{(C_1'A_1,C_2'A_2,C_3'A_3)<\beta J}.
```

Here $`H/H_0=P^{o(1)}`$, so $`J=H^{1-\tau+o(1)}`$. Also

```math
P^{-o(1)}\le h_i\le P^C,\qquad H\ge P^{\lambda-o(1)},\qquad
  \frac{\max(h_j,h_k)}{(w_j,w_k)}\ge P^{\lambda-o(1)}.
\tag{2}
```

Indeed $`\mu_{i,g}\ge1/Z`$ implies $`B_i/g\ge1/Z`$ by counting multiples. The last inequality uses $`(w_j,w_k)\le e_{jk}/g'`$ and (1), and also gives the lower bounds for $`H`$ and for the second largest height.

The [exact determinant identity](../speed-energy/README.md#2-an-exact-triple-identity) expresses the time integral after the expansion, at fixed admissible labels and $`a_i`$, as

```math
\frac1{N^2H}\sum_{\substack{\mathbf A\cdot\mathbf w=0\\A_1A_2A_3\ne0}}
\mathcal U(\mathbf A)K(\mathbf x,\mathbf A/H),\qquad
K(\mathbf x,\mathbf y)=\int_{\mathbb R}\prod_i
\chi_i\left(a_i\left(\frac{\mathbf x\times\mathbf y}{|\mathbf x|^2}
  +s\mathbf x\right)_i\right)ds.
\tag{3}
```

The coefficient $`\prod_i c_{v_i}(a_i)`$ is set aside in (3). Indeed $`\mathbf A=\mathbf w\times\mathbf n`$ runs through the perpendicular integer lattice by primitivity and the kernel on integer columns is $`\mathbb Z\mathbf w`$. The three centers equal $`n_i/v_i'`$ and are distinct exactly when all the coordinates of $`\mathbf A`$ are nonzero. The $`g'`$ numerator classes give the factor in (3), with error vector $`N(t\mathbf v'-\mathbf n)`$ tracing the displayed line at parameter rate $`N^2 Hg'`$ per class.

Fix now also $`g'`$ and use the finite bit tests of masks §2 through primes $`\le P^B`$ for the exact gcds $`e_{ij},g,g'`$ after imposing the individual divisibilities. Averaging separates the roles. At each nonzero realization all supported triples are primitive at primes through $`H^3`$, and all but $`O(N^3H^{-100})`$ satisfy (2) and full primitivity of the $`\mathbf w`$ by masks (2). The second largest $`h_i`$ still meets the required lower bound since the fixed data $`e_{ij}`$ satisfy (1) and $`e_{ij}\ge g'`$. Take only fixed data for which an exact triple is possible. On both sides of the tensor estimate in [centers §1](centers.md#1-tensor-formula), errors due to any failures of these gcd tests after averaging are negligible in total by masks §2. In detail all data choices are subpower, $`|A_i|\ll H`$ on the relevant support, the coefficient and bit weights are subpower, and the separate coefficient normalizations are $`\le1/N^2`$ and $`1/N^3`$. Thus one can take $`D_0=3C+10`$ in that bound before accounting for smooth tensor factors of subpower size.

## 3. Structural assumptions after the divisions

The roles in [trilinear §1](trilinear.md#1-setup) may use fixed exponents $`\kappa_1,\rho_1,\epsilon_1`$ sufficiently small after $`\kappa,\rho,\epsilon,C`$, for example smaller than the corresponding exponents divided by $`10C`$. In configuration 4 take $`\tau`$ small enough also for [translates §2](translates.md#2-keeping-a-collection-of-scalar-intervals) at the new exponents. The bit realizations or further restrictions within roles are permitted. Use $`p_i=a_i g'`$ for the divisor removed in role $`i`$.

* For every ordinary role the grid exclusion passes by multiplication back by $`p_i`$. Moreover $`B_i/g>P^\kappa`$ since otherwise the $`\ge N/Z`$ labels counted by $`\mu_{i,g}`$ would violate the original exclusion. Thus $`h_i\ge1`$. The centered box exclusion in configuration 1 likewise passes by multiplication back.
* In configuration 2 work at fixed denominators $`b_i`$ chosen in §1 on the assigned roles. If an assigned role has fewer than $`N H^{-\omega}`$ modified labels along a subsequence for some fixed $`\omega>0`$, configuration 1 applies with a smaller fixed gap. Otherwise we may assume both have $`\gtrsim N`$ labels. Indeed a failure of a uniform saving permits subsequences of the size exponents with one of these alternatives. The labels $`b_i v_i`$ then occupy an integral subpower enlargement of the assigned box and retain the ordinary exclusion as in [centers §3](centers.md#3-proof-of-the-shorter-count). Apply [rows §2](rows.md#2-occupied-boxes) dividing by $`b_i p_i`$. This gives integral boxes for $`w_i`$ of volume $`\lesssim N`$, which after scaling both sets of steps by $`g'`$ are compatible at subpower distortion with their respective original boxes since $`b_i,a_i`$ are subpower. Compatibility between the modified boxes at distortion $`H^{\rho_1}`$ would therefore imply compatibility between the originals at distortion $`P^\rho`$.
* For a grid role of step $`a`$ its new step is $`a'=a/(a,p_i)`$. The ratio

```math
r_i=\frac{p_i a'}a=\frac{p_i}{(p_i,a)}
```

is a subpower integer. Indeed $`g\mid an`$ forces $`g/(g,a)\mid n`$. There are $`\ge N/Z`$ such indices by the frequency test and the full index bound is $`\lesssim N`$. Now $`g'\mid g`$ and $`a_i`$ is subpower. Thus $`g'a'/a=r_i/a_i`$ has subpower reduced height. The new index bound is $`\lesssim N`$ and $`h_i/a'=P^{o(1)}`$ since also $`B_i/a=P^{o(1)}`$ by counting original indices in the band. In particular configuration 3's pairwise step separation persists, by the common factor $`g'`$ and the reduced height comparisons. Its designated translate gap persists too. Indeed a translate in the modified ordinary role $`j`$ of step $`a'`$ and index bound $`N H^{\rho_1}`$ multiplies back to one of step $`p_j a'`$ with $`p_j a'/a=a_j r_i/a_i`$. Splitting by the denominator of this ratio gives subpower many translates of step $`a`$ within the original index bound.
* In configuration 4 fix an ordinary role $`j`$ whose original translate has representative $`x_j`$. The labels left after imposing $`p_j\mid v_j`$ and dividing lie on a translate of step $`a/(a,p_j)`$ with index bound $`\lesssim N`$. This follows directly by solving $`a n\equiv -x_j\bmod p_j`$. This step and the new grid step $`a'`$ above have subpower reduced ratio since $`p_i/p_j=a_i/a_j`$. Splitting again into subpower many pieces, take translates of step $`a'`$ with representatives $`x_j'=v_j^*/p_j`$ at actual remaining labels. This subdivision only restricts the weights.
A relation in (2) of the main statements at exponent $`\rho_1`$ on $`x_1',x_2',a'`$ multiplies by $`g'`$ to give

```math
b_1 v_1^*/a_1+b_2 v_2^*/a_2+b_3 a r_3/a_3=0,
```

taking the grid at position 3. Substitute $`v_j^*=x_j+a n_j`$ with $`|n_j|\lesssim N`$ and clear the three subpower denominators. This contradicts the original exclusion at exponent $`\rho`$. The same proof works if the original step for either translate differs from $`a`$ by a ratio of subpower reduced height, by first splitting into subpower many translates of step $`a`$ and clearing the additional denominators. Representatives chosen after splitting may shift by $`N P^{o(1)}`$ in the index, an allowed cost upon decreasing the exponent.

We thus have [centers (2)](centers.md#1-tensor-formula) for the separated tensors under consideration. All conclusions of this paragraph about power savings are uniform by subsequence contradiction with fixed structural gaps, on using a sufficiently small fixed positive strip exponent in the corresponding analytic estimate. The tensor estimate itself is independent of this strip choice.

## 4. Summing against the geometric kernel

In (3) we may multiply $`K`$ by a fixed smooth compact cutoff in $`\mathbf y`$ equal to one on the plane support in use. Indeed there $`|\mathbf y|`$ is bounded in terms of $`K`$'s interval supports by crossing the error vector with $`\mathbf x`$. At least one $`x_i`$ exceeds $`1/2`$, so on the resulting compact support the $`s`$ integral lies in a fixed bounded range. Use a smooth extension supported away from $`\mathbf x=0`$. Every fixed derivative is bounded by $`D^{O_j(1)}`$, with first derivatives $`O(D^2)`$.

Apply the tensor argument of [prime-window transfer §5](../prime-window/transfer.md#5-the-geometric-kernel). A product partition of unity at mesh $`D^{-100}`$ with sampled values of the kernel gives a sum of $`D^{O(1)}`$ smooth tensors in the six coordinates, with fixed derivatives $`D^{O_j(1)}`$ and uniform error $`O(D^{-90})`$. The factors in $`\mathbf x`$ are separate label weights. Thus all power errors from centers (2) sum to $`o(1)`$ since the number of choices of the original products, fixed data, divisor tests and tensors is subpower, the bit tests are averaged, and $`H\ge P^{\lambda-o(1)}`$.

To bound the total approximation error, first use centers (2) with a single fixed nonnegative tensor majorant of one on the enlarged support and with absolute values of the mask coefficients. Average the bits and restore the exact conditions by §2. The resulting continuous cost is $`O(D^{12})`$ by masks (1) and $`\sum_U|U|=O(N^3)`$. Indeed the normalized area on fixed support in (2) of centers is bounded, each original triple occurs once at the fixed data determined by its labels and chosen mask divisors, and their absolute coefficient sum per triple is at most $`D^{12}`$.
Consequently the discrete cost of that majorant is $`O(D^{12})+o(1)`$ as well. Since $`\mathcal U`$ is nonnegative this bounds both uniform approximation errors after multiplication by $`O(D^{-90})`$.

We can therefore replace (3) by the corresponding plane integral in the entire signed sum. By the Jacobian of the determinant identity,

```math
\frac1{|\mathbf x|}\int_{\mathbf x^\perp}K(\mathbf x,\mathbf y)\,d\mathcal H^2(\mathbf y)
  =\prod_i\frac{\int\chi_i}{a_i}.
```

After averaging the bits with exact restoration, keep admissibility while summing over all mask divisors. The result is

```math
\frac1{N^3}\sum_U\sum_{\mathbf v\ {\mathrm{admissible}}}
\prod_i\left[\left(\int\chi_i\right)\left(\sum_{a\mid v_i} c_{v_i}(a)/a\right)\right]
  +o(1),
```

using the menu partition of the products. By masks (1) the second factor at each index equals $`\alpha_{v_i}+o(1)`$ uniformly. The total accumulated error is $`o(1)`$ by the assumed bound on $`\sum_U|U|`$. Now discard admissibility using nonnegativity of the means, and undo the product partitions. Since $`\int\chi_i\le |I_{v_i}|+\varepsilon`$, the resulting upper bound differs from (3) of the main statements by at most $`O(\varepsilon)+o(1)`$. Let $`\varepsilon`$ decrease to zero to finish.
