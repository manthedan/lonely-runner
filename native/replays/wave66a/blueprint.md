# Wave 66A · Prime-indexed grid complexity

**Step 1 [uses OBJ_L_V, OBJ_P_N, OBJ_W66A_GRID_COMPLEXITY].**
Let $`N=k+1\ge3`$, $`V`$ a set of $`k`$ distinct positive integers and $`\delta=1/N`$.
Write $`L(V)=\max_{t\in\mathbb R/\mathbb Z}\min_{v\in V}\|vt\|`$, where $`\|x\|`$ denotes distance to the nearest integer. All logarithms are natural.
Let $`p_N(V)`$ be the Haar probability of $`\min_v\|vt\|>\delta`$. In particular $`L(V)\le\delta`$ implies $`p_N(V)=0`$.
Fix $`0<\varepsilon<1`$, $`M=\lfloor(1-\varepsilon)N\rfloor\ge1`$, $`[m]=\{1,\ldots,m\}`$.
Then $`G_\varepsilon(V)`$ is the least $`r`$ with $`V\subseteq\bigcup_{i=1}^r s_i[M]`$, $`s_i>0`$ arbitrary.
An occupied step is rational. For $`s_i=u/w`$ reduced, its integer labels are $`u[\lfloor M/w\rfloor]`$, so integer steps give the same minimum.

**Step 2 [uses 1, EX_W66A_PRIMORIAL, prime number theorem].**
Raw step divisibility has no constant bound. For this example take $`M=\lfloor 2N/3\rfloor`$, $`h=N-1-M`$, and $`P=\prod_{M<p<N}p`$ over primes.
For large $`N`$, both $`[M]\cup P[h]`$ and $`P[M]\cup[h]`$ are primitive sets of size $`N-1`$ in two grids.
Indeed $`P>M`$ and $`1\le h<M`$. By the prime number theorem the product has $`\sim N/(3\log N)`$ factors, so it exceeds every fixed power of $`N`$ eventually.
The raw step $`P`$ contains them all. We must identify the steps that can actually account for a prime.

## THM_W66A_PRIME_WINDOW

**Step 3 [uses 1, OBJ_W66A_PRIME_WINDOW].**
Fix integers $`g,W\ge1`$ with core $`K=V\cap g[W]`$ of size $`>51N/100`$. Write $`v/g=a_v/b_v`$ reduced.
Set $`A=1/(N^2W)`$ and $`B=100/A`$. A prime $`200\le p<N`$ is missing if no $`v`$ has $`p\mid a_v`$ and $`a_v\le B`$.
Let $`E`$ be the set of missing primes. We prove

```math
p_N(V)\ \ge\ \frac{A}{200}\sum_{p\in E}(p-1).
```

This finite statement needs no height theorem. The sampling proof below adapts Wave 15A, blueprint Steps 18–21, with the full interval starting at zero.

**Step 4 [uses 3].**
For each such prime sample $`t=(j+\ell/p+x)/g`$ independently in its three coordinates, uniformly on
$`j\in\{0,\ldots,g-1\}`$, $`\ell\in[p-1]`$, $`0\le x\le A`$.
All the intervals in $`t`$ across all triples $`(p,j,\ell)`$ are disjoint inside $`[0,1)`$.
Within a unit cell before division by $`g`$, distinct reduced fractions have spacing at least $`1/(pp')>A`$, including $`p=p'`$, and distance at least $`1/p>A`$ from the right end.
Thus the law at $`p`$ is uniform on a set of length $`(p-1)A`$.

**Step 5 [uses 4].**
For one speed omit subscripts and put $`Q=p/\gcd(p,a)`$, $`D=bQ`$, $`T=aQA`$, $`U=D/N`$.
Modulo one, $`vt=(r+y)/D`$ with $`y=aQx`$ uniform on $`[0,T]`$ independent of
$`r=aQj+(aQ/p)\ell\pmod D`$. For $`Q=p`$, $`a\ell`$ is uniform on the nonzero classes modulo $`p`$.
For $`Q=1`$ there is just one class modulo $`Q`$. In either case, given $`\ell`$, $`aj`$ supplies all $`b`$ lifts equally since $`b\mid g`$ and $`\gcd(a,b)=1`$.
Hence $`r`$ is uniform on the $`DH`$ classes coprime to $`Q`$, where $`H=1-1/p`$ for $`Q=p`$ and $`H=1`$ otherwise.

**Step 6 [uses 5].**
A hit means $`\|vt\|\le\delta`$. Unfolding $`m=nD-r`$ over integers $`n`$, its probability is

```math
\frac{1}{TDH}\sum_{m\in\mathbb Z,\ \gcd(m,Q)=1}|[0,T]\cap[m-U,m+U]|.
```

Each $`m`$ determines its class and translates for that class are disjoint since $`2U<D`$.
For $`m\ne0`$, drop coprimality and pair opposite signs. Each pair $`\pm m`$, $`m>0`$, gives $`w(m)=|[-T,T]\cap[m-U,m+U]|`$.
For $`z\ge0`$, $`w(z)=\max(0,\min(2T,2U,T+U-z))`$ is nonincreasing.
Thus $`\sum_{m\ge1}w(m)\le\int_0^\infty w(z)\,dz=2TU`$ by evenness and integrating first over the centers of intervals of length $`2U`$.
The nonzero contribution is at most $`2/(NH)`$ and vanishes when $`T+U<1`$.

**Step 7 [uses 5–6, EX_W66A_ENDPOINT].**
For $`v\in K`$ we have $`b=1`$, $`a\le W`$, and even at $`p=N-1`$,

```math
T+U\le p/N^2+p/N\le1-1/N^2.
```

This is where the upper endpoint matters. With $`p=N-1`$ prime, $`g=1`$, $`a=W=N`$, the wider choice $`A'=1/(4pW)`$ gives $`T'=1/4`$ and $`U=1-1/N`$.
For $`N>4`$ the allowed $`m=1`$ contributes positive length. Nor can we require a witness for $`p=N`$ prime.
For $`V=[N-1]`$ there is none at $`g=1`$, yet $`L(V)=1/N`$ by the smallest circular gap among $`0,t,\ldots,(N-1)t`$ and equality at $`t=1/N`$.

**Step 8 [uses 5–7].**
The term $`m=0`$ occurs only if $`Q=1`$, equivalently $`p\mid a`$. Then it is exactly

```math
\frac{\min(T,U)}{Tb}=\min\left(\frac1b,\frac1{NaA}\right).
```

For $`p\in E`$ every such term has $`a>B`$ and costs $`<1/(100N)`$ regardless of $`b`$.
All zero terms together cost $`<1/100`$. Only the $`<49N/100`$ speeds outside $`K`$ can contribute nonzero terms.
The union bound on hits is therefore less than

```math
\frac{1}{100}+\frac{49}{50}\frac{200}{199}=\frac{1}{100}+\frac{196}{199}<\frac{199}{200}.
```

The sampled good probability exceeds $`1/200`$ on each missing prime. Summing the disjoint lengths from Step 4 proves Step 3.

## THM_W66A_GRID_COMPLEXITY

**Step 9 [uses 1–3, 8].**
Return to general $`M`$. Fix any grid cover and drop unused grids.
Assign each nonmissing prime $`p>M`$ in $`[200,N)`$ to a grid containing one witness $`v=s_i m`$.
In lowest terms write $`s_i/g=c_i/d_i`$. Then

```math
a_v=c_i\frac{m}{\gcd(m,d_i)},\qquad b_v=\frac{d_i}{\gcd(m,d_i)}.
```

Since $`m\le M<p`$, we get $`p\mid c_i`$ and $`c_i\mid a_v`$, hence $`c_i\le B`$.
In particular the product of all distinct primes assigned to an occupied witness grid divides $`c_i`$ and is at most $`B`$.
In Step 2 use $`W=M`$ and respectively $`g=1,P`$. The large step has reduced numerator $`P>B`$ eventually in the first family and $`1`$ in the second.
The other step has reduced numerator $`1`$ in both families. Thus all interval primes are missing. Partial cancellation is already covered by the displayed identity.

**Step 10 [uses 1, THM_POLYNOMIAL_HEIGHT_MAJORITY].**
Take tolerance $`1/2`$ in that theorem. It supplies absolute $`c>0`$, an exponent rounded up to an integer $`C\ge1`$, and a threshold such that for all larger $`N`$,
$`p_N(V)<c`$ gives $`U_0\subseteq V`$ of size $`>51N/100`$ with $`\max U_0/\gcd U_0\le N^C`$.
The size requirement $`|V|\le N`$ holds. Use $`g=\gcd U_0`$, $`W=N^C`$ simultaneously for every prime and cover. Thus $`B=100N^{C+2}`$.

**Step 11 [uses 9–10, prime number theorem].**
Put $`D_0=C+2`$, $`\alpha=1-\varepsilon`$. For fixed $`\varepsilon`$ take $`N`$ large enough that $`\alpha N\ge200`$ and $`\alpha^{D_0+1}N>100`$.
If $`p_N(V)<c`$, a grid can receive at most $`D_0`$ primes from $`(\alpha N,N)`$ because $`(\alpha N)^{D_0+1}>B`$.
By the classical prime number theorem $`\pi(x)\sim x/\log x`$, the count $`\pi(N-1)-\pi(\alpha N)=(\varepsilon+o(1))N/\log N`$ is at least $`3\varepsilon N/(4\log N)`$ eventually.

**Step 12 [uses 3, 8, 10–11].**
Take a minimal cover. If $`G_\varepsilon(V)<\varepsilon N/(2D_0\log N)`$ and $`p_N(V)<c`$, at least $`\varepsilon N/(4\log N)`$ interval primes are missing.
Each has $`p-1\ge\alpha N/2`$. Step 3 yields

```math
p_N(V)\ge\frac{\varepsilon(1-\varepsilon)}{1600N^C\log N}.
```

For $`p_N(V)\ge c`$ the same conclusion holds eventually since the right side tends to zero.
Consequently $`L(V)\le1/N`$ forces $`G_\varepsilon(V)\ge\varepsilon N/(2(C+2)\log N)`$ for all sufficiently large $`N`$.
This includes every strict counterexample without any gcd restriction. Each extra singleton costs at most one grid by taking its speed as step, and $`k/\log k\sim N/\log N`$.
