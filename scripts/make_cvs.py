"""Render the made-up Markdown CVs in data/samples/cvs/ to simple PDFs."""

from pathlib import Path

from fpdf import FPDF
from fpdf.enums import XPos, YPos

CV_DIR = Path("data/samples/cvs")


def write(pdf: FPDF, text: str, size: int, style: str = "", height: float = 6) -> None:
    pdf.set_font("Helvetica", style, size)
    pdf.multi_cell(0, height, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT)


def md_to_pdf(md_path: Path) -> Path:
    pdf = FPDF()
    pdf.add_page()
    for line in md_path.read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            write(pdf, line[2:], 16, "B", 9)
        elif line.startswith("## "):
            pdf.ln(2)
            write(pdf, line[3:], 13, "B", 8)
        elif not line.strip():
            pdf.ln(3)
        else:
            write(pdf, line, 11)
    pdf_path = md_path.with_suffix(".pdf")
    pdf.output(str(pdf_path))
    return pdf_path


if __name__ == "__main__":
    for md in sorted(CV_DIR.glob("*.md")):
        print("created", md_to_pdf(md))
