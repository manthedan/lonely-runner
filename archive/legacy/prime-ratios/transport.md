# Passing a third point through prime projections

[Results](README.md) · [Counting](counts.md)

## 1. A prescribed third time

Use the [all-prime setting](../prime-lags/README.md#1-setting). Work with ordered pairs of distinct points, first point $`i`$ in $`[0,1)`$ and positive gap $`h=s_j-s_i`$. Write $`\mathcal I`$ for expectation of the sum over these pairs. For tests of $`h`$ and $`\lambda_j-\lambda_i`$ the measure is $`c^2\,dh\,d\lambda`$ with $`d\lambda`$ Haar probability. Put

```math
E_{ij}=\{p:\lambda_i\equiv\lambda_j\bmod p\},
  \quad \mathcal P=\{p:p\le P\},\quad H=\sum_{p\in\mathcal P}1/p.
```

All indices $`p`$ here denote primes.

Let $`a`$ be a prescribed real number different from $`0,1`$. More generally it may be a measurable function of extra marks attached to the two points that are unchanged under projection and of real component data unchanged under every projection. Use the same prescription on the image process. Set

```math
s_*=(1-a)s_i+a s_j.
```

Write $`B`$ for the existence of a point $`k`$ at $`s_*`$. The point is unique and distinct from both endpoints. Let $`W=[l,b]\subset(0,\infty)`$ be a nondegenerate compact interval.

**Lemma.** The mean fraction of agreeing primes lost at the third point satisfies

```math
\frac1H\mathcal I\!\left[
  1_{\{h\in W\}}1_B\,\#\big((E_{ij}\setminus E_{ik})\cap\mathcal P\big)
\right]\longrightarrow 0. \tag{1}
```

Quantities requiring $`k`$ are set to zero off $`B`$. For the existence of a completion in a list of at most a fixed number of such prescriptions, the probability weight of losing every completion satisfies the same estimate, by summing over the list.

We use the random divisor argument for [recurring real gaps](../prime-lags/transport.md#3-summing-in-the-larger-window). Here one pair already specifies the third time. Choose a fixed $`x>0`$. Choose $`S\subseteq\mathcal P`$ independently at each prime with inclusion probability $`x/(p+x)`$, independently of the process, and set $`d=\prod_{p\in S}p`$. The agreement count lost by omitting $`S`$ on the left of (1), before dividing by $`H`$, is bounded in mean by

```math
c^2 |W|x\sum_p p^{-2}.
```

It suffices to bound, for every $`\eta>0`$, the pair mass with $`h\in W`$, $`B`$ true and at least $`\eta H`$ missed primes in $`\mathcal P\setminus S`$, averaged over $`S`$. This is because $`\#(E_{ij}\cap\mathcal P)/H`$ has bounded second moment on the window, by the product pair law.

## 2. Summation over the moduli

For any fixed $`S`$, the indicated pair mass equals the mass in the larger window $`u=s_j-s_i\in dW`$ of pairs satisfying

```math
B,\qquad S\subseteq E_{ij}\cap E_{ik},\qquad
\#((E_{ij}\setminus E_{ik})\cap\mathcal P)\ge\eta H.
```

Indeed, project the three points to their common residue mod $`d`$. All such projections preserve the process law by composition. The prescribed time scales by $`1/d`$, and agreement is unchanged away from $`S`$. Conversely, if the projected pair has a completion then the larger-window pair has that completion with the required residue. The first-point window projects to a window of length $`1/d`$, which cancels when summing over residues by stationarity.

Since $`\mathbb E\log d\le x\sum_{p\le P}(\log p)/p\ll x\log P`$, we can drop $`d>P^C`$ at cost $`O_W(c^2x/C)`$ by the original-window bound. For fixed larger-window data use $`1/d\le b/u`$. The weight of $`S`$ is $`x^{|S|}/(d\prod_{p\in\mathcal P}(1+x/p))`$. Summing over all eligible $`S`$, the missed primes therefore give the bound

```math
\frac b u(1+x)^{-\eta H}
  \frac{(1+x)^{\#(E_{ij}\cap\mathcal P)}}
{\prod_{p\in\mathcal P}(1+x/p)}.
```

This depends only on the two endpoints. The ratio has mean one for a Haar difference, by independence across primes. Integrating over $`l\le u\le bP^C`$ gives an upper bound

```math
c^2 b(1+x)^{-\eta H}\log(bP^C/l).
```

Take $`x`$ so $`\eta\log(1+x)>1`$, and use $`H=\log\log P+O(1)`$. This contribution tends to zero for every fixed $`C`$. Let $`C\to\infty`$ to prove the lemma.

In fact the maximum missed count over all available completions in any list of $`(log P)^{O(1)}`$ prescriptions still satisfies (1), with zero for an empty set of completions. The prescriptions may change with $`P`$. To see this, use the common bound on omitted primes in $`S`$, then test existence of a completion with at least $`\eta H`$ misses **outside** $`S`$. Drop the tail in $`d`$ only once with the original pair bound. Use the sum over prescriptions only in the larger window, where there must be at least one surviving completion with that many misses. Choose $`x`$ to beat the extra fixed power of $`\log P`$.

For any fixed prescription, almost surely **every** observed triple of this form satisfies

```math
\#((E_{ij}\setminus E_{ik})\cap\mathcal P)=o(H).
```

Indeed take $`P`$ along successive first crossings of $`n^2`$ by $`H`$ and put $`C=H`$. The omitted count in $`S`$ exceeds $`\eta H`$ at a pair cost $`O_{x,\eta,W,c}(1/H)`$ by Markov. This and the tail cost are summable, and so is the larger-window bound. Apply Borel–Cantelli to the event that any pair in the windows has at least $`2\eta H`$ misses. Use monotonicity between crossings, then exhaust by countably many $`\eta`$, windows and unit translates. For a fixed real $`a`$, applying the same result with permuted roles gives pairwise symmetric differences $`o(H)`$ among all three agreement sets.
## 3. Constancy in the gap

For a fixed prescription one may multiply $`1_B`$ by any bounded, translation-invariant test $`w`$ unchanged under every prime projection retaining all three points. Use the same measurable rule in the image, with its real component taken to be the direct image of the original one. In particular the test can use membership in specified relations between the [real classes](../prime-hidden/profiles.md#2-real-classes-and-marking), provided these relations are preserved.

Let $`F(h)`$ denote the density of $`\mathcal I[1_B w]`$ in $`h`$, bounded by $`c^2\|w\|_\infty`$. We claim it is constant almost everywhere on the positive half-line. In the integral against a compactly supported continuous test $`f`$ insert $`\#(E_{ij}\cap\mathcal P)/H`$, which converges to one in mean square on bounded windows. Up to an error tending to zero by (1), keep just the primes at which all three points agree. Projecting at each of these primes and summing over residues as in §2 gives

```math
\int f(h)F(h)\,dh
  =\lim_{P\to\infty}\frac1H\sum_{p\le P}\frac1p
\int f(h)F(h/p)\,dh. \tag{2}
```

Here the image of the retained triples is exactly the family being tested in the projected process. The [logarithmic block argument](../prime-atoms/frequencies.md#3-real-rescaling) gives the assertion using the prime number theorem. The same argument applies to the event that there is at least one completion in a fixed finite list, using a weight preserved whenever one or more completions survive. The lost primes in that case are bounded by the union of the losses in the individual tests.

All arguments also apply to negative gaps by using their absolute values for the windows and the divisor estimates.
