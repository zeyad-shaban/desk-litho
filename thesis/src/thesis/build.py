"""Two-pass build: render, paginate with Word, re-render with real page numbers."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))

import render  # noqa: E402
import paginate  # noqa: E402
from content import front, ch1, ch2, ch3, ch4, ch5, refs  # noqa: E402

OUT_DIR = ROOT / "output"


def body_blocks():
    blocks = []
    for mod in (ch1, ch2, ch3, ch4, ch5):
        blocks.extend(mod.BLOCKS)
    blocks.append(("h1plain", "REFERENCES"))
    for i, text in enumerate(refs.REFERENCES, start=1):
        blocks.append(("ref", i, text))
    return blocks


def entries(blocks):
    """Ordered (key, search_text) pairs matching collect_entries keys."""
    out = []
    chapter_no = 0
    for b in blocks:
        kind = b[0]
        if kind == "h1":
            chapter_no += 1
            out.append((f"{chapter_no}  {b[1]}", b[1]))
        elif kind == "h1plain":
            out.append((b[1], b[1]))
        elif kind in ("h2", "h3"):
            out.append((b[1], b[1]))
        elif kind in ("fig", "table"):
            label = b[2].split(":")[0].strip()
            out.append((label, label + ":"))
    return out


def make_meta(blocks):
    headings, figures, tables = render.collect_entries(blocks)
    meta = dict(front.META)
    meta.update(
        headings=headings,
        figures=figures,
        tables=tables,
        acronyms=front.ACRONYMS,
        standards=front.STANDARDS,
        constraints=front.CONSTRAINTS,
    )
    return meta


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    blocks = body_blocks()
    meta = make_meta(blocks)

    print("pass 1: rendering without page numbers")
    render.build(blocks, meta, pages={})
    pdf1 = paginate.docx_to_pdf(render.OUT, OUT_DIR / "pass1.pdf")

    print("resolving page numbers")
    marker = "Microfabrication produces structures with dimensions"
    pages, missing, body_start = paginate.resolve_pages(pdf1, entries(blocks), marker=marker)
    print(f"body starts on pdf page {body_start + 1}; "
          f"resolved {len(pages)} entries; missing {missing}")

    print("pass 2: rendering with page numbers")
    render.build(blocks, meta, pages=pages)
    pdf2 = paginate.docx_to_pdf(render.OUT, OUT_DIR / "Litho_AI_Thesis.pdf")
    print(f"done: {render.OUT}")
    print(f"pdf:  {pdf2}")


if __name__ == "__main__":
    main()
