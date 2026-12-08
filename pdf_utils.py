
from pypdf import PdfReader

MAX_CHARS = 12000   


def read_pdf(file):
    """Get all the text out of an uploaded PDF."""
    reader = PdfReader(file)
    return "\n".join((page.extract_text() or "") for page in reader.pages)


def clean_text(text):
    """Remove extra spaces/blank lines and cut very long text. Returns (text, was_cut)."""
    text = " ".join(text.split())
    was_cut = len(text) > MAX_CHARS
    return text[:MAX_CHARS], was_cut
