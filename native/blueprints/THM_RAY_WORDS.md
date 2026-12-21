# [THM_RAY_WORDS](../claims.jsonl)

AI-assisted proof for independent review.

Step 1 [uses exact-tables/colors §§3–5]. Let $`L_i`$ be any fixed finite family of pairwise nonparallel primitive integer forms on $`\mathbb Z^d`$. Place any finite colors at their unary values, separately for each form. Pass to limits of the joint word frequencies conditional on the real and profinite base, as in THM_ALL_RAYS. Write $`\nu`$ for the resulting finite joint law and $`\nu_i`$ for its marginals. At almost every base the following holds for every $`\epsilon>0`$ and all sufficiently large primes $`p`$.

There is a **mixture** of deterministic words $`b_i:\mathbb F_p\to\mathcal A_i`$ in which each individual word frequency vector differs from $`\nu_i`$ in total variation by at most $`\epsilon`$. Under this mixture, sampling uniform $`v\in\mathbb F_p^d`$ produces a joint law of $`(b_i(L_i(v)))_i`$ within $`\epsilon`$ of $`\nu`$ in total variation.

Step 2 [uses 1 setup]. Work on bounded rectangles off the form zero sets, reversing signs as needed and encoding the finite family of colorings in one alphabet. In [Exact Tables, colors §§3–5](../../archive/legacy/exact-tables/colors.md#3-a-common-space), fix the real and profinite inputs. For almost every such base the conditional joint law of a word is the integral of its product of one-coordinate probabilities on the displayed inverse limit of joined groups $`H_n`$, by uniqueness of the weak density. This applies on primitive base data by restriction. Work simultaneously over all colors, using the product of the marginal group as in that reference. At a sufficiently high finite level approximate the probability vectors in marginal $`L^1`$ by continuous simplex-valued functions $`F_i`$ on $`G/\Gamma`$. This is possible by density of continuous cylinder functions and projection onto the simplex. By telescoping and the Haar projections, all individual and joint probabilities change by arbitrarily little.

Step 3 [uses 2]. The Lie algebra of $`H=H_n`$ contains the coefficient vectors of $`(L_i(X)^b E)_i`$ for every free generator $`E`$ of weight $`b`$. For a generic integer vector $`v`$ with $`L_i(v)\ne0`$, the stacked vector

```math
w_i=L_i(v)^{b-1} E
```

satisfies $`(L_i(e_j)w_i)_i\in\operatorname{Lie}H`$ for every coordinate $`j`$, by differentiating in $`X_j`$ at $`v`$ and dividing by $`b`$. Thus the rational subspace $`W`$ defined by these $`d`$ conditions projects onto every marginal horizontal space, since the generators there span it. This is the only Lie-algebra hypothesis of LEM_NIL_PENCILS Steps 8–11, besides rationality and onto group projections, supplied by [Exact Tables, fibers §1](../../archive/legacy/exact-tables/fibers.md#1-the-joint-group).

Step 4 [uses 3, LEM_NIL_PENCILS Steps 8–11]. Choose $`w\in W`$ simultaneously for all entries of all $`F_i`$. For each lift $`h\in H`$ take the probability vectors

```math
u_{i,t}=F_i(h_i\exp(tw_i/p)\Gamma),\qquad t\in\mathbb F_p.
```

For all large $`p`$ their individual frequency averages have arbitrarily small squared deviation from the approximating means under the two-sided invariant mean on $`H`$. For each fixed $`v\in\mathbb F_p^d`$, the product of entries evaluated at $`t_i=L_i(v)`$ has the same mean as the corresponding joined integral from Step 2. This uses the exact right lattice wrap and the simultaneous displacement in $`H`$ from Step 3.

Step 5 [uses 4]. Independently color every slot $`(i,t)`$ according to $`u_{i,t}`$. This preserves the expected joint word probabilities, because each test samples each row only once. It adds at most $`1/p`$ to each individual frequency variance. Taking the invariant mean of the probabilities of each deterministic family gives an ordinary probability distribution on a finite set. Restrict to the families within the desired individual tolerance and renormalize. By the square bound the discarded mass can be made arbitrarily small, proving Step 1.

Step 6 [uses 5, LEM_PRIME_PENCILS]. For $`d=2`$ and a forbidden joint pattern of positive individual miss probabilities, (2) of LEM_PRIME_PENCILS immediately yields THM_ALL_RAYS (1) by taking $`\epsilon`$ below its uniform joint lower bound. This gives a second bridge independent of the ergodic decomposition of the local shift processes.

Step 7 [checks]. The oracle word_derivatives checks 11,250 differentiated coefficients (6,470 nonzero) and an exact four-form mixture on 73,728 samples with all 16 binary words.
