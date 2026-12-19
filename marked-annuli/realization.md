# Realizing the block on sequences of sparse vectors

[Main results and proof index](README.md)

[Profiles](profiles.md) · [Signed annuli](annuli.md) · [Insertion bounds](insertions.md)

## 1. Prime blocks and truncations

Take $`x_0\to\infty`$ along a sequence realizing the prime hypothesis of [the theorem](README.md#1-theorem). Use

```math
H_0=\log\log x_0,\qquad R=\exp(H_0^8),\qquad
\mathcal B=\mathcal P\cap[R,x_0],\qquad H=\sum_{p\in\mathcal B}1/p.
```

Here $`H\sim H_0`$, since the discarded initial reciprocal sum is $`O(\log H_0)`$. The [prime estimate for the tensor argument](symbols.md#1-statement) applies. All block estimates are in the limiting law. The order is to pass to the limit in $`N`$ with every block fixed, then to increase the blocks along this sequence.

Use the two sublists and tests (20) of [Profiles §3](profiles.md#3-the-real-tests) in separated real frequency bands. Every label $`w`$ determines a subset $`B=\{p\in\mathcal B:\nu_p(w)>e_p\}`$ on the left, denoted $`B'`$ on the right. Restrict both sizes to be at most $`C_0 H`$ for fixed large $`C_0`$. The discarded masses are $`O(1/C_0)`$ by (19) there, so the cost in the pairing is $`O(C_0^{-1/2})`$ by (13) of [Incidence](incidence.md#2-an-abstract-hilbert-space). On either side now require

```math
p\nmid n\qquad(p\in B)
\tag{22}
```

on the respective sparse numerator. The total mass of omitted numerators is $`O(\sum_{p\in\mathcal B}p^{-2})=O(1/R)`$ by (19) and the fraction $`1/p`$ at the given label. Thus this costs $`O(R^{-1/2})`$ by the norm computation in (13).

Use one pair of sizes $`b,b'`$ at a time. If necessary take the conjugate pairing and $`C^*`$ so that the larger size is on the left. Apply the completion rule of [Annuli §2](annuli.md#2-the-completed-pairing) using as positive indices the excesses $`j_p=\nu_p(w)-e_p>0`$ on $`B`$ or $`B'`$. At every other prime set $`j_p=0`$, leaving the original local dependence unchanged until §3. We first explain the interpretation of the rule on the positive indices.

## 2. Realizing a change of annulus

For each $`p`$ let $`a^{(p)}`$ be the local coordinate of $`a`$ in (12) and use the scaled variable $`a'_p=p^{e_p}a^{(p)}`$. Its shift coefficient on the marker is $`v/p^{e_p}\in p\mathbb Z_p`$ as explained after (15). At a positive index $`j_p`$, (22) means $`\nu_p(a'_p)=-j_p`$. The winner test is constant in that local coordinate on this shell. At a zero index the support lies in $`a'_p\in\mathbb Z_p`$ and the test can vary there.

At a set $`D`$ of primes where $`j_p=1`$ the replacement of $`h_1`$ by $`h_0/\sqrt{p-1}`$ changes the corresponding unnormalized shell indicator to $`1_{\mathbb Z_p}(a'_p)`$. Keep the old winner test from the shell on the remaining coordinates. Put $`a_D=\prod_{p\in D}p`$. In terms of (12) these replacement factors give the following exact count.
* Restrict to the prescribed sublist and the condition $`\nu_p(w)=e_p+1`$ at every $`p\in D`$.
* Use the reduced speed $`w/a_D`$, with the internal election on

```math
W_D=\{w/a_D:w\in W,\ \nu_p(w)\ge e_p+1
\text{ for all }p\in D\}.
```

  Keep the other top conditions (22) at the primes outside $`D`$.
* Replace each test of the old real error $`X`$ by that test at $`a_D X'`$ where $`X'`$ is the real error on the reduced speed.

Indeed the new local support requires $`n=a_D n'`$ at the original numerator. Every competitor for the old shell needed exponent at least $`e_p+1`$ at $`p\in D`$, since this is the full exponent in the shell denominator. Among these competitors, after division by $`a_D`$ every speed still has exponent at least $`e_p`$, the exact exponent of the candidate $`w/a_D`$. Thus the local availability tests at these primes are automatic for the reduced election, even if $`n'`$ is divisible by additional powers. Elsewhere the tests agree because $`a_D`$ is a local unit. This proves the exact election identity, including competition from labels outside the sublist and from labels divisible by higher powers of primes in $`D`$.

This is an allowed sparse list of size at most $`N`$ and energy at most $`E_+(W)`$, by multiplying an additive relation by $`a_D`$. All remaining top conditions are fixed numerator residues at this fixed block. We may include every one of these counts, their affine copies, and all real step approximants in the extraction for [Incidence §2](incidence.md#2-an-abstract-hilbert-space). The collection for countably many blocks is still countable. The additions with a real dilation act on both tests simply by replacing their real arguments as in $`D_c`$.

## 3. Separating the smaller valuations

Let $`E_p`$ average (15) over the shifts $`p^{-e_p}\mathbb Z_p`$ supported at $`p`$. This is ordinary averaging over $`\mathbb Z_p`$ in $`a'_p`$, since the initial $`l_p`$ factor is $`1_{\mathbb Z_p}`$ and the shifts preserve it. For $`J\subseteq\mathcal B`$ form

```math
\Pi_J=\prod_{p\in J}(1-E_p)\prod_{p\notin J} E_p.
```

These are mutually orthogonal, sum to one and commute with $`C`$. Insert them on both sides of the completed pairing, matching identical $`J`$.

Every local factor at $`p\in B`$ is fixed by $`E_p`$, including a changed shell at $`j_p=1`$. Thus $`B\cap J=B'\cap J=\varnothing`$ in any contributing term. At $`p\notin B\cup J`$ the projection acts on a function supported on $`\mathbb Z_p`$ in the scaled variable and gives a single constant times $`h_0`$. This includes the terms with $`\nu_p(w)<e_p`$. The coordinates in $`J`$ may now be included in the outside multiplicity. Their simultaneous unit rotations still fix all the inputs since $`E_p`$ commutes with such rotations. The complete pairing on this component is precisely the rule of Annuli on the primes of $`\mathcal B\setminus J`$. To see the agreement also at a changed shell, the terminal replacement there is applied on $`B`$ or $`B'`$, where $`E_p`$ fixes both possible factors. The other independent local projections commute with the replacement. All these operations commute with simultaneous real dilations.

Here are the norm estimates, including after aggregation of the smaller valuations. Work at finite $`N`$ with a fixed sign and the coordinates of [Profiles §3](profiles.md#3-the-real-tests). The common $`g(s)`$ is omitted throughout this paragraph. Before projecting, at fixed tuple of nonnegative excesses $`\mathbf j=((\nu_p(w)-e_p)_+)_p`$ the summands in (12) are orthogonal at distinct labels by their common election. Integrating $`\phi(w\omega)`$ as in (13) bounds the sum of squared norms over tuples by a fixed constant times the total mass of tested labels in units of $`N`$. The projections preserve the supports distinguishing these tuples, since a shift by $`\mathbb Z_p`$ in $`a'_p`$ preserves every positive shell and the entire integral ball. Include all factors $`p^{e_p/2}`$ from the unitary coordinate changes, the horizontal window, and the other finite cutoff factors. After projection by $`\Pi_J`$ factor out the unit vectors $`h_{j_p}`$ and $`1_{\mathbb Z_p}(l_p)`$ for $`p\notin J`$. The remaining coefficients $`f_{J,\mathbf j,N}`$ are functions in the outside variables. They have

```math
\sum_{J,\mathbf j}\|f_{J,\mathbf j,N}\|^2\ll 1.
\tag{23}
```

The same coefficients are used with a changed normalized factor $`h_0/\sqrt{p-1}`$ in §2.

For each $`p`$ the sum of these squares over $`J`$ containing $`p`$ is $`O(1/p)`$ in upper limit. Indeed this sum is the squared norm after applying just $`1-E_p`$. Positive indices contribute zero. The labels below the exponent $`e_p`$ cost $`O(1/p)`$ in squared norm by (19) and (13). At equality use (17) if $`e_p>0`$, with all the other numerator restrictions kept. Its proof only used the unit shell at this prime and the norm bound for the unchanged other conditions. At $`e_p=0`$ the factor for equality is already fixed by $`E_p`$. Thus, with $`H_J=\sum_{p\in J}1/p`$,

```math
\limsup_N\sum_{J,\mathbf j} H_J\|f_{J,\mathbf j,N}\|^2
  \ll \sum_{p\in\mathcal B}p^{-2}\ll1/R.
\tag{24}
```

At fixed $`J`$ include the additional indices $`\alpha_p=(j_p-1)_+`$ for $`p\notin J`$ in the outside space. As in [Annuli §4](annuli.md#4-passing-to-one-contraction-per-subset), for each subset $`B`$ use the direct sum of the outside coefficients with these indices, multiplying by $`\sqrt{1-1/p}`$ at $`j_p=1`$. Denote the resulting vector by $`x_{J,B,N}`$, and do the same on the right. The estimates (23)–(24) continue to hold with these vectors in place of the coefficients and $`B`$ in place of $`\mathbf j`$. There are finitely many such vectors for each fixed block, even if some $`\alpha_p`$ tend to infinity.

## 4. Limiting compressions

Fix $`J`$ throughout the construction. The following argument retains precisely the Gram matrices required by the tensor estimate.

1. Form an outside space $`\mathcal X`$ by taking limits of the joint Gram matrix of the $`x_{J,B,N}`$ from both sides, after extraction. For each family of the common maps $`J_T`$ in [Annuli §4](annuli.md#4-passing-to-one-contraction-per-subset), including the local error variants, take their images on these vectors at finite $`N`$. Use the fixed profinite coefficient $`v=s_*u+h_*`$ divided by $`p^{e_p}`$ in the local maps at $`p`$, with the horizontal variables $`x,u`$ included as base coordinates. Every such image lies in

```math
\mathcal J_N=L^2(d\omega\,da\,dx\,du\,dl/N)
```

  with no logarithmic variable $`s=\log|z|`$. Undo the unitary local changes of $`a`$ when mapping into this common space. The maps have norm at most one at every $`N`$.
2. Form $`\mathcal J`$ from the limiting joint Gram matrix of these images together with the following ordinary vectors in $`\mathcal J_N`$. For each generator (12), including its affine copies, take

```math
e^s F_{i,N}(\sigma e^s\omega,a)\,b(x,u,l)
```

  at rational $`s`$, for a countable dense family of base functions $`b`$ on a compact exhaustion. Include all functions of finitely many residues used by the local projections. Every image map in step 1 becomes a contraction $`\mathcal X\to\mathcal J`$ since the norm inequalities pass to limits of finite linear combinations.
3. The original $`\mathcal L`$ at the chosen sign embeds isometrically in $`L^2(ds;\mathcal J)`$ by the real change of variables. To see this, the ordinary vectors in step 2 are norm-continuous in $`s`$, uniformly in $`N`$ on compact sets, for every fixed generator. For an indicator of an interval the symmetric difference under nearby real dilations has length tending to zero uniformly for bounded endpoints. Apply the calculation of (13) before any affine copy, which is unitary and commutes with these real substitutions. This gives the required continuity for each of the specified generators. Inner products agree at every rational $`s`$ by the real Jacobian and then at all $`s`$ by continuity. Integrating gives the embedding first for simple products and then by completion.
4. Under this embedding the projections and subsequent $`U_{1/p}`$ of [Annuli §3](annuli.md#3-exact-prime-projections) on the specified tests have exactly the stated images. Indeed the averages defining $`E_p`$ on the initial and changed vectors can be taken over finitely many residues, by the fixed open stabilizers of the generating sequences. The further averages on the local factors for $`p\notin J`$ use only $`p`$ residues. They use the actions (15) with the indicated shifts, which agree on the sequences by their common open stabilizers. The dilation uses (15) with $`q=1/p`$ and $`b=0`$. On the other finite places this acts by a unit rotation, preserving the simultaneous radial factors, including each marker cutoff. The factor $`p`$ in §1 of Annuli is the Jacobian multiplier from $`|z|`$ under this change, and translation by $`-\log p`$ in the logarithm gives the displayed spectral phase. These assertions can first be checked in the sequence spaces on intervals and compact real windows. Passing to (20) by (13) yields those same identities in the embedding.

Extend $`C`$ by zero on the orthogonal complement of this embedded space and take the Fourier transform in the logarithmic variable. Thus the common maps and their variants act on the multiplicity spaces alone, and all projected pairings are realized by contractions as in Annuli, with the factor two allowed in (14). This procedure avoids assuming any tightness of the indices $`\mathbf j`$ or any summability of inner products between different subsets after projection. In particular a positive fraction of the labels can have $`\nu_p(w)\to\infty`$ at a given prime.

## 5. Summing over the projections

For $`H_J\le 1`$ the sets of primes $`\mathcal B\setminus J`$ meet the hypotheses of [Symbols §1](symbols.md#1-statement) uniformly, since the reciprocal sum has changed by at most one. Use $`2C_0`$ in place of $`C_0`$ there to choose $`\epsilon`$, so that the size bound relative to $`H-H_J`$ suffices. By (7) the completed pairing on each such $`J`$ is exponentially small times the two outside norms. Sum by Cauchy–Schwarz and (23).

For $`H_J>1`$ use the rough bound from (8). More explicitly, the proof of [Symbols §5](symbols.md#5-a-rough-bound-for-tails) gives $`\exp(O_{\epsilon,C_0}(H))`$ uniformly for **every** subcollection of the primes in the block. In (3) there use $`|A|\le 2+O(H^{-2})`$, sum over the smaller set, and keep the original $`H,x_0`$ in the mesh and size bounds. By (24) summing over $`H_J>1`$ therefore costs $`O(\exp(O_{\epsilon,C_0}(H))/R)`$ times the norms of the fixed logarithmic tests, using one derivative on the input. This tends to zero. The same rough estimate on all $`J`$, with (23), also bounds the entire completed pairing when changing the real tests.

The number of pairs of sizes is polynomial in $`H`$. This proves the required decay for the completed pairing. It remains to prove that the completion changes the original pairing by $`o(1)`$, which we do in [Insertion bounds](insertions.md).
