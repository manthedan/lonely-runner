# Recovering the exact step after deletions

[Main results and proof index](README.md)

Use [the notation of Theorem 2](README.md#1-results). Here we establish the intermediate bound $`C\sqrt N`$ on the number of distinct summands. The [final argument](README.md#2-proofs-and-auxiliary-result) gives the logarithmic and product bounds.

## 1. Disjoint groups

Suppose the assertion fails. Take a sequence with $`N\to\infty`$, $`\epsilon\to0`$ and a set of bad speeds of total private mass above $`\beta`$ failing the conclusion at constants $`C\to\infty`$. We can take $`0<\beta\le1`$. Drop speeds from the bad set if $`p_v< b/N`$ with $`b=\beta/2`$. At least $`\beta N/4`$ bad speeds remain since $`p_v\le2/N`$. For each choose one witnessing set $`R_v`$.

On a subsequence we may assume that at least $`cN`$ bad speeds have disjoint witnessing sets for some fixed $`c>0`$, allowing removal of $`o(N)`$ speeds from the full list. Indeed let $`d(w)`$ count these witnessing sets containing $`w`$, among the current bad speeds. If a positive fraction of the bad speeds have $`\max_{w\in R_v}d(w)`$ bounded on some subsequence, greedily take disjoint witnesses among them. Each choice conflicts with boundedly many others. Otherwise choose $`L\to\infty`$ slowly so almost all bad speeds have $`\max_{w\in R_v}d(w)>L`$. Delete the $`o(N)`$ labels with $`d(w)>L`$ from the full list and from all witnesses. Keep only bad speeds that remain and whose witnesses have shrunk. This preserves a positive fraction. The miss probability increases by $`o(1)`$, the remaining private masses can only increase, and a conclusion for the new list would imply the same for the old one by inclusion of the allowed sums and the decrease of $`D`$. Repeat. The largest witness size strictly decreases, so this terminates.

Write $`\mathcal R`$ for the disjoint groups thus obtained. Each has a distinguished speed $`v\in R`$ with $`p_v\ge b/N`$.

## 2. Choosing a projection

Take $`\tau=10^{-8}b^2/(r+1)`$. By [the concentration lemma](factors.md#1-the-lemma) and $`\epsilon\to0`$, for sufficiently large $`N`$ there is a group $`R`$ with distinguished speed $`v`$ and a trigonometric polynomial $`d_R`$ satisfying $`|d_R|\le2`$ and

```math
\int_{P_v}(1-|d_R|^2)_+\le\tau/N,\qquad
\int_{\mathbb T\setminus U_R}|d_R|^2\le\tau/N,\qquad
\sum_{k\notin S_R}|\widehat d_R(k)|^2\le\tau/N. \tag{1}
```

Here $`U_R=\bigcup_{w\in R}E_w`$ and $`S_R`$ is the set of sums from that lemma at its fixed constant $`C_0`$. Let $`Q`$ denote the Fourier projection of $`d_R`$ onto $`S_R`$. Since $`|U_R|\le2r/N`$, we have $`\|d_R\|_2^2\le(8r+\tau)/N`$. For every measurable $`I`$,

```math
\left|\int_I(|Q|^2-|d_R|^2)\right|
  \le 2\sqrt{(8r+\tau)\tau}/N<b/(100N). \tag{2}
```

## 3. A bounded multiple of the desired step

Write $`e(u)=e^{2\pi i u}`$. Let $`m=\lfloor N/2\rfloor`$ and use the Fejér kernel $`K_m(y)=m^{-1}|\sum_{j<m,\ j\ge0}e(jy)|^2`$. On $`E_v`$, $`K_m(vt)\ge4m/\pi^2`$. In the integral of $`|Q|^2 K_m(vt)`$ each frequency can pair only with frequencies at differences $`jv`$, $`|j|<m`$, and the kernel coefficients have modulus at most one. By $`2|xy|\le|x|^2+|y|^2`$ the integral is bounded above by

```math
\|Q\|_2^2\max_{k\in S_R}\#\{j:|j|<m,\ k+jv\in S_R\}.
```

By (1), (2) and $`P_v\subset E_v`$, we have $`\int_{E_v}|Q|^2\ge b/(2N)`$. Hence $`S_R`$ contains a translate of $`vJ`$ for some $`J\subseteq[0,N-1]\cap\mathbb Z`$ of size at least $`\delta N`$, with $`\delta=b/(300r)`$.

We record the elementary addition argument. For such a $`J`$, let $`d=\gcd(J-J)`$ and $`A=(J-\min J)/d`$. Then $`d\le2/\delta`$ and $`h=\max A\in[\delta N-1,N]`$. The image $`B`$ of $`A`$ in $`\mathbb Z/h`$ contains zero, generates the group and has size at least $`\delta N-1`$.

For completeness, in any finite abelian group $`G`$ with generating set $`B`$ containing zero, a nonempty $`X`$ with $`X+B\ne G`$ satisfies $`|X+B|-|X|\ge |B|/2`$. If any such $`X`$ exists, let $`\kappa`$ be the minimum difference and take a smallest minimizer $`X`$ translated to contain zero. The reflected complement $`Y=-(G\setminus(X+B))`$ also qualifies and has $`Y+B`$ disjoint from $`-X`$. Thus $`Y`$ is also a minimizer and $`2|X|+\kappa\le |G|`$. If a translate $`X'`$ meets $`X`$, their intersection qualifies. Since $`(X\cap X')+B\subseteq(X+B)\cap(X'+B)`$, the size of $`(X\cup X')+B`$ is at most $`2|X|+\kappa-|X\cap X'|<|G|`$. Adding the two boundary differences for intersection and union therefore gives at most $`2\kappa`$. Both minimize, so $`X'=X`$ by smallest size. It follows that $`X`$ is a subgroup. At least two of its cosets meet $`B`$ by generation, proving $`\kappa\ge |X+B|/2\ge|B|/2`$.

Consequently for $`k=\lceil5/\delta\rceil`$ we have $`kB=\mathbb Z/h`$, where $`kB`$ denotes sums of exactly $`k`$ terms. Any integer from $`kh`$ to $`(k+1)h`$ is the sum of $`k`$ elements of $`A`$ in its residue class plus at most $`k+1`$ extra copies of $`h`$. Padding by zero gives this whole interval in $`(2k+1)A`$. Repeating $`\lceil2/\delta\rceil`$ times suffices to obtain at least $`N+1`$ consecutive integers. Scaling back, the sum of boundedly many copies of $`S_R`$ contains a progression of $`N+1`$ terms of step $`dv`$. All bounds here depend only on $`b,r`$.

## 4. Removing an unwanted prime from the step

Let $`H=\lceil1000r/b\rceil`$ and set

```math
R_0=\{w\in R:\max(v,w)/\gcd(v,w)\le H\},\qquad
g=\gcd R_0,\qquad a=v/g.
```

Here $`v\in R_0`$, and $`a\le H^r`$ by taking the least common multiple of $`v/\gcd(v,w)`$ over $`R_0`$. Every $`w/g`$ for $`w\in R_0`$ is at most $`H^{r+1}`$.

Fix a prime $`p\mid d`$ and put $`q=p^{1+\nu_p(a)}`$. Thus $`q\mid da`$ and $`q\nmid a`$. We claim that, for a constant $`L`$ depending only on $`b,r`$, there exist $`x,y\in S_R`$ with

```math
y-x=m_p g,\qquad 1\le m_p\le LN,\qquad q\nmid m_p. \tag{3}
```

Use the set

```math
I=E_v\setminus\bigcup_{w\in R_0\setminus\{v\}} E_w,\qquad
I'=I+1/(qg).
```

Then $`P_v\subset I`$ and $`I'`$ misses every $`E_w`$ with $`w\in R_0`$. Indeed for $`t\in I`$ write $`|gt-n/a|<1/(Na)`$ for some integer $`n`$. If $`t+1/(qg)`$ hits $`w=g u`$ with $`w\in R_0`$, we obtain

```math
\left\|u\left(\frac n a+\frac1q\right)\right\|
  <\frac{1+u/a}{N}<\frac1{a q}
```

for sufficiently large $`N`$ since $`u,a,q`$ are bounded. The fraction must therefore be integral. The reduced denominator of $`n/a+1/q`$ has exact $`p`$-part $`q`$, so $`q\mid u`$. This is impossible for $`w=v`$, and for any other $`w`$ it implies that $`t`$ itself hits $`w`$, a contradiction.

For $`w\in R\setminus R_0`$ the translated pair overlap satisfies

```math
|I'\cap E_w|\le\frac4{N^2}+\frac{4\gcd(v,w)}{N\max(v,w)}.
```

To see this, sum the periodic interval overlap over the center displacement grid of step $`1/\operatorname{lcm}(v,w)`$ with multiplicity $`\gcd(v,w)`$. Its integral gives the first term. A shifted grid sum differs from the integral times the grid size by at most the total variation, bounded by twice the smaller interval length by periodizing the real overlap. This gives the second term. Thus $`|I'\cap U_R|\le b/(100N)`$ for all large $`N`$. By (1) and $`|d_R|\le2`$,

```math
\int_I |d_R|^2\ge (b-\tau)/N,\qquad
\int_{I'} |d_R|^2\le (.04b+\tau)/N.
```

Write $`\mathbf1_I(t)=J_0(gt)`$ with $`J_0`$ the indicator of a union of intervals having at most $`2rH^{r+1}`$ boundary points. Convolve $`J_0`$ on the circle with the probability kernel used in [the concentration proof](factors.md#3-restricting-the-sums), now taking its parameter large enough in terms of $`r,b`$. This gives $`0\le P\le1`$ of degree at most $`LN`$ with $`\|P-J_0\|_1\le b/(100N)`$, by the first moment bound and the boundary count. Replacing the two indicators by $`P(gt),P(gt-1/q)`$ changes each integral above by at most $`.04b/N`$. Replacing $`d_R`$ afterwards by $`Q`$ costs at most $`.01b/N`$ each by the same Cauchy estimate as (2). In particular

```math
\int |Q(t)|^2 P(gt)\,dt\ne\int |Q(t)|^2 P(gt-1/q)\,dt.
```

Only Fourier indices $`m`$ with $`q\nmid m`$ and $`|m|\le LN`$ can contribute to this difference. The frequencies of $`|Q|^2`$ belong to $`S_R-S_R`$. Taking the positive difference gives (3).

## 5. Combining the shifts

Put $`M=da`$. For each prime $`p\mid d`$ choose the pair $`(x_p,y_p)`$ from (3). We have

```math
\gcd(M,(m_p)_{p\mid d})\mid a
```

because $`\nu_p(m_p)\le\nu_p(a)`$ for each such prime, and the other prime powers in $`M`$ already divide $`a`$. Thus every $`ja`$ is a combination of the $`m_p`$ modulo $`M`$, say with coefficients $`0\le l_p<M`$. Use $`M`$ summands for each pair, with $`l_p`$ copies of $`y_p`$ and the rest $`x_p`$. This gives a fixed base plus $`g\sum l_p m_p`$.

Let $`s`$ be the number of primes in $`d`$, and take $`L`$ integral. For each $`0\le j\le N`$,

```math
M s L N+ja-\sum_{p\mid d}l_p m_p
  \quad\text{belongs to}\quad M[0,(sL+1)N]\cap M\mathbb Z.
```

The progression from §3 repeated $`sL+1`$ times supplies the corresponding multiple of $`Mg=dv`$ above its own fixed base. Thus the combined sums contain a progression with step $`ag=v`$ and $`N+1`$ terms. For $`d=1`$ the conclusion already holds in §3. Only boundedly many copies of $`S_R`$ have been used. Consequently the total number of summands, the number of distinct labels and the height are respectively $`O(N)`$, $`O(\sqrt N)`$ and $`O(D)`$ with constants fixed along the subsequence. This contradicts the failure at constants tending to infinity and proves the theorem.
