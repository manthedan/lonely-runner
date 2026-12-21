# Conditional entropy of the remaining time forecasts

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

The arguments use [the earlier profile forecasts](../profile-clocks/README.md). We take an ordered pair of distinct primes $`p,r`$. Measurements take place in real time as before. In the entropy estimate we count the forecasts in a ball of the $`p`$-adic coordinate and let its volume grow. No assumption of finite entropy for a continuous mark or time is made.

## 1. A stationary process and an earlier history

Take just the points of clock zero in one prescribed class at $`p`$ and one prescribed class at $`r`$, retaining the full marked clusters there. Denote this process by $`X`$. Let $`\mathcal G_0`$ be the full real past of the clock tuple up to zero, with the augmentation in [the detection theorem](../profile-clocks/profiles.md#1-a-statement-for-the-limiting-observations). The coordinates

```math
\lambda_p=a_p/u_p,\qquad \lambda_r=a_r/u_r
```

are common to the roots at one time. A root has label $`b`$ and finite coordinate $`a\in\mathbb A_f`$. Write $`\eta=ds\,\tau(dC)`$ for the intensity of points with time $`s`$ and cluster mark $`C`$. The raw intensity counting roots is at most $`ds\,da\,\rho(db)`$ for a sigma-finite label measure $`\rho`$.

For the forecasted times, use the predictable compensator $`A`$ of $`X`$ in its **own** augmented natural filtration. Write $`S`$ for the actual points at time atoms of $`A`$. These atoms are opportunities. An opportunity may have no point. Almost surely each opportunity has a single pair $`(\lambda_p,\lambda_r)`$, and distinct opportunities have distinct values in each coordinate.

More generally one can start with any stationary $`X`$ satisfying these model hypotheses.

* The factorial pair intensity at distinct times is $`\eta\otimes\eta`$. Points are simple in real time.
* The full law is invariant under simultaneous positive rational dilations $`D_q`$ multiplying $`s,a`$ by $`q`$ and fixing labels. At either of $`p,r`$ it is invariant under all translations $`\lambda_l\mapsto\lambda_l+c`$, equivalently $`a_l\mapsto a_l+c u_l`$, fixing all other coordinates and times.
* An initial field $`\mathcal G_0`$ includes the natural past of $`X`$ up to zero. Each of the dilations and at least all rational translations above act jointly on $`X`$ and the earlier observation generating $`\mathcal G_0`$, preserving the law and transporting that field onto itself. Almost surely all future points of $`S`$ have their coordinate pairs on a countable $`\mathcal G_0`$-measurable list.

Use standard Borel spaces and sigma fields countably generated modulo completion. These hypotheses hold in the clock setting by [the preliminary argument](candidates.md#1-the-predictable-opportunities). They also hold under [simultaneous tags](../prior-coordinates/README.md) with just the original earlier history.

## 2. The list of possible entries

Use a positive measurable weight $`w(C)\le1`$ invariant under $`D_p,D_r`$ and the two translations, with

```math
\int_{\{\lambda_p\in\mathbb Z_p,\lambda_r\in\mathbb Z_r\}}
w(C)\,d\tau(C)<\infty.
```

Such weights exist. Conditional on $`\mathcal G_0`$ project the expected future point measure of $`S`$ weighted by $`w`$ onto $`(\lambda_p,\lambda_r)`$. Take its positive atoms as the candidate list. Each candidate $`i`$ has a pair $`(x_i,y_i)`$, mass $`m_i\in(0,1]`$ and a scale $`h_i>0`$, the lower median of the weighted conditional time law on the pair. These data are known in $`\mathcal G_0`$.

There is at most one future opportunity with this pair. Denote its time by $`T_i`$, using $`\infty`$ if there is none. In particular every actual future point of $`S`$ is an entry with the correct time. For any measurable finite-alphabet test $`g`$ of the extended positive half-line we consider the answers

```math
Y_i=g(T_i/h_i).
```

The list and its time marks are justified in [Candidates](candidates.md).

## 3. Zero conditional entropy per unit volume

Fix $`\alpha>0`$, $`L>0`$ and a bounded ball $`B\subset\mathbb Q_r`$ of positive radius. Use the candidates

```math
\mathcal A_n=\{i:m_i\ge\alpha,\ h_i\le L,\ y_i\in B,\
x_i\in p^{-n}\mathbb Z_p\}.
```

Their expected number is finite and is $`p^n`$ times the expected number at $`n=0`$. Use any earlier-measurable ordering of this finite list.

**Theorem 1.** With conditional Shannon entropy and natural logarithms,

```math
\lim_{n\to\infty}\frac1{p^n}
H((Y_i)_{i\in\mathcal A_n}\mid\mathcal G_0)=0. \tag{1}
```

Consequently for every $`\epsilon>0`$ and all sufficiently large $`n`$, a menu of at most $`\lceil\exp(\epsilon p^n)\rceil`$ answer vectors measurable in the earlier observation includes the true vector with probability greater than $`1-\epsilon`$.

This includes tests with prescribed finite bins in the time coordinate relative to each candidate's earlier median. The same zero bound holds with any fixed finite time partition applied directly to $`T_i`$. It does not say that any particular candidate has its precise time known earlier, or give a list bound independent of $`n`$.

[Recovery](recovery.md) proves that the time at one entry can be reconstructed from observations of actual points outside a ball containing its second coordinate, together with the earlier observation. [Entropy](entropy.md) proves (1) by showing that entropy rates add across different such balls even for observations containing the full outcome marks at a fixed finite precision. It also gives the menu and fixed-bin assertions.

## 4. Application to the finite lists

[The joint forecasts](arithmetic.md) apply to almost covers with tight speeds and few pairs of small reduced height. For a grid of $`p^n`$ translates we give lists of bounded length, independent of $`n`$ and of the desired resolutions. The time forecasts attach a bin to each listed entry. A single joint assignment of timing bins from a menu of subexponential size succeeds on most translates with high probability, in the precise sense of Theorem 2. No hypothesis on a common normalization at any prime is needed. The proof uses a [restriction lemma](restriction.md) and applies to common-start samples.

See [the finite checks](checks.md). These results do not decide the existence of the almost covers.
