# Ratios predicted from one point

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

Fix a point of a stationary process on the adèles. From its mark, predict the ratios in selected coordinates of a triple through that point. We show that all successful predictions come from atoms of the mark prediction law. Moreover every point of such a triple has a recurring displacement in those coordinates. This works for infinitely many places simultaneously, including the set of all finite places.

## 1. Model and conclusion

Use the [stationary model](../finite-poles/README.md#1-statement) on

```math
G=\mathbb R\times F,\qquad F=\mathbb A_f,\qquad K=\widehat{\mathbb Z},
```

with $`[0,1]\times K`$ of volume one. The point process $`X`$ has marks $`b_x`$ in a standard Borel space, intensity $`dg\,\alpha(db)`$ for a measure $`\alpha`$ of finite positive mass $`c`$, and ordered factorial pair intensity the product of this intensity with itself. The law is invariant under translations and positive rational dilations, keeping the marks unchanged.

Choose a nonempty set $`S`$ of places of $`\mathbb Q`$. Write $`G=U\times H`$ for the split into $`S`$ and its complement, using restricted products at the finite places. Denote the projections by $`x_U,x_H`$. Each local coordinate almost surely distinguishes **all** the points by the pair law and countable exhaustion.

An $`S`$-displacement recurs if it is an atom of the measure of differences $`y_U-x_U`$ of distinct points, per unit $`U`$ volume of first points in the component for translations by $`U`$, for some bounded window on the two $`H`$ positions. Use any increasing compact exhaustion containing every compact subset. A point is recurrent for $`S`$ if it occurs in such a pair. For $`S`$ the real place or all finite places these are [the two recurrence lists](../independent-inputs/README.md#3-application-to-two-recurrence-tests).

**Theorem 1.** Prescribe any Borel function $`a`$ of one mark, taking values in the unrestricted product of the fields at the places in $`S`$. Almost surely, simultaneously for all triples of distinct points satisfying

```math
\frac{z_U-x_U}{y_U-x_U}=a(b_x) \tag{1}
```

coordinate by coordinate, we have the following conclusions.

1. The predicted value is an atom of $`a_*\alpha`$ on the **whole product**.
2. All three points are recurrent for $`S`$.

In particular the statement works for a countable list of predictions. We may choose any one of the three points for the input mark, since interchanging the points makes an invertible fractional linear change of (1) on ratios avoiding $`0,1`$ at every place.

For the real place this extends the [fixed real ratio theorem](../prime-ratios/README.md#1-the-results) to predictions from an arbitrary mark on a single point. The class conclusions there still apply after the reduction to atoms. For all finite places the projection to each field separately would not suffice to give item 1. A diffuse measure on a countable product can have finite support in every individual projection.

## 2. Conditional predictions

Allow a standard Borel extension carrying the same symmetries, and an arbitrary measurable equivariant decoration of each point, such as a countable family of selection bits. The mark of a point may now include this decoration. Denote the joint invariant field for translations and positive rational dilations by $`\mathcal I`$. The [conditional first and pair laws](../pair-criteria/observations.md#1-mark-rates-and-invariant-data) give the same assumptions in almost every such component, using the mark rate there. Indeed countably many selection bits suffice to encode any standard Borel decoration.

In particular one may observe the entire dilation-invariant field of the process rooted at one point. Use the Palm probability at that point, with all coordinates translated by the negative of its position. Positive rational dilations preserve this probability by the Campbell formula and preservation of volume. The invariant field is countably generated up to null sets by separability of $`L^2`$. At each point attach bits for a countable generating family in its rooted configuration. Translation equivariance is immediate, and the Campbell formula and countability give dilation equivariance simultaneously at the points. One can include auxiliary data with a measurable group action on a standard Borel space. This use of the invariant field concerns a single root. The invariant field after rooting at **two** points already includes the ratios.

**Corollary 2.** With any such decoration, consider the measure counting ordered pairs and taking expectation. Condition on $`\mathcal I`$, both positions, and the decorated mark of the first point. If almost surely there are no recurrent points for $`S`$, the conditional probability of **any given** $`S`$-ratio at a third point **of the line through the pair** is zero. In other words, the conditional law of any measurable choice from these ratios, restricted to success of the choice, has no atoms. For arbitrary triples the same conclusion holds when conditioning only on $`\mathcal I`$ and the one decorated mark, for any probability sampling a triple on the extension and absolutely continuous on the sample space. It applies to $`S`$ equal to the real place or all finite places in the [replacement laws without recurrence](../joint-removal/README.md#2-results).

On disintegrating by $`\mathcal I`$ the recurrence test is unchanged. The ergodic components for $`U`$ project to ergodic components of the original process, since the joint law decomposes the original law and the projection preserves the action. Equivalently the component difference measures can be read from the original process by averaging over $`U`$. Thus Theorem 1 still applies with the new marks and the conditional mark rate.

For the assertion on lines use [Finite Poles, Corollary 2](../finite-poles/README.md#1-statement) in each such law. The conditional law of the normalized line depends only on the two marks and the sign of the real difference. The unobserved mark still has its ordinary law in the component by product pairs. For each sign, enumerate the normalized points other than zero and one by a measurable rule in the normalized configuration, possible by local finiteness. For each index the distribution of the $`S`$-projection on success thus depends only on the first mark in the component. Its atoms are a countable list of measurable functions of that mark. For example enumerate those of size at least $`1/n`$ by successively refining intervals in a real Borel coding. Theorem 1 excludes each prediction. A countable union gives a single conditional law under which every individual value has probability zero of occurring anywhere on the line.

For arbitrary triples use the same enumeration of atoms directly on the conditional law of the ratio in the specified sampling. Each atom is a prediction from $`\mathcal I`$ and one mark. These are excluded by Theorem 1 on the component laws and absolute continuity.

## 3. Proof guide

* [Rich maps](rich.md) proves a finite statement for simultaneous affine maps over any product of characteristic-zero fields. The number of rich compositions is controlled by projecting to a single place. A small product theorem then gives one large subfamily with a common structure at **every** place.
* [From pairs to grids](grids.md) uses the pair law to rule out concurrency at each fixed place. It converts the parallel alternatives into a single atom in the full product.
* [Fixed ratios](gaps.md) gives a direct displacement argument for any choice of places.

The results concern predictions from a single mark. We have no exclusion of diffuse ratio laws on lines, or of a prediction jointly using arbitrary marks at two points.

## 4. Finite checks

Run [the diagnostics](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

* From 57,252 pairs of ordered inputs and ordered outputs on two-coordinate sets, the script finds 857 maps with at least three successful inputs. Of the 815 projected maps, 42 have several such lifts. It checks the disjointness of successful input pairs across different lifts.
* On two grids, 69 edges have 37 distinct quotients in total, counting separately by grid. There are 109 ordered endpoint pairs of four-step walks. The script checks the multiplication order and recovery of walks from the starting point and quotients on 18,835 walks.
* The script checks 2,016 iterated commutators, with 1,512 nonzero translations, and 4,032 choices of maps for both fixed point coset identities.
* In 10,200 displacement counts it checks the grouped Cauchy inequality and the bound by local multiplicities. The local sum exceeds its diagonal contribution in 3,115 cases. The grouped inequality has equality with positive total in 1,245 cases.

These tests concern finite calculations. The incidence and group results, component arguments and limiting assertions require mathematical review.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
