from pathlib import Path
from bs4 import BeautifulSoup, NavigableString, Tag
import markdown
import html
import re

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Image, Table,
    TableStyle, PageBreak, KeepTogether
)

ROOT = Path(__file__).resolve().parent.parent
MD_FILE = ROOT / "report" / "final_report.md"
PDF_FILE = ROOT / "report" / "final_report.pdf"

source = MD_FILE.read_text(encoding="utf-8")
converted = markdown.markdown(
    source,
    extensions=["tables", "fenced_code", "sane_lists"]
)
soup = BeautifulSoup(converted, "html.parser")

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(
    name="ReportTitle", parent=styles["Title"],
    fontName="Helvetica-Bold", fontSize=17,
    leading=21, alignment=TA_CENTER, spaceAfter=16
))
styles.add(ParagraphStyle(
    name="H1Custom", parent=styles["Heading1"],
    fontSize=13, leading=15, spaceBefore=8, spaceAfter=4,
    keepWithNext=True
))
styles.add(ParagraphStyle(
    name="H2Custom", parent=styles["Heading2"],
    fontSize=10, leading=12, spaceBefore=6, spaceAfter=3,
    keepWithNext=True
))
styles.add(ParagraphStyle(
    name="H3Custom", parent=styles["Heading3"],
    fontSize=9, leading=10.5, spaceBefore=5, spaceAfter=3,
    keepWithNext=True
))
styles.add(ParagraphStyle(
    name="BodyCustom", parent=styles["BodyText"],
    fontSize=8.5, leading=10.5, spaceAfter=4,
    alignment=TA_LEFT
))
styles.add(ParagraphStyle(
    name="SmallCustom", parent=styles["BodyText"],
    fontSize=6.5, leading=8
))
styles.add(ParagraphStyle(
    name="CellCustom", parent=styles["BodyText"],
    fontSize=7, leading=9
))

def inline(node):
    if isinstance(node, NavigableString):
        return html.escape(str(node))
    if not isinstance(node, Tag):
        return ""
    name = node.name.lower()
    content = "".join(inline(child) for child in node.children)
    if name in ("strong", "b"):
        return f"<b>{content}</b>"
    if name in ("em", "i"):
        return f"<i>{content}</i>"
    if name == "code":
        return f'<font name="Courier" size="8">{content}</font>'
    if name == "a":
        href = node.get("href", "")
        return f'<link href="{html.escape(href, quote=True)}" color="blue">{content}</link>'
    if name == "br":
        return "<br/>"
    if name in ("sup", "sub"):
        return f"<{name}>{content}</{name}>"
    return content

story = []
page_width, page_height = A4
usable_width = page_width - 36 * mm

def add_table(tag):
    rows = []
    for tr in tag.find_all("tr", recursive=True):
        cells = []
        for cell in tr.find_all(["th", "td"], recursive=False):
            cells.append(Paragraph(inline(cell), styles["CellCustom"]))
        if cells:
            rows.append(cells)
    if not rows:
        return

    columns = max(len(row) for row in rows)
    for row in rows:
        while len(row) < columns:
            row.append(Paragraph("", styles["CellCustom"]))

    widths = [usable_width / columns] * columns
    tbl = Table(rows, colWidths=widths, repeatRows=1, hAlign="LEFT")
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e8edf3")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.black),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.grey),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    story.append(Spacer(1, 4))
    story.append(tbl)
    story.append(Spacer(1, 8))

def add_list(tag, depth=0):
    for li in tag.find_all("li", recursive=False):
        nested = li.find_all(["ul", "ol"], recursive=False)
        for item in nested:
            item.extract()
        text = inline(li).strip()
        if text:
            bullet = "•" if tag.name == "ul" else "–"
            story.append(Paragraph(
                ("&nbsp;" * (depth * 4)) + bullet + " " + text,
                styles["BodyCustom"]
            ))
        for item in nested:
            add_list(item, depth + 1)

def process(parent):
    for node in parent.children:
        if isinstance(node, NavigableString):
            continue
        if not isinstance(node, Tag):
            continue

        name = node.name.lower()

        if name in ("h1", "h2", "h3"):
            heading_text = node.get_text(" ", strip=True)

            if name == "h1" and heading_text in (
                "References",
                "Additional analysis: sensitivity study"
            ):
                story.append(PageBreak())

            text = inline(node)
            if name == "h1":
                style = styles["H1Custom"]
            elif name == "h2":
                style = styles["H2Custom"]
            else:
                style = styles["H3Custom"]
            story.append(Paragraph(text, style))

        elif name == "p":
            img = node.find("img")
            if img:
                src = img.get("src", "")
                image_path = (ROOT / "report" / src).resolve()
                if image_path.exists():
                    picture = Image(str(image_path))
                    picture._restrictSize(usable_width, 95 * mm)
                    story.append(Spacer(1, 5))
                    story.append(picture)
                    alt = img.get("alt", "")
                    if alt:
                        story.append(Paragraph(
                            html.escape(alt), styles["SmallCustom"]
                        ))
                    story.append(Spacer(1, 8))
                else:
                    story.append(Paragraph(
                        f"[Image not found: {html.escape(src)}]",
                        styles["SmallCustom"]
                    ))
            else:
                text = inline(node).strip()
                if text:
                    story.append(Paragraph(text, styles["BodyCustom"]))

        elif name == "table":
            add_table(node)

        elif name in ("ul", "ol"):
            add_list(node)

        elif name == "hr":
            story.append(Spacer(1, 8))

        elif name == "blockquote":
            story.append(Paragraph(
                inline(node), styles["BodyCustom"]
            ))

        elif name == "pre":
            code = node.get_text()
            story.append(Paragraph(
                html.escape(code).replace("\n", "<br/>"),
                styles["SmallCustom"]
            ))

        else:
            process(node)

process(soup)

def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.grey)
    canvas.drawString(18 * mm, 12 * mm, "Odometry assignment — Report version 2")
    canvas.drawRightString(
        page_width - 18 * mm, 12 * mm, f"Page {doc.page}"
    )
    canvas.restoreState()

doc = SimpleDocTemplate(
    str(PDF_FILE),
    pagesize=A4,
    rightMargin=18 * mm,
    leftMargin=18 * mm,
    topMargin=17 * mm,
    bottomMargin=20 * mm,
    title="Odometry assignment, report version 2",
    author=""
)

doc.build(story, onFirstPage=footer, onLaterPages=footer)

print(f"\nPDF created: {PDF_FILE}")
print(f"File size: {PDF_FILE.stat().st_size / 1024:.1f} KB")
