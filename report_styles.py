"""
Shared typography, page templates, and reusable layout helpers for the
Spatiotemporal Explainable Human Activity Recognition Project Report.
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import inch, cm
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT, TA_JUSTIFY
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table,
    TableStyle, PageBreak, NextPageTemplate, Image, Preformatted, KeepTogether
)
from reportlab.platypus.tableofcontents import TableOfContents

NAVY   = colors.HexColor("#0F172A")
BLUE   = colors.HexColor("#1D4ED8")
LBLUE  = colors.HexColor("#EFF6FF")
SLATE  = colors.HexColor("#334155")
MUTED  = colors.HexColor("#64748B")
BORDER = colors.HexColor("#CBD5E1")
ROWALT = colors.HexColor("#F8FAFC")


def build_styles():
    base = getSampleStyleSheet()
    s = {}

    s["CoverCollege"] = ParagraphStyle(
        "CoverCollege", parent=base["Normal"], fontName="Times-Bold",
        fontSize=16, leading=21, alignment=TA_CENTER, textColor=NAVY, spaceAfter=4
    )
    s["CoverDept"] = ParagraphStyle(
        "CoverDept", parent=base["Normal"], fontName="Times-Bold",
        fontSize=12.5, leading=17, alignment=TA_CENTER, textColor=BLUE, spaceAfter=12
    )
    s["CoverTitle"] = ParagraphStyle(
        "CoverTitle", parent=base["Normal"], fontName="Times-Bold",
        fontSize=19, leading=26, alignment=TA_CENTER, textColor=NAVY, spaceAfter=14
    )
    s["CoverSub"] = ParagraphStyle(
        "CoverSub", parent=base["Normal"], fontName="Times-Italic",
        fontSize=11.5, leading=16, alignment=TA_CENTER, textColor=SLATE, spaceAfter=10
    )
    s["CoverBody"] = ParagraphStyle(
        "CoverBody", parent=base["Normal"], fontName="Times-Roman",
        fontSize=12, leading=18, alignment=TA_CENTER, textColor=NAVY
    )
    s["CoverBold"] = ParagraphStyle(
        "CoverBold", parent=base["Normal"], fontName="Times-Bold",
        fontSize=12.5, leading=18, alignment=TA_CENTER, textColor=NAVY
    )

    s["FrontHeading"] = ParagraphStyle(
        "FrontHeading", parent=base["Heading1"], fontName="Times-Bold",
        fontSize=16, leading=22, alignment=TA_CENTER, textColor=NAVY,
        spaceBefore=6, spaceAfter=16
    )
    s["ChapterLabel"] = ParagraphStyle(
        "ChapterLabel", parent=base["Normal"], fontName="Times-Bold",
        fontSize=13, leading=17, alignment=TA_LEFT, textColor=NAVY,
        spaceBefore=0, spaceAfter=6
    )
    s["ChapterTitle"] = ParagraphStyle(
        "ChapterTitle", parent=base["Heading1"], fontName="Times-Bold",
        fontSize=16.5, leading=22, alignment=TA_CENTER, textColor=NAVY,
        spaceBefore=0, spaceAfter=14
    )
    s["Heading2"] = ParagraphStyle(
        "Heading2Custom", parent=base["Heading2"], fontName="Times-Bold",
        fontSize=13.5, leading=18, alignment=TA_LEFT, textColor=NAVY,
        spaceBefore=14, spaceAfter=6, keepWithNext=True
    )
    s["Heading3"] = ParagraphStyle(
        "Heading3Custom", parent=base["Heading3"], fontName="Times-Bold",
        fontSize=11.8, leading=16, alignment=TA_LEFT, textColor=BLUE,
        spaceBefore=10, spaceAfter=4, keepWithNext=True
    )
    s["Body"] = ParagraphStyle(
        "BodyCustom", parent=base["Normal"], fontName="Times-Roman",
        fontSize=11.5, leading=18, alignment=TA_JUSTIFY, textColor=colors.black,
        spaceAfter=8
    )
    s["Bullet"] = ParagraphStyle(
        "BulletCustom", parent=s["Body"], leftIndent=18, firstLineIndent=-10,
        spaceAfter=5
    )
    s["Caption"] = ParagraphStyle(
        "CaptionCustom", parent=base["Normal"], fontName="Times-BoldItalic",
        fontSize=9.8, leading=13, alignment=TA_CENTER, textColor=SLATE,
        spaceBefore=4, spaceAfter=12
    )
    s["Code"] = ParagraphStyle(
        "CodeCustom", parent=base["Code"], fontName="Courier",
        fontSize=7.0, leading=9.5, alignment=TA_LEFT, textColor=NAVY,
        leftIndent=4, rightIndent=4, spaceBefore=3, spaceAfter=6
    )
    s["Equation"] = ParagraphStyle(
        "EquationCustom", parent=base["Normal"], fontName="Times-Italic",
        fontSize=11, leading=16, alignment=TA_CENTER, textColor=NAVY,
        spaceBefore=6, spaceAfter=8
    )
    s["TableHeader"] = ParagraphStyle(
        "TableHeader", parent=base["Normal"], fontName="Helvetica-Bold",
        fontSize=9.2, leading=12, alignment=TA_LEFT, textColor=colors.white
    )
    s["TableCell"] = ParagraphStyle(
        "TableCell", parent=base["Normal"], fontName="Times-Roman",
        fontSize=9.5, leading=13, alignment=TA_LEFT, textColor=colors.black
    )
    s["TOC0"] = ParagraphStyle(
        "TOC0", fontName="Times-Bold", fontSize=11, leading=15,
        leftIndent=0, firstLineIndent=-0, spaceBefore=5, spaceAfter=2, textColor=NAVY
    )
    s["TOC1"] = ParagraphStyle(
        "TOC1", fontName="Times-Roman", fontSize=10, leading=13.5,
        leftIndent=16, firstLineIndent=0, spaceBefore=1, spaceAfter=1, textColor=SLATE
    )
    s["TOC2"] = ParagraphStyle(
        "TOC2", fontName="Times-Italic", fontSize=9.3, leading=12.5,
        leftIndent=30, firstLineIndent=0, spaceBefore=0, spaceAfter=1, textColor=MUTED
    )
    return s


class ReportDocTemplate(BaseDocTemplate):
    """Multi-template ReportLab document with automatic TOC tracking."""

    def __init__(self, filename, **kw):
        super().__init__(filename, **kw)
        self.figure_entries = []
        self.table_entries = []
        frame = Frame(
            self.leftMargin, self.bottomMargin,
            self.width, self.height, id="normal_frame"
        )
        cover_frame = Frame(
            0.85 * inch, 0.8 * inch,
            A4[0] - 1.7 * inch, A4[1] - 1.6 * inch, id="cover_frame"
        )
        self.addPageTemplates([
            PageTemplate(id="Cover", frames=[cover_frame], onPage=self._draw_cover_border),
            PageTemplate(id="Front", frames=[frame], onPage=self._draw_front_page),
            PageTemplate(id="Main",  frames=[frame], onPage=self._draw_main_page),
        ])

    def _draw_cover_border(self, canvas, doc):
        canvas.saveState()
        w, h = A4
        canvas.setStrokeColor(colors.black)
        canvas.setLineWidth(2.0)
        canvas.rect(0.52 * inch, 0.52 * inch, w - 1.04 * inch, h - 1.04 * inch)
        canvas.setStrokeColor(colors.black)
        canvas.setLineWidth(0.8)
        canvas.rect(0.59 * inch, 0.59 * inch, w - 1.18 * inch, h - 1.18 * inch)
        canvas.restoreState()

    def _draw_front_page(self, canvas, doc):
        canvas.saveState()
        w, h = A4
        canvas.setStrokeColor(colors.black)
        canvas.setLineWidth(1.5)
        canvas.rect(0.52 * inch, 0.52 * inch, w - 1.04 * inch, h - 1.04 * inch)
        canvas.setFont("Times-Roman", 9.5)
        canvas.setFillColor(SLATE)
        canvas.drawCentredString(w / 2.0, 0.64 * inch, f"Page {doc.page}")
        canvas.restoreState()

    def _draw_main_page(self, canvas, doc):
        canvas.saveState()
        w, h = A4
        bar_brown = colors.HexColor("#6B4226")
        text_brown = colors.HexColor("#4A2C18")
        muted_brown = colors.HexColor("#7D5A44")

        # Top Header (uppercase project title + thick brown horizontal border rule)
        canvas.setFont("Times-Bold", 7.6)
        canvas.setFillColor(text_brown)
        canvas.drawString(
            doc.leftMargin,
            h - 0.58 * inch,
            "SPATIOTEMPORAL EXPLAINABLE HUMAN ACTIVITY RECOGNITION USING 3D-CNN AND GRAD-CAM"
        )
        canvas.setStrokeColor(bar_brown)
        canvas.setLineWidth(2.5)
        canvas.line(doc.leftMargin, h - 0.67 * inch, w - doc.rightMargin, h - 0.67 * inch)

        # Bottom Footer (thick brown horizontal border rule + dept left + page right)
        canvas.setStrokeColor(bar_brown)
        canvas.setLineWidth(2.5)
        canvas.line(doc.leftMargin, 0.68 * inch, w - doc.rightMargin, 0.68 * inch)

        canvas.setFont("Times-Bold", 8.5)
        canvas.setFillColor(text_brown)
        canvas.drawString(doc.leftMargin, 0.50 * inch, "DEPARTMENT OF AIML, GNDEC, BIDAR")

        canvas.setFont("Times-Roman", 8.5)
        canvas.setFillColor(muted_brown)
        canvas.drawRightString(w - doc.rightMargin, 0.50 * inch, f"Page {doc.page}")
        canvas.restoreState()

    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph):
            text = flowable.getPlainText()
            style_name = flowable.style.name
            if style_name == "FrontHeading" and text not in ("TABLE OF CONTENTS",):
                self.notify("TOCEntry", (0, text, self.page))
            elif style_name == "ChapterTitle":
                self.notify("TOCEntry", (0, text, self.page))
            elif style_name == "Heading2Custom":
                self.notify("TOCEntry", (1, text, self.page))
            elif style_name == "Heading3Custom":
                self.notify("TOCEntry", (2, text, self.page))
            elif style_name == "CaptionCustom":
                if text.startswith("Figure "):
                    self.figure_entries.append((text, self.page))
                elif text.startswith("Table "):
                    self.table_entries.append((text, self.page))


def make_table(data, col_widths, styles, repeat_rows=1):
    """Build a styled academic table with wrapped cells."""
    wrapped = []
    for r_idx, row in enumerate(data):
        st = styles["TableHeader"] if r_idx == 0 else styles["TableCell"]
        wrapped.append([Paragraph(str(cell), st) for cell in row])
    t = Table(wrapped, colWidths=col_widths, repeatRows=repeat_rows)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR",  (0, 0), (-1, 0), colors.white),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, ROWALT]),
        ("GRID", (0, 0), (-1, -1), 0.5, BORDER),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
    ]))
    return t


def add_chapter_heading(story, num_str, title_str, styles):
    story.append(PageBreak())
    story.append(Paragraph(f"Chapter {num_str}", styles["ChapterLabel"]))
    story.append(Paragraph(f"{num_str}. {title_str}", styles["ChapterTitle"]))


def add_code_block(story, title, code_text, styles):
    story.append(Paragraph(title, styles["Heading3"]))
    # Normalize non-ASCII symbols that lack Courier glyphs
    clean_text = (
        code_text.strip("\n")
        .replace("\u2500", "-")
        .replace("\u2550", "=")
        .replace("\u2192", "->")
        .replace("\u2014", "--")
        .replace("\u2026", "...")
        .replace("\u26a1", "[FAST]")
        .replace("\u2705", "[OK]")
        .replace("\u274c", "[ERR]")
    )
    clean_text = "".join(ch if ord(ch) < 128 else " " for ch in clean_text)
    raw_lines = clean_text.split("\n")
    lines = []
    max_len = 96
    for ln in raw_lines:
        ln = ln.rstrip("\r")
        if len(ln) <= max_len:
            lines.append(ln)
        else:
            # Wrap long source lines cleanly inside box width
            while len(ln) > max_len:
                lines.append(ln[:max_len] + " \\")
                ln = "    " + ln[max_len:]
            lines.append(ln)
    chunk_size = 48
    for start in range(0, len(lines), chunk_size):
        chunk = "\n".join(lines[start:start + chunk_size])
        pre = Preformatted(chunk, styles["Code"])
        tbl = Table([[pre]], colWidths=[450])
        tbl.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F8FAFC")),
            ("BOX", (0, 0), (-1, -1), 0.6, BORDER),
            ("TOPPADDING", (0, 0), (-1, -1), 5),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
            ("LEFTPADDING", (0, 0), (-1, -1), 7),
            ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ]))
        story.append(tbl)
        story.append(Spacer(1, 5))
