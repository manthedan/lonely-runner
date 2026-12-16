#set document(title: "@TITLE@", author: "Lonely Runner project",
  keywords: ("Lonely Runner Conjecture", "computational preprint", "intervals", "prime powers"))
#let ink = rgb("#163d44")
#let accent = rgb("#166065")
#set page(
  paper: "a4",
  margin: (left: 23mm, right: 23mm, top: 22mm, bottom: 22mm),
  numbering: "1",
  header: context if counter(page).get().first() > 1 {
    set text(8pt, fill: rgb("#396067"))
    [LONELY RUNNER PROBLEM #h(1fr) COMPUTATIONAL PREPRINT  /  INDEPENDENT REVIEW]
    v(3pt)
    line(length: 100%, stroke: 0.35pt + rgb("#96a7a7"))
  }
)
#set text(font: "Libertinus Serif", size: 10.9pt, lang: "en")
#set par(justify: true, leading: .54em)
#set heading(numbering: none, outlined: true)
#show heading.where(level: 1): set text(size: 20pt, fill: ink, hyphenate: false)
#show heading.where(level: 2): set text(size: 14pt, fill: ink)
#show heading.where(level: 3): set text(size: 12pt, fill: accent)
#show link: set text(fill: rgb("#00636f"))
#show math.equation.where(block: true): set block(above: .82em, below: .82em)
#show raw: set text(size: 9pt)
#set table(stroke: .4pt + rgb("#b9cdcb"), inset: (x: 7pt, y: 4pt),
  fill: (x, y) => if y == 0 { rgb("#e8f1f0") })
#let byline(body) = block(width: 100%, below: 1.15em, inset: (bottom: 8pt),
  stroke: (bottom: 0.6pt + rgb("#8cacab")), text(10.3pt, fill: accent, body))
#let caption(body) = block(width: 94%, inset: (left: 8pt), above: 0pt, below: .8em, [
  #set text(size: 9.6pt, fill: ink)
  #set par(leading: .44em)
  #body
])
#let numbered(tag, eq) = {
  set math.equation(numbering: n => text(size: 10pt, fill: ink, "(" + tag + ")"))
  eq
}
#let pairing() = block(width: 100%, sticky: true, below: 0pt)[
  #align(center, image("/figures/pairing.svg", width: 89%,
    alt: "The inside point misses the partner interval. The outside point lies inside that interval."))
]
