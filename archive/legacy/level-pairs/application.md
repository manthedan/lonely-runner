# One arbitrary selection beside two sparse hits

[Main results and proof index](README.md)

Use the setup of [Conditional second moments](../joint-moments/README.md), including the assumptions on the sparse list $`W`$ and its pair heights. More generally we can use any fixed $`\mu>b_*`$ in place of $`\beta`$, where $`b_*=2.709974204\ldots`$ is the [fourth-stage exponent](../fourth-stage/README.md). Use [the corresponding conditional moment result and central estimate](../fourth-stage/applications.md). For the observation use one presentation of horizontal dimension $`d`$ with any finite set of offsets, at one fixed integral layer $`k`$. As in [the presentation setup](../progressions/bases.md), pass to reduced bases with $`\|Bj\|`$ uniformly comparable to $`\max_i |j_i|/L_i`$, where $`L_i\to\infty`$ and $`\prod L_i\asymp N`$. Reindex all marks accordingly. Take all integral indices $`j`$ in a fixed bounded window for $`Bj`$, omitting the zero index if $`k=0`$. We work with a closed ball or box with boundary of measure zero, since extra decisions can be encoded in the marks. Retain the positive speeds

```math
z=aBj+h^Tk
```

and call the resulting list $`U`$. For each fixed larger window all speeds are polynomially bounded in absolute value and no nonzero index has zero speed, for all large $`N`$. In particular labels in this layer are distinct. Negative speeds can be treated separately by changing signs.

At each speed of $`U`$ take an arbitrary bit $`b_z`$ and an error interval $`J_z\subset[-K,K]`$. Count raw hits with this bit equal to one and $`N(zt-n_z)\in J_z`$. Write $`T`$ for this count. Let $`Y`$ count the ordered distinct winners in $`W`$ with intervals $`I_x,I'_y`$ as in [the pair theorem](../joint-moments/README.md#1-statement). Use uniform time as there and keep all choices fixed before sampling time.

**Conclusion.** In the joint weak limit with converging single means,

```math
\mathbb E[YT]=\lim \mu_I\mu_{I'}\mu_T,
  \qquad \mu_T=\frac1N\sum_{z\in U} b_z|J_z|. \tag{1}
```

Here the expectation is in the limiting law. Equivalently use ordinary compact lattice cutoffs, then exhaust the observation space. We do not claim convergence of the raw uncapped expectations. In particular this does not give the pair identity upon revealing all arbitrary marks jointly.

We shall apply [the level argument](transfer.md#1-a-measure-for-one-triple) with $`\kappa=1/100`$. A key point is to decide which parts of a numerator level contribute on compact exhaustion. This is handled by [the cutoff argument](cutoff.md) after separating out the pairs with many short relations.

## 1. The compact calculation before marking

All references to a limiting measure of triples unless otherwise specified mean the following calculation. First take a continuous cutoff in $`[0,1]`$ supported on a compact set of ordinary lattice observations. Pass to a limit using the actual triples of hits. Then exhaust by an increasing sequence of such cutoffs tending to one. Use subsequences and ordinary measure limits for the finitely or countably many tests used below. For a fixed compact cutoff, $`T`$ and its version with all possible marks set to one on a fixed bounded error interval are uniformly bounded. The sparse pair counts are uniformly integrable by [Joint moments, Triples §2](../joint-moments/triples.md#2-uniform-integrability). Thus this procedure computes the products in a joint weak limit. The full unmarked answer on error boxes with constant intervals is given by the pair theorem, since the unmarked $`U`$ hits are observable, with integrable limiting count and mean given by the ordinary intensity. For the positive-speed restriction normalize the speed form by $`\max(\|a\|,|h^Tk|)`$ and pass to a nonzero limiting form on the layer. Its zero locus has measure zero. A nonzero constant limit is harmless.

One can also impose arbitrary sublists on the two $`W`$ coordinates and any fixed Boolean combination of the following tests on the third label,

```math
z\le A_N,\qquad q_N\mid z,
```

with arbitrary thresholds and positive integral moduli. Thresholds are half-spaces, whose indicators can be read up to negligible error by the same normalization and compactness argument applied to the new affine form. The horizontal row is nonzero, so every normalized test can be taken to have a nonzero limit along further subsequences. For divisibility, a positive-density restriction forces $`q_N/\gcd(q_N,(aB)_i)=O(1)`$ for every $`i`$. Indeed fixing all other coordinates selects at most one residue class modulo this integer in a range of length $`O(L_i)`$ where $`L_i\to\infty`$ is the side parameter. Hence either we have $`o(N)`$ labels, negligible in probability, or after further extraction this is a fixed congruence condition in the indices. Fixed levels of the observation record it. The ordinary limiting mean in each case is also the limit of the actual single means, by uniform integrability of the count on the full bounded window. This follows for instance by [the intensity argument](../progressions/incidence.md#1-conditional-counts), using the linear lattice mean value formula also for a zero layer in dimension one.

Consequently the unmarked calculation, including these sublist restrictions, gives the ordinary product of the three means. The cutoff tails tend to zero for the entire bounded error box on all three lists, hence for any further label restrictions.

At a fixed compact cutoff we may also truncate the **raw** counts on all three lists at an arbitrarily large fixed constant, with arbitrarily small cost. They have bounded means, so the exceptional probability is uniformly small and uniform integrability of $`Y`$ applies. A coincidence of centers of a sparse winner with any structural hit may be ignored by [the coincidence estimate](../progressions/coincidence.md), using the same argument. Shared centers between the two distinct sparse winners are impossible. Repeated labels at a bounded scaled error necessarily have the same center for large $`N`$.

After these restrictions each pair of positions has label mass $`O(1/N^2)`$ per ordered pair, by the distinct-center estimate and the bounded number of choices for its completion. Constants can depend on the compact set and truncation. We can ignore the exceptional sparse pairs from the hypothesis on $`W`$. Also each fixed $`u`$ has $`o(N)`$ neighbors $`x\in W`$ with $`H(x,u)\le N^{1.2}`$, uniformly in $`u`$. Two such neighbors have $`H(x,y)\le N^{2.4}`$ by multiplying reduced ratios. Thus the pairs involving $`U`$ can also be assumed to have height above $`N^{1.2}`$, after negligible deletions. The same deletions are negligible in the nominal product calculation.

## 2. The early cuts preserve the unmarked identity

In a bounded error box use the two early classes of [the upper estimate](cuts.md#1-setup-and-a-nonnegative-sieve) at a small exponent $`\epsilon>0`$. We claim that for suitable fixed $`\epsilon`$ tending to zero the product answer holds **separately** on the union of these classes and on its complement. This assertion is initially for an unmarked third list. The dyadic speed classes and the pair and triple gcds defining the cuts are handled as follows.

Write $`C`$ for a common height exponent. Pass to limits of the nominal product distribution of the finitely many variables $`\log_N v_i`$ and $`\log_N\gcd(v_i:i\in J)`$, $`|J|\ge2`$, with the individual mask means as weights and mass $`1/N`$ per label. These are finite measures on fixed compact ranges. The actual limiting distribution from §1 in each constant error box is the same times its volume. It suffices to test by Lipschitz functions.

For speeds use a fixed fine partition in the scaled logarithm, allowed by §1. For each gcd coordinate use

```math
\log_N\gcd(v_i:i\in J)
  =\sum_{p^a}\frac{\log p}{\log N}
\prod_{i\in J}1_{p^a\mid v_i}.
```

First work at fixed compact cutoff and count truncation in the actual calculation. Discard prime powers dividing fewer than $`\theta N`$ members of some one of the indicated lists. This costs $`O(\theta)`$ in mean under either law, with constants allowed to depend on the truncations. Indeed use the pair mass bound on the exceptional list and one other. Sum the logarithmic weights using $`\sum_{p^a\mid v}\log_N p\le C`$ for each label in that other list. The remaining weights have total $`O(1/\theta)`$ by the same bound in one list. Approximate their sum by that total times the average of a fixed number of terms sampled independently with probabilities proportional to the weights, using zero for an empty sum. For any desired mean accuracy the number may be chosen uniformly in $`N`$, by the variance estimate followed by Cauchy–Schwarz. A single deterministic sample realizes the accuracy in both laws, by adding the mean errors. Clip the resulting coordinates to $`[0,C]`$.

For the bounded approximate test remove the truncations, paying at most the already chosen tail errors. Its value uses a fixed finite partition into rectangles of the kind covered by §1, with bounded coefficients. Thus the two laws agree in the limit up to the stated errors. Choose the initial truncations for any desired accuracy before making the subsequent approximations. This proves the distribution claim.

Choose $`\epsilon\downarrow0`$ through continuity values for all the tests defining the cuts in the limiting distribution. Replacing exact speeds by dyadic endpoints in the speed test costs $`O(1/\log N)`$ in the scaled logarithm. The claim about the two classes follows. It applies also to each cut separately if needed.

On the early classes [the upper estimate](cuts.md) bounds each marked contribution by the corresponding product calculation in upper limit, since §1 permits both fixed truncations. Apply the same estimate to the complementary marks inside each bounded error box. The unmarked equality just proved gives equality for the marked contributions too. This argument also handles arbitrary fixed sublists of $`W`$. For restrictions to sublists, the same conclusion follows by partitioning each original $`W`$ coordinate into its two sublists and summing the nonnegative deficits, without needing any extra continuity choices. We can use a sequence $`\epsilon_N\downarrow0`$ sufficiently slowly for these conclusions and estimates, passing to subsequences as necessary. For precision we work with fixed countably many bounded tests on error boxes with rational endpoints and fixed countably many mark choices at a time. We may include all sublists determined by the discretizations of interval endpoints that occur in the proof.

All the compact cutoff calculations with such a varying label restriction can be interpreted by first extracting the limits with each of a countable exhaustion of cutoffs separately. The tails under every restriction are bounded by the unmarked tails of §1. Equivalently take the exhaustion and raw count truncation tending to infinity sufficiently slowly, since the same bounds on the limsup of the tails apply successively.

## 3. Removing the zero levels

Consider the remaining triples, imposing the pair assumptions of §1. All three pair heights are at least $`N^{\mu-o(1)}`$ there. Indeed the triple height $`D`$ dominates the $`W`$ pair height and its ratio to each pair height is subpolynomial by the two early cuts. Take a shortest primitive relation for each triple, and use notation $`h,L`$ from [the level calculation](transfer.md#1-a-measure-for-one-triple).

In a fixed compact calculation with the count truncations of §1, the contribution from zero levels of triples with $`h\le CN`$ is negligible for each fixed $`C`$. This is exactly the central part of the argument of [the three-center bound](../joint-moments/triples.md#1-an-upper-bound-at-three-different-centers), with no need to charge the noncentral levels. The score cap is available because all the counts are bounded. To account for the raw third list one may thin it independently with probability $`1/2`$ per label. Any contributing third label is the sole surviving active third label with probability bounded below by a positive constant depending on the truncation. It is then a winner in that sublist. Thus the vanishing assertion for separate elections suffices. It applies uniformly to all these thinnings by the same proof, or by choosing a worst thinning. The sparse position needed for the bounded equations is one of the original $`W`$ positions.

For $`CN<h\le N^{1+\kappa}`$ the zero level alone costs $`O(1/C+N^2/D)`$ per triple after normalization by $`N^3`$, by the line calculation in §1 of the level proof with no masks and a compact majorant. Send $`C`$ to infinity. Thus we can use the noncentral convention throughout this range, keeping the whole measure on $`h>N^{1+\kappa}`$. Requiring the three centers to be different may be dropped again on compact sets by §1.

Use [the separation of sparse pairs](separation.md), which only needs the preceding calculations. Outside its blocks we already have the product answer, also after arbitrary label restrictions by taking complements. Inside the blocks we have the representation required by [the cutoff argument](cutoff.md#2-two-cutoffs) on all but negligible exceptions. Thus we can restrict to these represented within-block triples. All have $`h\le N^{1+o(1)}`$. We continue to omit the zero levels.

## 4. Rigidity on the remaining triples

On the represented within-block family the total unmarked measure converges to $`c`$ times Lebesgue measure in the three scaled errors, where $`c`$ is the remaining nominal product mass of the labels, after further extraction. This follows from §§1–3 and the block argument on the constant error boxes, using approximation and the fact that box boundaries have zero Lebesgue measure. Split the measures according to $`L`$. On a subsequence the counting measures of $`L`$ in units of $`1/N^3`$ converge on $`[0,\infty]`$.

Choose a sufficiently slowly diverging threshold $`B_N`$ so that the mass of labels with $`L>B_N`$ tends to the atom at infinity. This can be done by diagonalization at an increasing sequence of continuity points. On $`L>B_N`$, [the prime comparison on compact exhaustion](cutoff.md#5-the-prime-comparison-on-compact-exhaustion) gives individual constant densities $`c_{\mathbf v}`$, with total $`o(1)`$ absolute error on each fixed test in the normalization $`N^{-3}\sum\mathcal M_{\mathbf v}`$. Here and below use a diagonal compact exhaustion as in that result. Take a further limit of $`N^{-3}\sum_{L>B_N}c_{\mathbf v}`$, denoted by $`c_\infty`$.

In fact $`c_\infty=c`$. For $`L\le B`$ fixed, no nonzero level meets the error ball of radius $`r=1/(2B)`$ about zero, since $`|u\cdot e|\ge1/L`$ on these levels. For $`B<L\le B_N`$, the noncentral contribution to this ball in the individual normalization is $`O(r^3)+o_B(1)`$ with an absolute constant. Use a continuous radial majorant of radius $`2r`$ in (1) of the level proof. Each section is $`O(r^2)`$ and there are at most $`4rL`$ allowed nonzero integers. Consequently $`0\le c-c_\infty`$ is at most a fixed constant times the limiting counting mass in $`(B,\infty)`$ excluding the atom at infinity, for each continuity point $`B\ge1`$. Send $`B\to\infty`$. By positivity the whole range $`L\le B_N`$ is negligible in every fixed bounded box, even after marking.

It follows that on the remaining triples every label restriction has a measure of constant density along any extraction on which the corresponding sums of $`c_{\mathbf v}/N^3`$ converge. In particular take sublists of $`W`$ and any third mark, with constant error intervals. Outside the blocks the answer is already the product calculation. On the early classes the same conclusion holds by §2 with the actual nominal densities. Thus the **full** limiting measure with this marking is a constant times Lebesgue measure. It remains to identify the constant.

## 5. Broadening the third interval

Let $`T_R`$ count any fixed selection of the third labels in scaled errors $`[-R,R]`$, and write $`\tau`$ for the limit of their number divided by $`N`$. In the limiting law,

```math
T_R/(2R)\longrightarrow \tau
  \quad\text{in }L^1\text{ as }R\to\infty. \tag{2}
```

We give details for all dimensions and layers. Integer $`R`$ will suffice.

At a fixed $`R`$ the limiting mean is $`2R\tau`$ by the unmarked domination and compactness in §1. Counts can be extracted jointly on all the indicated windows. At each compact cutoff, distinct centers contribute at most $`(2R\tau)^2`$ to the second factorial moment, by the ordinary bound $`4R^2/N^2`$ per label pair. Pairs at equal centers which are linearly independent as extended lattice vectors contribute nothing in the limit. Indeed their two vertical coordinates $`e_1,e_2`$ and horizontal points $`x_1,x_2`$ obey

```math
(a x_1+h^T k)e_2=(a x_2+h^T k)e_1.
```

Normalize the speed form as in §1. In a fixed compact chart the finitely many independent column pairs satisfy the limiting equation only on a Haar null set. For the zero layer the linear group maps the two independent vectors to arbitrary independent images subject in dimension two to a fixed nonzero determinant. In dimension two the equation in fact forbids a nonzero determinant. For nonzero fixed layer the two indices have nonzero linear difference, whose image varies under the linear group, and the common shift varies freely. In particular even for a constant limiting form the equation is nontrivial. These claims use the ordinary affine Haar law locally with a fixed frame. Compact cutoff and then exhaustion justify ignoring those pairs.

Distinct proportional columns at the same layer are possible only on the zero layer. There remove all columns of content exceeding $`J`$ in the limiting lattice, with fixed positive integer $`J`$. Content is the largest integer by which the column is divisible in that lattice. By the mean value formula the expected loss is at most

```math
O(R)\sum_{j>J} j^{-(d+1)}
```

since each removed column is a multiple of a point in the window scaled by $`1/j`$. For the retained columns there are at most $`2J`$ proportional partners for each, hence a contribution of $`O(JR)`$ to the second moment, including the diagonal. For nonzero layer just use the diagonal. These estimates apply after marking by domination. The truncated variable divided by $`2R`$ has mean at least $`\tau-O(J^{-1})`$ and second moment at most $`\tau^2+O(J/R)`$. Its squared distance in mean from $`\tau`$ is $`O(1/J+J/R)`$. Return the tail in $`L^1`$ and take $`R`$ large and then $`J`$ large to get (2).

Let $`T_R^*`$ denote the count with all marks equal to one. It is measurable in the ordinary observation and it too satisfies (2) with the corresponding total density. By [the conditional pair theorem](../joint-moments/README.md#1-statement), the limiting conditional expectation of $`Y`$ on this observation is the constant $`m=\lim\mu_I\mu_{I'}`$. Consequently

```math
\lim_{R\to\infty}\mathbb E[YT_R/(2R)]
  =m\tau.
```

First restrict $`T_R^*/(2R)`$ to be at most a fixed number exceeding its limiting density. The omitted contribution tends to zero by conditioning on the observation and (2) for the full count. On the remaining event use integrability to truncate $`Y`$, and then (2) for the selected part.

For fixed intervals and sublists in the first two positions, §4 says that the ratio on the left is constant for all positive integral $`R`$, and computes every other bounded third interval by multiplication by its length. This proves (1) with fixed intervals in each position and arbitrary label restrictions. Finally use a common finite mesh to shrink or enlarge each label's interval to mesh endpoints, using an empty lower interval when necessary. Group by the three pairs of endpoints and use the fixed-interval result. The upper and lower answers differ by $`O_K(\text{mesh size})`$ since each individual mean is a normalized sum of lengths with weights at most one and the lists have $`O(N)`$ terms. Positivity and passage to arbitrarily fine meshes prove (1). All extractions can be made from any starting subsequence with the stated weak limit and limiting means.
