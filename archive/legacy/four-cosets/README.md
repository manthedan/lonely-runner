# Four cosets and recovery from two lists of recurrent points

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

We give a stationary example in which almost all of the intensity can come from points that have no recurring displacement in either direction. Observing all the points with recurring real gaps leaves the first intensity of these other points unchanged. The same is true using only recurrences in the finite coordinates. Yet the two lists together determine every point exactly.

## 1. Result

Let $`F=\mathbb A_f`$ be the finite adèles, $`K=\widehat{\mathbb Z}`$ and $`G=\mathbb R\times F`$ with product Haar volume $`dg`$ normalized by $`|[0,1]\times K|=1`$. We use the [two recurrence tests](../independent-inputs/README.md#3-application-to-two-recurrence-tests). A real gap recurs if it is an atom in its real translation component of the displacement measure of distinct points in a finite cell. Use the ordinary cell $`K`$ and the consistent lists on enlarging it to $`(n!)^{-1}K`$. Recurrence of a finite displacement is defined using atoms in the component for translations of $`F`$, with the two times in a bounded interval. Let $`Y_R,Y_F`$ be the lists of actual points in such pairs in the respective directions.

**Theorem 1.** Given any four positive real numbers $`w_A,w_B,w_C,w_D`$, there exists a simple point process $`X`$ on $`G`$, with no extra marks, invariant under translations and simultaneous positive rational dilations. Its intensity is $`c\,dg`$ and its ordered factorial pair intensity is product, where $`c=w_A+w_B+w_C+w_D`$. Write

```math
A=Y_R\setminus Y_F,\quad B=Y_F\setminus Y_R,\quad
C=Y_R\cap Y_F,\quad D=X\setminus(Y_R\cup Y_F).
```

Each list has the given intensity per unit volume. The ordered factorial pair formula is product even with these four designations as marks. We have

```math
\mathbb E[D\mid A,C]=\mathbb E[D\mid B,C]=w_D\,dg,\qquad
D\text{ is measurable given }Y_R,Y_F. \tag{1}
```

In particular the intensity left unrecovered separately can be an arbitrarily large fraction of the total. Neither conditional conclusion requires access to external random parameters.

The [independence argument for an ergodic translation law](../independent-inputs/directions.md#3-independence) thus cannot give the joint conditional intensity conclusion on general translation mixtures. This example also has a nonempty common list $`C`$. Below we use $`C`$ explicitly to translate between the coordinate systems. The model satisfies the all-prime distributional identities in the ordinary cell. Almost sure coverage by any fixed bounded radius fails. The construction leaves the corresponding question for covers open.

## 2. Construction and proof

* [Random changes of coordinates](maps.md) gives two independent random bijections up to null sets. One rearranges dyadic intervals on the real line, the other acts at a single prime. We prove their behavior under changes of origin, inversion and scaling.
* [The four cosets](model.md) uses one lattice and three independent affine translates. The fourth is their signed sum. The real change is used precisely on $`B,D`$ and the finite change on $`A,D`$. This gives the symmetries, the moments and the two separate conditional means.
* [The recurrence tests](lists.md) identify all four lists from the two kinds of recurrence and prove the failure of coverage.
* [Exact reconstruction](recovery.md) recovers hidden real coordinates up to a simultaneous reversal. The unchanged coordinates of $`C`$ determine which shifts to use. Two density arguments then give the observed positions of $`D`$.

## 3. Checks

Use Python 3.10 or later with assertions enabled to run [the finite diagnostics](check.py).

~~~sh
python3 -IB check.py
~~~

The script enumerates all 128 permutations of a binary tree of depth three. It tests inversion and 1,520 real and 128 finite recenterings in cyclic models. It checks 12,096 triple phase masses and 819,200 translated coordinate identities. Simultaneous sign reversal and the approximation in (8) are tested in 153,424 strip decisions with 62,140 retained. The stationary process and limiting reconstruction use the proofs.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
