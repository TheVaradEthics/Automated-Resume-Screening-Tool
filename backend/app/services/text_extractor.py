from pathlib import Path
import tempfile
import pdfplumber
from docx import Document

SUPPORTED_EXTENSIONS = {".pdf", ".docx", ".txt"}


def extract_text_from_bytes(filename: str, content: bytes) -> str:
    """Extract text from PDF, DOCX, or TXT upload bytes."""
    suffix = Path(filename).suffix.lower()
    if suffix not in SUPPORTED_EXTENSIONS:
        raise ValueError(f"Unsupported file type: {suffix}. Use PDF, DOCX, or TXT.")

    if suffix == ".txt":
        return content.decode("utf-8", errors="ignore")

    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        tmp.write(content)
        tmp_path = tmp.name

    try:
        if suffix == ".pdf":
            text_parts = []
            with pdfplumber.open(tmp_path) as pdf:
                for page in pdf.pages:
                    text_parts.append(page.extract_text() or "")
            return "\n".join(text_parts)

        if suffix == ".docx":
            doc = Document(tmp_path)
            return "\n".join(paragraph.text for paragraph in doc.paragraphs)
    finally:
        try:
            Path(tmp_path).unlink(missing_ok=True)
        except Exception:
            pass

    return ""
