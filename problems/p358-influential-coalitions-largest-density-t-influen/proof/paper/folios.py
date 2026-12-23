"""Run in the directory containing Coalitions.pdf after the final LaTeX pass."""
from io import BytesIO
from pathlib import Path
import sys
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas

source = PdfReader("Coalitions.pdf")
out = PdfWriter(clone_from=source)
for index, page in enumerate(out.pages, start=1):
    w, h = float(page.mediabox.width), float(page.mediabox.height)
    layer = BytesIO()
    folio = canvas.Canvas(layer, pagesize=(w, h))
    folio.setFont("Times-Roman", 10)
    folio.drawCentredString(w / 2, 78, str(index))
    folio.showPage()
    folio.save()
    page.merge_page(PdfReader(layer).pages[0])
target = Path(sys.argv[1])
out.write(target)
check = PdfReader(target)
assert len(check.pages) == len(source.pages)
assert "SMALL COALITIONS" in check.pages[0].extract_text()
assert all(page.extract_text().rstrip().endswith(str(i)) for i, page in enumerate(check.pages, start=1))
print(len(check.pages), "pages,", target.stat().st_size, "bytes")
