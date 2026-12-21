# BARRIER_POOLED_BAND

[BARRIER_POOLED_BAND](../claims.jsonl) · AI-assisted proof for independent review.

Step 1 [uses OBJ_POOLED_CONDUCTORS, THM_POOLED_CONDUCTORS]. Fix $`\epsilon>0`$, a positive integer $`r`$, and let

```math
N^\epsilon\le b,\quad b N^\epsilon\le W\le N,\quad
F=NW/b,\quad Y=cF,\quad X=YW,\quad K=bc
```

where $`b`$ is integral and $`c`$ is one or a polynomially bounded prime. Write $`\asymp_*,\lesssim,\gtrsim`$ for comparisons allowing uniform $`N^{o(1)}`$ factors. We show that the $`YF`$ term of Pooled Conductors (1) is sharp on the whole range in which it dominates, for one mask independent of the length. Namely, some $`V\subset[Y/2,Y]`$ of $`\asymp_*N`$ integers, $`|V|\le N`$, and trigonometric polynomial $`0\le H\ll1`$ of degree $`\le X`$ with $`\int H^2\asymp_*K/X`$ satisfy, simultaneously at every integer $`1\le D\le F/W`$,

```math
\sum_{v\in V}\frac1{\varphi(v)}
\sum_{\chi\bmod v:\ \operatorname{cond}\chi=v/c}
|S_v(\chi) I_v(\chi)|^2
\gtrsim YF D \int H^2. \tag{1}
```

Here all $`v/c`$ are distinct primes. In particular the version with $`c=1`$ has mutually coprime labels.

Step 2 [uses Step 1]. Every real translated progression of rank $`\le r`$ and volume $`\le N^{1+\kappa}`$ contains $`\le N^{1-\kappa}`$ labels, with $`\kappa=\epsilon/10`$; volume counts representations. At each $`v`$ the total mass $`\sum_{n\bmod v,\ (n,v)=1}H(n/v)`$ lies in $`[\varphi(c),2\varphi(c)]`$. The mask majorizes one on $`\asymp_* K`$ disjoint arcs of length $`\asymp1/X`$; throughout each arc at least $`\gtrsim N/b`$ labels have $`|vt-n|\le 1/W`$ with distinct centers. The union has measure $`\asymp_* b^2/(NW^2)`$, a factor $`b`$ smaller than the saturation scale $`b^3/(NW^2)`$ at this level. Thus this is a barrier to a purely pooled improvement. It leaves open the use of actual saturation and simultaneous large correlations from Pooled Conductors Step 5.

Step 3 [uses Step 1]. Put $`s=\lfloor F W\rfloor`$ and $`\Phi(t)=5|\sum_{j=1}^s e(jt)|^2/(4s^2)`$. Its integral is $`5/(4s)`$, and

```math
\Phi(t)\le\min(5/4,1/(s\|t\|)^2),\qquad
\Phi(t)\ge1\quad\text{for }\|t\|\le1/(50s).
```

Use the geometric sum and, below, the real part after centering the phases. Take $`b`$ independent uniform phases $`\theta_i`$ on the circle. In row $`i`$ use primes $`f`$ in $`(F/2,F]`$ other than $`c`$, marked when

```math
\|\theta_i-a/f\|\le 1/(100s)
  \quad\text{for some }1\le a<f.
```

Each prime is marked with probability $`\asymp 1/W`$. There are $`\gg F/\log F`$ eligible primes by the elementary dyadic estimate in [Cluster Planes §1](../../archive/legacy/cluster-planes/converse.md#1-choosing-a-scale-and-prime-denominators). The expected total count over all rows is $`\gtrsim N`$. Distinct reduced fractions are $`F^{-2}`$ separated. Thus the count in any row is at most $`1+2F^2/(100s)\le N/b`$.

Step 4 [uses Step 3]. Drop a mark $`(i,f)`$ if another row marks the same prime or if

```math
\sum_{j\ne i}\sum_{a'=0}^{f-1}\Phi(a'/f-\theta_j)>1/2.
```

Conditionally on its own phase and mark, the probability of a loss is $`O(b/W)`$ by independence, integration and Markov. Hence the surviving expectation remains $`\gtrsim N`$.

Step 5 [uses Step 3]. Uniformly in all the progressions of Step 2, except on an event of probability smaller than any inverse power of $`N`$, the original marks in their label sets $`v=cf`$ number at most $`N^{1-\kappa}`$. For each fixed set, divide each row count by $`N/b`$ to get independent $`0\le Z_i\le1`$. Their sum has expectation $`O(b^2 N^{\kappa}/W)=o(bN^{-\kappa})`$. Using $`\mathbb E\exp Z_i\le1+(\exp(1)-1)\mathbb E Z_i`$, the upper tail at $`bN^{-\kappa}`$ is $`\le\exp(-b N^{-\kappa}/2)`$.

Step 6 [uses Step 5]. Only polynomially many traces on the integers in $`[Y/2,Y]`$ are possible. Fix the integer box lengths of product $`\le N^{1+\kappa}`$, translating the parameter box to start at zero. Among the vectors $`(1,u)`$ of parameters mapping into these integers choose a maximal independent family of at most $`r+1`$. The vectors and their integer images determine the map on their span, and no parameter outside the span contributes. Thus a polynomial union bound applies, including for arbitrary real coefficients and nonunique representations.

Step 7 [uses Steps 3–6]. Also discard the event that two phases are closer than $`1/s`$, of probability $`O(b^2/s)\ll N^{-3\epsilon}`$. Since at most $`N`$ marks ever occur, some remaining realization has $`\gtrsim N`$ surviving marks. Retain only rows with at least half the surviving total divided by $`b`$ marks. Thus $`\asymp_* b`$ rows remain, each with $`\asymp_*N/b`$ marks, no prime repeated. Use precisely these surviving labels as $`V`$. Set

```math
H(t)=\sum_{i\text{ retained}}\Phi(ct-\theta_i).
```

Then $`H\ll1`$ by spacing and quadratic decay; its degree is $`\le cs\le X`$, and $`\int H\ll b/s`$.

Step 8 [uses Step 7]. Each retained phase gives $`c`$ arcs $`\|ct-\theta_i\|\le1/(100s)`$. They are disjoint across all phases and lifts and $`H\ge1`$ there. This proves the asserted squared mass and arc count. On any one lift write $`ct=\theta_i+j+\eta`$ with $`j`$ integral, $`|\eta|\le1/(100s)`$. For its marked primes use the corresponding lifted $`a/f`$ so that

```math
|cf t-(a+jf)|\le f/(50s)\le 1/W.
```

Each reduced center has denominator divisible by its own $`f`$ and by no other eligible prime, hence the centers differ.

Step 9 [uses Steps 3–4,7]. Fix a retained $`v=cf`$. Write $`L(x)=\sum_{n\bmod v,\ (n,v)=1,\ n\equiv x\bmod f}H(n/v)`$ for $`x`$ a unit modulo $`f`$. There are $`\varphi(c)`$ lifts, each testing $`ct=x/f\bmod 1`$. Thus $`L(a)\ge\varphi(c)`$ and $`\sum L\le2\varphi(c)`$, since at its marking phase the sum over the other residues is $`O((f/s)^2)`$ by quadratic decay, and other phases cost at most $`1/2`$ by Step 4.

Step 10 [uses Step 9]. Let $`\mathcal R`$ be the integers in $`[D,2D)`$ coprime to $`c`$; $`|\mathcal R|\gg D`$ by the prime or unit choice. These are distinct units modulo $`f`$, since $`D\le N/b=o(F)`$. Characters of conductor $`f`$ correspond to all nonprincipal characters modulo $`f`$. With

```math
C(y)=\sum_{m\in\mathcal R}L(y/m)
```

orthogonality gives the summand at this $`v`$ in (1) exactly as

```math
\frac1{\varphi(c)}
  \left(\sum_y C(y)^2-\frac{(\sum_y C(y))^2}{f-1}\right)
  \ge\varphi(c)|\mathcal R|\left(1-\frac{4|\mathcal R|}{f-1}\right)
  \gg c D,
```

using the distinct $`y=ma`$ for the lower bound. Sum over $`\gtrsim N`$ labels. Since $`YF K/X=N c`$, this proves (1). In particular reducing the coefficient $`YF`$ by any fixed power fails when $`D/(F/W)`$ saves a power, even with all restrictions in Step 2.
