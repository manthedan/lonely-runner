# Excluding a sparse remainder with visible structured speeds

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Suppose we split a list of speeds into a part selected by generalized polynomial tests on bounded-rank progressions and a remainder of small additive energy. We show that an almost cover then requires a positive density of pairs of relatively small height. The proof conditions on avoiding the selected speeds. For a large sparse remainder we need two times at once. A minimality argument over initial segments of the speed list keeps both times visible in a single lattice observation.

## 1. Statement

Let $`V=S\sqcup W\subset[1,N^C]`$ consist of at most $`N`$ distinct positive integers, with $`C`$ fixed. Assume

```math
\begin{aligned}
  E_+(W)&=\#\{(a,b,c,d)\in W^4:a+b=c+d\}=o(N^3),\\
  \#\{(v,w)\in V^2:H(v,w)<N^{\beta-\eta_N}\}&=o(N^2)
    \quad\text{for some }\eta_N\downarrow0,
\end{aligned} \tag{1}
```

where $`H(v,w)=\max(v,w)/\gcd(v,w)`$ and $`\beta=2.71397957871768\ldots`$ is the [branch exponent](../branches/README.md#1-a-bound-for-weighted-triples). Suppose $`S`$ has the descriptions of [Nested floor tests, Theorem 1](../nil-marks/README.md#1-a-sparse-majority). Thus up to any fixed tolerance in proportion to $`N`$, on further subsequences, $`S`$ is selected in a finite collection of lattice presentations by boundedly many generalized polynomial comparisons of bounded complexity, allowing coefficients depending on $`N`$.

**Theorem.** Under these hypotheses

```math
\liminf_N p_N(V)>0,\qquad
p_N(V)=\Pr_t(\|vt\|>1/N\ \text{for all }v\in V),
```

with $`t`$ uniform modulo one.

**General form.** In place of the descriptions of $`S`$, it suffices to have

1. $`\liminf p_N(S)>0`$,
2. the first and second moment estimates stated at the start of §3, valid along every subsequence and after restriction of $`V,S,W`$ to any common speed prefix $`[1,L_N]`$.

In property 2 elect winners internally in the restricted $`W`$. The retained centers of each remaining label are unchanged by a speed prefix. The second observation only needs to test labels with $`Nv|h_N|\le D`$ for each fixed $`D`$, taking a limit in $`D`$ afterwards. Thus conditional moment theorems for colored lattice windows apply once they cover both absence events in §3. The argument by itself does not give these estimates for arbitrary dense subsets of progressions.

For the original descriptions, (1) excludes any positive proportion of $`V`$ in a grid $`g[DN]`$ for fixed $`D`$. The [avoidance result for bounded progressions](../progressions/README.md) gives property 1, as in [the application to selections](../nil-marks/floors.md#4-applying-the-sparse-first-moment). Indeed, if $`S`$ itself almost covered on a subsequence, its approximation by subsets of boundedly many bounded-rank progressions of volume $`O(N)`$ to every fixed accuracy would contradict that result. Property 2 is verified in §3. Every speed prefix is allowed since the presentations admit another linear speed comparison. We now prove the general form.

Assume to the contrary that $`p_N(V)\to0`$ after taking a subsequence. Among all further subsequences and speed prefixes $`V\cap[1,L_N]`$ still satisfying almost coverage, minimize the limiting number of labels divided by $`N`$. This minimum is attained by a diagonal sequence, choosing successively larger indices with uncovered probability tending to zero and label proportion tending to the infimum. Keep the original parameter $`N`$. All hypotheses persist since (1) is hereditary, a prefix only enlarges the avoidance event, and property 2 holds on prefixes. Relabel the resulting lists as $`V,S,W`$. No further subsequence admits deletion of a final segment of positive limiting proportion preserving almost coverage.

## 2. Winners, holes and a cubic upper bound

Elect winners internally in $`W`$. At each rational center $`n/v`$ modulo one keep the interval with smallest speed, which contains all the others at that center. Let $`\alpha_v`$ be the fraction of centers kept at $`v`$, and $`X(t)`$ the number of retained intervals containing $`t`$. Define the event $`F(t)`$ by having no hit from $`S`$. After extraction put

```math
w=\lim 2|W|/N,\qquad m=\lim\mathbb E X=\lim\frac2N\sum_{v\in W}\alpha_v,
  \qquad p=\lim\Pr(F).
```

We have

```math
1<m\le w\le2,\qquad p\ge w-1,\qquad
\Pr(F,\ X=0)=o(1). \tag{2}
```

The last assertion is almost coverage. The estimate on $`p`$ follows from the union bound, and $`p>0`$ follows from property 1. We verify $`m>1`$ in §3 before its first use.

Write $`(n)_k=n(n-1)\cdots(n-k+1)`$ and

```math
T_k(n)=(n)_2\min((n-2)_+,k).
```

We claim that for every fixed integer $`k\ge8`$,

```math
\limsup \mathbb E T_k(X)\le U(m,w):=w^3-6(m-1)(w-m). \tag{3}
```

This upper bound restores some of the contribution of discarded hits. We give the details because the list $`W`$ itself need not almost cover.

Fix $`d>0`$ and keep only labels of $`W`$ with $`\alpha_v\ge d`$, recomputing retention on the resulting list $`W_d`$. Let $`X_d,Y_d`$ count its retained and discarded hits. The new winning fractions on $`W_d`$ are still at least $`d`$. Passing to limits $`m_d=\lim\mathbb E X_d`$ and $`w_d=\lim 2|W_d|/N`$, we have

```math
m-2d\le m_d\le w_d\le w.
```

Indeed $`X_d\le X`$, and a loss at a center requires a deleted winning hit, of total mean at most $`2d`$.

The [upper estimates for the capped score](../dense-equations/proof.md#2-the-scores-left-after-removing-large-coefficients) give

```math
\limsup\mathbb E\big[T_k(X_d)+3Y_d(X_d-1)\min((X_d-2)_+,2)\big]
  \le w_d^3. \tag{4}
```

Here is the application of those estimates.

* Use their score with cap $`k`$ on three retained hits and cap two on one discarded and two retained hits at three different centers. The expectation in (4) is exactly the integrated sum. The original derivation of a **lower** bound from almost coverage is unnecessary. In the upper estimates fixed $`k`$ changes only the constant in pointwise bounds at a pair and in the bound by a constant divided by the number of active centers. All scores remain at most one.
* In the reduction use an arbitrary positive tolerance for the [Fourier estimate](../short-relations/README.md#2-the-contribution-of-a-triple) above a sufficiently large fixed multiple of $`N`$. All initial deletions and noncentral charges together cost at most $`w_d^3`$ plus this tolerance in upper limit. The $`8/N^3`$ product term per removed triple uses only the bound one on its score.
* The surviving central weights contribute $`o(1)`$ by [the sparse-input conclusion](../dense-equations/proof.md#3-the-remaining-sizes) with sparse input $`W_d`$ itself. The [mixed estimate](../mixed-triples/README.md#1-result) applies at the fixed winning-fraction cutoff $`d`$. For fixed bounded equations there are $`o(N^2)`$ solutions by the energy assumption. Sending the tolerance to zero gives (4).

As in [restoring raw hits](../short-relations/moments.md#raw-triples), the mixed term is at least $`6Y_d(X_d-2)`$ and
$`\mathbb E[Y_d(X_d-1)]\to m_d(w_d-m_d)`$ by the pair estimate. Thus (4) gives $`\limsup\mathbb E T_k(X_d)\le U(m_d,w_d)`$. By [uniform integrability](../joint-moments/triples.md#2-uniform-integrability), $`X^2`$ is uniformly integrable in the limit, while $`\Pr(X_d\ne X)\le2d`$. Since $`T_k(X)\le kX^2`$, the cost of returning to $`X`$ tends to zero as $`d\downarrow0`$. The function $`U(x,y)`$ increases in $`y\ge x\ge0`$ since $`3x^2-6(x-1)>0`$. Taking $`d\downarrow0`$ proves (3). These subsequence arguments may start on any subsequence realizing the upper limit in (3).

## 3. Conditional moments

For each label $`v`$ of $`W`$ we may restrict the winning hit to a deterministic interval of scaled errors $`N(vt-n)`$ contained in $`[-1,1]`$, allowing empty intervals. For counts of ordered pairs of distinct winning hits allow two such families of intervals in a fixed larger $`[-K,K]`$, $`K\ge1`$. Subtracting or adding interval counts with the same masks also permits bounded unions. For each family $`I`$ set

```math
\mu_I=\frac1N\sum_{v\in W}\alpha_v |I_v|.
```

The expectation on $`F`$ of the first count is $`\Pr(F)\mu_I+o(1)`$. For the pair count it is $`\Pr(F)\mu_I\mu_J+o(1)`$. Both estimates also hold on the whole space, and with $`F`$ replaced by

```math
F(t)\cap F(t+h_N) \tag{5}
```

for any deterministic signed shift with

```math
\lim_{D\to\infty}\limsup_N
  \frac1N\#\{v\in S:Nv|h_N|>D\}=0. \tag{6}
```

These are the estimates required by property 2. To verify them for generalized polynomial selections, use [the clipped first moment](../nil-marks/prime.md#4-completing-the-first-moment-argument) and [the marked pair theorem](../marked-pairs/README.md#1-the-result) in the full coefficient observations of their proofs. Time may be taken modulo $`N!`$ since our counts and events are periodic modulo one. We explain the window checks.

* In a fixed approximation for $`S`$ intersect with the speed bound $`v\le N^C`$. The pair theorem also needs every bounded window of the presentation to have polynomially bounded speeds. This follows after discarding redundant layers. In the notation $`v=aBj+h^Tk`$, $`|Bj|,|k|\le R`$, pass to a subsequence and discard layers $`k`$ contributing $`o(N)`$ selected labels. On any remaining layer $`\|a\|=O(N^C)`$. Otherwise the allowed $`Bj`$ lie in a slab of vanishing width inside a fixed ball. The fundamental cells have volume $`1/N`$ and diameter tending to zero, so only $`o(N)`$ points lie there. Therefore $`h^Tk=O(N^C)`$ on each remaining layer. Restrict the offset lattice to the subgroup generated by these finitely many fixed $`k`$, using a fixed integral basis of that subgroup. This preserves the absence of bounded relations, and every bounded window now has the required height. Empty presentations are dropped.
* As in [the selection argument](../nil-marks/floors.md#4-applying-the-sparse-first-moment), first impose $`Nv|h_N|\le D`$ for the second test. Both absence tests use bounded windows at time $`t`$. Their vertical comparisons on each layer are $`|z|\le1`$ and $`|z+Nvh_N|\le1`$, where $`z=N(vt-n)`$. The comparisons are polynomials in local chart variables. The same argument with coefficient normalization and null boundaries works for shifts of either sign. Degenerate comparisons use the actual coefficient observations.
* Replacing $`S`$ by its approximation and omitting the tail (6) at the second observation changes these events by arbitrarily small probability in the iterated limit. Uniform integrability passes the expectations through this approximation. For pairs the enlarged-radius bound is [the same estimate](../joint-moments/triples.md#2-uniform-integrability) at $`q=1/K`$.

**Other selection rules.** Suppose a joint observation theorem gives these same first and pair identities conditionally on all the bounded-window lattice data and arbitrary finite colors of the horizontal indices, at the lattice columns, with one coloring per presentation. For selections in the range of such a theorem this suffices for property 2. Indeed encode the membership in the selected set after the speed cutoff, separately for every bounded layer, as one finite vector of bits at the horizontal index. For fixed $`D`$, include in the color also the mesh bins of $`Nvh_N`$ on $`[-D,D]`$, with a separate symbol outside. Replacing the shift by a bin endpoint in each normalized test costs $`O(\varepsilon)`$ in probability for a mesh of size $`\varepsilon`$, by the union bound over $`O(N)`$ labels. We can now read the events in bounded windows by fixed vertical inequalities, up to null boundaries by the ordinary lattice law. If necessary take a slightly larger fixed horizontal window, encoding all horizontal boundary decisions in the colors. Passing through these approximations uses the same uniform integrability. This observation asserts only the implication from the specified joint conditional theorem.

Returning to the general case, in any joint limit with the event indicator, $`X`$ has mean $`m`$ and second factorial moment $`m^2`$ on $`F`$ and separately on its complement whenever those events have positive limiting probability. Here we used uniform integrability from §2. By almost coverage, $`X\ge1`$ on $`F`$ in this limit. Since $`p>0`$, we have $`m\ge1`$, and equality would give $`X=1`$ almost surely on $`F`$, contradicting its positive second factorial moment. This finishes (2).

## 4. The one-time estimate for $`w\le17/10`$

Work in this joint limit. The bound (3) gives $`\mathbb E(X)_3\le U(m,w)`$ by monotone convergence in $`k`$. On $`F`$ use $`(X-1)(X-r)^2\ge0`$ with $`r=m^2/(m-1)`$, obtaining

```math
\mathbb E[(X)_3\mid F]\ge T:=m^3+\frac{(2-m)m^2}{m-1}.
```

On the complement use $`X(X-2)(X-3)\ge0`$ for nonnegative integers, giving the lower bound $`2m^2-2m`$ there. This is at most $`T`$. Thus

```math
U(m,w)\ge (w-1)T+(2-w)(2m^2-2m). \tag{7}
```

The right side minus the left is concave in $`w`$. At $`w=m`$ it equals $`m(m-1)(2-m)^2>0`$. At $`w=17/10`$, multiply the difference by $`m-1`$ and write $`u=m-3/2`$. The result is

```math
\frac{149}{4000}+\frac{37}{1000}u+
  u^2\left(\frac54-\frac{13}5u+\frac7{10}u^2\right)>0
  \qquad(-1/2\le u\le1/5).
```

This contradicts (7).

## 5. Tightness at both displacements

Suppose $`w\ge17/10`$. For $`s=1/5,2/5`$ choose $`0<h_s\le2/N`$ with

```math
\sum_{v\in W}v\alpha_v\min(h_s,2/(Nv))=s. \tag{8}
```

The left side rises continuously from zero to $`\mathbb E X>2/5`$. Write $`h=h_{2/5}`$.

**Claim.** The tail bound (6) holds for $`h`$ with $`V`$ in place of $`S`$.

If it fails, pass to a subsequence on which the empirical measures of $`Nvh`$ for $`v\in V`$, normalized by $`N`$, converge on $`[0,\infty]`$ with a positive atom at infinity. Choose $`a_N,b_N\to\infty`$ slowly with $`a_N/b_N\to0`$, so that the labels with $`Nvh>b_N`$ have positive limiting proportion and those with $`a_N<Nvh\le b_N`$ number $`o(N)`$. This follows by taking successively larger pairs of continuity points for the limit measure, then diagonalizing.

Call the labels with $`Nvh\le a_N`$ slow and those with $`Nvh>b_N`$ fast. Let $`J`$ be the event avoiding the slow labels, and $`Z`$ count the **globally** retained hits from fast labels in the whole list $`V`$. A retained fast hit from $`W`$ also wins within $`W`$, and each such label contributes its entire internal winning mass to (8) at $`h`$ for large $`N`$. Consequently

```math
\limsup\mathbb E Z\le2/5+2-w\le7/10.
```

The boundary of $`J`$ has size at most twice the sum of the slow labels, at most $`2a_N/h`$. The largest fast interval length is at most $`2h/b_N`$. The product tends to zero. Hence [Scale mass, Lemma 2](../scale-mass/README.md) gives

```math
\mathbb E[1_J Z]=\Pr(J)\mathbb E Z+o(1).
```

It applies by (1) with the masks for the full election. On $`J`$ there must be a fast winner except on a set of measure $`o(1)`$, since the intermediate labels have total hit measure $`o(1)`$ and $`V`$ almost covers. This forces $`\Pr(J)\to0`$, contradicting prefix minimality. The claim follows.

Both shifts satisfy the claim since $`h_{1/5}\le h`$. For each $`s`$ consider

```math
X=X(t)=A+B,\qquad X'=X(t+h_s)=A+C,
```

where $`A,B,C`$ count the common, departing and arriving winning intervals of $`W`$. Use the same rational center at both times for $`A`$. Each center has only one retained interval, and the small positive shift gives means tending to $`(m-s,s,s)`$ by (8). Set $`F'=F(t+h_s)`$ and $`E_s=F\cap F'`$, passing to limits

```math
e_s=\lim\Pr(E_s)\ge 2p-1>0.
```

**Conditional pair calculation.** On $`E_s`$ the limiting means of $`(A,B,C)`$ are still $`(m-s,s,s)`$, and their conditional factorial moments of total order two are the products of these means. Indeed first omit the labels with $`Nvh_s>D`$. On all remaining labels the three intervals of normalized errors are the intersection of $`[-1,1]`$ and $`[-1,1]-Nvh_s`$ and their two respective differences. They are disjoint up to endpoints. Apply §3 to all the pair counts with $`K=1+D`$. Each desired factorial product counts distinct winning hits since the intervals are disjoint. For the first moments at $`A,B`$ use $`t`$, and for $`C`$ use $`t+h_s`$ with the reverse shift so its test is inside $`[-1,1]`$. In removing the cutoff, any count changes only if a tail label hits at one of the two times. This probability tends to zero by the claim as $`D\to\infty`$ after $`N\to\infty`$. All the products are bounded by $`2(X^2+(X')^2)`$, uniformly integrable by §2 and stationarity. This proves the calculation.

In particular on $`E_s`$ either total has limiting first and second factorial moments $`m,m^2`$. Subtraction from the single-time identities gives these same moments on $`F\setminus E_s`$ for $`X`$ and $`F'\setminus E_s`$ for $`X'`$ whenever those events have positive limiting probability. All assertions may equivalently be read after multiplying the moments by the event probabilities.

## 6. The two-time estimate

Write $`T_8=P+Q`$ with

```math
P(n)=-4n+\tfrac52(n)_2+3\,1_{n=2}+1_{n=3}.
```

These functions are twice the two summands in [Two displacements](../short-relations/moments.md#4-two-displacements). Use the integer inequalities (6) and (7) there, with the conditional pair calculation on $`E_s`$. Either endpoint total can vanish on this event only with probability $`o(1)`$, so the bounded additive errors cost $`o(1)`$. Put

```math
\begin{aligned}
  a &=\tfrac52m^2-4m,\qquad b=\tfrac{29}{50}-\tfrac15m,\\
  D &=6m^2-18m+20+\tfrac43(m-\tfrac{67}{40})^2+\tfrac1{80}.
\end{aligned}
```

At $`s=1/5`$ the conditional lower bound for $`(P(X)+P(X'))/2`$ in expectation is $`a+b`$ in the limit. At $`s=2/5`$ the bound for $`(Q(X)+Q(X'))/2`$ is $`D-a-b`$. Explicitly the two expressions before substituting the respective $`s`$ are

```math
\tfrac52m^2-(4+s)m+4s-\tfrac{11}2s^2,\qquad
\tfrac{68}3-\tfrac{56}3m+\tfrac{29}6m^2+(4+m)s-\tfrac{41}6s^2.
```

Outside the two joint events we use the separate quadratic bounds

```math
\begin{aligned}
  P(n)&\ge\tfrac52(n)_2-4n &&(n\ge0),\\
  Q(n)&\ge\tfrac92(n)_2-16n+20 &&(n\ge1),\\
  Q(n)&\ge\tfrac23((n)_2-n) &&(n\ge0).
\end{aligned} \tag{9}
```

For the second bound at $`n=1,2,3`$ the slacks are $`0,3,3`$. At $`4\le n\le10`$ the slack is $`(n-1)(n-4)(n-5)`$, and at $`n\ge10`$ it is $`(n)_2+20n-20`$. The third follows from the second for $`n\ge4`$ and directly for $`0\le n\le3`$. Define

```math
L=7m^2-20m+20,\qquad R=\tfrac{19}6m^2-\tfrac{14}3m.
```

Then $`L-a`$ and $`R-a`$ are the respective expectations of the two quadratic minorants for $`Q`$ under the factorial moment prescriptions $`m,m^2`$.

Use stationarity to average the two endpoints. For $`P`$ on the complement of $`E_{1/5}`$ use the first bound of (9), subtracting the known moments on $`E_{1/5}`$ from the full moments. For $`Q`$ at the second shift, on $`F\setminus E_{2/5}`$ use the positive-count bound on $`X`$, paying only a bounded error at zero. Use the last bound on $`F^c`$. Do the same for $`X'`$ with $`F'`$ in place of $`F`$. The result is

```math
\begin{aligned}
  \liminf\mathbb E P(X)&\ge a+e_{1/5}b,\\
  \liminf\mathbb E Q(X)&\ge e_{2/5}(D-a-b)
    +(p-e_{2/5})(L-a)+(1-p)(R-a).
\end{aligned}
```

Write $`r=2p-1`$ and $`J=\min(L,D-b)`$. Both joint probabilities are at least $`r`$ and $`b>0`$. Retaining mass $`r`$ at each shift and using the smaller bound on the remaining covered mass gives

```math
\liminf\mathbb E T_8(X)\ge rD+(1-p)(J+R).
```

This increases in $`p`$ since $`J\le D`$ and $`R\le10/3<D`$ on $`1\le m\le2`$. Insert $`p\ge w-1`$ and (3), obtaining

```math
U(m,w)\ge(2w-3)D+(2-w)(J+R). \tag{10}
```

## 7. Final comparison

For each of the two choices $`J=L,D-b`$, the right side of (10) minus the left is concave in $`w`$. At $`w=2`$ it is $`\frac43(m-\frac{67}{40})^2+\frac1{80}>0`$. For the other endpoint $`w=\max(m,17/10)`$ the following expansions suffice.

* If $`m\le17/10`$, put $`u=17/10-m\in[0,7/10]`$. At $`w=17/10`$ the two differences are

```math
\frac{137}{6000}+\frac{73}{300}u-\frac1{60}u^2,\qquad
  \frac{647}{6000}+\frac7{12}u+\frac1{12}u^2.
```

Both are positive throughout this interval.
* If $`m\ge17/10`$, put $`u=2-m\in[0,3/10]`$. At $`w=m`$ the differences are

```math
\frac{23}{150}+\frac4{25}u-\frac{14}{15}u^2-\frac72u^3,\qquad
  \frac{23}{150}+\frac2{15}u-\frac{19}6u^3.
```

Both are concave here and positive at both ends.

Hence (10) fails even with the smaller choice $`J`$, a contradiction. This completes the proof.

## 8. Finite checks

Run [the exact checks](check_gap.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_gap.py
```

These checks cover the component inequalities for counts through 100, the two shift inequalities for common, departing and arriving counts through 20, and the scalar identities on a rational mesh. The polynomial comparisons above establish the full parameter ranges.
