# Wave 67A · Which affine grids force many dilates?

## THM_W67A_AFFINE_DICHOTOMY

**Step 1 [uses OBJ_L_V, OBJ_P_N, OBJ_W67A_AFFINE_MENU].**
Let $`N=|V|+1\ge3`$ for distinct positive integer speeds, $`[n]=\{1,\ldots,n\}`$, $`L(V)=\max_{t\in\mathbb R/\mathbb Z}\min_{v\in V}\|vt\|`$ with distance to the nearest integer.
Let $`p_N(V)`$ be the circle measure of times with minimum strictly above $`1/N`$. By continuity $`p_N=0`$ iff $`L\le1/N`$.
Fix $`D\ge1`$ integral and a nonempty finite list of triples $`(a_i,b_i,h_i)`$ with $`0\le a_i<b_i`$ fixed real and $`h_i`$ a residue modulo $`D`$.
Each grid is $`s T_i(N)`$ for arbitrary real $`s>0`$, where

```math
T_i(N)=\{n\in\mathbb Z:a_iN<n\le b_iN,\ n\equiv h_i\pmod D\}.
```

Write $`G(V)`$ for the least number covering $`V`$. Different fixed moduli can be split into residues modulo their lcm, changing counts by at most a constant factor.
We also allow each template to gain or lose a bounded number of positive integer labels of size $`O(N)`$ before choosing dilates. The changes are fixed for that template at each $`N`$.

**Step 2 [uses 1, OBJ_W67A_MULTIPLIER_TEST].**
Put $`B=D+1`$. Test each unit $`u\bmod D`$ (one class for $`D=1`$) and $`1/B<x\le1`$ for existence of $`i`$ and a positive integer $`m`$ satisfying

```math
mu\equiv h_i\pmod D,\qquad a_i<mx\le b_i.
```

Only $`m\le B\max_i b_i`$ matter. Test the right endpoint of every cell cut by $`a_i/m,b_i/m`$ in the test interval, including $`1`$.
Membership is constant on each left-open, right-closed cell. Passing is equivalent to coverage for all $`0<x\le1`$, by multiplying $`x`$ by a power of $`B\equiv1\pmod D`$ and absorbing that power into $`m`$.
Failure therefore gives a unit $`u`$ and fixed $`1/B<\alpha<\beta<1`$ with the entire open interval $`(\alpha,\beta)`$ missing.

**Step 3 [uses 2, prime number theorem in arithmetic progressions].**
In the failure case put $`\gamma=(\beta-\alpha)/\varphi(D)`$. There are $`(\gamma+o(1))N/\log N`$ primes $`p\equiv u\pmod D`$ in $`(\alpha N,\beta N)`$ by the [fixed-modulus theorem, Thm. 2.1](https://academic.csuohio.edu/soprunov-ivan/wp-content/uploads/sites/93/2023/02/primes.pdf).
No original label can be a multiple $`mp`$, by taking $`x=p/N`$. Each added label costs at most one such prime eventually since $`(\alpha N)^2`$ exceeds its size.
After these deletions at least $`3\gamma N/(4\log N)`$ primes remain for large $`N`$, all at least $`200`$.

**Step 4 [uses 1, THM_POLYNOMIAL_HEIGHT_MAJORITY, THM_W66A_PRIME_WINDOW].**
At tolerance $`1/2`$ take the majority theorem's constant $`c_0>0`$ and exponent rounded up to an integer $`C\ge1`$.
For large $`N`$, if $`p_N(V)<c_0`$, more than $`51N/100`$ speeds lie in $`g[W]`$ for $`g`$ the gcd of the supplied subset and $`W=N^C`$.
Write $`v/g=A_v/F_v`$ in lowest terms. Call $`p`$ witnessed if some $`p\mid A_v`$ with $`A_v\le100N^{C+2}`$.
The audited prime window gives, for any unwitnessed primes $`E\subseteq[200,N)`$,

```math
p_N(V)\ge\frac{1}{200N^{C+2}}\sum_{p\in E}(p-1).
```

**Step 5 [uses 3–4].**
Assign each witnessed remaining prime to a grid containing its witness $`v=sn`$. The occupied scale has $`s/g=c/d`$ rational in lowest terms.
Then $`A_v=cn/\gcd(n,d)`$, so $`c\mid A_v`$ and $`p\mid c`$ since $`p\nmid n`$.
The product of all distinct primes assigned to this grid is at most $`c\le100N^{C+2}`$, allowing at most $`C+2`$ eventually since $`(\alpha N)^{C+3}>100N^{C+2}`$.
Thus if $`G(V)<\gamma N/(2(C+2)\log N)`$, at least $`\gamma N/(4\log N)`$ primes are unwitnessed. Using $`p-1\ge\alpha N/2`$ gives

```math
p_N(V)\ge\frac{\alpha\gamma}{1600 N^C\log N}.
```

This also holds eventually if $`p_N(V)\ge c_0`$. In particular $`L(V)\le1/N`$ forces the stated grid lower bound.

**Step 6 [uses 1–2].**
Suppose the test passes. For each $`v\in[N]`$ write $`v=hw`$ where $`h`$ contains exactly the prime powers of $`v`$ supported on primes dividing $`D`$ and $`w`$ is a unit modulo $`D`$.
Choose the least $`j\ge0`$ with $`x=B^jw/N>1/B`$. Then $`x\le1`$. Apply Step 2 to $`u=w\bmod D`$. The original label $`m B^j w`$ lies in $`T_i(N)`$ and scale $`h/(mB^j)`$ sends it to $`v`$.
There are $`O((1+\log N)^{\omega(D)})`$ choices of $`h`$ by counting exponents of distinct primes dividing $`D`$, $`O(1+\log N)`$ of $`j`$ and boundedly many of $`m,i`$.
Repair each deleted label in each used grid by one extra grid, scaling any surviving label to its lost speed. Each template grows linearly.
This covers $`[N]`$ in $`O((1+\log N)^{1+\omega(D)})`$ grids. The subset $`[N-1]`$ has $`L=1/N`$ by the smallest circular gap among $`0,t,\ldots,(N-1)t`$ and evaluation at $`t=1/N`$.
Thus failure of the finite test is necessary and sufficient for a universal $`\Omega(N/\log N)`$ bound at $`L\le1/N`$.

**Step 7 [uses 2, 5–6, EX_W67A_THRESHOLDS].**
For a single triple $`(a,a+c,h)`$ let $`m_u`$ be the first integer $`>a`$ with $`m_u u\equiv h\pmod D`$.
The test passes exactly when

```math
c\ge\max_{u}\max\{m_u-a,\ Da/m_u\}.
```

Indeed at $`x=1`$ the first cost $`mx-a`$ is $`m_u-a`$. On $`a/m_u<x\le1`$ this is the maximum cost of the least admissible multiplier.
If $`a>0`$, on $`a/(m_u+jD)<x\le a/(m_u+(j-1)D)`$ for $`j\ge1`$ the least multiplier is $`m_u+jD`$ and maximal cost is $`Da/(m_u+(j-1)D)`$, attained at the right endpoint.
For $`a=0`$ there is only the first interval. Step 2 permits testing all $`x`$ down to zero.
For $`D=1`$ this covers $`\lfloor aN\rfloor+[\lfloor cN\rfloor]`$ up to one endpoint. The thresholds at $`a=0,1/2,3/2`$ are respectively $`1,1/2,3/4`$.
For $`a=0`$, $`D\ge2`$ and unit $`h`$ the threshold is $`D-1`$, corresponding to $`(1-1/D)N+O(1)`$ terms.

## BARRIER_W67A_WINDOW_RADIUS

**Step 8 [uses 1, 6, EX_W67A_THRESHOLDS].**
Free translations of any fixed positive fractional length $`M=\lfloor cN\rfloor`$ cover $`[N-1]`$ by $`\lceil(N-1)/M\rceil`$ consecutive blocks for large $`N`$.
One homogeneous $`[M]`$ suffices when $`M\ge N-1`$. Equality therefore rules out both unrestricted extensions.
At any order $`q<N`$, a missing multiple gives strict clearance at $`1/q`$. At $`q=N`$ it gives only $`L\ge1/N`$, still enough against strict failure. The consecutive set exhibits equality.
At $`q=N+1`$ the consecutive set even has clearance $`1/q<1/N`$ at every unit numerator, since one of the two signed inverses lies in $`[N-1]`$.

**Step 8a [uses 1, 8].**
One homogeneous grid of length $`N`$ cannot give strict failure. Its scale is rational and its denominator must be $`1`$ since a larger denominator leaves at most $`N/2<N-1`$ integral entries.
Divide out this integer scale, preserving $`L`$ by surjectivity on the circle. The normalized set is $`[N]`$ minus one label $`j`$.
For $`j=N`$ there is equality. For $`N/2<j<N`$ use $`1/j`$.
For $`j\le N/2`$ use $`t=1/j+1/(2Nj)`$. A nonmultiple $`v`$ has distance at least $`1/j-v/(2Nj)\ge1/(2j)\ge1/N`$, strictly above $`1/N`$ since simultaneous equality requires $`v=N=2j`$.
Every retained multiple has $`2j\le v\le N`$, so its distance is $`v/(2Nj)\in[1/N,1/2]`$. Only $`2j`$ touches $`1/N`$ and moves strictly away on a small right shift. Hence $`L>1/N`$ whenever $`j<N`$.

**Step 9 [uses 1, OBJ_W67A_WINDOW_RADIUS, EX_W67A_EVEN_TAIL].**
For $`e\in\{0,1\}`$ use terminal order $`Q=N-e`$. Take fixed odd $`d\ge101`$, even $`r\ge2`$, $`Q=dr+1`$, $`N=Q+e`$ and

```math
V=\{r+1,\ldots,Q\}\ \cup\ \{Q+2i-1:1\le i\le r+e-1\}.
```

This primitive set has $`N-1`$ speeds, height $`H<Q+2r<51N/50`$ and lies in $`[N]\cup2[N]`$.
For every integer $`g\ge2`$ at most $`H/2<51N/100`$ speeds are divisible by $`g`$, so only $`g=1`$ can be a Wave 66A majority step.
For every integer $`g\ge1`$ we have $`|g[N-1]\setminus V|\ge r`$, by the first $`r`$ omissions for $`g=1`$ and the count otherwise.
Taking $`d`$ large fits any one grid $`[\lfloor CN\rfloor]`$ with fixed $`C>1`$. For each fixed $`d`$ the omissions remain linear.

**Step 10 [uses 9].**
For every $`1\le q\le Q`$ the multiple $`v=q\lfloor Q/q\rfloor`$ lies in $`(Q/2,Q]`$, hence in $`V`$.
At $`t=\ell/q+x`$ for every integer $`\ell`$, it gives $`\|vt\|\le Q|x|`$. Throughout $`|x|\le1/(NQ)`$ no sample clears strictly and throughout the interior even weak clearance fails.
This includes every Wave 66A width $`1/(N^2W)`$ with an eligible core, every lift since $`g=1`$, and all composite and prime-power orders through $`Q`$.

**Step 11 [uses 3 (fixed-modulus theorem), 9–10].**
At $`t=d/Q+x_0`$ with $`x_0=1/(NQ)`$ the only speed at distance $`\le1/N`$ is $`Q`$, exactly at equality.
Indeed $`dr\equiv-1\pmod Q`$, so $`d`$ is a unit. The only zero residue is $`v=Q`$. Residue $`-1`$ of $`dv`$ requires $`r`$ or $`Q+r`$, both absent since $`Q+r`$ is odd.
Residue $`-2`$ requires $`v=2r`$ in range, giving distance $`(2-2r/N)/Q>1/N`$.
Every remaining nonzero residue is between $`1`$ and $`Q-3`$ and gains $`0<v x_0<2/Q`$, giving strict clearance.
By continuity all clear strictly for $`x`$ just above $`x_0`$ since $`Qx`$ increases through $`1/N`$.
Thus $`x_0`$ is the exact infimum of absolute shifts for strict clearance over these orders and the attained minimum for weak clearance. Infinitely many terminal $`Q`$ are prime by Step 3's fixed-modulus theorem with class $`1\bmod 2d`$.

**Step 12 [uses 6, 9–11].**
In every passing menu the same family costs only polylogarithmically many grids by covering $`[N]`$ and doubling that cover.
These are barriers to deductions from the specified windows even with linear prefix omissions. They have $`L>1/N`$. They do not witness strict failure or contradict THM_QUADRATIC_ISOLATION, whose asymptotic premise includes $`o(N)`$ omissions.

**Step 13 [OPEN_W67A_STRICT_AFFINE].**
For each fixed $`C\ge1`$, must $`L(V)<1/N`$ force $`\Omega_C(N/\log N)`$ arbitrary translated progressions of length $`\lfloor CN\rfloor`$ to cover $`V`$?
This would include long homogeneous grids. Step 11 identifies a range beyond the tested shifts where additional information can enter.
