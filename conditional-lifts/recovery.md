# Recovering slopes across column classes

[Main results and proof index](README.md)

Work at one step of [the normalized argument](classes.md#1-records-and-the-next-graph), with

```math
u=1+t\ge v\ge1-t,\quad B=2+e,\quad
2.698\le\nu=\mu-2e<2.7042.
```

An orientation has row and column exponents $`a,b`$ and target $`L=2E-a-\mu\le4-a-\nu`$. Whenever $`L<0`$ use direct comparison. Otherwise in each schedule below stop at the first cumulative prime exponent reaching $`L`$, truncating it there. Increase each retained cumulative exponent by $`j\epsilon`$ at step $`j`$, with sufficiently small fixed $`\epsilon>0`$. When $`L=0`$ use the first step with its positive margin. Prime exponents are the successive increments.

Use [the projection tests](local.md#1-ordinary-tests) and [the recovery conventions](local.md#3-fixed-blocks-and-recovery). Put

```math
\begin{aligned}
  d_k&=F(k,1.022/3,A_k) \qquad (7\le k\le9),\\
  f&=F(7,1/3,A_7),\qquad f_-=F(7,0.944/3,A_7),\\
  g&=F(8,1/3,0.631),\qquad \sigma=0.00649.
\end{aligned}
```

The [exact comparisons](check_margins.py) give

```math
\nu<d_9<d_8<d_7<3,\qquad
\nu+\sigma<g<f<f_-<3.
```

Write $`S_0`$ for storage before margins. Each displayed lower bound for $`b-S_0`$ continues to hold if the schedule stops early, since the storage up to $`L`$ uses the indicated final budget throughout plus the successive surcharges only up to the respective endpoints or $`L`$, whichever is smaller.

## 1. The initial reduction

Start with $`a=u,\ b=v`$. At $`P=1`$ the ordinary nine-slot test with two omissions gives support at most seven. Its threshold for $`c=1/2`$ is $`50824132901545/19058389960618<2.698`$.

For $`t\ge0.022`$ take five, four, three and two residues at respective nominal cumulative exponents

```math
d_9-\nu,\qquad d_8-\nu,\qquad d_7-\nu,\qquad L.
```

The ordinary tests with three omissions apply after the corresponding primes since $`a\ge1.022`$. Their supports have sizes at most six, five and four, in that order. We have

```math
b-S_0\ge 5\nu-5-d_9-d_8-d_7+t>0.0014.
```

This gives a full-graph reduction with drop at least $`0.001`$.

Henceforth $`t<0.022`$. Consider also a graph on the same rows and a class of columns of exponent $`v-h`$ with $`0\le h\le0.0325`$, with dense edges in those sizes. This includes the full graph with $`h=0`$.

### Five positions in either orientation

If there is [concentration on five rows](ranks.md) in either orientation, this graph has a dense lift. Use the witnessing orientation. The equations can be taken with polynomially bounded integer coefficients by the nullspace argument in [the proof for six positions](../dense-endpoint/triples.md#2-no-concentration-on-six-slots). Reduce to active lists, and keep a full count with fixed support pattern. Repeat on five parts by the same power-mean proof. In detail at each common column replace each position in turn by any required fixed number of positions, marking an assignment if every choice of one per part is marked. Raise the number of valid choices of that slot to the required power, keeping the others fixed, and sum. Each replacement preserves a full count by the power mean. Thus with at most three residues we can recover arbitrarily many positions projectively by single replacements on the participating parts.

For $`a=u,\ b=v-h`$, a single prime suffices since $`3L\le3(3-\nu)\le0.906`$ and $`b\ge0.9455`$. In the other orientation $`a=v-h\ge0.944,\ b=u`$, use three and two residues up to $`f_- -\nu,\ L`$. The second step uses the ordinary seven-slot test at cutoff just below $`0.944/3`$. Then

```math
b-S_0\ge3\nu-5-t-2h-f_->0.0238.
```

Both schedules give a drop at least $`0.022`$ after margins. By [the one-step bound](classes.md#1-records-and-the-next-graph) this proves the asserted class lift. When $`h=0`$ it already proves the full theorem.

## 2. Obtaining equations on six rows

In the full graph we may now assume there is no concentration on five rows or five columns. We use $`a=u,\ b=v`$ throughout this section. We seek on a full count a sufficiently long block on which **every** six positions carry an active irreducible equation. Its list may depend on the original labels and the projective class after a first step of exponent $`\sigma+\epsilon`$, when that step is used. The degree and coefficient height exponents will be bounded independently of the desired block length.

### If six rows already give concentration

Use no first prime, writing $`P=1`$. Repeat on six parts as in Section 1, using active equations on each transversal. Shorter supports are excluded on a full count by five-row nonconcentration. Indeed for each fixed degree bound we have a fixed power saving on the number of exceptional five-tuples and, on all other five-tuples, on the number of columns satisfying any one nonzero homogeneous equation of that degree or less. This is exactly the negation of concentration, by taking a diagonal sequence if necessary. At fixed labels all lists are bounded, so padding any shorter support to five positions and counting extensions trivially suffices.

Keep one part as a long block, with one fixed position from each of the other five as fillers. For any six positions of the long block consider their six equations with the five fillers. The gradients are independent by the nonzero partials at the six new positions. A nonzero combination cancels the five fillers. Thus the [gradient criterion](../branches/normals.md#1-a-criterion-for-a-projected-equation) gives an equation on the new positions. Active reduction and factorization supply the desired six-position equations, since again shorter supports cost a power saving. This construction uses at most eleven labels in its lists.

### If there is no concentration on six rows

The initial nine-slot test from Section 1 gives lists independent of any earlier class and an active support of size at most seven on every sufficiently long fixed subset. We can discard shorter supports by six-row nonconcentration as above. Use the spaced subblock construction to obtain an arbitrarily long fixed block with irreducible equations on every seven. Use a first prime $`P`$ at nominal exponent $`\sigma`$ with five recorded residues. If $`L\le\sigma`$ this alone suffices since $`5\sigma<0.033`$.

Otherwise $`\nu+[P]>2.70448>F(10,0.249999,0.8375)`$. Apply [the test with prior seven-position equations](local.md#2-tests-with-prior-equations) on the block. Its failure alternative would give on a full count eight positions with multiaffine equations on all sevens among them. These equations were available **before** using $`P`$. Hence there would be $`N^{8u-o(1)}`$ ordered eight-tuples with these equations fixed on $`N^{v-o(1)}`$ common columns. Indeed fix the positions by pigeonholing and retain full exponents in the count of original label tuples and the number of common columns per tuple. At each such tuple the seven-equation choices are bounded independently of the columns. Fix the equations there, and then use the trivial extension bound to forget the other labels, taking one witness per ordered eight-tuple. This contradicts [the rational family argument](ranks.md#4-application-to-a-family-of-multiaffine-equations) with $`k=6`$, since there is no concentration on six rows or five columns and $`\mu>4E/3`$.

Thus on a full count we obtain an active support of size at most six with the same support pattern on every fixed-size subset of a long block. If the support size is five or less, slide on this block at the next prime with at most three residues. Use the ordinary seven-slot test after cumulative exponent $`f-\nu`$ and finish with two residues up to $`L`$. The cost is bounded by the schedule of Section 3, since a step of three residues can be split at $`g-\nu`$ by repeating its original list. If the support size is six, use a sufficiently spaced subblock and factorization to obtain the desired six-position equations.

## 3. Using the six-position equations

In either case of Section 2 use the following schedule, with the first row only when that prime was used.

| Step | Residues | Nominal cumulative exponent |
| --- | ---: | --- |
| Seven-position equations | 5 | $`\sigma`$ |
| Six-position equations | 4 | $`g-\nu`$ |
| Shorter projection | 3 | $`f-\nu`$ |
| Ordinary seven-slot test | 2 | $`L`$ |

The margin is

```math
v-S_0\ge4\nu-5-f-g+t-\sigma>0.0042.
```

Thus success gives a full-graph drop of at least $`0.001`$ as required.

At the four-residue step recover the entire long block of Section 2, using its six-position equations. If needed apply [the test with prior six-position equations](local.md#2-tests-with-prior-equations) on eights at the resulting cumulative exponent, now above $`g-\nu`$. The success alternative gives an active equation on at most five positions at the three-residue step. Recover a sufficiently long subblock there by sliding. If needed, apply the ordinary test on seven slots after the next prime to finish at the two-residue step. The preceding classes used for each test are recovered on the required positions. At the four-residue step, even if the six-position equations use the class on a larger block, that block was recovered at the five-residue step whenever $`P\ne1`$.

This leaves a full count giving the failure alternative in the test on eights, with multiaffine equations on every six among seven selected positions. Their lists may need $`P`$ but no later prime. We now handle this last case by fixing column classes.

### Fixing the classes

Keep a full count, fixing all selected positions and the seven final positions by pigeonholing. If $`P\ne1`$, take six other positions in the original block with active seven-position equations on every seven. We reserved enough positions for this when choosing the lengths. Fix the labels at these six reference positions by averaging, retaining at least $`N^{(m-6)u+v-o(1)}`$ incidences for $`m`$ original positions. Partition the common columns by the projective class on these six modulo $`P`$. There are at most $`P^5`$ classes. Given this class and all the original labels, the projective class of the whole original seven-equation block has boundedly many possibilities. Indeed normalize by one reference position and use the other five reference slopes with each extra position in turn. The original lists were independent of $`P`$, and their active derivatives were required to be units there. This gives a bounded root list for each further position. In particular the six-position equations within the final seven have boundedly many choices at fixed labels and fixed class, since the six-position lists need no classes elsewhere.

When $`P=1`$ take just the single class of all columns, without fixing any reference labels. Write $`m'`$ for the remaining number of labels in either case. There are at most $`N^{0.0325}`$ classes since $`5(\sigma+\epsilon)<0.0325`$. Keep a dyadic band of class sizes retaining $`N^{m'u+v-o(1)}`$ incidences. On a subsequence write their sizes as $`N^{v-h+o(1)}`$. Disjointness and the incidence count give $`0\le h\le0.0325`$ and $`N^{h+o(1)}`$ classes. We can keep $`N^{h+o(1)}`$ classes with $`N^{m'u+v-h-o(1)}`$ incidences each, by the trivial upper bound on the count for one class.

The original graph restricted to each retained class is dense in those sizes. By bounded pigeonholing and trivial extension as in Section 2, each class has $`N^{7u-o(1)}`$ ordered seven-tuples, each carrying fixed multiaffine equations on all six-subsets on $`N^{v-h-o(1)}`$ common columns.

Take any sequence of these classes. If five-position concentration occurs in either orientation, the argument of Section 1 supplies a dense lift on a subsequence. Otherwise [the rational family argument](ranks.md#4-application-to-a-family-of-multiaffine-equations) for $`k=5`$ gives a contradiction. Consequently each retained class admits a dense lift with uniform losses. Indeed any sequence with a fixed power loss in the best such lift would contradict the same argument on that sequence, with the uniform height bounds of [the first reduction](classes.md#1-records-and-the-next-graph). The [combination of the classes](classes.md#2-combining-lifts) gives a dense lift on the full graph.

This completes every step of the bounded descent and proves the modular theorem.
