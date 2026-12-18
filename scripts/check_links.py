"""Check local Markdown destinations and the root preprint and theorem indexes."""

import re
from urllib.parse import unquote, urlsplit

from lint_math import ROOT, discover_markdown_files
from markdown_it import MarkdownIt

# These chapters are indexed in their preprint's README. The preprint
# itself and all other papers must appear in the root table.
CHAPTERS = {
    "order-filter/comparison.md",
    "order-filter/filter.md",
    "order-filter/returns.md",
    "single-kernel/averages.md",
    "single-kernel/colors.md",
    "single-kernel/frames.md",
    "single-kernel/geometry.md",
    "single-kernel/transfer.md",
    "no-kernel/geometry.md",
    "no-kernel/independent.md",
    "no-kernel/proof.md",
    "common-sample/applications.md",
    "common-sample/sample.md",
    "fourth-stage/applications.md",
    "fourth-stage/displacement.md",
    "fourth-stage/modular.md",
    "fourth-stage/recovery.md",
    "ray-colors/colors.md",
    "ray-colors/frames.md",
    "ray-colors/primes.md",
    "ray-colors/shifts.md",
    "dense-boxes/argument.md",
    "dense-boxes/examples.md",
    "dense-boxes/fourier.md",
    "dense-boxes/higher.md",
    "dense-boxes/intermediate.md",
    "dense-boxes/plane.md",
    "dense-boxes/short.md",
    "dense-boxes/transverse.md",
    "dense-boxes/vector-recovery.md",
    "joint-moments/escape.md",
    "joint-moments/prime.md",
    "joint-moments/triples.md",
    "marked-pairs/pairs.md",
    "marked-pairs/shifts.md",
    "essential/digits.md",
    "essential/factors.md",
    "essential/mass.md",
    "essential/steps.md",
    "local-coordinates/denominators.md",
    "local-coordinates/lifting.md",
    "local-coordinates/window.md",
    "rescaled-triples/classes.md",
    "rescaled-triples/congruences.md",
    "rescaled-triples/coordinates.md",
    "rescaled-triples/entropy.md",
    "rescaled-triples/factors.md",
    "rescaled-triples/regrouping.md",
    "mixed-triples/centers.md",
    "mixed-triples/classes.md",
    "mixed-triples/coordinates.md",
    "mixed-triples/entropy.md",
    "mixed-triples/factors.md",
    "mixed-triples/regrouping.md",
    "freeze/counting.md",
    "freeze/paths.md",
    "freeze/preparation.md",
    "freeze/recovery.md",
    "dense-equations/proof.md",
    "incidence-mixing/mixing.md",
    "incidence-mixing/pullback.md",
    "incidence-mixing/rays.md",
    "incidence-mixing/setup.md",
    "nil-marks/coefficients.md",
    "nil-marks/floors.md",
    "nil-marks/prime.md",
    "nil-marks/reduction.md",
    "divisor-paths/proof.md",
    "signed-boxes/denominators.md",
    "signed-boxes/kernel.md",
    "signed-boxes/outsider.md",
    "signed-boxes/rank-two.md",
    "signed-boxes/ratio.md",
    "grid-moments/applications.md",
    "grid-moments/grids.md",
    "grid-moments/mixed.md",
    "nil/heights.md",
    "nil/inputs.md",
    "nil/mixing.md",
    "nil/residues.md",
    "nil/sampling.md",
    "nil/translated.md",
    "long-paths/paths.md",
    "long-paths/reduction.md",
    "return-orders/congruence.md",
    "return-orders/sampling.md",
    "return-orders/spectral.md",
    "return-orders/transfer.md",
    "height-grid/centers.md",
    "height-grid/far.md",
    "height-grid/grid.md",
    "height-grid/large-prime.md",
    "height-grid/pairs.md",
    "height-grid/transfer.md",
    "period-many/finite.md",
    "period-many/growing.md",
    "period-many/individual.md",
    "period-many/losses.md",
    "period-many/many.md",
    "period-many/pair.md",
    "period-many/pruning.md",
    "period-two/core-count.md",
    "period-two/cyclic.md",
    "period-two/lift.md",
    "period-two/macro.md",
    "period-two/masks.md",
    "period-two/overlap.md",
    "period-two/profiles.md",
    "period-two/scalar.md",
    "period-two/spectral.md",
    "period-two/threshold.md",
    "period-two/translated-pair.md",
    "period-two/two.md",
    "period-two/variance.md",
    "return-primes/centers.md",
    "return-primes/grid.md",
    "return-primes/transfer.md",
    "return-rank/lattice.md",
    "return-rank/pairs.md",
    "return-rank/sampling.md",
    "period-basis/relations.md",
    "period-basis/residues.md",
    "period-basis/sampling.md",
    "period-basis/tilting.md",
    "residue-family/products.md",
    "residue-family/projection.md",
    "residue-family/simultaneous.md",
    "residue-family/transfer.md",
    "few-orders/adaptive.md",
    "few-orders/dilations.md",
    "few-orders/harmonic-divisors.md",
    "few-orders/powers.md",
    "few-orders/transfer.md",
    "grid-orders/grid-harmonic.md",
    "grid-orders/slow-harmonic.md",
    "grid-orders/upgrade.md",
    "uniform-turnover/counts.md",
    "uniform-turnover/departures.md",
    "uniform-turnover/gap.md",
    "uniform-turnover/grid.md",
    "uniform-turnover/product.md",
    "uniform-turnover/signed.md",
    "uniform-turnover/simultaneous.md",
    "uniform-turnover/transfer.md",
    "uniform-turnover/weighted.md",
    "gain70/caps.md",
    "gain70/entropy.md",
    "gain70/even.md",
    "gain70/force.md",
    "gain70/high.md",
    "gain70/low.md",
    "gain70/median.md",
    "gain70/moment.md",
    "gain70/ratios.md",
    "gain70/spectrum.md",
    "gain70/tail.md",
    "bounded-height/height-mill/averaging.md",
    "bounded-height/height-mill/columns.md",
    "bounded-height/height-mill/ladder.md",
    "cyclic-selection/finite.md",
    "cyclic-selection/lattice.md",
    "cyclic-selection/levels.md",
    "cyclic-selection/parities.md",
    "abelian-kernels/abelian.md",
    "abelian-kernels/affine-extenders.md",
    "abelian-kernels/klein.md",
    "uniform-count/groups.md",
    "uniform-count/limits.md",
    "uniform-count/projection.md",
    "gain68/caps.md",
    "gain68/entropy.md",
    "gain68/even.md",
    "gain68/force.md",
    "gain68/high.md",
    "gain68/low.md",
    "gain68/median.md",
    "gain68/moment.md",
    "gain68/ratios.md",
    "gain68/spectrum.md",
    "gain68/tail.md",
    "supported/minimal.md",
    "supported/projection.md",
    "supported/facets.md",
    "supported/rectangle.md",
    "light-grid/spans.md",
    "light-grid/groups.md",
    "composite-energy/orders.md",
    "composite-energy/mixed.md",
    "composite-energy/intervals.md",
    "composite-energy/large.md",
    "bounded-height/height-gap/isolation.md",
    "bounded-height/height-gap/sampling.md",
    "bounded-height/height-gap/spread.md",
    "bounded-height/height-gap/propagation.md",
    "high-order/harmonics.md",
    "high-order/high-transfer.md",
    "modular-lifts/determinant.md",
    "modular-lifts/descent.md",
    "modular-lifts/boxes.md",
    "modular-boxes/lifts.md",
    "modular-boxes/orders.md",
    "translated/boolean.md",
    "translated/obstruction.md",
    "translated/short.md",
    "translated/grid.md",
    "translated/combine.md",
    "period-grid/exposure.md",
    "period-grid/far.md",
    "period-grid/frame.md",
    "period-grid/grid.md",
    "period-grid/ideal.md",
    "period-grid/power.md",
    "period-grid/short.md",
    "period-grid/sieve.md",
    "period-grid/sparse.md",
    "period-grid/transfer.md",
    "bounded-height/below-two/averaging.md",
    "bounded-height/below-two/cap.md",
    "bounded-height/below-two/odd.md",
    "bounded-height/below-two/partners.md",
    "bounded-height/below-two/polynomial.md",
    "bounded-height/below-two/residual.md",
    "bounded-height/below-two/rows.md",
    "bounded-height/below-two/split-weights.md",
    "bounded-height/below-two/split.md",
    "bounded-height/below-two/weights.md",
    "bounded-height/below-two/widths.md",
    "branches/branches.md",
    "branches/endpoint.md",
    "branches/extra.md",
    "branches/initial.md",
    "branches/main.md",
    "branches/normals.md",
    "branches/packing.md",
    "branches/prior.md",
    "near-half/divisor.md",
    "near-half/simultaneous.md",
    "near-half/modular.md",
    "tight-divisor/proof.md",
    "tight-divisor/strength.md",
    "tangent-rank/circuits.md",
    "tangent-rank/local.md",
    "tangent-rank/sliding.md",
    "tangent-rank/endpoint.md",
    "turnover/clipping.md",
    "turnover/three-times.md",
    "turnover/endpoint.md",
    "ratio-boxes/pairs.md",
    "ratio-boxes/returns.md",
    "ratio-boxes/distances.md",
    "grid-inverse/energy.md",
    "grid-inverse/returns.md",
    "nine-rows/compatible.md",
    "nine-rows/endpoint.md",
    "nine-rows/nine.md",
    "nine-rows/tangent.md",
    "jet-height/second.md",
    "jet-height/nested.md",
    "jet-height/endpoint.md",
    "height-frontier/frontier.md",
    "height-frontier/divisors.md",
    "height-frontier/endpoint.md",
    "cyclic-colors/labels.md",
    "cyclic-colors/planar.md",
    "cyclic-colors/segments.md",
    "cyclic-colors/four.md",
    "cyclic-colors/induction.md",
    "one-anchor/anchor.md",
    "one-anchor/anchor-sums.md",
    "one-anchor/arrays.md",
    "one-anchor/no-own.md",
    "one-anchor/saturation.md",
    "common-lifts/affine.md",
    "common-lifts/branches.md",
    "common-lifts/compression.md",
    "common-lifts/examples.md",
    "common-lifts/mixed.md",
    "common-lifts/products.md",
    "prime-pairs/mixed.md",
    "prime-pairs/pair-sums.md",
    "prime-pairs/quotient.md",
    "prime-pairs/short-slopes.md",
    "prime-pairs/single.md",
    "prime-pairs/zero.md",
    "mixed-energy/completion.md",
    "mixed-energy/intervals.md",
    "mixed-energy/powers.md",
    "three-colors/five.md",
    "three-colors/prime-power.md",
    "three-colors/quadratic.md",
    "three-colors/saturation.md",
    "three-colors/three.md",
    "prime-windows/bridge.md",
    "prime-windows/prime-windows.md",
    "prime-windows/transport.md",
    "height-cap/classes.md",
    "height-cap/determinant.md",
    "height-cap/main.md",
    "prime-cells/cells.md",
    "prime-cells/determinants.md",
    "prime-cells/iteration.md",
    "prime-cells/prime.md",
    "prime-cells/raw.md",
    "prime-cells/residual.md",
    "prime-cells/small.md",
    "parity-exact/balanced.md",
    "parity-exact/endpoint.md",
    "parity-exact/finite.md",
    "parity-exact/no_line.md",
    "parity-exact/one.md",
    "parity-exact/perturb.md",
    "parity-exact/planar.md",
    "parity-exact/shell.md",
    "parity-exact/three_planes.md",
    "lattice-trace/trace.md",
    "lattice-trace/moments.md",
    "parity-fibers/compact.md",
    "parity-fibers/parallel.md",
    "two-stocks/odd-free.md",
    "two-stocks/odd-tight.md",
    "two-stocks/layers.md",
    "two-stocks/short.md",
    "two-stocks/moments.md",
    "parity-limit/sites.md",
    "parity-limit/selection.md",
    "parity-limit/transfer.md",
    "high-primes/main.md",
    "high-primes/cofactors.md",
    "high-primes/progressions.md",
    "high-primes/tail.md",
    "parity-planes/affine-gap.md",
    "parity-planes/affine.md",
    "parity-planes/conditional-phases.md",
    "parity-planes/cubic.md",
    "parity-planes/four-stocks.md",
    "parity-planes/four.md",
    "parity-planes/mixed-pair.md",
    "parity-planes/phases.md",
    "parity-planes/plane.md",
    "parity-planes/pointed.md",
    "parity-planes/symmetric.md",
    "parity-planes/three.md",
    "parity-planes/tools.md",
    "common-periods/transfer.md",
    "common-periods/returns.md",
    "common-periods/gcd.md",
    "triple-heights/central.md",
    "triple-heights/fast.md",
    "triple-heights/low.md",
    "triple-heights/gcd.md",
    "triple-heights/modular.md",
    "triple-heights/divisors.md",
    "index-colors/observations.md",
    "index-colors/period.md",
    "index-colors/quadratic.md",
    "index-colors/shifts.md",
    "index-colors/divisors.md",
    "index-colors/blockers.md",
    "index-colors/lines.md",
    "index-colors/wide.md",
    "index-colors/obstruction.md",
    "grid-pairs/outer.md",
    "grid-pairs/middle.md",
    "grid-pairs/sieve.md",
    "grid-pairs/entropy.md",
    "fixed-height/scales.md",
    "fixed-height/fibers.md",
    "fixed-height/simultaneous.md",
    "energy-exponent/minor.md",
    "energy-exponent/rational.md",
    "polynomial-marks/polynomial.md",
    "polynomial-marks/plane.md",
    "polynomial-marks/application.md",
    "fixed-cofactor/full-stocks.md",
    "fixed-cofactor/sparse-marks.md",
    "fixed-cofactor/dense-notes.md",
    "fixed-cofactor/scalar-parity.md",
    "sparse-pairs/mixed.md",
    "sparse-pairs/escape.md",
    "sparse-pairs/pairs.md",
    "speed-energy/paths.md",
    "speed-energy/projection.md",
    "speed-energy/minor.md",
    "speed-energy/operators.md",
    "speed-energy/rational.md",
    "speed-energy/hybrid.md",
    "speed-energy/scales.md",
    "rank-three/labels.md",
    "rank-three/lifting.md",
    "rank-three/cancel.md",
    "progressions/bases.md",
    "progressions/incidence.md",
    "progressions/coincidence.md",
    "progressions/external.md",
    "progressions/horizontal.md",
    "progressions/rigidity.md",
    "progressions/plane.md",
    "polynomial-height/concentration.md",
    "polynomial-height/conditioning.md",
    "polynomial-height/denominators.md",
    "polynomial-height/displacement.md",
    "polynomial-height/moments.md",
    "polynomial-height/remainder.md",
    "polynomial-height/transfer.md",
    "torus-lines/normalization.md",
    "torus-lines/contacts.md",
    "torus-lines/walls.md",
    "torus-lines/volume.md",
    "torus-lines/packing.md",
    "short-span/slopes.md",
    "short-span/dilate.md",
    "short-span/paths.md",
    "coprime-odd/phase.md",
    "coprime-odd/spectrum.md",
    "coprime-odd/all-primes/angles.md",
    "coprime-odd/all-primes/seven.md",
    "coprime-odd/all-primes/vacancy.md",
    "coprime-odd/axis/angles.md",
    "coprime-odd/axis/marker.md",
    "coprime-odd/axis/center.md",
    "coprime-odd/axis/orientation.md",
    "coprime-odd/axis/profile.md",
    "coprime-odd/axis/small/geometry.md",
    "coprime-odd/axis/small/nineteen.md",
    "coprime-odd/axis/small/repeated.md",
    "coprime-odd/axis/small/thirteen.md",
    "coprime-odd/axis/hidden/angles.md",
    "coprime-odd/axis/hidden/project.md",
    "coprime-odd/axis/hidden/thirteen.md",
    "coprime-odd/seven/angles.md",
    "poisson-gaps/algorithm.md",
    "poisson-gaps/applications.md",
    "poisson-gaps/lower.md",
    "poisson-gaps/upper.md",
    "poisson-gaps/triple.md",
    "poisson-gaps/finite.md",
    "short-relations/moments.md",
    "short-relations/phases.md",
    *(f"coprime-sparse-seven/{name}.md"
      for name in ("cycles", "lifts", "orbits", "rank", "singletons", "spectrum")),
    "bounded-height/rows.md",
    "bounded-height/reflection/rows.md",
    "bounded-height/reflection/tail.md",
    *(f"bounded-height/five-progressions/{name}.md"
      for name in ("history", "transversal", "unit-history", "pair-history", "residual-01331")),
    "coprime-eleven/bounds.md",
    "coprime-eleven/lattice.md",
    "coprime-finite-primes/finite-prefix.md",
    "coprime-finite-primes/multipliers.md",
    "coprime-finite-primes/primitive-removal.md",
    "coprime-five-plus/initial.md",
    "coprime-five-plus/triangles.md",
    "coprime-four/triangles.md",
    "coprime-middle/compact.md",
    *(f"coprime-42/{name}.md" for name in ("iteration", "layers", "penalty", "weights")),
    *(f"coprime-rough/{name}.md" for name in ("local", "estimates")),
    "coprime-seventeen/bounds.md",
    "coprime-seventeen/lattice.md",
    "coprime-seventeen/split.md",
    *(f"coprime-twentythree/{name}.md" for name in ("bounds", "lattice", "shifts", "split")),
    "pollard/exception.md",
    "pollard/rank.md",
    *(f"weighted-sum-free/{name}.md" for name in ("assignment", "collision", "dense", "one-step")),
    *(f"coprime-three/{name}.md" for name in ("grid", "levels", "mixed", "punctured", "type-I", "type-III")),
}


def check_theorem(target, fragment, name, where):
    match = re.fullmatch(r"L([1-9]\d*)", fragment)
    lines = target.read_text().splitlines()
    line = int(match[1]) if match else 0
    theorem = re.escape(name.split(".")[-1])
    if not 1 <= line <= len(lines) or not re.match(rf"theorem {theorem}\b", lines[line - 1]):
        raise SystemExit(f"{where}: expected theorem {name}")


def page_links(parser, page, anchors):
    blocks = parser.parse(page.read_text(encoding="utf-8"))
    for i, block in enumerate(blocks):
        if block.type != "inline":
            continue
        children = block.children
        if blocks[i - 1].type == "heading_open":
            title = "".join(t.content for t in children if t.type in ("text", "code_inline"))
            base = re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")
            slug = base
            suffix = 0
            while slug in anchors:
                suffix += 1
                slug = f"{base}-{suffix}"
            anchors.add(slug)
        for j, token in enumerate(children):
            if token.type not in ("link_open", "image"):
                continue
            href = token.attrGet("href" if token.type == "link_open" else "src")
            url = urlsplit(href)
            if url.scheme or url.netloc:
                continue
            target = (page.parent / unquote(url.path)).resolve() if url.path else page
            where = f"{page.relative_to(ROOT)}:{block.map[0] + 1}: {href}"
            if not target.is_relative_to(ROOT) or not target.exists():
                raise SystemExit(f"{where}: missing or outside repository")
            if target.is_dir() and (target / "README.md").is_file():
                target /= "README.md"
            label = children[j + 1].content if token.type == "link_open" else None
            in_table = blocks[i - 1].type == "td_open"
            yield where, target, unquote(url.fragment), label, in_table


def preprint_directories():
    return [
        path.parent
        for path in ROOT.glob("*/README.md")
        if not path.parent.name.startswith(".") and path.parent.name != "gain55-preprint"
    ]


def check_links():
    parser = MarkdownIt().enable("table")
    headings = {}
    links = []
    indexed = set()
    chapters = set()
    declarations = set()
    for page in discover_markdown_files([]):
        headings[page] = set()
        for where, target, fragment, label, in_table in page_links(parser, page, headings[page]):
            links.append((where, target, fragment))
            if page == target.parent / "README.md" and target.relative_to(ROOT).as_posix() in CHAPTERS:
                chapters.add(target)
            if page == ROOT / "README.md" and in_table and label:
                if target.name != "README.md" or not fragment:
                    indexed.add(target)
                if target.suffix == ".lean":
                    check_theorem(target, fragment, label, where)
                    declarations.add(label)

    for where, target, fragment in links:
        if (
            fragment
            and (target.suffix == ".md" or target.is_dir())
            and fragment not in headings.get(target, set())
        ):
            raise SystemExit(f"{where}: missing heading")

    required = {ROOT / "gain55-preprint/README.md"}
    for directory in preprint_directories():
        required.update(directory.rglob("*.md"))
    required_chapters = {ROOT / name for name in CHAPTERS}
    if required_chapters - chapters:
        raise SystemExit(f"Missing chapter links in preprint indexes: {sorted(required_chapters - chapters)}")
    missing = sorted(str(p.relative_to(ROOT)) for p in required - required_chapters - indexed)
    if missing:
        raise SystemExit(f"README.md: missing preprints: {missing}")
    verified = re.findall(
        r"^#guard_msgs in\n#print axioms (\S+)$", (ROOT / "Verify.lean").read_text(), re.MULTILINE
    )
    if len(verified) != 4 or len(declarations) != 4 or set(verified) != declarations:
        raise SystemExit("README.md: theorem index must match the four axiom checks in Verify.lean")
    print(
        f"Verified {len(links)} local links in {len(headings)} files "
        f"and {len(required)} preprint entries.",
        flush=True,
    )


if __name__ == "__main__":
    check_links()
