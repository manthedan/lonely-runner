# Two roots and a random divisor

[Statement](README.md) · [Reading one prime at a time](single.md)

## 1. Palm samples

Use the assumptions of the [main statement](README.md#1-setting). Put $`K=\widehat{\mathbb Z}`$ and use $`c>0`$ for the point rate. Decompose into ergodic components $`\omega`$ for real translation, and use the typical point law $`\Pr^*_\omega`$ obtained by summing over roots in $`[0,1)`$ and dividing by $`c`$ there. In almost every component,

* the finite mark $`Y`$ of the root is Haar on $`K`$,
* the displacement measure of the other points per root is locally finite,
* every specified residue projection maps to an ergodic component and maps the typical point law conditioned on the root residue to the typical point law there.

These are the [component and projection facts](../prime-atoms/frequencies.md#1-pair-measures-in-a-component). In the last assertion the rate of the chosen roots in the input is $`c/d`$ for modulus $`d`$, canceled by the change of real scale. All the projections of the process have its original law by composition. The image components therefore have the original distribution, separately for each residue.

Fix a real window $`W=[a,b]`$ with $`0<a<b<\infty`$. In a rooted sample let $`h`$ range over real gaps to other points. Such a point is unique for any given gap by simplicity. Put

```math
D_h=\lambda_{\mathrm{other}}-Y\in K,\qquad
E_h=\{p:p\mid D_h\}.
```

Let $`\mathcal P`$ be the primes at most $`P`$ and $`H=\sum_{\mathcal P}1/p`$. In the ordinary first rooted sample with the component averaged, gaps and finite differences have joint intensity $`c\,dh\,dD`$, with $`dD`$ Haar probability. In particular $`\#(E_h\cap\mathcal P)`$ there has mean $`H`$ and variance at most $`H`$ at each gap, in the sense of these intensities.

For $`I\subseteq\mathcal P`$, take **two** rooted samples in the same component. After the first ordinary one, take the second independently conditioned on matching the first root's residues at the primes of $`I`$. Write $`\mathbb E_I`$ for this expectation, averaging the component too. Use primes on symbols to denote the second sample, and $`B'_h`$ for the event that it too has a point at gap $`h`$.

## 2. The estimate

Fix $`0<\theta<1`$ and include primes independently in $`R\subseteq\mathcal P`$ with probability $`\theta`$. Then

```math
\frac1H\mathbb E_R^{\mathrm{set}}\,\mathbb E_R
\sum_{h\in W}1_{B'_h}
\#\big((E_h\setminus E'_h)\cap R\big)
  \longrightarrow0. \tag{1}
```

Here and below the sum over gaps uses only those observed at the first root. The superscript $`\mathrm{set}`$ denotes the expectation over the choice of the indicated random set.

To prove (1), use an auxiliary positive parameter $`x`$, fixed as $`P\to\infty`$. It may be taken arbitrarily large. Put $`x_p=\min\{x,p(1-\theta)/\theta\}`$. First choose $`I`$, including each prime independently with probability $`\theta(1+x_p/p)`$. Given $`I`$ choose $`S\subseteq I`$ independently at its primes with inclusion probabilities $`x_p/(p+x_p)`$. Put

```math
d=\prod_{p\in S}p,\qquad R=I\setminus S.
```

Thus $`R`$ has the stated law, and $`x_p=x`$ except for boundedly many primes depending on $`x,\theta`$. For fixed $`I,S`$ we have the exact identity

```math
\begin{aligned}
  &\mathbb E_R\sum_{h\in W}
    1_{B'_h}1_{\{\#((E_h\setminus E'_h)\cap R)\ge\eta H\}} \\
  &\quad =\mathbb E_I\sum_{u\in d W}
    1_{B'_u}1_{\{S\subseteq E_u\cap E'_u\}}
    1_{\{\#((E_u\setminus E'_u)\cap I)\ge\eta H\}}
\end{aligned}\tag{2}
```

for any fixed $`\eta>0`$. Indeed in the second experiment the two roots have a common uniform residue modulo $`d`$. Project both samples to that residue. The two gaps divide by $`d`$ when retained, and agreement at any remaining prime is preserved.
After projection the two roots share precisely the conditioning on $`R`$. This follows by first sampling the common residues there, which the affine change modulo those primes permutes bijectively. Conditional on all the common residues, the rooted samples are independent. They remain independent in the image component because their conditional laws depend only on that component and those remaining transformed residues. This proves (2) without any averaging over moduli.

## 3. Summing in the larger window

We have

```math
\mathbb E\log d\le x\sum_{p\le P}\frac{\log p}{p}
  \ll x\log P.
```

Thus $`d>P^C`$ costs $`O(x/C)`$ in probability, hence at most $`O_W(cx/C)`$ in (2) by its left side.

Fix $`I`$, work in the second experiment of (2), and fix $`u`$ observed in both samples. The probability weight of a given $`S`$ is

```math
\frac{\prod_{p\in S} x_p}{d\prod_{p\in I}(1+x_p/p)}.
```

Use $`1/d\le b/u`$ and sum over subsets of $`I\cap E_u\cap E'_u`$. If the discrepancy test in (2) holds, this gives at most

```math
\frac{b}{u} C_{x,\theta}
(1+x)^{-\eta H}
  \frac{\prod_{p\in I\cap E_u}(1+x_p)}
{\prod_{p\in I}(1+x_p/p)}. \tag{3}
```

Indeed each missing prime removes a factor $`1+x`$ apart from the bounded initial segment. This bound now uses the first sample alone. Sum over its gaps in $`[a,bP^C]`$ and average. The ratio in (3) has mean one for a Haar difference, by independence. Hence the total contribution is at most

```math
c b C_{x,\theta}(1+x)^{-\eta H}\log(bP^C/a).
```

Choose $`x`$ so $`\eta\log(1+x)>1`$. Since $`H=\log\log P+O(1)`$ this tends to zero at every fixed $`C`$. Now let $`C\to\infty`$. The averaged left side of (2) tends to zero for every $`\eta>0`$. This proves (1) because the discrepancy divided by $`H`$ is bounded by $`\#(E_h\cap\mathcal P)/H`$, uniformly bounded in mean square in the first sample on $`W`$.

The essential gain is that one real scale costs just an integral of $`du/u`$, whereas each missing prime suppresses the sum by a factor that can be chosen arbitrarily large. Symmetry gives the same conclusion with the two agreement sets reversed.
