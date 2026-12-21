# Generic finite projective spaces

[Main theorem](README.md) · [Adding intersections](stars.md) · [Sampling](sampling.md)

Start with any sequence of event families as in [the extension lemma](stars.md), indexed with parameter $`n\to\infty`$. Make successive extensions using $`\delta=1/j`$ at step $`j`$, calling the families $`W_0,W_1,\ldots`$. At each fixed step the size is $`O_j(n)`$ and the rank laws hold uniformly up to every fixed tuple size. Old ranks are unchanged. Choices at finitely many early indices for each step are immaterial.

## 1. The limiting measure and ranks

Take an ultralimit along a free ultrafilter on the sequence, keeping the counts divided by $`n`$. Write $`W_j`$ also for the limiting set at each step and put $`W=\bigcup_j W_j`$. We use measures on $`W^k`$ for each finite $`k`$, writing $`\lambda`$ also for these measures with the number of coordinates understood. On bounded stages the measure on tuples is given by counting divided by $`n^k`$. We recall the construction to specify precisely the properties of this limit used below.

* A point in a bounded stage is a sequence of points, with sequences equal when they agree on an index set in the ultrafilter. An internal set of tuples is specified likewise by one subset at each index. On a fixed bounded stage such sets form an algebra, with measure given by the ultralimit of normalized sizes. Countable additivity when the union is internal follows since a decreasing sequence of nonempty internal sets has nonempty intersection. Indeed at each index take a point in the longest initial intersection possible, with length capped by the sequence index. Each fixed initial intersection is available on a set in the ultrafilter. Thus the measures extend to the generated sigma fields, which we complete. They agree on passing between stages and give sigma-finite measures on $`W^k`$. They are atomless since each bounded stage can be partitioned internally into finitely many sets of arbitrarily small fixed upper measure.
* Fubini holds for any splitting of coordinates. On internal sets the section measures are measurable since they are ultralimits of bounded real functions, approximable uniformly by rounding to finite meshes. The integral identity follows from the same rounding and finite counting. Extend by monotone classes, completion and exhaustion. In particular disjoint coordinate blocks give independent samples on probability restrictions. The sigma field on tuples can be larger than the ordinary product sigma field.
* We can count over uniformly bounded fibers of internal relations and exchange the order of such counts when both directions have bounded fibers. For example on equal numbers of coordinates, the identity

```math
\int\sum_{y:(x,y)\in B} h(x,y)\,d\lambda(x)
  =\int\sum_{x:(x,y)\in B} h(x,y)\,d\lambda(y)
```

holds for an internal relation $`B`$ of bounded degrees. Use the measure on the relation obtained by counting over the first coordinate, with the induced sigma field before completion. The equality follows by finite counting for internal subsets of the relation, then measure extension and completion in this counting measure. We thus avoid restricting a function defined only almost everywhere in the ambient product to a null relation. Finite choices can be enumerated by internal orders, kept consistent on enlarging stages. The same facts hold for countable unions by taking disjoint differences and using nonnegative tests first.

The ranks now give an exact simple matroid on finite subsets of $`W`$, with each rank-$`k`$ closure containing at most $`[k]_q`$ points. Relations of given rank on fixed tuples are internal on each bounded stage. Closures of finite tuples are measurable finite lists, obtained first within fixed stages and then by countable union. In particular on ordered collinear triples of distinct points the measure counting third points over the first pair is invariant under all permutations. Write $`xy`$ for the line through distinct points $`x,y`$. By this invariance we may integrate a function on the triples by summing over the remaining points of $`xy`$ and integrating over $`(x,y)`$, with any choice of the pair.

Call statements about generic tuples those valid almost everywhere in the indicated measure on tuples. Generic $`k`$-tuples are independent by the closure bound. We use the following change of generators. In the closure of a generic $`k`$-tuple, **every** independent ordered $`s`$-tuple, $`s\le k`$, avoids any preassigned null set in $`W^s`$. To see this, exhaust by bounded stages. Extend the independent $`s`$-tuple to a basis using entries of the original tuple. For each such new ordered basis there are at most $`[k]_q^k`$ original tuples because they lie in its closure. Apply the bounded-fiber count and the nullity for the first $`s`$ entries of the new basis by Fubini.

## 2. Plane incidences

**Claim.** In the closure of a generic triple in $`W`$, every two lines meet.

Indeed, fix a stage $`W_j`$ and take the triples and the pairs specifying both lines in this stage. For $`m>j`$ count the triples for which the lines still miss after extension to stage $`m`$. For each first line, the bound (3) of [the extension lemma](stars.md) leaves $`O_q(1+n/m)`$ choices of the second line. Here a line given by a pair of old points extends to a unique line, and distinct old lines stay distinct. There are $`O_j(n^2)`$ first lines. The pairs of lines considered span rank three, so there are only $`O_q(1)`$ triples inside their common plane. Thus after taking the ultralimit, the measure of triples with this failure is $`O_{q,j}(1/m)`$. Send $`m`$ to infinity and then exhaust the stages. This proves the claim, including lines whose defining points entered at later stages than the original triple.

Call a pair *rich* if its line contains at least three points in $`W`$. For generic triples,

```math
x,y\text{ rich and }y,z\text{ rich}
  \quad\Longrightarrow\quad x,z\text{ rich}.
```

Indeed take $`u\in xy\setminus\{x,y\}`$ and $`v\in yz\setminus\{y,z\}`$. Then $`uv`$ meets $`xz`$ by the claim, and independence of $`x,y,z`$ implies the intersection is neither $`x`$ nor $`z`$.

Consequently there are countably many pairwise disjoint measurable sets $`X`$ of positive measure such that almost every rich pair lies in one $`X^2`$, and almost every pair in each $`X^2`$ is rich. Here and below countably many allows a finite or empty family. To verify this, use an equivalent probability measure on $`W`$ with a positive density. For almost every point $`x`$, its set $`B_x`$ of rich neighbors has almost every internal pair rich and almost no rich pair crossing from it to its complement, by Fubini. Two such sets either agree up to null sets or have null intersection, since otherwise an internal rich pair in one could cross the other with positive probability.
The positive sets up to this equivalence are countable. Take disjoint representatives after removing null overlaps. Almost every pair from the remaining complement fails to be rich, since almost every section restricted there has measure zero. This proves the assertion. Call the sets $`X`$ the components. In particular, for generic pairs in a component the **entire** line lies in that component, by the change of generators applied to the assertion excluding rich pairs across its boundary.

## 3. Projective spaces from finitely many points

Fix a component $`X`$. For any $`k\ge4`$, take a generic tuple $`x_1,\ldots,x_k`$ in $`X`$. Generate a set $`B`$ by adjoining all points on all lines through pairs already present, repeating until no change. It lies in the closure of the tuple, so the procedure terminates after boundedly many steps. By §1, the generic pair and triple assertions used above hold simultaneously for every independent pair and triple in that closure. Thus all points of $`B`$ belong to $`X`$ and each line has at least three points. All the line lists and these finite constructions are measurable, also for almost every fixing of a portion of the tuple.

Moreover the Veblen axiom holds on $`B`$. Indeed when two lines through four distinct points meet, the four points have rank at most three. If that rank is three, the opposite lines meet by the claim, and their intersection belongs to $`B`$ by generation. The rank-two case is immediate. The sets generated by the successive initial segments of our tuple form a strictly increasing chain of subspaces, starting with the empty set. Indeed each new point lies outside the matroid closure of its predecessors. Thus the dimension is at least $`k-1\ge3`$. By the [finite projective space theorem of Veblen and Young, in the form of Giraud and Thas, §VII.F, Theorem VII.3](https://backoffice.biblio.ugent.be/download/1019951/1028959#page=78), it is a projective space over a finite field. Its dimension is exactly $`k-1`$ since the tuple generates it by lines.

All lines in $`B`$ have the same size. Applying this to the first and last pair of a generic four-tuple shows that the field order $`r`$ is constant almost everywhere on the component, since the two pair samples are independent under any equivalent probability on $`X`$. It is a prime power with $`2\le r\le q`$ by (2) of [the extension lemma](stars.md). Any independent projective $`s`$-tuple inside $`B`$ is also matroid independent, since it extends to a projective basis of $`k`$ points generating all of $`B`$, whose matroid rank is $`k`$. Thus changes of generators as in §1 are allowed for these projective subtuples as well.

This proves the generic projective space properties used in [Sampling](sampling.md). We use only the set generated by lines. Extra elements in the full matroid closure of the original tuple need no classification.
