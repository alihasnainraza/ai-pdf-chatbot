"""Extract plain text from a PDF file."""

from pathlib import Path


def extract_text(pdf_path: str | Path) -> str:
    """Return all readable text from the PDF at *pdf_path*."""
    try:
        from pypdf import PdfReader
    except ImportError as exc:  # pragma: no cover - depends on environment
        raise RuntimeError(
            "pypdf is not installed. Run: pip install -r requirements.txt"
        ) from exc

    reader = PdfReader(str(pdf_path))
    pages = [(page.extract_text() or "").strip() for page in reader.pages]
    text = "\n\n".join(page for page in pages if page)
    if not text:
        raise ValueError("No readable text found. The PDF may be scanned images.")
    return text
