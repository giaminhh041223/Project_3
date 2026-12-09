"""Build the final report .docx from its Markdown source (the Markdown stays the single source).

    python report/build_docx.py [report/FINAL_REPORT_DRAFT.md]   # writes the .docx next to the .md

Handles the Markdown subset the report uses: #/##/### headings, paragraphs, '- ' bullets,
'1. ' numbered items (numbers kept as text so separate lists do not continue each other),
'> ' quotes, '![caption](image)' figures, pipe tables, ``` code blocks, '---' rules,
'<!-- pagebreak -->', '<!-- toc -->' (Word field listing ## and ### headings), **bold**, *italic* and `code` inline.
Style follows the project's earlier report_build.py: A4, Times New Roman.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

FONT, MONO = "Times New Roman", "Consolas"
INLINE = re.compile(r"(\*\*[^*]+\*\*|`[^`]+`|(?<![\w*])\*[^*\s][^*]*\*(?![\w*]))")


def set_font(run, name=FONT, size=None, bold=None, italic=None):
    run.font.name = name
    run._element.rPr.rFonts.set(qn("w:eastAsia"), name)
    if size:
        run.font.size = Pt(size)
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic


def add_inline(par, text, size=None, italic=None, bold=None):
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)  # links -> their text
    for part in INLINE.split(text):
        if not part:
            continue
        if part.startswith("**"):
            set_font(par.add_run(part[2:-2]), size=size, bold=True, italic=italic)
        elif part.startswith("`"):
            set_font(par.add_run(part[1:-1]), MONO, size=(size or 12) - 2, bold=bold, italic=italic)
        elif part.startswith("*") and part.endswith("*") and len(part) > 2:
            set_font(par.add_run(part[1:-1]), size=size, bold=bold, italic=True)
        else:
            set_font(par.add_run(part), size=size, bold=bold, italic=italic)


def shade(cell, fill):
    tc = cell._element.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    tc.append(shd)


def bottom_rule(par):
    pbdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    for k, v in (("w:val", "single"), ("w:sz", "6"), ("w:space", "1"), ("w:color", "999999")):
        bottom.set(qn(k), v)
    pbdr.append(bottom)
    par._p.get_or_add_pPr().append(pbdr)


def page_number_footer(section):
    par = section.footer.paragraphs[0]
    par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = par.add_run()
    for tag, text in (("begin", None), (None, "PAGE"), ("end", None)):
        if tag:
            el = OxmlElement("w:fldChar")
            el.set(qn("w:fldCharType"), tag)
        else:
            el = OxmlElement("w:instrText")
            el.set(qn("xml:space"), "preserve")
            el.text = text
        run._r.append(el)
    set_font(run, size=10)


def field_char(par, kind):
    el = OxmlElement("w:fldChar")
    el.set(qn("w:fldCharType"), kind)
    par.add_run()._r.append(el)


def add_toc(doc, lines):
    """TOC field; Word fills page numbers on opening, other viewers show the heading list cached here."""
    set_font(doc.add_paragraph().add_run("Mục lục"), size=16, bold=True)
    heads = [(len(m.group(1)) - 1, m.group(2)) for ln in lines if (m := re.match(r"(#{2,3}) (.*)", ln))]
    par = None
    for k, (level, text) in enumerate(heads):
        par = doc.add_paragraph()
        par.paragraph_format.space_after = Pt(1)
        par.paragraph_format.left_indent = Cm(0.7 * (level - 1))
        if k == 0:
            field_char(par, "begin")
            code = OxmlElement("w:instrText")
            code.set(qn("xml:space"), "preserve")
            code.text = r'TOC \o "1-2" \h \z \u'
            par.add_run()._r.append(code)
            field_char(par, "separate")
        set_font(par.add_run(text), size=11)
    field_char(par, "end")
    update = OxmlElement("w:updateFields")
    update.set(qn("w:val"), "true")
    doc.settings.element.append(update)


def add_table(doc, rows):
    cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
    header, body = cells[0], [r for r in cells[2:]]
    table = doc.add_table(rows=1 + len(body), cols=len(header))
    table.style = "Table Grid"
    table.autofit = False
    # column width ~ longest cell text (clamped), scaled to the 16.5 cm text width
    need = [min(max(10, min(len(header[j]), 15), max((len(r[j]) for r in body if j < len(r)), default=0)), 50)
            for j in range(len(header))]  # body text drives width; long headers wrap instead
    longest_word = [max(len(w) for r in [header] + body if j < len(r) for w in (r[j].split() or [""])) for j in range(len(header))]
    need = [max(n, int(1.6 * w)) for n, w in zip(need, longest_word)]  # never split a word mid-way
    widths = [Cm(16.5 * n / sum(need)) for n in need]
    for j, w in enumerate(widths):
        table.columns[j].width = w  # tblGrid: LibreOffice/Google Docs read this, Word reads the cell widths
    for i, row in enumerate([header] + body):
        for j, text in enumerate(row[: len(header)]):
            cell = table.cell(i, j)
            cell.width = widths[j]
            par = cell.paragraphs[0]
            par.paragraph_format.space_after = Pt(0)
            par.paragraph_format.keep_with_next = i < len(body) <= 12  # short tables stay on one page
            numeric = bool(re.fullmatch(r"[\d.,\s]+", text)) and i > 0
            if numeric:
                par.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            add_inline(par, text, size=10, bold=True if i == 0 else None)
            if i == 0:
                shade(cell, "D9E2F3")
    repeat = OxmlElement("w:tblHeader")  # header row repeats when a table spans pages
    repeat.set(qn("w:val"), "true")
    table.rows[0]._tr.get_or_add_trPr().append(repeat)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


def build(md_path: Path) -> Path:
    doc = Document()
    sec = doc.sections[0]
    sec.page_height, sec.page_width = Cm(29.7), Cm(21)
    sec.top_margin, sec.bottom_margin, sec.left_margin, sec.right_margin = Cm(2), Cm(2), Cm(2.5), Cm(2)
    for name, size in (("Normal", 12), ("Title", 20), ("Heading 1", 16), ("Heading 2", 14), ("Heading 3", 12),
                       ("List Bullet", 12)):
        st = doc.styles[name]
        st.font.name, st.font.size = FONT, Pt(size)
        st.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
        st.font.color.rgb = RGBColor(0, 0, 0)
        pf = st.paragraph_format
        pf.space_after = Pt(6)
        if name.startswith("Heading") or name == "Title":
            st.font.bold = True
            pf.space_before, pf.keep_with_next = Pt(12), True
    doc.styles["Normal"].paragraph_format.line_spacing = 1.15
    page_number_footer(sec)

    lines = md_path.read_text(encoding="utf-8").splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        if line.startswith("```"):
            i += 1
            while i < len(lines) and not lines[i].startswith("```"):
                par = doc.add_paragraph()
                par.paragraph_format.space_after = Pt(0)
                par.paragraph_format.left_indent = Cm(0.5)
                set_font(par.add_run(lines[i]), MONO, size=8)
                i += 1
            i += 1
            doc.add_paragraph().paragraph_format.space_after = Pt(2)
            continue
        if line.startswith("|"):
            block = []
            while i < len(lines) and lines[i].startswith("|"):
                block.append(lines[i])
                i += 1
            add_table(doc, block)
            continue
        if line.strip() == "<!-- pagebreak -->":
            if "<!-- pagebreak -->" not in (ln.strip() for ln in lines[:i]):  # first break ends the cover page
                for par in doc.paragraphs:
                    par.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    par.paragraph_format.space_after = Pt(30)
            doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
        elif line.strip() == "<!-- toc -->":
            add_toc(doc, lines)
        elif line.strip() == "---":
            bottom_rule(doc.add_paragraph())
        elif m := re.fullmatch(r"!\[(.*)\]\((.+)\)", line.strip()):
            # figure: image (path relative to the .md file), then its caption centred below
            pic = doc.add_paragraph()
            pic.alignment = WD_ALIGN_PARAGRAPH.CENTER
            pic.paragraph_format.keep_with_next = True
            pic.add_run().add_picture(str(md_path.parent / m.group(2)), width=Cm(16))
            cap = doc.add_paragraph()
            cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            add_inline(cap, m.group(1), size=10, italic=True)
        elif m := re.match(r"(#{1,3}) (.*)", line):
            level = len(m.group(1))
            par = doc.add_heading(level=0 if level == 1 else level - 1)
            add_inline(par, m.group(2))
        elif line.startswith("> "):
            par = doc.add_paragraph()
            par.paragraph_format.left_indent = Cm(1)
            add_inline(par, line[2:], italic=True)
        elif line.startswith("- "):
            add_inline(doc.add_paragraph(style="List Bullet"), line[2:])
        elif m := re.match(r"(\d+)\. (.*)", line):
            par = doc.add_paragraph()
            par.paragraph_format.left_indent = Cm(0.9)
            par.paragraph_format.first_line_indent = Cm(-0.6)
            add_inline(par, f"{m.group(1)}. {m.group(2)}")
        else:
            par = doc.add_paragraph()
            par.paragraph_format.keep_with_next = line.rstrip().endswith(":")  # lead-in stays with its list or table
            add_inline(par, line)
        i += 1

    out = md_path.with_suffix(".docx")
    doc.save(out)
    return out


if __name__ == "__main__":
    src = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("FINAL_REPORT_DRAFT.md")
    print(build(src))
