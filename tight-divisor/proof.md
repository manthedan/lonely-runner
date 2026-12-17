# Proof of divisor tightness

[Main results and proof index](README.md)

Let $`V`$ consist of at most $`N`$ distinct positive integers. The number outside $`g\mathbb Z`$ is at most $`(1/2-\epsilon)N`$ with fixed $`\epsilon>0`$. We will prove the following uniform assertion. For every $`\delta>0`$ there are $`L`$ and $`\eta>0`$ depending only on $`\delta,\epsilon`$ such that, for all sufficiently large $`N`$ and all $`g`$,

```math
p_N(V\cap(g/\gcd(g,L))\mathbb Z)\ge\delta
  \quad\Longrightarrow\quad
p_N(V)\ge\eta. \tag{1}
```

Here $`p_N(W)`$ is the probability that all hit events $`\|vt\|\le 1/N`$ for $`v\in W`$ fail at uniform time $`t`$ on the circle.

Suppose the assertion fails. Take $`L=i!`$ and $`\eta=1/i`$ and choose counterexamples with $`N=N_i\to\infty`$ as $`i\to\infty`$. In particular $`p_N(V)\to0`$. We suppress $`i`$ in the proof.

## 1. Removing small prime powers

Take integers $`P\to\infty`$ sufficiently slowly that

```math
\prod_{p<P}p^{\lfloor 2P^3/\log p\rfloor}\mid i!
```

with products over primes. Write

```math
d_0(v)=g/\gcd(g,v),\qquad m(v)=\max_{p<P}\nu_p(d_0(v))\log p.
```

By averaging, choose $`T\in[P^3,2P^3]`$ with just $`o(N)`$ speeds satisfying $`T<m(v)\le T+6\log P`$. Delete these speeds. They cost $`o(1)`$ in covered measure. Put

```math
D=\gcd\left(g,\prod_{p<P}p^{\lfloor T/\log p\rfloor}\right),\quad
G=g/D,\quad d=d(v)=G/\gcd(G,v)=d_0(v)/\gcd(D,d_0(v)).
```

Call the remaining speeds with $`d=1`$ the core. Its missed measure is at least $`\delta`$ since $`D\mid i!`$. All other remaining speeds are called outsiders. Their total mass, counting each speed with mass $`2/N`$, is at most $`1-2\epsilon`$. Call $`d`$ rough if it has no prime divisor below $`P`$. Every remaining nonrough $`d`$ has **some** prime power factor $`p^k>P^6`$ with $`p<P`$, since then $`m(v)>T+6\log P`$.

## 2. Two estimates on a fiber

We use several coordinate systems, each given by a divisor $`U`$ of $`G`$. Write

```math
t=(u+w)/U,\qquad v/U=a/b
```

in lowest terms, with $`u`$ uniform in $`[0,1)`$ and $`w`$ independently uniform modulo $`U`$. A hit for $`v`$ requires and suffices that for some integer $`h`$,

```math
|a u-h|\le b/N,\qquad a w\equiv-h\pmod b. \tag{2}
```

Here $`b\mid U`$. Each active test, meaning one satisfying the interval condition, asks for a residue of probability $`1/b`$. At a projected center $`z=h/a=c/q`$ in lowest terms the test reads $`qw\equiv-c\pmod b`$, since $`q\mid a`$ and $`(a,b)=1`$.

**Short rows.** Take any group of $`n`$ speeds with $`1<b\le N/2`$ in these coordinates. Let $`M=2n/N`$. At a center $`z`$ modulo one put

```math
c_z(u)=\sum_{\text{active tests at } z}1/b,\qquad
\Lambda(u)=\sum_z c_z(u),\quad
Q_\lambda(u)=\sum_z\min\{\lambda,c_z(u)\}.
```

We keep multiplicities. Up to null sets only one real lift of each $`z`$ can be active at a time since each radius $`b/(Na)`$ is at most $`1/(2a)`$. Use that lift for the numerator in the congruence. Each speed contributes $`a`$ intervals on the circle counted with weight $`1/b`$, so $`\int\Lambda=M`$. For $`0<\lambda\le1`$,

```math
\int Q_\lambda\le M,\qquad
\|Q_\lambda-\textstyle\int Q_\lambda\|_2\ll\lambda^{1/4}. \tag{3}
```

Indeed the available radii and weights are identical at all reduced numerators of each denominator $`q`$, by $`q\mid a`$. The clipped profile is a nonincreasing step function of distance with radii at most $`1/(2q)`$. Write it as a sum of interval indicators with nonnegative weights totaling at most $`\lambda`$. The [weighted form of the Koukoulopoulos–Maynard–Yang variance bound](../fixed-height/scales.md) gives variance $`O(\lambda M+\sqrt\lambda M^{3/2})`$, which proves (3).

**Conditioning.** Suppose $`B'`$ means avoiding some congruence tests on $`w`$ whose moduli divide $`U`$ and have only prime factors at least $`P`$. Suppose at each prime $`p`$ the tests with modulus divisible by $`p`$ collectively require at most $`K`$ different residues modulo $`p`$. For any $`b\mid U`$ put

```math
s_X(b)=\sum_{\substack{p\mid b\\ p\ge X}}1/p.
```

If $`J`$ depends only on $`w\bmod b`$ and $`K s_P(b)<1`$, then

```math
\Pr_w(J\cap B')\le
  \frac{\Pr_w(J)\Pr_w(B')}{1-Ks_P(b)}. \tag{4}
```

Indeed first impose avoidance of just the tests with modulus coprime to $`b`$. They are independent of $`w\bmod b`$. Conditional on this avoidance, if possible, all remaining tests can be blocked by avoiding at most $`K`$ residues at each shared prime, at total cost at most $`K s_P(b)`$. This gives (4), including the trivial case where $`B'`$ is impossible.

## 3. A positive event

Use $`U=G`$ and write $`(x,y)`$ for $`(u,w)`$. Let $`F`$ be the set of $`x`$ missed by the core, of measure at least $`\delta`$. Fix large $`C`$, small $`\lambda>0`$ and much smaller $`\sigma>0`$ in that order. Put $`K=C/\lambda`$, and require $`3K\sigma\le\min(1/2,\epsilon)`$.

Call an outsider good if $`s_P(d)\le\sigma`$. Apply the short-row definitions to just the good short rough speeds ($`d\le N/2`$ and $`d`$ rough). Restrict to $`\Lambda(x)\le C`$ at cost at most $`1/C`$ in measure. At such $`x`$ at most $`K`$ centers are heavy, meaning $`c_z(x)>\lambda`$. Let $`B`$ require avoiding all active tests at these heavy centers. At a given prime each heavy center asks for at most one residue. After any subfamily has been avoided, each next test has conditional probability at most $`2/d`$ by (4), since $`s_P(d)\le\sigma`$. Thus for $`P\ge4`$,

```math
\Pr_y(B)\ge\prod_{\text{heavy tests}}(1-2/d)\ge e^{-4C}.
```

Consequently the event

```math
A=\{x\in F,\ \Lambda(x)\le C\}\cap B
  \quad\text{has}\quad
\Pr(A)\ge(\delta-1/C)e^{-4C}. \tag{5}
```

We will charge the remaining tests against this same $`A`$, including when the coordinates change. If $`S`$ is a product of full prime power factors of $`G`$, put $`U=G/S`$. Decompose

```math
y=y_0+S w,\qquad 0\le y_0<S,\qquad u=(x+y_0)/S.
```

Conditional on $`u`$, both $`x`$ and $`y_0`$ are fixed. We still have independent uniform $`w\bmod U`$. If $`A`$ is possible, it requires avoiding the remaining congruence tests of $`B`$ in $`w`$. Each test inconsistent modulo the exposed factors can be ignored, and every surviving condition modulo an unexposed prime power is transformed by the same invertible affine substitution $`y=y_0+S w`$. Thus at most $`K`$ residues are required at each remaining prime. Formula (4) applies in the new coordinates, with $`B'`$ replaced by $`A`$ at fixed $`u`$, including when $`A`$ is impossible. In particular, for every test in (2) with $`s_P(b)\le3\sigma`$, writing $`W(u)=\Pr(A\mid u)`$ and $`R=(1-3K\sigma)^{-1}`$, its active congruence costs at most $`R W(u)/b`$ in joint probability with $`A`$ given $`u`$.

## 4. Choosing coordinates for the other speeds

For all good speeds retain $`U=G`$, $`b=d`$. To handle the other outsiders, start at $`P_0=P`$. Choose $`P_{j+1}`$ to be the first integer larger than $`P_j`$ with

```math
\sigma\le\sum_{P_j\le p<P_{j+1}}\frac1p\le\sigma+1/P_j.
```

This is possible by divergence of the prime reciprocal series. Also $`P_{j+1}\ge(1+\sigma)P_j`$. Assign each remaining outsider to the **last** $`j`$ with $`s_{P_j}(d)>\sigma`$. For this group expose every prime below $`P_j`$, using

```math
S=\prod_{p<P_j}p^{\nu_p(G)},\qquad U=G/S.
```

In these coordinates $`b=d/\gcd(d,S)`$, so for all sufficiently large $`P`$

```math
\sigma< s_{P_j}(b)=s_P(b)=\sum_{p\mid b}1/p\le2\sigma+1/P_j\le3\sigma. \tag{6}
```

Classify rows in each group as short or long by this **new** denominator $`b`$. The upper bound in (6) permits the conditioning estimate. Its lower bound makes a union of congruences at a common short center unlikely even if there are many active tests there.

## 5. The remaining short rows

In any short group call a center light if $`c_z(u)\le\tau`$, with threshold $`\tau`$ for that group. By (3) and §3 the probability of $`A`$ and at least one hit at light centers in this group is at most

```math
R\int W(u)Q_\tau(u)\,du\le R M\Pr(A)+O(\tau^{1/4}). \tag{7}
```

Indeed $`0\le W\le1`$ and $`\int W=\Pr(A)`$. For good short rough rows take $`\tau=\lambda`$. Their heavy hits are excluded on $`A`$. In every other short group we use the following fact. If at fixed $`u`$ and any center the union of the active congruences there has **unconditional** $`w`$-probability at most $`r`$, then the group's heavy hits have probability at most $`r M/\tau`$, since the expected number of heavy centers is at most $`M/\tau`$.

* In the good short nonrough group take $`\tau=1/P`$. At a fixed center $`c/q`$ every hit requires $`qw+c`$ divisible by a power $`p^k>P^6`$ with $`p<P`$ and $`p\nmid q`$. For each $`p`$ use the least such power, considering only powers dividing $`U`$. Hence $`r=P^{-5}`$ suffices.
* In the short part of group $`j`$ take $`\tau=P_j^{-1/2}`$. Each hit at $`c/q`$ requires

```math
\sum_{\substack{p\mid U,\ p\ge P_j\\p\nmid q,\ p\mid qw+c}}1/p>\sigma
```

by (6). The expectation of the sum in $`w`$ is at most $`\sum_{n\ge P_j}n^{-2}\le 1/(P_j-1)`$. Thus $`r=1/(\sigma(P_j-1))`$ suffices.

Summing (7) and the heavy bounds, the probability of $`A`$ and some short hit is at most

```math
R M_{\mathrm{short}}\Pr(A)+O(\lambda^{1/4})+o(1) \tag{8}
```

with $`M_{\mathrm{short}}`$ the total mass of these short rows, including good short rough. Indeed for fixed $`\sigma`$ the sum of $`P_j^{-1/8}`$ over all $`j`$ tends to zero by geometric growth, and the heavy costs also tend to zero. The constant on $`\lambda^{1/4}`$ is absolute.

## 6. Long rows

In a group of $`n`$ long rows, $`b>N/2`$, use all integer translates in (2). Put

```math
Y(u)=\sum_v b^{-1}\sum_{h\in\mathbb Z}
\mathbf1_{\{|a u-h|\le b/N\}},\qquad M=2n/N.
```

For the single good group and all groups $`j`$, each with its own variable $`u`$, we claim

```math
\sum_{\mathrm{groups}}\|Y-M\|_1=o(1). \tag{9}
```

First, terms with $`b>LN`$ for fixed real $`L>1`$ contribute at most $`1/L`$ in total after centering, by counting integers in an interval. For the remaining terms the summand in $`Y`$ is periodic in $`a u`$ with mean $`2/N`$ and Fourier coefficients at nonzero $`m`$ of absolute value at most $`1/(\pi b|m|)`$. Truncate at $`|m|\le H`$ for fixed $`H`$. The tail has $`L^2`$ norm $`O(1/(N\sqrt H))`$ per row and thus costs $`O(H^{-1/2})`$ overall.

At fixed $`m\ne0`$ in a group, the frequencies $`ma`$ have multiplicity bounded by the number $`D_*`$ of distinct eligible denominators up to $`LN`$, since $`v`$ is determined by $`U,a,b`$. Orthogonality and Cauchy–Schwarz give $`L^2`$ norm at most $`O(\sqrt{D_*/N}/|m|)`$ for this harmonic in the group.

* In the good group $`D_*=o_L(N)`$. Nonrough denominators are at most $`LNP^{-5}`$ in number by §1. Rough ones are eventually coprime to any fixed primorial. Count by periodicity, then let that primorial grow using the divergence of the prime reciprocal series.
* In group $`j`$ we have $`D_*\le LN/(\sigma(P_j-1))`$, since summing $`s_{P_j}(b)`$ over $`b\le LN`$ gives at most $`LN\sum_{n\ge P_j}n^{-2}`$.

Thus even the sum over groups of the bounds for each fixed harmonic tends to zero. Let $`N`$ tend to infinity first and then take $`H,L`$ arbitrarily large. This proves (9).

At each $`u`$ the conditional joint probability of $`A`$ and a hit from this group is at most $`R W(u)Y(u)`$ by §3, since all these rows satisfy $`s_P(b)\le3\sigma`$. Integrate and sum, using (9). We get at most $`R M_{\mathrm{long}}\Pr(A)+o(1)`$ in total.

## 7. Conclusion

On $`A`$ every core test fails. Up to probability $`o(1)`$ an outsider must hit, by the initial almost covering and the negligible deletions in §1. Adding the bounds of §§5–6 gives

```math
\Pr(A)\le \frac{1-2\epsilon}{1-3K\sigma}\Pr(A)
  +O(\lambda^{1/4})+o(1).
```

Take $`C>2/\delta`$ and then $`\lambda`$ so small that the absolute error $`O(\lambda^{1/4})`$ is below $`\epsilon\delta e^{-4C}/4`$. Take $`\sigma`$ as in §3. The coefficient is at most $`1-\epsilon`$, contradicting (5) for large $`N`$. This proves (1).
