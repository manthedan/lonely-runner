# A quadratic threshold with one opposite multiplier

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

On a dense family of short integer relations in three lists, a single multiplicity bound rules out reduced heights above the quadratic scale. No pairwise gcd assumption on the speeds is needed. This extends the [three-multiplier theorem](../cube-charts/README.md#1-the-result).

## 1. Statement

Fix $`C_0>0`$ and $`\mu_0>2`$. Take three lists of at most $`N`$ distinct positive integers each, all bounded by $`N^{C_0}`$. On a family of triples $`x,y,z`$ from their product let there be primitive integral relations

```math
A x+B y+C z=0,\qquad
0<|C|\le h:=\max(|A|,|B|,|C|)\le N^{1+o(1)}.
```

Use one such relation per triple. At each fixed pair $`x,y`$, assume each value of $`|C|`$ occurs at most $`N^{o(1)}`$ times. There is no corresponding hypothesis at either other pair. Write

```math
D=\max(x,y,z)/\gcd(x,y,z).
```

**Theorem 1.** The number of these triples with $`D\ge N^{\mu_0}`$ is at most $`N^{3-\delta}`$ for some $`\delta>0`$ and all sufficiently large $`N`$. One may use sufficiently small fixed positive exponents in place of both $`o(1)`$ losses, with all constants depending only on $`C_0,\mu_0`$.

Equivalently, at every $`x,y`$ count **distinct** positive integers $`|C|`$ coming from such relations with $`D\ge N^{\mu_0}`$, allowing any completion $`z`$. The sum of these counts over $`x,y`$ is at most $`N^{3-\delta}`$, possibly decreasing $`\delta`$. In fact two nonproportional relations on one triple would give a nonzero cross product of height at most $`2N^{2+o(1)}`$, an integral multiple of the primitive speed triple. Thus the relation is unique up to sign. The [example using one list of primes](../cube-charts/sharpness.md) shows sharpness of the quadratic exponent.

**Theorem 2.** For sufficiently small $`\epsilon>0`$ the following weighted conclusion holds. Require $`D\ge N^{\mu_0}`$ and $`N^{1-\epsilon}\le h\le N^{1+\epsilon}`$, with primitive relations and $`C\ne0`$. Give the triples weights $`0\le w\le1/h`$ satisfying only

```math
\sum_{x,y\ \mathrm{fixed},\,n\mid C} w
  \le N^\epsilon/n\qquad(n\ge1). \tag{1}
```

Then $`\sum w\le N^{2-\epsilon}`$. Again $`\epsilon`$ may be chosen in terms of $`C_0,\mu_0`$ only.

## 2. Outline

* [Normalization](normalization.md) removes large pairwise divisors without losing the determinant inequality. The coefficients may now have different exponents.
* [Projective charts](charts.md) gives the exact changes to the [dense argument](../cube-charts/README.md#2-normalization-and-projective-coordinates). We use the same sampling and descent steps.
* [Rigidity with a single multiplier](rigidity.md) is the main new input. A second rational solution would let us fix $`C`$ as a function of $`z`$ on a large subfamily. Counting collisions of $`C(z)z`$ modulo $`x`$ then forces small denominators in the second position. Eliminating the anchor coefficient leaves very few values of the second multiplier for fixed $`x,z`$, which is impossible by a congruence.

The statements concern short relations. They leave open smaller coefficient exponents, single-grid concentration and the Lonely Runner Conjecture.

## 3. Checks

Run the following checks with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_normalization.py
python3 -IB check_rows.py
```

These scripts check finite identities and counting steps used in the proof.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
