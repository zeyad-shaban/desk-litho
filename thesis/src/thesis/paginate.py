"""Convert the generated .docx to PDF with Word and recover printed page numbers."""
from __future__ import annotations

import os
from pathlib import Path

import fitz  # PyMuPDF


def docx_to_pdf(docx_path: Path, pdf_path: Path) -> Path:
    import win32com.client as win32

    word = win32.DispatchEx("Word.Application")
    word.Visible = False
    word.DisplayAlerts = 0
    try:
        doc = word.Documents.Open(str(docx_path))
        doc.SaveAs(str(pdf_path), 17)  # wdFormatPDF
        doc.Close(False)
    finally:
        word.Quit()
    return pdf_path


def _norm(s: str) -> str:
    return " ".join(s.replace("\u00ad", "").split()).lower()


def _page_text(page) -> str:
    return _norm(page.get_text("text"))


def find_body_start(pdf, marker="1.1 background and motivation") -> int:
    needle = _norm(marker)
    for i in range(len(pdf)):
        if needle in _page_text(pdf[i]):
            return i
    raise RuntimeError("could not locate the first body page")


def resolve_pages(pdf_path: Path, entries, marker="1.1 background and motivation"):
    """entries: list of (key, search_text) in document order.

    Returns dict key -> printed arabic page number of the body.
    """
    pdf = fitz.open(str(pdf_path))
    body_start = find_body_start(pdf, marker)
    result = {}
    missing = []
    cursor = body_start
    for key, needle in entries:
        needle = _norm(needle)
        found = None
        for j in range(cursor, len(pdf)):
            if needle in _page_text(pdf[j]):
                found = j
                break
        if found is None:
            missing.append(key)
            continue
        result[key] = found - body_start + 1
        cursor = found
    pdf.close()
    return result, missing, body_start
