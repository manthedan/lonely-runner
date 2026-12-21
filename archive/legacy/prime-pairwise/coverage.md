# A necessary inequality after any one failure

[Results](README.md) · [The enlarged observation](recurrent.md)

Give each point a closed interval centered at its time, of length $`\ell(x)`$ in $`[a,b]`$ for fixed $`0<a\le b<\infty`$, specified by the extra mark. Suppose the line is covered almost surely. Use [the enlarged observation](recurrent.md#1-setting-and-conclusion). Put

```math
z=\int\ell\,d\alpha_Z.
```

For each fixed time $`t`$, list the candidates of $`Y`$ and write $`p_i`$ for the conditional probability given $`\mathcal B`$ that candidate $`i`$ is present and covers $`t`$. Let $`w=\sum_i p_i`$. The lists are countable and the count has finite second moment at any fixed $`t`$.

**Necessary inequality.** We have

```math
w\ge 1-z,\qquad w-p_i\ge 1-z\quad\text{whenever }p_i<1. \tag{7}
```

Indeed on conditioning further on failure of the indicated candidate the mean of each other hit indicator stays the same by conditional pairwise independence. The expected number of hits by $`Z`$ is still $`z`$. The line has to remain covered. The first inequality follows by using no query.

Equivalently, at a time with no certain hit by $`Y`$, the fractional sum of the other candidates must suffice with the allowance $`z`$ even when *any one* candidate is removed. A candidate with $`p_i=1`$ can itself guarantee coverage there. At every fixed $`t`$ the same inequalities hold in every projected cover on the full extension using the corresponding scaled intervals, since they all use the same factor and pairwise independent observations. By Fubini they hold simultaneously for almost every $`t`$ in all these covers.

For an integer count $`N_Y`$ of actual hits of $`Y`$ at the given test, the conditional variance is

```math
\operatorname{Var}(N_Y\mid\mathcal B)
  =\sum_i p_i(1-p_i).
```

This follows first on finite partial lists and then by convergence in mean square using the second moment bound. Its conditional covariance with the $`Z`$ count vanishes by the single-query assertion.
