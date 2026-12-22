# Wave 59G · Legacy inputs

Gemini Helium (xhigh) reviewed the theta sieve and both raw-center specializations with no fatal gap. All three cards move from DRAFT_MAIN_REPO to AUDITED. The following supplies the identities used in archive/legacy/theta-sieve/README.md §2.

## 1. Finite transform and Poisson summation

Let J be quarter rotation, W=1/|det T|, G(r)=exp(−πr²), and f a primitive projective test modulo q>1 extended by zero on nonprimitive pairs.
For q=pᵃ group the Fourier sum at y by unit multiples of each projective representative x.
Subtracting multiples of p from all residues gives Ramanujan weight q[ q divides x·y ] − (q/p)[ q/p divides x·y ].
The second term cancels by the fiber condition, as does the first if p divides both entries of y.
Otherwise the first selects the unique perpendicular direction, giving q f(J⁻¹y).
CRT applies this calculation separately at each prime power since local frequency unit factors preserve directions.
In particular for coprime d,d′ with q=dd′>1 the product of f_d and the conjugate of f_d′ is primitive by fiber cancellation.
Two-dimensional Poisson summation on each coset modulo q gives the full Gaussian sum against f as W/q² times the sum of G(|T⁻ᵀy|/q) times the finite transform.
The two-by-two adjugate formula gives |T⁻ᵀy|=W|T(J⁻¹y)|, so reindexing gives W/q times the original sum with T replaced by WT/q.
The zero terms vanish. Replacing T by uT scales the prefactor by u⁻² and the dual argument by u⁻¹. Applying −u∂ᵤ−1 at one reverses the sign for ψ, proving (3) by Gaussian decay.

## 2. Primitive radial bound

Let λ₁ ≤ λ₂ be successive minima of the image lattice in the Euclidean disk. Below λ₂ all points lie on one line with at most two primitive points.
For radius R ≥ λ₂, lines parallel to a shortest vector have spacing 1/(Wλ₁) by extending its primitive preimage to a basis. This spacing is at most λ₂ by an independent vector.
There are O(RWλ₁) lines meeting the disk and O(R/λ₁) points per line, hence O(WR²) points.
Bound L on the unit disk and sum on dyadic annuli outside it using L(r) ≪ r⁻⁴ from §2. This gives ∑ over primitive y of L(|Ty|) ≪ W+1 uniformly in shape.

## 3. Raw counts

In archive/legacy/raw-center-tail/tail.md use Lebesgue measure modulo one and delete every hit at one most populated center, counting repeated hits elsewhere. For THM_LIFT_TAIL, w is radius, full width 2w, so μ=2|V|w ≤ 2Nw. For nonempty V, polynomial upper bounds on w, 1/w and K absorb the logarithm and K to an arbitrarily small positive power in Theorem 1. The fixed power separation eventually implies K ≥ max(2,1024μ). This yields the stated subpower loss without a label height bound. An empty list is trivial.

For THM_RAW_PROJECTION_INPUT use Theorem 2, second case, one role, common radius r>0, K=T and P=P₀. Labels, T and P₀ are bounded above by fixed powers of N. The lower bound P₀ ≥ Nᶜ implies P₀ ≥ 8 eventually. The scale condition gives P₀μ ≤ T/128. Take E measurable and read ≳ as ≥ N^(−o(1)) times the displayed quantity. The exponent e=0 drops the integer translation modulo one. Use the optional deletion conclusion at radius 2P₀r, recomputing a most populated center there.
