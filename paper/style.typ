#set document(title: "@TITLE@")
#set page(
  paper: "a4",
  margin: (left: 23mm, right: 23mm, top: 22mm, bottom: 22mm),
  numbering: "1",
  header: context if counter(page).get().first() > 1 {
    set text(8pt, fill: rgb("#396067"))
    [LONELY RUNNER PROBLEM #h(1fr) @LABEL@]
    v(3pt)
    line(length: 100%, stroke: 0.35pt + rgb("#96a7a7"))
  }
)
#set text(font: "Libertinus Serif", size: @SIZE@, lang: "en")
#set par(justify: true, leading: @LEADING@)
#set heading(numbering: none, outlined: true)
#show heading.where(level: 1): set text(size: 19pt, fill: rgb("#163d44"), hyphenate: false)
#show heading.where(level: 2): set text(size: 14pt, fill: rgb("#163d44"))
#show heading.where(level: 3): set text(size: 12pt, fill: rgb("#24484d"))
#show link: set text(fill: rgb("#00636f"))
#show math.equation.where(block: true): set block(above: .8em, below: .8em)
#show raw: set text(size: 9pt)
