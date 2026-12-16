#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = ["pypandoc-binary==1.17", "typst==0.15.2"]
# ///
"""Rebuild the computational preprint from its GitHub Markdown source."""

import argparse
import re
from datetime import datetime, timezone
from pathlib import Path

import pypandoc
import typst

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "gain55.md"
DATE = int(datetime(2026, 12, 16, tzinfo=timezone.utc).timestamp())


def manuscript():
    source = SOURCE.read_text(encoding="utf-8")
    # GitHub math uses fenced displays and protected inline TeX.
    source = re.sub(
        r"^```math\n(.*?)\n```$", r"$$\n\1\n$$", source, flags=re.MULTILINE | re.DOTALL
    )
    source = source.replace("$`", "$").replace("`$", "$").replace(r"\\[0pt]", r"\\")
    title = source.partition("\n")[0].removeprefix("# ")
    # A downloaded PDF may travel separately from the supplementary files.
    # Print the names of those files and retain clickable external references.
    source = re.sub(r"(?<!!)\[([^\]\n]+)\]\((?!https?://)[^)]+\)", r"*\1*", source)
    source = re.sub(r"!\[(.*)\]\(figures/pairing.svg\)", "INTERVALFIGURE", source)
    tags = re.findall(r"\\tag\{(\d+[ab]?)\}", source)
    source = re.sub(r"\\tag\{(\d+[ab]?)\}", r"\\text{EQNUMBER\1}", source)
    body = pypandoc.convert_text(
        source,
        "typst",
        format="markdown",
        extra_args=["--wrap=none", "--fail-if-warnings"],
    )

    def symbols(match):
        value = match[0].replace(" sect ", " ∩ ")
        value = value.replace(" parallel", " ‖").replace("$parallel", "$‖")
        return value.replace("times.circle", "⊗").replace("plus.circle", "⊕")

    body = re.sub(r"\bparallel ([^$\n]*?) parallel\b", r"norm(\1)", body)
    body = re.sub(r"\$[^$]*\$", symbols, body)
    seen = []

    def number(match):
        math, tag = match.groups()
        seen.append(tag)
        return '#numbered("' + tag + '", $ ' + math.strip() + " $)"

    body = re.sub(
        r'^\$ ([^$]*)upright\("EQNUMBER(\d+[ab]?)"\) \$\s*$',
        number,
        body,
        flags=re.MULTILINE,
    )
    if tags != seen or "EQNUMBER" in body:
        raise ValueError("Equation number conversion failed")
    body = body.replace("INTERVALFIGURE", "#pairing()")
    body = re.sub(
        r"^(#emph\[Lonely Runner project .*?\])$",
        r"#byline[\1]",
        body,
        flags=re.MULTILINE,
    )
    body = re.sub(
        r"^(#emph\[Figure 1\.\].*)$", r"#caption[\1]", body, flags=re.MULTILINE
    )
    body = re.sub(
        r"^(== (?:2\. |9\. ).*)$",
        r"#pagebreak(weak: true)\n\1",
        body,
        flags=re.MULTILINE,
    )
    body = body.replace(
        "#box(stroke: black, inset: 3pt", "#box(stroke: .65pt + accent, inset: 6pt"
    )
    # Keep a short lead-in with the display it introduces.
    body = re.sub(
        r"^([A-Z][^#\n]{1,310}[^.!?\n])\n\n(?=(?:\$ |#numbered\())",
        r"#block(sticky: true)[\1]\n\n",
        body,
        flags=re.MULTILINE,
    )
    preamble = (ROOT / "scripts/style.typ").read_text(encoding="utf-8")
    return preamble.replace("@TITLE@", title) + "\n" + body


def typeset():
    data, warnings = typst.compile_with_warnings(
        manuscript().encode("utf-8"),
        format="pdf",
        timestamp=DATE,
        ignore_system_fonts=True,
        root=str(ROOT),
    )
    if warnings:
        raise RuntimeError("\n".join(str(w) for w in warnings))
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check", action="store_true", help="compare bytes without writing"
    )
    args = parser.parse_args()
    pdf = SOURCE.with_suffix(".pdf")
    data = typeset()
    if args.check:
        if not pdf.is_file() or pdf.read_bytes() != data:
            raise SystemExit(f"Regenerate {pdf.relative_to(ROOT)}")
        print("Verified", pdf.relative_to(ROOT))
    else:
        pdf.write_bytes(data)
        print("Wrote", pdf.relative_to(ROOT))


if __name__ == "__main__":
    main()
