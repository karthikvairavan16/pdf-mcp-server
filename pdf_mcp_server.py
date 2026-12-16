from collections.abc import Iterator
from pathlib import Path

import pymupdf as fitz
from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations

mcp = FastMCP("pdf-mcp-server")


def _pages(file_path: str) -> Iterator[str]:
    with fitz.open(Path(file_path).expanduser()) as document:
        if not document.is_pdf:
            raise ValueError("file_path must point to a PDF.")
        if document.needs_pass:
            raise ValueError("Password-protected PDFs are unsupported.")
        for page in document:
            blocks = page.get_text("blocks", sort=True)
            paragraphs = [" ".join(block[4].split()) for block in blocks if block[6] == 0]
            yield "\n\n".join(filter(None, paragraphs))


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=False))
def read_pdf(file_path: str) -> str:
    """Extract all selectable text from a local PDF as Markdown with page headings."""
    sections = []
    for number, text in enumerate(_pages(file_path), start=1):
        heading = f"## Page {number}"
        sections.append(f"{heading}\n\n{text}" if text else heading)
    return "\n\n".join(sections)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=False))
def search_pdf(file_path: str, query: str, top_k: int = 3) -> list[str]:
    """Return up to top_k matching pages ranked by case-insensitive phrase frequency."""
    needle = " ".join(query.casefold().split())
    if not needle:
        raise ValueError("query must contain non-whitespace text.")
    if top_k < 1:
        raise ValueError("top_k must be at least 1.")

    matches = []
    for text in _pages(file_path):
        count = " ".join(text.casefold().split()).count(needle)
        if count:
            matches.append((count, text))
    matches.sort(key=lambda match: match[0], reverse=True)
    return [text for _, text in matches[:top_k]]


def main() -> None:
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
