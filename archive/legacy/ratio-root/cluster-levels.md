# Prime agreements with arbitrary root multiplicity

[Statement and proof index](README.md)

Use the valuation and window setup of [the levels argument](levels.md). Write $`C_t`$ for the number of **times** in the window, with all eligible roots attached to each time. We use two consequences of the cluster pair theorem.

* The first and ordered factorial second moments of $`C_t`$ are $`ct`$ and $`c^2t^2`$, with $`c>0`$. The intensity of ordered pairs of eligible clusters is the product of their intensities, both constant in real time.
* The raw root intensity on the gate is $`ds\,da\,\rho(db)`$ with $`\rho`$ finite of mass $`c_0`$. Distinct-time ordered pairs of roots have product intensity.

The constant $`c`$ here pertains to times, so $`c\le c_0`$. Use the additional condition, for fixed $`t`$,

```math
\frac{\mathbb E[(C_t)_2 1_{\{C_t>A\}}]}{c^2t^2}
  \ll_t A^{-\delta} \tag{1}
```

for some $`\delta>0`$. This involves no multiplicities at any time. The [abstract distinct-time estimate](abstract-tail.md) proves it from the two pair laws and the projection of §1 alone. No uniformity of (1) is required as $`t`$ tends to zero.

**Theorem.** Under these hypotheses the almost sure dichotomy of [Levels §1](levels.md#1-agreement-for-a-pair) holds for every triple of roots at different times, at all valuation profiles. At any two fixed times the agreement sets obtained using different pairs of eligible roots differ in $`o(L(P))`$ primes through $`P`$, almost surely. Here $`L(P)=\sum_{p\le P}1/p`$.

## 1. The largest level in a cluster

At a prime $`p`$ order the eligible roots in each cluster by level. The maximal level exists by local finiteness. Comparing any two roots in one cluster uses the same coordinate $`\lambda_p=a_p/u_p`$. Thus if two different levels occur in a cluster the higher one's mark is divisible by $`p`$. In the separated class notation two classes cannot occur at one time. In the limit the mark at the higher class would be zero at $`p`$, which has zero raw intensity. In the arithmetic construction this follows by the ratio identity for coincident finite centers, since grouping on a fixed compact window commutes with passage to the limit by [cluster pairs](../cluster-pairs/process.md). Equivalently one may impose these within-cluster compatibility properties directly.

Write $`\mathbb E_t`$ for expectation over ordered pairs of occupied times in the window, normalized by $`c^2t^2`$. Choose a root at the largest $`p`$-level at each of the two times, and let $`I_p`$ be their agreement indicator. The test is independent of ties. Indeed at equal level the sheared digits for two roots vanish simultaneously. Moreover any agreement between one root at each time implies agreement of the two maximal roots. A shear at the lower of the two tested levels placing both marks in $`p\mathbb Z_p`$ also places any higher roots at their respective times there. The shear is admissible for the pair of maximal roots. If the old digit is $`b`$ at level $`e`$ and the maximal roots have minimum level $`e'\ge e`$, use $`p^{e'-e}b\bmod p`$ at $`e'`$ in the same class, or zero in a strictly higher class. During the projection any ineligible root above the cut stays ineligible because the perturbation there is integral.

As in [Levels §2](levels.md#2-projection-and-tails), take the minimum $`e_p`$ of the maximal levels of the base pair. When $`I_p=1`$, apply the corresponding unique shear digit and keep the roots with level at least $`e_p`$ placed in $`p\mathbb Z_p`$. Call this the selected subset. At either base time all maximal roots survive. Under the shear and division by $`p`$, the maximal levels at both base times remain unchanged in the new smaller window. Indeed in the reverse direction every root above the cut in that smaller window was eligible in the larger window. Hence computing the cut from the two base times in either direction gives the same result.

The projection identity of Levels §2 therefore holds for ordered **cluster** pairs with this choice of representatives. More explicitly, inserting $`I_p`$ in a pair expectation and testing the selected subset after the shear and division by $`p`$ gives $`1/p`$ times the expectation at $`t/p`$ of the complete smaller configuration restricted to roots of level at least the cut computed there. One can sum the identity first over levels and digits using a test that the levels really are maximal. The preceding reversibility checks this test on both sides. Counts at different times need no choice among surviving roots. In particular

```math
\mathbb E_t I_p=1/p. \tag{2}
```

Agreement on any two chosen maximal roots at other primes $`q\ne p`$ is tested by the old marks there, since multiplication by $`1/p`$ is a common local unit.

## 2. Frequency comparison and tails

For representatives chosen arbitrarily, one at either base time, write $`J_q`$ for the resulting agreement at $`q`$. The representatives are allowed to depend on the entire configuration. We have $`J_q\le I_q`$. Under $`\mathbb E_t`$, their joint marginal is dominated by the raw pair law times $`c_0^2/c^2`$, since each pair occurs among the raw choices. Thus

```math
\mathbb E_t\left|\sum_{q\le P}J_q-L(P)\right|\ll \sqrt{L(P)},
  \qquad
\mathbb E_t\sum_{q\le P}(I_q-J_q)\ll\sqrt{L(P)}. \tag{3}
```

The first bound uses the independent-indicator variance in the raw pair law, and the second uses (2). Both bounds are uniform in $`t`$. In particular for any event $`E`$,

```math
\mathbb E_t\left[1_E\sum_{q\le P} I_q\right]
  \le L(P)\Pr_t(E)+O(\sqrt{L(P)}). \tag{4}
```

Taking cutoffs of reciprocal sum $`2^j+o(1)`$ and using monotonicity on the nonnegative difference in (3) proves the second assertion of the theorem. Use a countable enumeration of possible representatives. Every fixed choice has agreement count asymptotic to $`L(P)`$ by the raw pair law.

Write $`T_t(A)=\Pr_t(C_t>A)`$. The lower-half argument of Levels §2, now ordering the times by their maximal level, gives

```math
\sum_{p\le P}\frac{T_{t/p}(A)}p
  \ll L(P)T_t(A/2)+\sqrt{L(P)}. \tag{5}
```

Indeed when more than $`A`$ times occur, at least half the ordered pairs have a member in the lower half of this ordering, and more than $`A/2`$ times survive their cut. Apply the projection identity followed by (4).

Let $`E_p(t)`$ be the probability under $`\Pr_{t/p}`$ that at least one additional time has all its roots strictly below the cut. Reordering at this third time and using maximal representatives as before gives for any $`A,B\ge1`$

```math
E_p(t)\le T_{t/p}(A)+O(B/p)+
  A p\,\mathbb E_t[I_p1_{\{C_t>B\}}]. \tag{6}
```

For detail, when there are at most $`A`$ times in the smaller window and a witness below the cut, use the first time and the witness as the base pair instead. Both original base times have roots strictly above the new cut. Keep at most $`A`$ choices of the old second time. Apply the projection identity for the reordered pair. In the larger window the two original times each have some root with mark divisible by $`p`$, since their chosen levels are strictly above that of the witness. On $`C_t\le B`$ count the witness times by $`B`$ and the original pair by the raw pair estimate for two divisible marks. This gives $`O(B/p)`$ after multiplication by $`p`$ in the identity. Otherwise use the retained cap and (2) with the indicated event, giving the final term of (6).

Consequently, with $`L=L(P)`$, for some $`\xi>0`$ depending only on $`\delta`$,

```math
\sum_{p\le P}E_p(t)/p\ll_t (1+L)^{1-\xi},\qquad
\sum_{p,q\le P}E_q(t/p)/(pq)\ll_t (1+L)^{2-\xi}. \tag{7}
```

To see this sum (6) using (4),(5). The first sum is
$`O(L T_t(A/2)+A L T_t(B)+B+(A+1)\sqrt L)`$.
For the second apply this bound at $`t/p`$ and then (5), obtaining the same expression times $`O(1+L)`$ with the tail arguments halved. Use (1) with $`B=(1+L)^{1/4}`$ and $`A=(1+L)^{\min(1,\delta)/8}`$.

Finally let $`D_p(t)`$ be the probability under $`\Pr_{t/p}`$ that **some** cluster in the smaller configuration has roots of different $`p`$-levels. One has

```math
D_p(t)\le T_{t/p}(A)+O(A/p),\qquad
\sum_{p\le P} D_p(t)/p\ll_t (1+L)^{1-\xi}. \tag{8}
```

Indeed any such time has a root with a divisible mark. When $`2\le C_{t/p}\le A`$, one can bound the number of ordered pairs occurring on this event by $`A`$ times the number of raw ordered pairs with first mark divisible. The two-time product law, (5) and the same parameter choice suffice.

## 3. Ordered selection at two primes

Let $`M`$ denote the number of other times capped at a fixed integer $`K`$, let $`F(t)=\mathbb E_t M`$, and let $`M_q`$ be the corresponding capped count after the selection at $`q`$, zero if the pair fails. Then

```math
\left|\mathbb E_t M_q-F(t/q)/q\right|
  \le K E_q(t)/q. \tag{9}
```

The reason is that in the smaller window an entire other time can disappear only when it is strictly below the cut.

For a fixed pair select at $`p`$ first. In the **selected** configuration compute the maximal-level agreement $`I_q^{(p)}`$ and the selected other-time count $`M_q^{(p)}`$ at $`q`$, using only roots in that configuration. Use values zero for failure at $`p`$. In particular these second selections do not require simultaneous maximizers at the two primes. The following losses are nonnegative:

```math
U_{p,q}= I_q^{(p)} M_p-M_q^{(p)}\qquad(q<p).
```

Testing the entire sum over $`q<p`$ in the first projection identity, one gets

```math
\mathbb E_t\sum_{q<p}U_{p,q}
  =
  \frac1p\mathbb E_{t/p}\sum_{q<p}(I_q M-M_q)
  +O\left(\frac Kp
  \left[L(p)(E_p(t)+D_p(t))+\sqrt{L(p)}\right]\right). \tag{10}
```

Indeed the smaller configuration in the exact identity retains all roots above the cut. It agrees with the full one unless an event counted by $`E_p(t)`$ or $`D_p(t)`$ occurs. Both losses on the exceptional event are bounded by $`K I_q`$ for the full configuration, since agreement can only increase as roots are added. Apply (4). In particular the error is controlled by the harmonic number of primes, even though the number of primes being tested is much larger.

In the first term on the right of (10), replace $`\sum_{q<p} I_q`$ by its mean at cost $`O(K\sqrt{L(p)})`$ inside that expectation by (3). Use (9) for the second count. Summing over $`p\le P`$ and using (7),(8) leaves

```math
\mathbb E_t\sum_{q<p\le P} U_{p,q}
  = \sum_{q<p\le P}\frac{F(t/p)-F(t/(pq))}{pq}
  + O_{K,t}((1+L(P))^{2-\xi})
```

with $`\xi>0`$ possibly decreased. The first sum is $`O(K(1+L(P)))`$ by the bounded variation argument of [the equal-level calculation](dichotomy.md#1-a-sum-over-ordered-pairs-of-primes). The function $`t^2F(t)`$ is nondecreasing, since the window was increasing and the number of times determines $`M`$ at any chosen pair.

## 4. Reading the inversion count

By summability along cutoffs $`L(P)=2^j+o(1)`$ and monotonicity, the total loss is almost surely $`o(L(P)^2)`$ at every base pair for each integer $`K`$. Use $`K\ge C_t`$ on the actual configuration. For fixed other time $`z`$ let the three times be the base pair and $`z`$. Designate arbitrary eligible representatives at each.

Except for $`o(L(P))`$ primes through $`P`$, all choices of representatives at these times give the same three pair agreements, by the second assertion of the theorem and finiteness of the configuration. Also only finitely many primes can have two eligible roots of different times both with divisible marks. At every remaining prime, the third time passes the selection exactly when all three pairs agree. Indeed use maximal roots in the three times. If all pairs agree and the third level is strictly below both base levels, both base marks must be divisible, which was excluded. If the third level is at least their minimum, agreeing with the lower base root is exactly the test for its digit after the base shear. Conversely when it passes the shear, all three marks are then divisible. For the pair of higher levels to fail its own agreement test, both levels must be strictly above the minimum, in which case their two original marks were already divisible. This also was excluded.

This reasoning remains valid inside **any** subset of the eligible roots retaining at least one at each of the three times, with the same exceptional primes. When $`p`$ is a nonexceptional common prime and $`q<p`$ a nonexceptional base agreement prime that is not common, $`z`$ therefore survives the first selection and is lost at the second with the base retained. Its indicator contributes to $`U_{p,q}`$. The exceptional primes involve at most $`o(L(P)^2)`$ ordered pairs of base agreement primes. Consequently the binary word for common agreement on the pair's agreement primes has $`o(n^2)`$ inversions through its first $`n`$ terms. [The binary argument](dichotomy.md#2-the-pathwise-conclusion) concludes the proof. Exhaust by countably many windows, using that their translations and common rational dilations change at most finitely many prime tests.
