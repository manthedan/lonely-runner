#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = ["pypandoc-binary==1.17", "typst==0.15.2"]
# ///
"""Rebuild the paper from the tracked Markdown with bundled fonts and a fixed date."""

import argparse
import re
from datetime import datetime, timezone
from pathlib import Path

import pypandoc
import typst

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "paper/two-percent.md"
DATE = int(datetime(2026, 12, 16, tzinfo=timezone.utc).timestamp())


def typeset(path):
    label, size, leading = "INTERVALS AND PRIME POWERS  /  LEAN 4", "10.8pt", ".55em"
    source = path.read_text(encoding="utf-8")
    # Undo GitHub's Markdown protection before Pandoc reads the original TeX.
    source = re.sub(r"^```math\n(.*?)\n```$", r"$$\n\1\n$$", source, flags=re.MULTILINE | re.DOTALL)
    source = source.replace("$`", "$").replace("`$", "$")
    title = source.partition("\n")[0].removeprefix("# ")
    # GitHub resolves links relative to the repository. Keep local references as
    # text in the standalone PDFs and preserve clickable external references.
    source = re.sub(r"\[([^\]\n]+)\]\((?!https?://)[^)]+\)", r"*\1*", source)
    source = re.sub(r"\\tag\{([^}]+)\}", r"\\qquad\\text{(\1)}", source)
    source = source.replace(r"\hbox", r"\text")
    body = pypandoc.convert_text(
        source, "typst", format="markdown", extra_args=["--wrap=none", "--fail-if-warnings"]
    )

    # Pandoc 3.9 uses a few math symbol aliases that differ from Typst's.
    def math_symbols(match):
        value = match[0].replace(" sect ", " ∩ ")
        value = value.replace(" parallel", " ‖").replace("$parallel", "$‖")
        return value.replace("times.circle", "⊗").replace("plus.circle", "⊕")

    body = re.sub(r"\$[^$]*\$", math_symbols, body)
    preamble = (ROOT / "paper/style.typ").read_text(encoding="utf-8")
    for key, value in {"TITLE": title, "LABEL": label, "SIZE": size, "LEADING": leading}.items():
        preamble = preamble.replace("@" + key + "@", value)
    return typst.compile(
        (preamble + "\n" + body).encode("utf-8"),
        format="pdf", timestamp=DATE, ignore_system_fonts=True, root=str(ROOT)
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare bytes without writing")
    args = parser.parse_args()
    pdf = SOURCE.with_suffix(".pdf")
    data = typeset(SOURCE)
    if args.check:
        if not pdf.is_file() or pdf.read_bytes() != data:
            raise SystemExit(f"Regenerate {pdf.relative_to(ROOT)}")
        print("Verified", pdf.relative_to(ROOT))
    else:
        pdf.write_bytes(data)
        print("Wrote", pdf.relative_to(ROOT))


if __name__ == "__main__":
    main()
