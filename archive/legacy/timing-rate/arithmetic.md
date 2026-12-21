# Joint forecasts for many translates

[Statement and proof index](README.md)

## 1. The finite experiment

Use the hypotheses of [the arithmetic theorem with valuation classes](../profile-clocks/README.md#1-finite-theorem). Thus $`V_N`$ consists of at most $`N`$ distinct positive integer speeds, $`x_v=v/B_N`$ is tight in $`(0,\infty)`$ in units of $`N`$, the number of pairs with reduced height at most $`JN`$ is $`o_J(N^2)`$ for every fixed $`J`$, and the miss probability at radius $`1/N`$ tends to zero. Take a fixed prime $`p`$.

**Theorem 2.** There is an absolute $`\gamma>0`$ such that along a subsequence one can choose the following data.

* There is a level $`m=m_N\ge0`$ with $`2\#\{v\in V_N:\nu_p(v)>m\}/N\le1-\gamma`$.
* A sublist $`W_N`$ still almost covers. It has the classes $`j_l(v)`$ and levels $`m_{l,j,N}`$ of the cited theorem at all primes. At $`p`$ it has a distinguished class, called class $`0`$, with level $`m`$. All its other classes have levels exceeding $`m`$ by differences tending to infinity.

Take independent uniform time $`t\in[0,1)`$ and Haar $`\beta\in\widehat{\mathbb Z}`$ and, for an integer $`n\ge1`$, use $`p^n`$ translates

```math
u_j=j/p^{m+n},\qquad 0\le j<p^n.
```

At translate $`j`$ use the original list $`V_N`$. A hit on $`v`$ has rational center $`z`$ satisfying $`v(z-u_j)\in\mathbb Z`$ and $`|t-z|\le1/(Nv)`$. Its time is $`s=NB_N(t-z)`$. The winner at that center is the smallest speed giving it.

For every $`0<\epsilon<1`$ choose $`T>0`$ and an integer $`J>0`$. For every prescribed lead $`H>0`$ there is a list length $`L<\infty`$. Now fix any finite partition $`\mathcal P`$ of $`[-T,T]`$ into intervals, allowing arbitrarily small mesh. For every sufficiently large fixed $`n`$ and every fixed modulus $`M\ge2`$ the following forecasts are possible.

1. At each translate output a list of at most $`L`$ tuples. The tuple to be predicted for $`v\in W_N`$ is

```math
\left(j_l(v),\ l^{m_{l,j_l(v),N}}(\beta_l-z)
\bmod M\mathbb Z_l\right)_{l\mid M}.
```

2. Also output at most $`\lceil\exp(\epsilon p^n)\rceil`$ joint assignments. Each assignment gives **one** interval in $`\mathcal P`$ to every listed entry, simultaneously over all translates. The lists are the same for all assignments.

The forecasts use only [bounded observations of earlier clocks](../profile-clocks/README.md#2-observations-and-proof) of $`W_N`$ at $`s<-T-H`$. There is one finite-menu rule on the subsequence for each fixed set of parameters. Its observation bounds may depend on them. The length $`L`$ is independent of the time resolution, $`n`$ and $`M`$.

A translate succeeds for an assignment if some hit there has its original winner in $`W_N`$, with the correct tuple on the list and its time in the interval assigned to that entry. Require in addition, on the event

```math
E_N=\{\|vt\|>1/N\text{ for all }v\in V_N
\text{ with }\nu_p(v)>m\},
```

that the successful winner be in class $`0`$ with $`|\nu_p(v)-m|\le J`$.

For all sufficiently large $`N`$ on the subsequence, with probability greater than $`1-\epsilon`$ some **single** assignment succeeds on at least $`(1-\epsilon)p^n`$ translates. The same probability bound holds conditional on $`E_N`$, which has probability at least $`\gamma`$. On $`E_N`$ this requires at least $`(1-\epsilon)p^{n-J}`$ distinct rational centers across the translates. Indeed two successful hits there at the same $`z`$ imply $`j-j'`$ is divisible by $`p^{n-J}`$ for $`n\ge J`$, by subtracting $`z-u_j`$ and $`z-u_{j'}`$, whose denominators have $`p`$-valuation at most $`m+J`$.

## 2. Retaining the lowest class

Take $`\gamma`$ positive below both one and the absolute tolerance of [the projection theorem on several cuts](../projection-cuts/README.md#2-simultaneous-restrictions-by-winning-mass). Take $`m`$ minimal among nonnegative integers satisfying the first bound of §1. Then

```math
2\#\{v\in V_N:\nu_p(v)<m\}/N\le1+\gamma.
```

For $`m>0`$ this follows by minimality at $`m-1`$. For $`m=0`$ the left side vanishes.

First take the sublist $`W'_N`$ and simultaneous classes of [the selection argument](../profile-clocks/classes.md#2-simultaneous-selection). It still almost covers. Make the diagonal selection there with one additional requirement. For $`R_{k,N}`$ the union of the dispersed sets removed at the first $`k`$ primes, pass to limits $`\alpha_k`$ of $`|R_{k,N}|/N`$ for every fixed $`k`$. Then take $`k_N\to\infty`$ slowly enough that $`|R_{k_N,N}|/N\to\lim_k\alpha_k`$ as well as preserving almost coverage. At $`p`$ compare each fixed class level with $`m`$ along a further subsequence. The difference is eventually constant or tends to one of the two infinities. Keep only the classes with finite difference or tending to positive infinity to form $`W_N`$.

For the almost cover assertion, use the cited projection theorem on $`W'_N`$ with the single modulus $`p^m`$. The winning mass below $`m`$ is bounded by the displayed raw mass. One can take the speed cutoff above all speeds. Thus for any $`K_N\to\infty`$ the labels of $`W'_N`$ with $`\nu_p(v)\ge m-K_N`$ still almost cover. In the theorem take $`L_N`$ with $`\nu_p(L_N)=\lfloor K_N\rfloor`$ and with the other required factors, for example the part prime to $`p`$ of $`\lfloor K_N\rfloor!`$. Tightness of the pairs of index and offset permits $`K_N`$ to grow so slowly that only $`o(N)`$ labels in the removed classes pass this cut. Indeed choose it diagonally for each fixed finite range of indices and offsets. Hence $`W_N`$ almost covers. There is at most one class of finite difference. Without such a class the probability of a hit would be at most $`1-\gamma+o(1)`$ by the raw upper bound and tightness, a contradiction. Recenter that class at $`m`$ and name it $`0`$.

For clarity, an ordinary hit of $`W_N`$ shares a center with an ordinary hit of $`V_N\setminus W_N`$ with probability $`o(1)`$. For the last removal this follows by separation of the classes. At a shared center of two labels separated by at least $`k`$ levels at a prime $`l`$, the numerator of the higher label is divisible by $`l^k`$, a divisor of the label. The total probability over higher labels is at most $`2l^{-k}`$ irrespective of the number of lower labels. Apply this after restricting indices and offsets to finite ranges using tightness, then increase $`k`$. The same estimate handles two different fixed indices at any prime.

For the first removal, the selection of $`W'_N`$ discarded a union over the first slowly growing number of primes of dispersed sets $`D_{l,N}`$ with $`o(N)`$ labels at every level at $`l`$, uniformly. For a fixed $`l`$ a co-hit with a discarded label in $`D_{l,N}`$ has probability $`o(1)`$. Restrict $`W'_N`$ to typical finite index and offset ranges at $`l`$ and use the previous bound for differences at least $`k`$. At smaller differences there are $`o(N)`$ candidate discarded labels, by dispersion and the fixed number of typical levels. Exhaust the ranges and $`k`$. In that selection the normalized size of the union outside any initial finite union tends to zero in the iterated limit as the initial union increases. Thus the same co-hit assertion holds for all the removals together. The argument at any fixed translate is identical by translation invariance. A union over the fixed number $`p^n`$ of translates still costs $`o(1)`$.

## 3. Passing to clocks

Pass to the [joint limiting clocks](../profile-clocks/clocks.md#1-joint-limits) of $`W_N`$. Let $`X`$ be the marginal process at clock zero. For this paragraph $`S`$ denotes the actual points at atoms of the natural compensator of the entire $`X`$. By [the Poisson independence result](../profile-clocks/independence.md#3-removing-the-addition), $`S`$ has an ordinary hit almost surely. Indeed one may take the natural filtration instead of the tuple filtration here. The shear required there at a class and all higher classes acts on those observations. For the completed Poisson argument with the natural classification use [the restriction lemma](restriction.md). Equivalently, apply the last assertion of that lemma directly to $`X`$. The ordinary hit test has finite intensity and is almost sure for $`X`$ by [the passage from compact windows](../profile-clocks/transfer.md).

Use the tuple action translating at the class $`0`$ of $`p`$ by $`c=j/p^n`$. This acts on $`X`$ by changing $`a_p`$ to $`a_p+c u_p`$ on class $`0`$ and fixing the higher classes. There are no lower classes. Consequently it acts by the same rule on $`S`$, by uniqueness of natural compensators. At finite $`N`$ this clock tests the hits of §1, since $`j/p^{m+n}`$ is integral at the other primes. In the limit an ordinary hit of this clock corresponds to a root at the original clock with

```math
|s x|\le1,\qquad a_l\in\mathbb Z_l\quad(l\ne p),\qquad
\begin{cases}
  a_p+c u_p\in\mathbb Z_p &\text{in class }0,\\
  a_p\in\mathbb Z_p &\text{in higher classes}.
\end{cases} \tag{8}
```

Here $`x`$ denotes normalized speed.

Fix a second prime $`r\ne p`$ and split class $`0`$ further by its class at $`r`$. For each resulting piece $`D`$, let $`X_D`$ be that restriction with all its marks. By [the restriction lemma](restriction.md) the actual points of $`S`$ in $`D`$ equal the points at the natural opportunities of $`X_D`$. Their coordinate pairs are also detected in the earlier tuple history. Thus [Theorem 1](README.md#3-zero-conditional-entropy-per-unit-volume) applies separately to every such piece.

The [profile detection theorem](../profile-clocks/profiles.md#1-a-statement-for-the-limiting-observations) gives a second earlier list, consisting of full profiles and all their coordinates at the actual points of $`S`$ after a deterministic cutoff. This uses only predictability of the countable set of natural opportunity times in the larger filtration.

## 4. Choosing bounded lists and joint assignments

Choose a small $`\delta>0`$, eventually much smaller than $`\gamma\epsilon^2`$. At the original clock the probability of an ordinary hit of $`S`$ within $`|s|\le T`$ is greater than $`1-\delta`$ for some $`T`$. Restrict the witnesses further to a compact speed range with continuity endpoints, finitely many classes at $`p,r`$ and compact tag annuli there, losing probability less than $`\delta`$. This uses tightness and the raw intensity bound, since the integral of $`x^{-1}`$ against the label reference is at most one. Choose $`J`$ to bound $`|\nu_p(u_p)|`$ on the tag cut at $`p`$. All retained higher-class witnesses are in fixed higher classes with bounded offsets. In particular for fixed $`n`$ the labels for those witnesses at finite $`N`$ satisfy $`\nu_p(v)\ge m+n`$ eventually.

Take cutoff $`t_0=-T-H-1`$. Use the second list of §3 at the original clock, keeping a finite number $`L`$ of entries large enough that the preceding success probability drops by less than $`\delta`$. Each entry provides the exact pair of prime coordinates before projection onto any finite digit tests. At any shifted clock apply the same rule to the translated earlier tuple, which is available by reindexing the clocks, and subtract $`c`$ from the class-$`0`$ coordinate at $`p`$ to restore its unshifted value. The success probabilities are identical by symmetry. For higher-class entries use instead one common list from clock zero, which works for all the translates since nothing in those classes changes. Concretely, take the union of the translated list restricted to class $`0`$ and the original list restricted to higher classes. Failure because a higher-class witness was omitted from the latter list among the tested hits can be made smaller than $`\delta`$ by increasing $`L`$ first, since the number of tested hits is almost surely finite. The total list length is at most $`2L`$, which may be used as the length in §1.

For each of the finitely many tested pieces $`D`$ inside class $`0`$, take the candidates of [Theorem 1](README.md#2-the-list-of-possible-entries) for $`X_D`$ with the real time origin moved to $`t_0`$. Choose common bounds $`m_i\ge\alpha>0`$ and $`h_i\le L'`$ large enough in range that the probability at clock zero of losing any tested actual hit from these pieces is less than $`\delta`$. This is possible by exhaustion as all those hits are candidates. The same holds at each translate, since under $`c`$ the candidate scales and masses are unchanged and the first coordinates are shifted by $`c`$. For a tested class-$`0`$ hit in (8) the coordinates satisfy

```math
x_i+c\in p^{-J}\mathbb Z_p,\qquad
y_i\in r^{-J'}\mathbb Z_r
```

with $`J'`$ fixed by the tag cuts. Hence for $`n\ge J`$ all the needed candidates, simultaneously over translates, are in the windows

```math
x_i\in p^{-n}\mathbb Z_p,\quad
y_i\in r^{-J'}\mathbb Z_r,\quad m_i\ge\alpha,\quad h_i\le L'.
```

Use the fixed-bin version of (1) for their times $`t_0+T_i`$, giving any dummy bin off $`[-T,T]`$. There are finitely many pieces $`D`$, so the concatenated vector also has conditional entropy $`o(p^n)`$ by subadditivity in the same earlier field. To deal with the higher classes, each list entry there gives at most one actual hit time in the tested range, since distinct actual points have distinct first coordinates in a single class by the exact pair law. Use its bin or a dummy bin in the absence of a hit. This adds at most $`L\log|\mathcal P|`$ to the conditional entropy. Thus a menu of at most $`\lceil\exp(\epsilon p^n)\rceil`$ answer vectors contains the true vector except with probability less than $`\delta`$ for all large $`n`$.

For each vector assign each class-$`0`$ list entry at each translate the bin predicted for its piece and exact coordinate pair in the candidate window, with a fixed fallback bin if unavailable. Use its indicated common bin for a higher-class entry. Only now project the full tuple at each list entry to the targets modulo $`M`$. Keep repeated entries even if the projections coincide. The assignments are attached to the individual entries. The expected fraction of translates without a successful tested hit for the true vector is at most $`5\delta`$ by the choices above and symmetry. Markov's inequality therefore bounds by $`\delta+5\delta/\epsilon`$ the probability that no vector on the menu succeeds on at least $`(1-\epsilon)p^n`$ translates, with the indicated cuts.

## 5. Finite rules and original winners

For each fixed $`n,M,\mathcal P`$ the lists after projection and their assignments take countably many values and are measurable in the augmented earlier field at $`t_0`$. As in [the finite transfer](../profile-clocks/transfer.md), approximate the output up to probability $`\delta`$ by a finite-menu rule using finitely many capped counts on earlier clocks at times $`s<-T-H`$. Test a hit from $`W_N`$ on the stated compact cuts, at the shifted clock, with the required tuple restored to its original coordinates. On the compact open tag cuts the restore operation uses $`c`$ at $`p`$ on class $`0`$. For a higher class $`i`$ it uses $`c p^{m_{p,i,N}-m}`$, which is zero modulo $`M\mathbb Z_p`$ for all sufficiently large $`N`$ at every fixed target $`M,n`$. To read the tuple restrict witnesses additionally to finite index sets and compact tag annuli at primes dividing $`M`$, sufficiently large that the lost probability for the finite family is below $`\delta`$. This last restriction does not change the forecasts. Compact grouping and the continuity windows in the cited transfer give convergence of the resulting success test, involving just finitely many clocks. Real time boundaries have zero intensity. The assignment and tuple match can be tested at the same root, since roots at a cluster share the full tuple and time.

By §2 the test agrees up to probability $`o(1)`$ with one giving successful hits of the original winners. Indeed at a shared ordinary center at any shifted clock all the hitting labels of $`W_N`$ have common indices at the finitely many target primes and at $`p,r`$, except on a set of probability $`o(1)`$. The same index gives the same normalized coordinate because $`z`$ is common. For the extra bound $`|\nu_p(v)-m|\le J`$ on the **winner**, enlarge $`J`$ and the finite witness tag ranges beforehand so that at clock zero the chance of any hitting class-$`0`$ winner violating the bound is below $`\delta`$. More explicitly, tightness on class $`0`$ bounds by $`2/N`$ times the number outside the cut the chance of any such hit. Use this bound on the fraction of translates, without a union bound in $`n`$. One can apply §4 with target fraction $`1-\epsilon/2`$ throughout and allow another $`\epsilon/2`$ for the fraction lost here. Higher-class witness labels in the compact cuts cannot hit on $`E_N`$, since they are divisible by $`p^{m+n}`$ and would give an unshifted hit. Thus successes on $`E_N`$ have the extra property in §1.

Taking, for example, $`\delta<\gamma\epsilon^2/1000`$ makes the unconditional failure probability strictly below $`\gamma\epsilon`$ for all sufficiently large $`N`$, with room for the finite approximation and the last Markov estimate. Division by $`\Pr(E_N)\ge\gamma`$ gives the claimed conditional bound as well.
