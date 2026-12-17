# One prime in each coefficient above exponent five halves

[Main results and proof index](README.md)

The combinatorial theorem requires no coverage assumption.

## 1. Statement

Let $`V\subset[1,N^C]`$ consist of at most $`N`$ distinct positive integers, for fixed $`C`$. On each ordered triple in a family choose one primitive integer relation

```math
ax+by+cz=0,\qquad abc\ne0,\qquad h=\max(|a|,|b|,|c|).
```

Write

```math
G=\gcd(x,y,z),\quad M=\max(x,y,z),\quad D=M/G,
  \qquad \mu=\log_N D,\quad \alpha=\log_N h.
```

Assume the following uniform bounds as $`N\to\infty`$, where equality up to $`N^{o(1)}`$ factors means in both directions.

* For some fixed $`\kappa>0`$, $`N^\kappa\le h\le N^{1+o(1)}`$. Each coefficient has absolute value $`h N^{o(1)}`$.
* The two largest speeds are comparable within $`N^{o(1)}`$. Each pair gcd equals $`G N^{o(1)}`$.
* Nonnegative weights satisfy $`w\le1/h`$. At every fixed $`x,y`$ and every positive integer $`d`$,

```math
\sum_{z:\ d\mid c} w(x,y,z)\le N^{o(1)}/d.
```

The analogous bounds hold at the two other pairs. We call these the opposite divisor bounds.

**Theorem.** Fix $`\delta>0`$. After deleting $`o(N^2)`$ weight, uniformly on triples with $`\mu>5/2+\delta`$ we have

```math
L=2\alpha+1-\mu\ge-o(1),\qquad
|a|=p_a s_a,\quad |b|=p_b s_b,\quad |c|=p_c s_c,
```

where $`p_a,p_b,p_c`$ are primes and $`1\le s_i\le N^{L+o(1)}`$. Each prime therefore has exponent at least $`\mu-1-\alpha-o(1)>1/2+\delta-o(1)`$. The primes are distinct on the retained triples.

A consequence for the central hits of [the raw surplus estimate](../triple-heights/central.md) is given in §9.

Throughout the proof parentheses enclosing integers as in $`(x,y)`$ denote their gcd when used in a divisibility expression.

## 2. Restrictions and two counting rules

Call a family large if its weight is $`N^{2-o(1)}`$. To prove the theorem we rule out a large family violating any conclusion by a fixed margin. Passage to subsequences and dyadic bands preserves largeness, as does retaining a subpower fraction of total weight. For any fixed finite collection of polynomially bounded nonzero integers assigned to the triples, we can therefore work with uniform limiting exponents $`[b]=\lim\log_N |b|`$ and similarly for other assignments. We use $`\mu,\alpha,L`$ also for their limits. In the proof assume $`\mu>5/2`$. We can fix the signs and relative ordering of the speeds.

We may delete all triples on which any of

```math
(a,yz),\qquad (b,xz),\qquad (c,xy)
```

has size above $`N^\epsilon`$, with $`\epsilon\to0`$ sufficiently slowly. This costs at most $`N^{2-\epsilon+o(1)}`$ by the opposite bounds summed over divisors of each pair product. All divisor counts used in this proof are $`N^{o(1)}`$ by polynomial height. Also $`(a,b)\mid z`$ by primitivity, and similarly at the other pairs of coefficients. Thus every two coefficients have gcd $`N^{o(1)}`$. We may also exclude every coefficient divisible by a square $`n^2`$ with $`n>N^\epsilon`$ by summing the opposite bounds over those squares. These deletions preserve largeness.

Say that data are **specified by** some parameters if they are drawn from a list of $`N^{o(1)}`$ choices given those parameters, uniformly. We can always fix one such choice on a further large family by taking a most productive entry at each setting of the parameters. If $`d\mid e`$, any data specified by $`x,y,d`$ are also specified by $`x,y,e`$.

**Rule 1.** For $`d\mid c,\ [d]<\alpha`$, if $`A\mid a,\ B\mid b`$ are specified by $`x,y,d`$, then

```math
[A]+[B]\le\alpha. \tag{1}
```

Indeed, set $`r=a/A,\ s=b/B`$, so $`Axr+Bys\equiv0\pmod d`$. Given $`x,y,d,A,B`$, the cross determinant of two choices of $`r,s`$ is divisible by $`d/(d,Ax)`$, and $`(d,Ax)=N^{o(1)}`$. The rational slopes $`r/s`$ have magnitudes $`N^{[B]-[A]+o(1)}`$ and separation between distinct slopes at least $`N^{[d]-2\alpha+2[B]-o(1)}`$. Since $`(r,s)=N^{o(1)}`$, this gives at most

```math
N^{o(1)}\big(1+N^{2\alpha-[d]-[A]-[B]}\big)
```

choices. Each gives only $`N^{o(1)}`$ possibilities for $`z\mid ax+by`$. Multiply by $`N^{2+[d]+o(1)}`$ choices of initial data and use $`w\le N^{-\alpha+o(1)}`$ to obtain (1).

**Rule 2.** Let $`d,e\mid c`$, $`g=(d,e)`$. If a positive integer $`R`$ is specified both by $`x,y,d`$ and by $`x,y,e`$, then it is specified by $`x,y,g`$ on a further large family.

Put $`\tau=[d],\nu=[e],t=[g]`$. At fixed $`x,y,g`$, let $`n_d(R)`$ count values of $`d`$ divisible by $`g`$ listing $`R`$, and similarly for $`e`$. We have
$`\sum_R n_d(R)\le N^{\tau-t+o(1)}`$ and $`\sum_R n_e(R)\le N^{\nu-t+o(1)}`$. Each allowed pair $`d,e`$ with this exact gcd costs at most $`N^{t-\tau-\nu+o(1)}`$ here by the opposite bound with $`\operatorname{lcm}(d,e)`$. Thus the assignments with $`n_d(R)<N^{\tau-t-\epsilon}`$ cost at most $`N^{-t-\epsilon+o(1)}`$, by summing over $`n_e(R)`$. There are at most $`N^{2+t+o(1)}`$ settings of $`x,y,g`$. Let $`\epsilon\to0`$ sufficiently slowly. The remaining $`R`$'s number only $`N^{o(1)}`$ at each setting, proving the rule.

## 3. A weighted path calculation

Fix any assignment $`d\mid c`$ with $`\tau=[d]<\alpha`$, including $`d=1`$. Anchor at $`x`$, with no restriction on its size relative to the other two speeds. The graph has one edge per triple, with component label $`x,G`$, left vertex $`y,d`$ and right vertex $`z`$. At a left vertex use local weights $`d w`$, and at a right vertex use $`w`$. The own coefficients at the two ends are respectively $`b,c/d`$. The local weight with any positive integer $`s`$ dividing the opposite coefficient is at most $`N^{o(1)}/s`$. For the left vertex this uses the opposite bound applied to $`ds\mid c`$.

On a further large subfamily we will select divisors

```math
F\mid b,\qquad C_1\mid c/d
```

specified by $`x,y,d`$ and by $`x,z`$, respectively. Put $`f=[F], u=[C_1]`$ and

```math
\beta=\alpha-\tau,\qquad p_l=\alpha-f,\quad p_r=\beta-u,\qquad
S=p_l+p_r,\quad q=\min(p_l,p_r).
```

If a factor of $`b`$ was prescribed at each left vertex before this selection, the selected $`F`$ will be at least as large. The same applies at the right. We prove the inequalities

```math
\begin{aligned}
  \beta+jS&\le 1+\big((2j+1)S-\mu\big)_+ &&(j\ge0),\\
  \beta-q+jS&\le 1+(2jS-\mu)_+ &&(j\ge1).
\end{aligned}\tag{2}
```

### Selection

For a small parameter $`\epsilon`$, put $`k_0=\lceil 10/\epsilon\rceil`$ and choose thresholds

```math
0<\sigma_1<\cdots<\sigma_{k_0+1}=\epsilon^2,\qquad
\sigma_{j+1}=100\sigma_j.
```

Send $`\epsilon\to0`$ so slowly that initial losses, all existing subpower factors including polynomial-height divisor bounds, logarithms and $`k_0`$ are $`N^{o(\sigma_1)}`$. One can work successively on sufficiently long ranges with each fixed $`\epsilon`$. Use a common actual dyadic band $`d\asymp d_0`$ throughout. There are at most $`d_0 N^{2+o(\sigma_1)}`$ left vertices and $`N^{2+o(\sigma_1)}`$ right vertices, since $`G`$ divides the anchor.

Measure frequencies on the starting graph. Discard vertices with local weight below $`N^{-\sigma_1}`$ at cost $`N^{2-\sigma_1+o(\sigma_1)}`$ in original weights. At either end of each remaining edge choose the largest divisor of the own coefficient whose multiples at that vertex have local weight at least $`N^{-\sigma_j}`$. Such divisors number at most $`N^{\sigma_j+o(\sigma_1)}`$ by summing all divisor weights there. The chosen sizes are nondecreasing in $`j`$ and bounded by $`N^{1+o(1)}`$, so some common step has growth at most $`N^\epsilon`$ at both ends of that edge. Retain a single index $`j`$ working on at least $`1/k_0`$ of total weight. Write $`\sigma=\sigma_j`$ and use the divisors at the earlier threshold of that step as $`F,C_1`$.

Make one vertex copy for each selected divisor at each end, assigning every edge uniquely. At any copy, the local weight with a given $`s>N^\epsilon`$ dividing the own residual $`b/F`$ or $`c/(dC_1)`$ is below $`N^{-100\sigma}`$. Otherwise the chosen divisor times $`s`$ would have been eligible at the next threshold on these edges. The local opposite divisor bounds hold for the residuals too. Restrict to common dyadic ranges of $`F,C_1`$, and prune iteratively at any copy whose current local weight drops below $`N^{-3\sigma}`$. Each copy can be pruned only once, so this costs at most $`N^{2-2\sigma+o(\sigma_1)}`$ in original weights, with $`d_0`$ canceled by the local normalization. Thus a large family survives and the choices of $`F,C_1`$ are specified as claimed.

### Paths and slopes

Take paths of any fixed length $`k`$ from a fixed starting copy. At each step prohibit either residual from having gcd exceeding $`N^\epsilon`$ with the product of the previous residuals. By the divisor bound, the local weight excluded is at most

```math
N^{-100\sigma+o(\sigma_1)}+N^{-\epsilon+o(\sigma_1)}.
```

Thus at least half the lower bound $`N^{-3\sigma}`$ remains. Write $`P,Q`$ for the products of the residuals on departing and arriving ends respectively. Then $`(P,Q)=N^{o(1)}`$ by the exclusions and within-edge gcds. The sizes are $`N^{P_*+o(1)}, N^{Q_*+o(1)}`$, with $`P_*+Q_*=kS`$, by multiplying the alternating sizes.

Use $`m=x/G`$ and coordinates

```math
U_l=F(y/G)/d,\qquad U_r=C_1(z/G).
```

All their displayed numerator and denominator factors have subpower gcd with $`m`$. The exact equation at each edge is

```math
(b/F)U_l+\big(c/(dC_1)\big)U_r=-a x/(Gd).
```

In particular, modulo $`m`$ the left side vanishes after multiplying through by $`d`$. On a path multiply the congruences with the indicated denominators cleared. Interior coordinate factors cancel after dividing the modulus by their gcd with it, a subpower loss. Explicitly, if $`U_i=u_i/v_i`$ as displayed, each edge contributes a factor $`u_i v_{i+1}`$ on the departing side and $`u_{i+1}v_i`$ on the arriving side. Every interior vertex contributes $`u_i v_i`$ on both sides. Split according to the gcd of their product with $`m`$, with subpower many choices.

For given endpoint copies in one part the cross determinant of any two pairs $`P,Q`$ is thus divisible by $`m`$ up to subpowers. The available slopes have range at most $`N^{P_*-Q_*+o(1)}`$ when $`x=M N^{o(1)}`$. If $`x/M`$ has strictly negative limiting exponent, both other speeds are $`M N^{o(1)}`$. The exact equation shows that the ratio of the two residuals at each step is the negative inverse ratio of their coordinates with relative error $`N^{o(1)} x/M`$. The products give the same relative error for $`P/Q`$ around $`(-1)^k U_{\mathrm{end}}/U_{\mathrm{start}}`$. Thus in both cases the range is at most $`N^{P_*-Q_*+o(1)} x/M`$, using the common dyadic range of $`M`$. Spacing between distinct slopes is at least $`m N^{-2Q_*-o(1)}`$. The gcd bound on $`P,Q`$ and factorization then give at most

```math
N^{o(1)}\big(1+N^{kS-\mu}\big)
```

choices of the ordered residuals.

### Recovery and first crossing

Put $`t_l=\tau,\ t_r=0`$. At each step from side $`i`$ there is available original weight at least $`N^{-t_i-o(1)}`$. Once residuals are given, each step from side $`i`$ to an interior vertex on side $`j`$ costs total weight at most $`N^{-t_i-p_j+o(1)}`$, by the local bound with the arriving residual as opposite divisor. The last step to a prescribed terminal copy costs at most $`N^{-\alpha+o(1)}`$, since there is just one edge per ordered triple. Terminal copies on side $`j`$ number at most $`N^{1+t_j+o(1)}`$ in this component.

Compare upper and lower bounds for the sum over paths of products of original weights. The $`t_i`$ for departures to interior vertices cancel, and the last two vertices have parameters summing to $`\tau`$. This gives

```math
\beta+\sum_{\mathrm{interior}} p_i\le1+(kS-\mu)_+.
```

For even lengths start on the side with smaller residual exponent, giving (2).

When $`p_l,p_r\le\beta`$ and $`S>0`$, the first length $`k`$ with left side of (2) above one is at least two. If $`k=2j`$, the two consecutive inequalities give

```math
\mu\le1-\beta+jS+q,\qquad (j-1)S\le1-\beta.
```

If $`k=2j+1`$, they give $`\mu\le1-\beta+(j+1)S`$ and $`jS-q\le1-\beta`$. Use $`q\le S/2`$ and $`S\le2\beta`$. In either case

```math
\mu\le1+k\beta,\qquad
\mu\le\frac{2k-1}{k-2}(1-\beta)\quad(k\ge3).
```

For $`k\ge3`$ the two bounds coincide at $`\beta=1/(k-1)`$, so their minimum is at most $`2+1/(k-1)\le5/2`$. Thus necessarily

```math
k=2,\qquad
\mu\le1-\beta+\max(p_l,p_r)+2\min(p_l,p_r).\tag{3}
```

## 4. What specifying a divisor costs

Apply §3 with $`d=1`$ at anchors $`x`$ and $`y`$, retaining both conclusions by successive restrictions. If $`S=0`$ at both then both $`a,b`$ are specified by $`x,y`$, since the residuals have exponent zero. This contradicts (1) since $`\alpha>0`$. Hence (3) gives $`\mu\le1+2\alpha`$ and

```math
3/4<(\mu-1)/2\le\alpha\le1,\qquad
0\le L=2\alpha+1-\mu<\alpha-1/2.
```

Use

```math
h_0=1-\alpha,\quad \rho=\mu-5/2,\quad
\Delta=\alpha-2L=3h_0+2\rho,\quad \Gamma=2\alpha-1-2L=2h_0+2\rho,
  \quad E=\max(0,h_0/2-\rho).
```

**Lower bounds above $`L`$.** Whenever $`d\mid c`$ and $`L<[d]<\alpha`$, there are factors $`A_d\mid a,\ B_d\mid b`$ specified by $`x,y,d`$ with

```math
[A_d],[B_d]\ge 2\alpha-1-[d],\qquad [A_d]+[B_d]\le\alpha .\tag{4}
```

Indeed take $`B_d=F`$ from §3. The length-two inequality gives $`\beta+p_l\le1+(2S-\mu)_+`$. If $`\beta+p_l>1`$, this implies

```math
\mu\le1-\beta+p_l+2p_r=1+2\alpha-\tau-f-2u,
```

contradicting $`\tau>L`$. Therefore $`\beta+p_l\le1`$, giving the claimed lower bound on $`f`$. Swap anchors for the factor of $`a`$, and use (1).

**Upper bounds up to $`L`$.** Suppose $`c`$ has some divisor $`d_*`$ with $`L<[d_*]<2\alpha-1`$. Then for every $`d\mid c,\ \tau=[d]\le L`$,

```math
F_0\mid b\text{ specified by }x,y,d\quad\Longrightarrow\quad [F_0]\le L-\tau.
\tag{5}
```

The same holds for factors of $`a`$. For $`\tau=0`$ we also have the sharper bound $`L/2`$.

Indeed for $`d=1`$ anchor at $`x`$. We cannot have $`S=0`$, for then $`b`$ itself is specified by $`x,y`$. This contradicts (1) with the positive-exponent factor $`A_{d_*}`$ from (4). Thus (3) gives

```math
\min(f,u)+2\max(f,u)\le L.
```

This bounds by $`L/2`$ every factor of $`b`$ specified by $`x,y`$, and every factor of $`c`$ specified by $`x,z`$, by first prescribing a productive list choice. In particular it proves the claim at $`\tau=0`$, since then $`d`$ has subpower many possible values.

For general $`\tau\le L`$, suppose a specified factor violates (5). Prescribe a productive choice and run §3. We have $`f>L-\tau`$ and $`u\le L/2`$, the latter by the preceding bound for $`c`$. As in (4), the length-two inequality then forces $`\beta+p_l\le1`$. Hence $`f\ge 2\alpha-\tau-1\ge\mu-2>L`$. Now $`p_l\le\beta`$, and $`p_r\ge\alpha-3L/2>0`$, so (3) applies. For $`p_l\ge p_r`$, it implies $`\tau+f+2u\le L`$, impossible. For $`p_r\ge p_l`$ it gives $`2f+u\le L`$, also impossible. Swap anchors for $`a`$. This proves (5).

## 5. Overlap of specified factors

Suppose $`d,e\mid c`$ have exponents strictly between $`L`$ and $`\alpha`$, with

```math
t=[(d,e)]\le L,\qquad
s=[\,|c|/\operatorname{lcm}(d,e)\,].
```

Assume the hypothesis for (5), the existence of $`d_*`$.

Take the assignments from (4) at $`d,e`$. By Rule 2 the overlap $`(A_d,A_e)`$ is specified by $`x,y,(d,e)`$, since it is specified separately from either divisor. Thus

```math
[(A_d,A_e)],[(B_d,B_e)]\le L-t.\tag{6}
```

If $`s>0`$, the lcms of the two pairs of assignments are specified by $`x,y,\operatorname{lcm}(d,e)`$, whose last component has exponent below $`\alpha`$. By (1),

```math
\alpha\ge2(4\alpha-2-[d]-[e]-L+t)=6\alpha-4-2L+2s.
```

Hence $`s\le2+L-5\alpha/2=h_0/2-\rho`$ when positive.

We claim in fact

```math
s\le\min(L,E)<\alpha/8 .\tag{7}
```

We have just proved $`s\le E`$. If $`s>L`$, put $`w_*=|c|/\operatorname{lcm}(d,e)`$. Then both $`(d,w_*)`$ and $`(e,w_*)`$ are subpower since their squares divide $`c`$. Apply the preceding result to $`d,w_*`$ and to $`e,w_*`$ to obtain $`[e]-t\le E`$ and $`[d]-t\le E`$. This forces $`\alpha\le L+3E`$, impossible since $`L<\alpha-1/2`$ and $`E<1/8`$. Finally if $`\alpha\le4/5`$ then $`L=2\alpha-3/2-\rho<\alpha/8`$, and for $`\alpha\ge4/5`$ we have $`E<\alpha/8`$.

## 6. Excluding two complementary divisors above $`L`$

Call a divisor balanced if both it and its complement have exponent strictly above $`L`$. Suppose some coefficient has a balanced divisor. The smaller half has exponent at most $`\alpha/2<2\alpha-1`$ and hence qualifies as $`d_*`$. Using (4) there shows the other two coefficients likewise have balanced divisors, since the two specified exponents are at least

```math
U=3\alpha/2-1>L
```

and sum to at most $`\alpha`$. Therefore (5)–(7) apply in every role. Also every balanced divisor has exponent at least $`U`$, since (4) and the sum inequality require $`2(2\alpha-1-[d])\le\alpha`$.

We can choose a split, after renaming the coefficients, with

```math
|c|=d e,\qquad \tau=[d]\ge\nu=[e],\qquad L<\nu\le\tau<\mu-2.
```

Indeed if the larger exponent in a balanced split is at least $`\mu-2`$, the smaller is at most $`\alpha+2-\mu`$. Apply (4) at that smaller divisor. The two new exponents are at least $`\alpha+\mu-3`$, so each and its complement are at most $`3-\mu<\mu-2`$. They remain balanced by the previous paragraph.

Use (4) at both $`d,e`$ of the chosen split. Its four specified factors are balanced since $`2\alpha-1-\tau>L`$. Put

```math
T_a=(A_d,A_e),\quad S_a=|a|/\operatorname{lcm}(A_d,A_e)
```

and define $`T_b,S_b`$ similarly. Since $`[(d,e)]=0`$ by the square deletion, $`T_a,T_b`$ are specified by $`x,y`$ by Rule 2. Their exponents are at most $`L/2`$ by (5).

Apply (7) at the two other pairs to obtain $`\sigma_a=[S_a]<\alpha/8,\ \sigma_b=[S_b]<\alpha/8`$.

Fix $`T_a,T_b`$ per $`x,y`$ and the pairs $`A_d,B_d`$ and $`A_e,B_e`$ per $`x,y,d`$ and $`x,y,e`$ respectively, each time retaining a most productive choice. The signs have already been fixed. We obtain

```math
\pm x T_b A_d A_e S_a\ \pm y T_a B_d B_e S_b
\ \pm d e z T_a T_b=0 .\tag{8}
```

At fixed $`x,y`$ draw the bipartite graph of occurring $`d,e`$. Each edge has weight at most $`N^{-\tau-\nu+o(1)}`$ by the opposite bound with $`de`$. If there are several triples on an edge, designate one of them for calculations.

If $`e,e'`$ have a common neighbor $`d`$, eliminate between the two designated equations (8) modulo $`d`$. We get

```math
d\mid x T_b A_d\big(A_e B_{e'} S_a S'_b-A_{e'} B_e S'_a S_b\big).
```

The multiplier $`x T_b A_d`$ has subpower gcd with $`d`$. For each choice of the four $`S`$'s, a nonzero difference in parentheses therefore allows at most $`N^{o(1)}`$ choices of $`d`$, by the divisor bound. There are only

```math
N^{2\sigma_a+2\sigma_b+o(1)}\le N^{\tau-\epsilon}
```

choices of these four factors for some $`\epsilon>0`$, since $`\tau\ge\alpha/2`$.

Call $`e,e'`$ related if the difference vanishes at some common neighbor. For related vertices we have

```math
(A_e,A_{e'})\ \ge N^{U-\sigma_a-o(1)},\qquad U-\sigma_a>L/2.
```

Indeed $`(A_e,B_e S_b)\mid(a,b)`$, so $`A_e`$ divides $`A_{e'}S'_a`$ up to subpowers. For the strict inequality use $`U-\alpha/8-L/2=3\alpha/8-3/2+\mu/2>0`$.

Discard edges below weight $`N^{-\tau-\nu-\theta_0}`$, then pairs with fewer than $`N^{\tau+\nu-\theta}`$ edges, taking $`\theta_0,\theta\to0`$ sufficiently slowly, with $`\theta_0=o(\theta)`$. This retains a large family by the edge count and weight bounds. At each surviving pair, Cauchy gives a sum of squared left degrees of at least $`N^{\tau+2\nu-o(1)}`$. Unrelated right pairs contribute at most $`N^{\tau+2\nu-\epsilon+o(1)}`$ by the common-neighbor count. Thus for some $`e'`$ the sum of common-neighbor counts over related $`e`$ is at least $`N^{\tau+\nu-o(1)}`$. Restrict to these $`e`$ per pair, still retaining a large family by the lower bound on edge weights. There the divisors $`(A_e,A_{e'})\mid a`$ are specified by $`x,y`$, since $`e'`$ is fixed at this pair and $`A_{e'}`$ has subpower many divisors. Their sizes contradict (5) at $`d=1`$. This excludes any balanced divisor.

## 7. Classifying a coefficient without the required prime

Thus every divisor has exponent at most $`L`$ or at least $`\alpha-L`$. This assertion, as for other limiting statements, applies to subsequently chosen divisors too. If a fixed-width exception persisted on a large family, selecting such a divisor on each triple and taking limits would contradict §6.

Suppose $`c`$ has no prime of exponent at least $`\alpha-L`$. Then every prime divisor has exponent at most $`L`$. Use the set $`\mathcal P`$ of its prime factors of limiting exponent at least $`\Delta`$. Explicitly take dyadic limits for all factors above $`N^{\Delta/2}`$, of which there are boundedly many and none repeated by §2. All omitted factors have exponent bounded strictly below $`\Delta`$, even allowing for uniform errors. Multiplying them successively cannot take any divisor from the range of exponents at most $`L`$ to the range at least $`\alpha-L`$. Indeed if a crossing occurs, take the first product above $`L+\Delta/2`$ on the exponent scale and use the gap on it and its predecessor.

Write $`d_I`$ for the product over $`I\subset\mathcal P`$, $`\ell(I)=[d_I]`$, and $`\sigma_c=[\,|c|/d_{\mathcal P}\,]`$. Call $`I`$ small if $`\ell(I)\le L`$, and large otherwise. Then

```math
I\text{ small}\ \Longrightarrow\ \ell(I)+\sigma_c\le L,\qquad
I\text{ large}\ \Longrightarrow\ \ell(I)\ge\alpha-L.
```

Exactly one of $`I`$ and its complement is small. Every singleton is small, and the whole set is large.

Every minimal large subset $`I`$ is proper since deleting a single prime from $`\mathcal P`$ leaves a large subset. Thus $`[d_I]\le\alpha-\Delta=2L<2\alpha-1`$, so $`d_I`$ qualifies as $`d_*`$ for (5).

For two distinct minimal large subsets $`I,J`$, the intersection is small. Apply (7) to $`d_I,d_J`$, obtaining

```math
\alpha-\ell(I\cup J)\le E<\Delta.
```

Thus $`I\cup J=\mathcal P`$. By taking complements, the maximal small subsets are pairwise disjoint. They partition $`\mathcal P`$ since each singleton is small. There must be at least three parts, since the full set is large and two complementary small parts are impossible. A pair drawn from two different parts is large, so its complement must be contained in a single part. This forces exactly three parts, all singletons.

We have shown that any coefficient without the required prime has the form

```math
|c|=s_c P Q R,\qquad \Delta\le[P],[Q],[R]\le L,\qquad
\sigma_c=[s_c]\le E .\tag{9}
```

Here $`P,Q,R`$ are distinct primes, each pair is a minimal large subset, and the last bound follows again from (7). In particular $`\sigma_c<\Gamma`$.

### Specifying the other primes

Take $`A_d,B_d`$ from (4) for $`d=P Q,P R,Q R`$. For two different subscripts $`d,e`$, put $`t=[(d,e)]`$, the exponent of their common prime. Then

```math
[(A_d,A_e)],[(B_d,B_e)]\le L-t
```

by (6). Hence

```math
[\operatorname{lcm}(A_d,A_e)]
  \ge 4\alpha-2-[\operatorname{lcm}(d,e)]-L\ge3\alpha-2-L>L,
```

since $`3\alpha-2-2L=2\mu-4-\alpha>0`$.

If $`a`$ had a prime of exponent at least $`\alpha-L`$, at most one of the three $`A`$'s could contain it by the overlap bound. The other two would both lie in a cofactor of exponent at most $`L`$, contradicting the lcm bound. Thus $`a`$, and similarly $`b`$, admits the same description (9) as $`c`$.

Remove from $`A_{P Q}`$ its overlaps with the other two assignments, dividing by the lcm of $`(A_{P Q},A_{P R})`$ and $`(A_{P Q},A_{Q R})`$. The remaining exponent is at least

```math
\big(2\alpha-1-[P]-[Q]\big)-(L-[P])-(L-[Q])=\Gamma.
```

Since $`[s_a]\le E<\Gamma`$, this requires a prime among the three in $`a`$ that is absent from the other two assignments. There are no repeated factors at this scale. The same applies to each $`A_d`$, so each contains exactly one of these primes, and similarly in $`b`$. Denote them by $`p_{P Q},p_{P R},p_{Q R}`$ in $`a`$ and $`q_{P Q},q_{P R},q_{Q R}`$ in $`b`$. At a fixed $`x,y`$, each subscript specifies its corresponding primes.

But $`p_{Q R}`$ cannot be specified by $`x,y,Q`$ alone on a large family. Otherwise (5) gives $`[p_{Q R}]\le L-[Q]`$, whereas

```math
[p_{Q R}]\ge2\alpha-1-[Q]-[R]-[s_a]>L-[Q]
```

by $`[R]\le L`$ and $`[s_a]<\Gamma`$. The same argument works with $`R`$ in place of $`Q`$, and for $`q_{Q R}`$.

## 8. A rectangle modulo the remaining prime

Fix $`x,y,P,Q,R`$ and one of the specified choices of the six primes in $`a,b`$. Modulo $`P Q R`$ the equation determines $`s_a/s_b`$ uniquely by the cross determinant, since both scalar coefficients are units by §2 and

```math
[s_a]+[s_b]\le2E<1/4<\alpha-[s_c]=[P Q R].
```

Thus only $`N^{o(1)}`$ pairs $`s_a,s_b`$ occur since $`(s_a,s_b)=N^{o(1)}`$, and only $`N^{o(1)}`$ labels $`z\mid ax+by`$. The total number of triples is at most $`N^{2+\alpha-[s_c]+o(1)}`$. The weight bound implies $`[s_c]=0`$. Repeat the argument with $`a,b`$ in place of $`c`$, since both now satisfy (9). This gives $`[s_a]=[s_b]=0`$ too.

Fix all three small parts on a large family. At each $`x,y`$ choose one pair $`p_d,q_d`$ per fixed subscript, successively taking productive list entries. Thus in the equation

```math
\pm x s_a p_{P Q}p_{P R}p_{Q R}
\ \pm y s_b q_{P Q}q_{P R}q_{Q R}
\ \pm z s_c P Q R=0 \tag{10}
```

the six primes on the left depend, for given $`x,y`$, only on the two primes in their respective subscripts.

Put $`u=[P],v=[Q],w_0=[R]`$, so $`u+v+w_0=\alpha`$. At fixed $`x,y`$ consider the triples $`P,Q,R`$ that occur. Each costs weight at most $`N^{-\alpha+o(1)}`$ by the opposite bound with $`P Q R`$.

We may assume that at fixed $`x,y,Q`$, any given value of $`p_{Q R}`$ occurs on at most $`N^{w_0-\epsilon}`$ different $`R`$'s, with some fixed $`\epsilon>0`$. Indeed, if values occurring on more than $`N^{w_0-o(1)}`$ choices could account for a large family, these values would be specified by $`x,y,Q`$, since there are only $`N^{w_0+o(1)}`$ possible $`R`$'s. This contradicts §7. Formally, if for every fixed positive $`\epsilon`$ the weight lost by this deletion had no power saving, pass to a diagonal sequence with $`\epsilon\to0`$ slowly and loss $`N^{2-o(1)}`$. Use the same bound for $`q_{Q R}`$, and for both assignments with $`Q,R`$ interchanged, decreasing $`\epsilon`$ if necessary.

Fix $`x,y`$ with at least $`N^{u+v+w_0-o(1)}`$ prime triples, possible by their weight bound. Count the choices $`P,Q_1,Q_2,R_1,R_2`$ with all four triples $`P,Q_i,R_j`$ present. There are at least $`N^{u+2v+2w_0-o(1)}`$ such choices. Indeed, for fixed $`P`$ with $`m_P`$ edges $`Q,R`$, Cauchy on the degrees and then on common-neighbor counts gives at least $`m_P^4/N^{2v+2w_0+o(1)}`$ ordered rectangles with repetitions allowed. Sum using Hölder.

Write $`p_{ij}=p_{Q_i R_j},q_{ij}=q_{Q_i R_j}`$. The rectangles with any two of these eight primes equal number at most $`N^{u+2v+2w_0-\epsilon+o(1)}`$ after decreasing $`\epsilon`$ if necessary. The two primes in a common cell are distinct by the gcd deletions. For two different cells fix all variables except one appearing in just one of the two cells, then apply the preceding sparsity bound. This also removes repeated rows or columns.

Now reduce (10) modulo $`P`$. All factors of its first two terms are units by the gcd deletions. Thus $`p_{ij}/q_{ij}`$ modulo $`P`$ is a product of a row term and a column term, times a constant. Consequently

```math
P\mid p_{11}p_{22}q_{12}q_{21}-p_{12}p_{21}q_{11}q_{22}.
```

The right side is nonzero by unique factorization and independent of $`P`$ at fixed $`Q_1,Q_2,R_1,R_2`$. Hence the rectangle count is at most $`N^{2v+2w_0+o(1)}`$, contradicting $`u\ge\Delta>0`$. This excludes a large family with any coefficient failing the prime conclusion.

All arguments allowed any subsequence with uniform limiting exponents. The stated uniform $`o(1)`$ losses follow by taking fixed-width violations to zero sufficiently slowly. The distinctness of the three primes follows from the coefficient gcd deletions. This proves the theorem.

## 9. Central hits

Apply the theorem in the polynomial normalization to [the central triples from the raw surplus estimate](../triple-heights/central.md). To ensure comparability of **all** coefficients, use the displacement truncation of [the short-interval estimate](../triple-heights/divisors.md) at all three pairs. At the pair with bound $`K=N^{o(1)}`$, choose the truncation exponent $`\epsilon\to0`$ slowly enough that $`KN^{-\epsilon}\to0`$. This uses only the displacement count at that pair.

Here are the details of the hypotheses. The bound $`D/H=N^{o(1)}`$ for every pair gives both the pair gcd condition and comparability of the two largest speeds, the latter by taking the pair omitting a largest speed. A shortest relation is primitive, and the lower exponent bound for $`h`$ follows with any fixed exponent below half the original energy saving. At each pair write $`u=(x,y)/G\le U=N^{o(1)}`$. The determinant formula gives a positive integral displacement $`d=|k||c|/u\le 2R`$ with $`R=H/N`$ and $`|k|\le 2D/(Nh)`$. Discarding $`d<RN^{-\epsilon}`$ costs at most $`KN^{-\epsilon}/2`$ per pair, taking $`K\ge1`$. Then $`|c|\ge h N^{-\epsilon}\max(x,y)/(2M)`$ and $`|k|\ge(D/(Nh))N^{-o(1)}`$. Apply this simultaneously at all three pairs.

For a fixed pair and $`n\mid c`$, we have $`n\mid ud`$, whence $`n/(n,u)\mid d`$. Taking the union over possible $`u`$ gives at most

```math
\frac{2R}{n}\sum_{1\le u\le U}(n,u)\le \frac{2R}{n} U^2
```

possible displacements. The individual hit estimate gives the opposite divisor bound $`KU^2/n`$ even at the third pair. This verifies all hypotheses on summing retained individual weights for each triple.

Fix a pair $`x,y`$ with an absolute raw bound, meaning that its weight over any restriction of individual hits is at most the number of possible positive displacements divided by $`2R`$, with

```math
H=\max(x,y)/(x,y),\quad R=H/N,\quad u=(x,y)/G.
```

At a central hit with numerators $`m_x,m_y`$ the displacement is

```math
D_{xy}=\frac{|x m_y-y m_x|}{(x,y)}
  = |k|\, p_c\,s_c/u,\qquad
1\le D_{xy}\le 2R,\qquad |k|\le2D/(Nh).
```

Indeed the usual determinant identity gives $`u\mid c`$, and $`u=N^{o(1)}`$, so $`u\mid s_c`$.

**A prime determined by the displacement.** Up to loss $`o(N^2)`$ among hits with $`\mu>5/2+\delta`$, the prime $`p_c`$ is the unique largest prime factor of $`D_{xy}`$, occurring once. In fact $`s_c`$ has exponent strictly below $`1/2`$ whereas $`p_c`$ has exponent above $`1/2`$, with fixed gaps. Moreover $`|k|\le p_c N^{o(1)}`$. A violation therefore requires two prime divisors counted with multiplicity, above $`N^{1/2}`$ and with exponents within $`o(1)`$ of each other. At this pair the proportion of such integers in $`[1,2R]`$ is at most the sum of $`1/(p q)`$ over the relevant prime pairs. This is $`o(1)`$ by the Mertens reciprocal prime estimate on the compact range of positive exponents, uniformly in the pair. Thus different completions at a fixed pair and displacement use the same large prime. This argument applies at both pairs with an absolute raw bound.

**A uniform tail bound.** For $`1/2<\theta_0<1`$, the total central weight where $`D>N^{2+\theta_0}`$ is at most

```math
\big(F(\theta_0)+o(1)\big)N^2,\qquad
F(\theta)=\log(1/\theta)-
  \frac12\int_{\theta}^1 \log\!\left(\frac{1+\theta-v}{\theta}\right)\frac{dv}{v}.
\tag{11}
```

Here the normalization is the one in the raw bound. The simple upper bound before subtracting the integral is $`\log(1/\theta_0)`$.

Indeed at each contributing pair put $`\theta=\log_N H-2`$. Then $`1+\theta=\log_N R`$ and $`\theta=\mu-2+o(1)`$. The exponent of $`p_c`$ lies in $`[\theta-o(1),1+o(1)]`$. To check uniformity it suffices to consider any sequence of contributing pairs on which $`\theta`$ tends to a limit in $`[\theta_0,1]`$. Use this limit as $`\theta`$ in the rest of the argument. For large $`N`$, no integer up to $`2R`$ has three prime factors in the indicated range because $`3\theta>1+\theta`$. The proportion having at least one is thus the sum of the single divisibility proportions less the sum over unordered distinct pairs. By the reciprocal prime estimate the first sum is at most $`\log(1/\theta)+o(1)`$.

For the subtracted sum restrict to prime exponents in $`[\theta+\epsilon,1-\epsilon]`$ with sum at most $`1+\theta-\epsilon`$. Each pair contributes $`(1+o(1))/(p q)`$ uniformly there, by counting multiples of $`p q`$. The Mertens estimate, applied first to small fixed rectangular boxes and then by approximation to this triangular region, gives half the integral of $`dv\,dw/(vw)`$ over the region in the limit, since the diagonal costs $`o(1)`$. Let $`\epsilon`$ decrease to zero. This proves the upper bound $`F(\theta)+o(1)`$. Finally

```math
F'(\theta)=\frac{-1+\log(1/\theta)/(1+\theta)}{\theta}<0
  \quad(1/2\le\theta\le1).
```

Apply the raw bound and sum over pairs. This proves (11).

The theorem is a restriction on high central triples. It leaves open whether they can carry positive weight on the $`N^2`$ scale.
