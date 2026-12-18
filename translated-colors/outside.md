# Small pairs among the remaining speeds

[Main results and proof index](README.md)

Let $`V=S\sqcup W`$ consist of at most $`N`$ distinct positive integers. There is no bound on their sizes. Write

```math
\begin{gathered}
p_N(V)=\Pr_{t\in\mathbb R/\mathbb Z}(\|vt\|>1/N\text{ for every }v\in V),\qquad
H(v,w)=\frac{\max(v,w)}{\gcd(v,w)},\\
E_+(W)=\#\{(a,b,c,d)\in W^4:a+b=c+d\},\qquad
g[L]=\{gi:1\le i\le L,\ i\in\mathbb Z\}.
\end{gathered}
```

Use uniform time and the [branch exponent](../branches/README.md#1-a-bound-for-weighted-triples) $`\beta=2.71397957871768\ldots`$. Suppose

```math
\sup_{g\in\mathbb N}|V\cap g[CN]|=o_C(N)
  \quad\text{for every fixed } C. \tag{G}
```

**Theorem.** Let $`S`$ be any admissible selection as specified in §1. If $`E_+(W)=o(N^3)`$ and for some $`\eta_N\downarrow0`$

```math
\#\{(v,w)\in W^2:H(v,w)<N^{\beta-\eta_N}\}=o(N^2), \tag{P}
```

then $`\liminf p_N(V)>0`$. The pair hypothesis concerns only the complement of the selection.

**Corollary.** Under (G), if $`p_N(V)\to0`$ and $`E_+(W)=o(N^3)`$, every such split admits constants $`c>0`$ and $`C<\infty`$ such that for all sufficiently large $`N`$

```math
\begin{aligned}
  \#\{(v,w)\in W^2:H(v,w)\le N^{\beta-c}\}&\ge cN^2,\\
  \max_{g\in\mathbb N}|W\cap g[N^{\beta-c}]|&
    \ge N\exp\left(-C\frac{\log N}{\log\log N}\right).
\end{aligned} \tag{1}
```

In particular $`S`$ may be **any subset of one translated arithmetic progression of length $`O(N)`$**. Section 4 gives a uniform version for this case.

## 1. Admissible selections

For each $`\epsilon>0`$, on a further subsequence of every subsequence, require an approximation to $`S`$ to within $`\epsilon N`$ terms in symmetric difference by a union of finitely many sets of positive integers. These come from bounded windows of presentations

```math
v=aBj+h^Tk,\qquad (j,k)\in\mathbb Z^d\times\mathbb Z^r,\qquad
|Bj|,|k|\le R.
```

Here $`d\ge1`$, $`r\ge0`$ and $`R`$ are fixed, $`\det B=1/N`$, the columns shrink, $`a`$ is nonzero and $`(aB,h^T)`$ is integral. All the fixed parameters may depend on the approximation and subsequence. Use either of the following joint hypotheses on the whole finite system.

* **Arbitrary selections.** Use the [arbitrary color setup](../ray-colors/README.md#1-setup) and the joint relation hypotheses of its theorem, of the [critical length version](../shorter-colors/README.md#1-statement), of [short horizontal relations](../single-kernel/README.md#1-setup) including its stronger range, or of [the joint translated theorem](README.md#2-joint-version). The [two-row extension](two-rows.md) is allowed. In each window take any deterministic subset of the indices.
* **Generalized polynomial selections.** Use the [nested floor hypotheses](../nil-marks/README.md#1-a-sparse-majority). Within each presentation the shortest nonzero relation in $`(Bj,k)`$ tends to infinity, and the horizontal bases are pairwise noncomparable even on further subsequences. Selection uses Boolean combinations of comparisons of generalized polynomials in $`(j,k)`$ of bounded total expression size. These expressions use real coefficients, addition, multiplication and floor.

For the latter case we can take reduced bases too, since a change of integral basis substitutes linear forms in the tests without affecting the horizontal lattices. Thus the column lengths of $`B`$ are $`1/L_i`$, with $`L_i\to\infty`$, the unit column matrices and their inverses are bounded, and $`\prod_i L_i\asymp N`$. In particular all windows have $`|j_i|\ll L_i`$.

An arbitrary subset of $`h+g[0,L)`$ with $`L\ll N`$ fits this definition under (G), where the notation means integer indices from $`0`$ through $`L-1`$ and $`g\ne0`$. Pass to a subsequence on which $`|S|/N`$ converges. At zero use the empty approximation. Otherwise

```math
Q=\frac{\max(|g|,|h|/N)}{\gcd(g,h)}
  \longrightarrow\infty.
```

Indeed bounded $`Q`$ puts all these positive speeds in $`\gcd(g,h)[O(N)]`$. Use $`d=r=1`$, $`B=1/N`$ and the layer $`k=1`$. After further extraction either $`Q=o(N)`$ or $`Q\gg N`$. The first case uses the prescribed translated relation, and in the second the critical length condition follows from the primitive relation $`(h,-g)/\gcd(g,h)`$.

## 2. A general lemma with a pair condition on $`W`$ alone

Suppose (G), (P), $`W\subset[1,N^A]`$ for fixed $`A`$, and $`E_+(W)=o(N^3)`$. The following two properties suffice for $`\liminf p_N(V)>0`$.

1. $`\liminf p_N(S)>0`$.
2. The conditional first and second moment identities below hold after restriction of $`V,S,W`$ to any common speed prefix $`[1,L_N]`$, on every subsequence, including the full lists.

For property 2 use the restricted lists throughout. At each center $`n/v`$ keep only its smallest speed in $`W`$, with fraction $`\alpha_v`$ of the centers kept at $`v`$. For deterministic intervals $`I_v`$, let $`X_I`$ count the winning hits with $`N(vt-n)\in I_v`$, and write $`\mu_I=N^{-1}\sum_{v\in W}\alpha_v |I_v|`$. Let $`Y_{I,J}`$ count ordered pairs of distinct winning hits obeying the two interval tests respectively. Put $`F(t)=\{\|vt\|>1/N\text{ for all }v\in S\}`$. The required identities are

```math
\begin{aligned}
  \mathbb E[1_E X_I]&=\Pr(E)\mu_I+o(1)
  &&(I_v\subset[-1,1]),\\
  \mathbb E[1_E Y_{I,J}]&=\Pr(E)\mu_I\mu_J+o(1)
  &&(I_v,J_v\subset[-K,K])
\end{aligned} \tag{2}
```

for every fixed $`K`$, allowing empty intervals. Use $`E`$ equal to the whole circle, $`F(t)`$, or $`F(t)\cap F(t+u_N)`$ for any deterministic signed shift satisfying

```math
\lim_{D\to\infty}\limsup_N
N^{-1}\#\{v\in S:Nv|u_N|>D\}=0. \tag{3}
```

**Proof.** Use the [general form of the conditional avoidance argument](../conditional-gap/README.md#1-statement). We give the change that permits (P) on $`W`$ alone. The prefix minimization still applies since (G), (P), the energy and the bound on $`W`$ are hereditary. Avoidance of $`S`$ only increases on a prefix. In [the upper bound for triples](../conditional-gap/README.md#2-winners-holes-and-a-cubic-upper-bound) all speed hypotheses apply only to $`W`$ or a sublist of it. The conditional inputs of [§3](../conditional-gap/README.md#3-conditional-moments) are precisely (2). The one-time and two-time scalar comparisons are unchanged.

The only extra issue is [tightness of the two shifts](../conditional-gap/README.md#5-tightness-at-both-displacements). Work at the prefix selected by minimality and call it $`V`$ again. If tightness fails, that proof obtains a shift $`u>0`$ and thresholds $`a_N,b_N\to\infty`$ with $`a_N/b_N\to0`$. Speeds with $`Nvu\le a_N`$ are slow and those with $`Nvu>b_N`$ fast. The intermediate list has size $`o(N)`$ and the fast list has positive limiting proportion. For the event $`J`$ avoiding the slow list and the count $`Z`$ of **globally** winning fast hits in $`V`$, the argument gives

```math
\limsup\mathbb E Z\le7/10,\qquad
\#\partial J\le2a_N/u,\qquad
\max_{v\ {\mathrm{fast}}}2/(Nv)\le2u/b_N.
```

To prove $`\mathbb E[1_J Z]=\Pr(J)\mathbb E Z+o(1)`$ apply the [retained mass reduction](../scale-mass/README.md) to this prefix, using (G). It gives a sublist $`U\subset V`$ such that

```math
M_V(V\setminus U)=o(1),\qquad
\#\{(v,w)\in U^2:H(v,w)\le LN\}=o_L(N^2)
  \quad\text{for each fixed }L,
```

where $`M_V`$ is the sum of winning lengths in the full prefix. In $`Z`$ keep just the labels in $`U`$, with the original global masks, obtaining $`Z_0`$. These masks depend only on $`v,\gcd(n,v)`$ and have no repeated center. The product of the two boundary and length bounds tends to zero. Hence [Scale mass, Lemma 2](../scale-mass/README.md#4-averaging-inside-a-set-with-few-boundary-points) on the fast part of $`U`$ gives the identity for $`Z_0`$. It follows for $`Z`$ since $`Z-Z_0\ge0`$ has mean $`o(1)`$.

On $`J`$ almost coverage requires a globally winning fast hit except on a set of measure $`o(1)`$. Thus $`\Pr(J)\to0`$, contradicting prefix minimality. This proves tightness and completes the use of the conditional avoidance argument.

## 3. Integral presentations after the height reduction

Suppose toward a contradiction that $`p_N(V)\to0`$ along a subsequence under the hypotheses of the theorem. Already $`\liminf p_N(S)>0`$. Indeed each window in §1 is contained in a bounded union of integral generalized progressions of bounded rank and volume $`O(N)`$, by separating its bounded layers. If $`S`$ almost covered on a further subsequence, successively extracting for accuracies $`1/m`$ and diagonalizing would contradict [Progressions, Theorem 1](../progressions/README.md) by (G).

By [Fixed height, Theorem 1](../fixed-height/README.md) there are integers $`q=q_N\ge1`$ and an absolute $`A`$ such that

```math
V'=(V\cap q[N^A])/q
```

still almost covers. Indeed take $`q`$ equal to the gcd of the extracted sublist and include all the indicated labels before dividing. Define $`S',W'`$ in the same way. Then (G), (P) and the energy bound are inherited, and $`p_N(S')\ge p_N(S)`$. The inclusion of all the indicated labels makes the restriction an exact arithmetic test even for generalized polynomial selections.

We verify (2) for the normalized lists including any prefix. In an approximation to $`S`$ retain only $`v`$ with $`q\mid v`$ and $`1\le v/q\le\min(N^A,L_N)`$. Both restrictions are allowed, in particular $`q\mid v`$ is the comparison $`v/q=\lfloor v/q\rfloor`$. After division by $`q`$ the error for the chosen prefix of $`S'`$ is still at most $`\epsilon N`$. Pass to a further subsequence and discard all fixed layers $`k`$ in each presentation contributing $`o(N)`$ selected terms, dropping empty presentations. Every surviving layer now has $`\gg N`$ selected labels.

Write $`b=aB`$ in one remaining presentation. For each horizontal coordinate $`i`$, fixing the other coordinates in a surviving layer forces $`j_i`$ into at most one residue class modulo

```math
d_i=q/\gcd(q,b_i).
```

Consequently the number of selected indices there is

```math
O\left(\frac{N}{L_i}(1+L_i/d_i)\right).
```

Thus $`d_i=O(1)`$ for every $`i`$. Moreover two selected indices agree away from coordinate $`i`$ and differ in it, since $`N/L_i=o(N)`$. Subtracting their normalized labels gives $`|b_i/q|\le N^A`$. Using any selected term in each layer then gives $`|h^Tk/q|\ll N^{A+1}`$.

Take $`D_*`$ to be the common least multiple of all these $`d_i`$ across the finite system, or one for the empty system. It is bounded for this approximation. Every $`D_*b_i/q`$ is integral. For each surviving layer $`D_*h^Tk/q`$ is likewise integral by using one selected term. In each presentation restrict the offset lattice to the subgroup generated by the surviving layer indices, writing $`k=T k'`$ in a fixed integral basis. Use the new row

```math
\frac{D_*}{q}\,(b,h^TT). \tag{4}
```

It is integral and all its entries are polynomially bounded, because the fixed columns of $`T`$ are integral combinations of the surviving layers. Thus every bounded window has polynomially bounded speeds.

All relation tests are preserved. For the generalized polynomial case the restriction is injective, horizontal noncomparability is invariant under the common rational scaling, and the substitutions in the tests are linear. For arbitrary colors the joint exclusion outside the prescribed lattices survives with a possibly smaller fixed critical constant, by applying the fixed map $`T`$ in each offset block. Prescribed horizontal relations are unchanged. In a prescribed translated factor with a surviving offset direction the change is multiplication of the offset by a fixed nonzero integer $`t`$. The primitive relation is obtained from $`(th,-g)`$ by dividing by its gcd, so its scaled length is comparable to the old one since

```math
\gcd(g,h)\mid\gcd(g,th)\mid |t|\gcd(g,h).
```

Its lattice is exactly the preimage of the old one. With the offset removed that preimage is zero. This proves the joint claim also for a mix of these factors and prescribed horizontal relations.

Apply the conditional moment theorems to $`D_*W'`$ in the chosen prefix and the observations for (4). The speed bound, pair counts and energy hypotheses hold. For generalized polynomial tests use [the clipped first moment](../nil-marks/prime.md#4-completing-the-first-moment-argument) and [the marked pair theorem](../marked-pairs/README.md#1-the-result). For arbitrary colors use the theorem chosen in §1. In both cases use the [two absence tests](../conditional-gap/README.md#3-conditional-moments) with shift $`u_N/D_*`$. Specifically, at the second time retain only labels with $`Nv'|u_N|\le D`$ for fixed $`D`$, where $`v'=v/q`$. The two vertical tests are $`|z|\le1`$ and $`|z+Nv'u_N|\le1`$ at the same observed column. For generalized polynomial tests use their coefficient observations as in that proof. For arbitrary colors record membership on each layer and a mesh bin of $`Nv'u_N`$ on $`[-D,D]`$ or an outside symbol. At fixed mesh width $`\rho`$ replacing each shift by a bin endpoint costs $`O(\rho)`$ in probability by summing the displaced boundary lengths. After binning the fixed vertical boundaries are null in the ordinary lattice law.

The winning counts for $`D_*W'`$ at time $`t`$ equal those for $`W'`$ at $`D_*t`$. Indeed an integer numerator $`n`$ at $`D_*w'`$ coincides in center with a numerator at $`D_*v'`$ precisely when $`nv'/w'`$ is integral, independently of $`D_*`$. The scaled errors agree as well, and the shifted event transfers because $`D_*(t+u_N/D_*)=D_*t+u_N`$. Thus (2) for the approximating events transfers exactly to normalized time. The same argument includes the whole-space tests.

The event errors cost $`O(\epsilon)+o(1)`$ in probability from approximation and deletion of layers, plus the mesh error and twice the normalized tail in (3). The [uniform integrability bound](../joint-moments/triples.md#2-uniform-integrability) at the fixed interval radius applies to the square of the winning count on $`W'`$ independently of the approximation, by the exact transfer. Hence (2) follows on letting these errors tend to zero. All extractions can start on any subsequence witnessing a failure of (2). The lemma now contradicts almost coverage of $`V'`$, proving the theorem.

## 4. Forcing small pairs and a grid

Under the hypotheses of the corollary use the same extraction as in §3. Its proof needs (P) only for $`W'`$ itself. Thus for some $`c>0`$ and all sufficiently large $`N`$, at least $`cN^2`$ pairs in $`(W')^2`$ have height at most $`N^{\beta-c}`$. Otherwise take successive failures with $`c=1/j`$ on increasing indices, obtaining (P) on a subsequence. Decreasing $`c`$ slightly permits counting only pairs of different labels.

Fix $`v'\in W'`$ with at least $`cN`$ such partners. Group them by $`g'=\gcd(v',w')`$. The [divisor bound at polynomial height](../dense-equations/README.md#2-proof) gives at most $`\exp(O_A(\log N/\log\log N))`$ groups. All partners in any one group lie in $`g'[N^{\beta-c}]`$. Taking a largest group and multiplying by $`q`$ gives the required grid inside $`W`$. The same multiplication preserves the pair heights. This proves (1).

**Uniform version for a translated progression.** For every fixed $`K`$ there are $`c>0`$, $`C<\infty`$ and $`N_0`$ such that if $`N\ge N_0`$ and $`p_N(V)<c`$, at least one of the following holds.

* Some $`g[CN]`$ contains at least $`cN`$ labels in $`V`$.
* For every choice of a translated arithmetic progression of length at most $`KN`$ and of a subset $`S`$ of its intersection with $`V`$, the complement $`W=V\setminus S`$ satisfies $`E_+(W)\ge cN^3`$ or both conclusions of (1) with these $`c,C`$.

Indeed a failure with $`c=1/j`$, $`C=j`$ and successive larger $`N`$ would give an almost cover with (G) and a split violating the corollary. One can also see the height transfer directly in this case. In $`h+gi`$ the condition $`q\mid h+gi`$ either has no solution or cuts the indices to $`i=i_0+(q/\gcd(q,g))l`$. On division by $`q`$ this is again a translated progression of length at most $`KN`$ and step $`g/\gcd(q,g)`$, with any subset still allowed.

## 5. Finite checks

Run [the normalization checks](check_outside.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_outside.py
```

These test 37,968 translated congruence and relation cases, 34,976 surviving layers and 99,840 joint comparisons of shifted absence and winning errors on prefixes. The asymptotic statements use the proofs above.
