"""
Main entry point to compile the Detailed Project Report (60-70 pages)
into project_report.pdf using ReportLab multiBuild with Table of Contents.
"""

import os
import re
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import inch
from report_styles import build_styles, ReportDocTemplate
from report_content_part1 import (
    build_front_matter, build_chapter_1, build_chapter_2,
    build_chapter_3, build_chapter_4
)
from report_content_part2 import (
    build_chapter_5, build_chapter_6, build_chapter_7,
    build_chapter_8_and_refs, build_appendix_code
)


def count_pdf_pages(pdf_path):
    with open(pdf_path, "rb") as f:
        data = f.read()
    # Match ReportLab /Count N in the root /Pages dictionary
    counts = re.findall(rb"/Type\s*/Pages\b[^>]*?/Count\s+(\d+)", data)
    if counts:
        return max(int(c) for c in counts)
    return len(re.findall(rb"/Type\s*/Page\b(?!s)", data))


def generate_report(output_path):
    styles = build_styles()
    doc = ReportDocTemplate(
        output_path,
        pagesize=A4,
        leftMargin=0.95 * inch,
        rightMargin=0.95 * inch,
        topMargin=0.92 * inch,
        bottomMargin=0.88 * inch,
        title="Spatiotemporal Explainable Human Activity Recognition using 3D CNN and Grad-CAM",
        author="Nitin Pandre, Sachin Tamballe, Vinayak Budnoor, Prashanth Levadi",
    )

    story = []
    build_front_matter(story, styles)
    build_chapter_1(story, styles)
    build_chapter_2(story, styles)
    build_chapter_3(story, styles)
    build_chapter_4(story, styles)
    build_chapter_5(story, styles)
    build_chapter_6(story, styles)
    build_chapter_7(story, styles)
    build_chapter_8_and_refs(story, styles)
    build_appendix_code(story, styles)

    doc.multiBuild(story)
    pages = count_pdf_pages(output_path)
    size_kb = os.path.getsize(output_path) / 1024.0
    print(f"Generated: {output_path}")
    print(f"Exact Page Count: {pages} pages ({size_kb:.1f} KB)")
    return pages


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "project_report.pdf")
    generate_report(out)
