# A selected progression against a sparse pair with concentrated valuations

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

For a sparse list with one typical valuation at each prime we prove
the mixed third moment with an arbitrary selection of a progression.
The valuations may grow with the list. The progression may have
arbitrary prime divisibility. We allow arbitrary shared centers in the
sparse list.

## 1. The mixed count

Use [the setting of the marked progression estimate](../marked-annuli/README.md#1-theorem).
There are at most $`N`$ distinct positive integer speeds $`W`$ bounded by
a fixed power of $`N`$, with ordered additive energy $`o(N^3)`$. At every
rational center $`n/w`$ elect the least speed of $`W`$ giving that center.
Use two tests on elected hits, each imposing a bounded interval on
$`N(wt-n)`$ at every speed. The intervals may be empty, depend on the
label and $`N`$, and lie in a fixed bounded range. Write $`Y`$ for the
ordered count from the two tests at distinct centers. Write $`m_1,m_2`$
for the limiting single means.

Use one [progression presentation](../free-colors/README.md#1-substitution-lemma)
in horizontal dimension at least two, with polynomial speed bounds on
fixed windows. In one fixed layer let its speed at an original
horizontal index $`j`$ be $`v_N(j)=s_N j+h_N`$, with integral coefficients.
Let $`T`$ count raw hits on a selection of positive speeds from that layer
in a fixed horizontal window. We allow bounded horizontal weights,
arbitrary intervals in a fixed bounded range for $`N(v_N(j)t-l)`$ and
an optional fixed divisibility $`m\mid l`$. Use time uniform modulo $`N!`$.

**Theorem 1.** Suppose that for every sufficiently large fixed prime
$`p`$ there are nonnegative integers $`k_{N,p}`$ such that

```math
\#\{w\in W:\nu_p(w)\ne k_{N,p}\}=o_p(N).
```

Then in every joint limiting law with converging means,

```math
\mathbb E[YT]=m_1m_2\,\mathbb E T. \tag{1}
```

For example one may multiply an arbitrary sparse list of speeds avoiding
each fixed prime eventually by a common factor of polynomial size.
There is no assumption on the size of the pairwise gcds. This is an
instance of [(5) in the mixed subcover setup](../mixed-subcover/setup.md#2-counts-and-conditioning).
The [relative allocation theorem](../relative-allocation/README.md)
gives additional conditioning under its group, height and pair
hypotheses. The [large common divisor argument](../marked-annuli/README.md)
and its [density extension](../prime-switch/README.md) allow broader
sparse valuation laws where the progression coefficients are divisible
by many prime powers. Neither the general mixed formula nor a pure
sparse cubic estimate is proved here.

## 2. A version with exceptions

Fix a set $`\mathcal P`$ of primes. For each $`p\in\mathcal P`$ take
nonnegative integers $`k_{N,p}`$ and a fixed integer $`r_p\ge0`$. Require

```math
\begin{split}
\#\{w\in W:\nu_p(w)\notin[k_{N,p}-r_p,k_{N,p}]\}&=o_p(N),\\
\delta_p&=\limsup_N N^{-1}
\#\{w\in W:\nu_p(w)<k_{N,p}\}.
\end{split} \tag{2}
```

Let $`\mathcal D\subseteq\mathcal P`$ consist of any primes where all
coefficients of $`v_N`$ are eventually divisible by $`p^{k_{N,p}+1}`$.
Require along the same sequence $`x\to\infty`$, with $`L=\log\log x`$,

```math
\begin{split}
\sum_{\substack{p\in\mathcal P\\p\le x}}\frac{\delta_p}p
&\ll\sqrt L,\\
\sum_{\substack{p\notin\mathcal P\\p\le x}}\frac1p
&\le (2\log 2-1)
\sum_{\substack{p\in\mathcal D\\p\le x}}\frac1p+O(\sqrt L).
\end{split} \tag{3}
```

**Theorem 2.** Under (2) and (3) the conclusion (1) holds.

Thus with $`\mathcal D`$ empty one may still omit primes with reciprocal
sum $`O(\sqrt L)`$ and permit downward exceptions as in (2)–(3). At the
other extreme one may take $`\mathcal P=\mathcal D`$ if its reciprocal
sum up to $`x`$ along a sequence is at least $`L/(2\log2)-O(\sqrt L)`$.
For instance, one may then omit every fourth prime in increasing order,
by grouping into fours and using monotonicity.

Both theorems apply also to structural winners from an election within
a selection in finitely many layers if each satisfies the hypotheses.
In both, the sparse hypotheses may hold in approximation. For every
$`\epsilon>0`$, on a further subsequence of every subsequence one may
delete up to $`\epsilon N`$ sparse labels to meet them, with parameters
depending on this choice. Use the original election in (1).

## 3. Proof

Theorem 1 follows from Theorem 2 with $`r_p=\delta_p=0`$ and
$`\mathcal D`$ empty. For Theorem 2 suppose first that the hypotheses
hold directly and the three tests use fixed intervals on sublists,
with a bit selection on the progression.

* [The incidence](incidence.md) reduces the problem to a contraction
  and disjoint real frequency bands. After handling lower valuations,
  we split the primes according to whether the normalized progression
  value is a unit. On the pieces retained, the unit primes have
  reciprocal sum $`H_g`$ and the others $`H_b`$, with
  $`H_g+2(\log2)H_b\ge L-O(\sqrt L)`$.
* [Prime operators](orientations.md) uses an upper tail in each of two
  independent systems. At a unit prime use a circle phase. At each
  other prime there is a pair of projection outcomes with the same
  image up to phase, of total probability near $`2/p`$. We keep a
  positive-probability upper tail in the number of these pairs as
  well. After normalization the modification tests the original
  pairing weakly.
* [Separation](separation.md) proves that this pairing tends to zero
  between disjoint frequency bands. The angular estimate from each
  kind of prime contributes the same cosine coefficient, allowing
  one integrated bound over all input pieces. The upper tails absorb
  the $`O(\sqrt L)`$ deficit.

It follows by [the real frequency argument](../marked-annuli/profiles.md#3-the-real-tests)
that the original form on real rectangle tests with common finite
cutoff is unchanged under simultaneous normalized real dilation.
Taking the dilation to infinity kills the pairing by
[the physical bound](../marked-annuli/incidence.md#4-a-size-bound-in-the-original-variables).
In the defining form the single and constant terms already vanish by
[the one-line conditional mean](../free-colors/README.md#1-substitution-lemma)
and the definition of the centered bit. The common-center subtraction
leaves exactly $`Y`$ and its mean before observing the bit is $`m_1m_2`$
given the ordinary data. Integrating therefore proves (1), contrary
to the proposed failure.

For arbitrary weights, intervals, structural elections and approximation
use [the final passage in the marked progression proof](../marked-annuli/README.md#2-proof).
It requires only the fixed-interval identity for deterministic
selections with any fixed numerator divisibility, which we just proved.
In particular all eligibility conditions for smaller proportional
winners in the selected layers are horizontal conditions and such
divisibilities, and the $`\epsilon N`$ sparse deletion changes the
conditional pair in $`L^1`$ by $`O(\sqrt\epsilon)`$ before integration
against the ordinary enclosing progression count.

## 4. Finite checks

Run the [exact finite tests](check.py) with Python 3.10 or later and
assertions enabled.

~~~sh
python3 -IB check.py
~~~

The script checks 702 projected elections containing 8,036 hits,
243 prime outcome patterns, 18,750 tilted row inequalities and
392 phase moment tests through order eight. The proofs of the
limiting arguments are independent of these tests.

OpenAI Codex and collaborating AI agents developed this argument and
the checks under human direction. The project [license](../../../LICENSE)
covers code and excludes the written mathematics.
