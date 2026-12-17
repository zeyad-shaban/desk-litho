"""Render the thesis blocks into a formatted .docx."""
from __future__ import annotations

import os
from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(__file__).resolve().parents[2]
FIG_DIR = ROOT / "assets" / "figures"
LOGO = ROOT / "assets" / "logo" / "aastmt_logo.png"
OUT = ROOT / "output" / "Litho_AI_Thesis.docx"

FONT = "Times New Roman"
BODY_W_CM = 15.0


# --------------------------------------------------------------------------- #
# low level helpers
# --------------------------------------------------------------------------- #
def _set_run_font(run, size=12, bold=False, italic=False, underline=False,
                  color=None, spacing=None, all_caps=False):
    run.font.name = FONT
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.underline = underline
    if color is not None:
        run.font.color.rgb = RGBColor(*color)
    else:
        run.font.color.rgb = RGBColor(0, 0, 0)
    if all_caps:
        run.font.all_caps = True
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rfonts.set(qn(attr), FONT)
    if spacing is not None:
        sp = OxmlElement("w:spacing")
        sp.set(qn("w:val"), str(spacing))
        rpr.append(sp)


def _para(doc_or_cell, text="", size=12, bold=False, italic=False,
          align=WD_ALIGN_PARAGRAPH.JUSTIFY, before=12, after=0,
          line=1.5, first_line=None, left_indent=None, style=None,
          spacing=None, underline=False, keep_with_next=False):
    p = doc_or_cell.add_paragraph(style=style) if style else doc_or_cell.add_paragraph()
    pf = p.paragraph_format
    pf.alignment = align
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    if line is not None:
        pf.line_spacing = line
    if first_line is not None:
        pf.first_line_indent = Cm(first_line)
    if left_indent is not None:
        pf.left_indent = Cm(left_indent)
    if keep_with_next:
        pf.keep_with_next = True
    if text:
        r = p.add_run(text)
        _set_run_font(r, size=size, bold=bold, italic=italic,
                      underline=underline, spacing=spacing)
    return p


def _shade(cell, fill="D9D9D9"):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    tcPr.append(shd)


def _cell_margins(table, top=40, bottom=40, left=80, right=80):
    tblPr = table._tbl.tblPr
    mar = OxmlElement("w:tblCellMar")
    for tag, val in (("w:top", top), ("w:left", left), ("w:bottom", bottom), ("w:right", right)):
        el = OxmlElement(tag)
        el.set(qn("w:w"), str(val))
        el.set(qn("w:type"), "dxa")
        mar.append(el)
    tblPr.append(mar)


def _repeat_header(row):
    trPr = row._tr.get_or_add_trPr()
    el = OxmlElement("w:tblHeader")
    el.set(qn("w:val"), "true")
    trPr.append(el)


def _cant_split(row):
    trPr = row._tr.get_or_add_trPr()
    el = OxmlElement("w:cantSplit")
    el.set(qn("w:val"), "true")
    trPr.append(el)


def _field(paragraph, instr, placeholder="1"):
    run = paragraph.add_run()
    fld_begin = OxmlElement("w:fldChar")
    fld_begin.set(qn("w:fldCharType"), "begin")
    run._r.append(fld_begin)

    run2 = paragraph.add_run()
    instr_el = OxmlElement("w:instrText")
    instr_el.set(qn("xml:space"), "preserve")
    instr_el.text = f" {instr} "
    run2._r.append(instr_el)

    run3 = paragraph.add_run()
    fld_sep = OxmlElement("w:fldChar")
    fld_sep.set(qn("w:fldCharType"), "separate")
    run3._r.append(fld_sep)

    run4 = paragraph.add_run(placeholder)
    _set_run_font(run4, size=10)

    run5 = paragraph.add_run()
    fld_end = OxmlElement("w:fldChar")
    fld_end.set(qn("w:fldCharType"), "end")
    run5._r.append(fld_end)


def _page_number_type(section, fmt="decimal", start=None):
    sectPr = section._sectPr
    pg = sectPr.find(qn("w:pgNumType"))
    if pg is None:
        pg = OxmlElement("w:pgNumType")
        sectPr.append(pg)
    pg.set(qn("w:fmt"), fmt)
    if start is not None:
        pg.set(qn("w:start"), str(start))


def _footer_page_number(section, placeholder="1"):
    section.footer.is_linked_to_previous = False
    footer = section.footer
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    _field(p, "PAGE", placeholder=placeholder)


def _clear_footer(section):
    section.footer.is_linked_to_previous = False
    for p in section.footer.paragraphs:
        for r in list(p.runs):
            r._r.getparent().remove(r._r)


# --------------------------------------------------------------------------- #
# document setup
# --------------------------------------------------------------------------- #
def _setup_styles(doc):
    styles = doc.styles

    normal = styles["Normal"]
    normal.font.name = FONT
    normal.font.size = Pt(12)
    normal.font.color.rgb = RGBColor(0, 0, 0)
    rpr = normal.element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rfonts.set(qn(attr), FONT)
    pf = normal.paragraph_format
    pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf.space_before = Pt(12)
    pf.space_after = Pt(0)
    pf.line_spacing = 1.5

    specs = {
        "Heading 1": dict(size=16, bold=True, caps=True, align=WD_ALIGN_PARAGRAPH.CENTER,
                          before=12, after=36, line=1.0, page_break=False),
        "Heading 2": dict(size=14, bold=True, caps=True, align=WD_ALIGN_PARAGRAPH.LEFT,
                          before=18, after=12, line=1.0, page_break=False),
        "Heading 3": dict(size=14, bold=True, caps=False, align=WD_ALIGN_PARAGRAPH.LEFT,
                          before=12, after=12, line=1.0, page_break=False),
        "Heading 4": dict(size=13, bold=True, caps=False, align=WD_ALIGN_PARAGRAPH.LEFT,
                          before=12, after=12, line=1.0, page_break=False),
        "Heading 5": dict(size=12, bold=False, caps=False, align=WD_ALIGN_PARAGRAPH.LEFT,
                          before=12, after=12, line=1.0, page_break=False, underline=True),
    }
    for name, s in specs.items():
        st = styles[name]
        st.font.name = FONT
        st.font.size = Pt(s["size"])
        st.font.bold = s["bold"]
        st.font.italic = False
        st.font.underline = s.get("underline", False)
        st.font.color.rgb = RGBColor(0, 0, 0)
        r = st.element.get_or_add_rPr()
        rf = r.find(qn("w:rFonts"))
        if rf is None:
            rf = OxmlElement("w:rFonts")
            r.append(rf)
        for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
            rf.set(qn(attr), FONT)
        pf = st.paragraph_format
        pf.alignment = s["align"]
        pf.space_before = Pt(s["before"])
        pf.space_after = Pt(s["after"])
        pf.line_spacing = s["line"]
        pf.keep_with_next = True
        if s["page_break"]:
            pf.page_break_before = True


# --------------------------------------------------------------------------- #
# entries (TOC / lists)
# --------------------------------------------------------------------------- #
def collect_entries(blocks):
    headings = []   # (level, display)
    figures = []    # (label, caption)
    tables = []
    chapter_no = 0
    for b in blocks:
        kind = b[0]
        if kind == "h1":
            chapter_no += 1
            headings.append((1, f"{chapter_no}  {b[1]}"))
        elif kind == "h1plain":
            headings.append((1, b[1]))
        elif kind == "h2":
            headings.append((2, b[1]))
        elif kind == "h3":
            headings.append((3, b[1]))
        elif kind == "fig":
            label = b[2].split(":")[0].strip()
            figures.append((label, b[2]))
        elif kind == "table":
            label = b[2].split(":")[0].strip()
            tables.append((label, b[2]))
    return headings, figures, tables


def _entry_line(doc, text, page, level=0, bold=False, size=12):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf.space_before = Pt(6 if level == 0 else 2)
    pf.space_after = Pt(2 if level else 4)
    pf.line_spacing = 1.0
    pf.left_indent = Cm(0.6 * level)
    pf.tab_stops.add_tab_stop(Cm(BODY_W_CM), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
    r = p.add_run(text)
    _set_run_font(r, size=size, bold=bold)
    r2 = p.add_run("\t" + str(page))
    _set_run_font(r2, size=size, bold=bold)


# --------------------------------------------------------------------------- #
# blocks
# --------------------------------------------------------------------------- #
def _add_heading(doc, text, level):
    p = doc.add_paragraph(style=f"Heading {level}")
    r = p.add_run(text)
    _set_run_font(r, size={1: 16, 2: 14, 3: 14, 4: 13, 5: 12}[level],
                  bold=level != 5,
                  underline=level == 5,
                  all_caps=level in (1, 2))
    return p


def _add_chapter_label(doc, label, page_break=True):
    p = doc.add_paragraph()
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.0
    if page_break:
        p.paragraph_format.page_break_before = True
    r = p.add_run(label)
    _set_run_font(r, size=14, italic=True, spacing=70)


def _add_reference(doc, number, text):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf.space_before = Pt(0)
    pf.space_after = Pt(8)
    pf.line_spacing = 1.15
    pf.left_indent = Cm(1.0)
    pf.first_line_indent = Cm(-1.0)
    r = p.add_run(f"[{number}]\t")
    _set_run_font(r, size=12)
    r2 = p.add_run(text)
    _set_run_font(r2, size=12)


def _add_body(doc, text, **kw):
    if "_{" not in text and "^{" not in text:
        return _para(doc, text, align=WD_ALIGN_PARAGRAPH.JUSTIFY, before=12, after=0, line=1.5, **kw)
    p = _para(doc, "", align=WD_ALIGN_PARAGRAPH.JUSTIFY, before=12, after=0, line=1.5, **kw)
    _run_text(p, text)
    return p


def _add_bullet(doc, text):
    p = doc.add_paragraph(style="List Bullet")
    pf = p.paragraph_format
    pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf.space_before = Pt(4)
    pf.space_after = Pt(4)
    pf.line_spacing = 1.5
    r = p.add_run(text)
    _set_run_font(r, size=12)


def _add_numbered(doc, text):
    p = doc.add_paragraph(style="List Number")
    pf = p.paragraph_format
    pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf.space_before = Pt(4)
    pf.space_after = Pt(4)
    pf.line_spacing = 1.5
    r = p.add_run(text)
    _set_run_font(r, size=12)


def _add_figure(doc, key, caption):
    label = caption.split(":")[0].strip()
    fig_id = label.replace("Figure", "").strip()
    path = FIG_DIR / key
    if path.exists():
        try:
            from docx.image.image import Image as _Img
            _im = _Img.from_file(str(path))
            aspect = _im.height / _im.width
        except Exception:
            aspect = 0.75
        width = 12.0 if aspect <= 0.9 else 9.0
        p = doc.add_paragraph()
        p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.keep_with_next = True
        run = p.add_run()
        run.add_picture(str(path), width=Cm(width))
    else:
        p = doc.add_paragraph()
        p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(18)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(f"[INSERT {fig_id} IMAGE HERE]")
        _set_run_font(r, size=12, bold=True)

    cap = doc.add_paragraph()
    cap.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.paragraph_format.space_before = Pt(6)
    cap.paragraph_format.space_after = Pt(24)
    cap.paragraph_format.line_spacing = 1.0
    r = cap.add_run(caption)
    _set_run_font(r, size=10, bold=True)


def _add_placeholder_description(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(18)
    p.paragraph_format.line_spacing = 1.0
    r = p.add_run("Description for replacement: " + text)
    _set_run_font(r, size=10, italic=True)


def _add_table(doc, caption, headers, rows, widths=None):
    cap = doc.add_paragraph()
    cap.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    cap.paragraph_format.space_before = Pt(12)
    cap.paragraph_format.space_after = Pt(12)
    cap.paragraph_format.line_spacing = 1.0
    cap.paragraph_format.keep_with_next = True
    r = cap.add_run(caption)
    _set_run_font(r, size=12, bold=True)

    ncols = len(headers)
    table = doc.add_table(rows=1, cols=ncols)
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    _cell_margins(table)

    if widths is None:
        widths = [BODY_W_CM / ncols] * ncols

    hdr = table.rows[0]
    _repeat_header(hdr)
    _cant_split(hdr)
    for i, h in enumerate(headers):
        cell = hdr.cells[i]
        cell.width = Cm(widths[i])
        p = cell.paragraphs[0]
        p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.line_spacing = 1.0
        rr = p.add_run(str(h))
        _set_run_font(rr, size=11, bold=True)
        _shade(cell)

    for row in rows:
        tr = table.add_row()
        _cant_split(tr)
        for i, val in enumerate(row):
            cell = tr.cells[i]
            cell.width = Cm(widths[i])
            p = cell.paragraphs[0]
            p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT if i > 0 else WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.0
            rr = p.add_run(str(val))
            _set_run_font(rr, size=10)

    # small spacer after table
    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(0)
    sp.paragraph_format.space_after = Pt(6)
    sp.paragraph_format.line_spacing = 1.0
    return table


def _eq_runs(p, text, size=12):
    """Add equation text, honouring _{...} and ^{...} sub/superscript markup."""
    _run_text(p, text, size=size, italic=True)


def _run_text(p, text, size=12, bold=False, italic=False):
    """Add text runs, honouring _{...} and ^{...} sub/superscript markup."""
    import re as _re

    pos = 0
    for m in _re.finditer(r"([_^])\{([^}]*)\}", text):
        if m.start() > pos:
            r = p.add_run(text[pos:m.start()])
            _set_run_font(r, size=size, bold=bold, italic=italic)
        r = p.add_run(m.group(2))
        _set_run_font(r, size=size - 1, bold=bold, italic=italic)
        if m.group(1) == "_":
            r.font.subscript = True
        else:
            r.font.superscript = True
        pos = m.end()
    if pos < len(text):
        r = p.add_run(text[pos:])
        _set_run_font(r, size=size, bold=bold, italic=italic)


def _add_equation(doc, text, number):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf.space_before = Pt(12)
    pf.space_after = Pt(12)
    pf.line_spacing = 1.5
    pf.tab_stops.add_tab_stop(Cm(BODY_W_CM / 2), WD_TAB_ALIGNMENT.CENTER)
    pf.tab_stops.add_tab_stop(Cm(BODY_W_CM), WD_TAB_ALIGNMENT.RIGHT)
    r0 = p.add_run("\t")
    _set_run_font(r0, size=12)
    _eq_runs(p, text)
    r2 = p.add_run("\t" + number)
    _set_run_font(r2, size=12)


# --------------------------------------------------------------------------- #
# front matter
# --------------------------------------------------------------------------- #
def _title_page(doc, meta):
    p = doc.add_paragraph()
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.add_run().add_picture(str(LOGO), width=Cm(3.0))

    _para(doc, "Arab Academy for Science, Technology and Maritime Transport",
          size=17, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, before=10, after=4, line=1.0)
    _para(doc, "College of Engineering and Technology",
          size=15, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, before=0, after=0, line=1.0)
    _para(doc, meta["department"], size=15, bold=True,
          align=WD_ALIGN_PARAGRAPH.CENTER, before=10, after=16, line=1.0)
    _para(doc, "A Graduation Project Submitted in Partial Fulfillment",
          size=12, align=WD_ALIGN_PARAGRAPH.CENTER, before=0, after=2, line=1.0)
    _para(doc, "of the Requirements for the Degree of",
          size=12, align=WD_ALIGN_PARAGRAPH.CENTER, before=0, after=4, line=1.0)
    _para(doc, "Bachelor of Science in Computer Engineering",
          size=13, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, before=0, after=8, line=1.0)

    _para(doc, meta["title"], size=16, bold=True,
          align=WD_ALIGN_PARAGRAPH.CENTER, before=40, after=10, line=1.0)
    _para(doc, meta["subtitle"], size=14, bold=True,
          align=WD_ALIGN_PARAGRAPH.CENTER, before=0, after=22, line=1.0)

    _para(doc, "Presented By:", size=13, align=WD_ALIGN_PARAGRAPH.CENTER,
          before=14, after=8, line=1.0)
    for name, reg in meta["students"]:
        p = doc.add_paragraph()
        p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(1)
        p.paragraph_format.line_spacing = 1.0
        r = p.add_run(f"{name}")
        _set_run_font(r, size=12, italic=True)
        r2 = p.add_run(f"  ({reg})")
        _set_run_font(r2, size=11)

    _para(doc, "Supervised By:", size=13, align=WD_ALIGN_PARAGRAPH.CENTER,
          before=12, after=8, line=1.0)
    for sup in meta["supervisors"]:
        p = doc.add_paragraph()
        p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(1)
        p.paragraph_format.line_spacing = 1.0
        r = p.add_run(sup)
        _set_run_font(r, size=12, italic=True)

    _para(doc, meta["date"], size=13, bold=True,
          align=WD_ALIGN_PARAGRAPH.CENTER, before=18, after=0, line=1.0)


def _declaration(doc, meta):
    _para(doc, "DECLARATION", size=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER,
          before=0, after=24, line=1.5)
    text = (
        "We hereby certify that this material, which we now submit for assessment on the "
        "programme of study leading to the award of Bachelor of Science in Computer "
        "Engineering, is entirely our own work, that we have exercised reasonable care to "
        "ensure that the work is original, and that it does not, to the best of our "
        "knowledge, breach any law of copyright, and has not been taken from the work of "
        "others save to the extent that such work has been cited and acknowledged within "
        "the text of this work."
    )
    _add_body(doc, text)

    _para(doc, "", before=6, after=6, line=1.0)
    rows = [(n, r) for n, r in meta["students"]]
    _add_table(doc, "Table 0-1: Authors and registration numbers",
               ["Name", "Registration No.", "Signature"],
               [(n, r, "") for n, r in rows],
               widths=[7.0, 3.5, 4.5])

    _para(doc, f"Date: {meta['date']}", size=12, align=WD_ALIGN_PARAGRAPH.LEFT,
          before=18, after=0, line=1.5)


def _dedication(doc):
    _para(doc, "", before=0, after=0, line=1.0)
    _para(doc, "", before=180, after=0, line=1.0)
    _para(doc, "To our families, whose patience and support made this work possible;",
          size=13, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, before=0, after=12, line=1.5)
    _para(doc, "and to every engineer who believes that precision should not be a luxury.",
          size=13, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, before=0, after=0, line=1.5)


def _acknowledgment(doc):
    _para(doc, "ACKNOWLEDGMENT", size=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER,
          before=0, after=36, line=1.5, keep_with_next=True)
    _add_body(doc,
        "We would like to express our sincere gratitude to our supervisors, Dr. Amr Bayoumi "
        "and Dr. Ahmed Abd Rabou, for their guidance, technical insight, and continuous "
        "encouragement throughout the development of this project. Their feedback shaped "
        "both the engineering direction and the academic quality of this work.")
    _add_body(doc,
        "We are grateful to the Department of Computer Engineering at the College of "
        "Engineering and Technology, Arab Academy for Science, Technology and Maritime "
        "Transport, for providing the laboratory environment, equipment access, and "
        "academic foundation that made this project possible. We also thank the technical "
        "staff who supported the fabrication and assembly of the benchtop platform.")
    _add_body(doc,
        "Finally, we thank our families and colleagues for their patience, encouragement, "
        "and support during the long hours of design, coding, assembly, and testing. Their "
        "confidence in us was a constant source of motivation.")


def _abstract(doc, text):
    _para(doc, "ABSTRACT", size=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER,
          before=0, after=36, line=1.5, keep_with_next=True)
    for para in text:
        _add_body(doc, para)


def _toc(doc, headings, pages):
    _para(doc, "TABLE OF CONTENTS", size=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER,
          before=0, after=24, line=1.5, keep_with_next=True)
    for level, text in headings:
        _entry_line(doc, text, pages.get(text, "00"), level=level - 1, bold=(level == 1))


def _list_of(doc, title, items, pages):
    _para(doc, title, size=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER,
          before=0, after=24, line=1.5, keep_with_next=True)
    for label, caption in items:
        _entry_line(doc, caption, pages.get(label, "00"), level=0, size=11)


def _acronyms(doc, rows):
    _para(doc, "LIST OF ACRONYMS/ABBREVIATIONS", size=16, bold=True,
          align=WD_ALIGN_PARAGRAPH.CENTER, before=0, after=24, line=1.5, keep_with_next=True)
    _add_table(doc, "Table 0-2: Acronyms and abbreviations",
               ["Acronym", "Definition"], rows, widths=[4.0, 11.0])


def _standards(doc, rows):
    _para(doc, "LIST OF UTILIZED STANDARDS", size=16, bold=True,
          align=WD_ALIGN_PARAGRAPH.CENTER, before=0, after=24, line=1.5, keep_with_next=True)
    _add_table(doc, "Table 0-3: Standards considered in the design and evaluation",
               ["Standard", "Title / Scope", "Relevance to this project"],
               rows, widths=[3.2, 6.2, 5.6])


def _constraints(doc, items):
    _para(doc, "LIST OF REALISTIC CONSTRAINTS", size=16, bold=True,
          align=WD_ALIGN_PARAGRAPH.CENTER, before=0, after=24, line=1.5, keep_with_next=True)
    _add_body(doc,
        "The following realistic constraints were identified and considered throughout the "
        "design, implementation, and evaluation of the benchtop lithography system. Each "
        "constraint is addressed in further detail in Chapter Four.")
    for title, text in items:
        p = doc.add_paragraph()
        p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.line_spacing = 1.5
        r = p.add_run(title + ". ")
        _set_run_font(r, size=12, bold=True)
        r2 = p.add_run(text)
        _set_run_font(r2, size=12)


# --------------------------------------------------------------------------- #
# main build
# --------------------------------------------------------------------------- #
def build(blocks, meta, pages=None):
    pages = pages or {}
    doc = Document()
    _setup_styles(doc)

    sec = doc.sections[0]
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    sec.top_margin = Cm(2.54)
    sec.bottom_margin = Cm(2.54)
    sec.left_margin = Cm(4.0)
    sec.right_margin = Cm(2.0)
    sec.header_distance = Cm(1.25)
    sec.footer_distance = Cm(1.25)

    # ---- section 1: title page ----
    _page_number_type(sec, "lowerRoman", 1)
    _clear_footer(sec)
    _title_page(doc, meta)

    # ---- section 2: front matter ----
    sec2 = doc.add_section(WD_SECTION.NEW_PAGE)
    sec2.page_width = Cm(21.0)
    sec2.page_height = Cm(29.7)
    sec2.top_margin = Cm(2.54)
    sec2.bottom_margin = Cm(2.54)
    sec2.left_margin = Cm(4.0)
    sec2.right_margin = Cm(2.0)
    sec2.header_distance = Cm(1.25)
    sec2.footer_distance = Cm(1.25)
    _page_number_type(sec2, "lowerRoman", 2)
    _footer_page_number(sec2, "ii")

    _declaration(doc, meta)
    doc.add_page_break()
    _dedication(doc)
    doc.add_page_break()
    _acknowledgment(doc)
    doc.add_page_break()
    _abstract(doc, meta["abstract"])
    doc.add_page_break()
    _toc(doc, meta["headings"], pages)
    doc.add_page_break()
    _list_of(doc, "LIST OF FIGURES", meta["figures"], pages)
    doc.add_page_break()
    _list_of(doc, "LIST OF TABLES", meta["tables"], pages)
    doc.add_page_break()
    _acronyms(doc, meta["acronyms"])
    doc.add_page_break()
    _standards(doc, meta["standards"])
    doc.add_page_break()
    _constraints(doc, meta["constraints"])

    # ---- section 3: body ----
    sec3 = doc.add_section(WD_SECTION.NEW_PAGE)
    sec3.page_width = Cm(21.0)
    sec3.page_height = Cm(29.7)
    sec3.top_margin = Cm(2.54)
    sec3.bottom_margin = Cm(2.54)
    sec3.left_margin = Cm(4.0)
    sec3.right_margin = Cm(2.0)
    sec3.header_distance = Cm(1.25)
    sec3.footer_distance = Cm(1.25)
    _page_number_type(sec3, "decimal", 1)
    _footer_page_number(sec3, "1")

    first_chapter = True
    for b in blocks:
        kind = b[0]
        if kind == "h1":
            _add_chapter_label(doc, b[2], page_break=not first_chapter)
            first_chapter = False
            _add_heading(doc, b[1], 1)
        elif kind == "h1plain":
            doc.add_page_break()
            _add_heading(doc, b[1], 1)
        elif kind == "ref":
            _add_reference(doc, b[1], b[2])
        elif kind == "h2":
            _add_heading(doc, b[1], 2)
        elif kind == "h3":
            _add_heading(doc, b[1], 3)
        elif kind == "h4":
            _add_heading(doc, b[1], 4)
        elif kind == "h5":
            _add_heading(doc, b[1], 5)
        elif kind == "p":
            _add_body(doc, b[1])
        elif kind == "bullet":
            _add_bullet(doc, b[1])
        elif kind == "num":
            _add_numbered(doc, b[1])
        elif kind == "fig":
            _add_figure(doc, b[1], b[2])
            if len(b) > 3 and b[3]:
                _add_placeholder_description(doc, b[3])
        elif kind == "table":
            _add_table(doc, b[2], b[3], b[4], widths=b[5] if len(b) > 5 else None)
        elif kind == "eq":
            _add_equation(doc, b[1], b[2])
        elif kind == "pagebreak":
            doc.add_page_break()
        elif kind == "center":
            _para(doc, b[1], align=WD_ALIGN_PARAGRAPH.CENTER, before=12, after=12, line=1.5)
        elif kind == "quote":
            _para(doc, b[1], italic=True, align=WD_ALIGN_PARAGRAPH.CENTER,
                  before=12, after=12, line=1.5)
        else:
            raise ValueError(f"unknown block kind: {kind}")

    doc.save(str(OUT))
    return OUT
