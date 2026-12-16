import pymupdf
import pytest

from pdf_mcp_server import read_pdf, search_pdf


@pytest.fixture
def pdf_path(tmp_path):
    path = tmp_path / "sample.pdf"
    with pymupdf.open() as document:
        for text in ("alpha", "ALPHA alpha", "beta", "alpha again"):
            document.new_page().insert_text((72, 72), text)
        document.save(path)
    return str(path)


def test_read_pdf_returns_markdown_for_every_page(pdf_path):
    assert read_pdf(pdf_path) == (
        "## Page 1\n\nalpha\n\n## Page 2\n\nALPHA alpha\n\n"
        "## Page 3\n\nbeta\n\n## Page 4\n\nalpha again"
    )


def test_search_pdf_ranks_and_limits_matching_pages(pdf_path):
    assert search_pdf(pdf_path, " Alpha ") == ["ALPHA alpha", "alpha", "alpha again"]
    assert search_pdf(pdf_path, "alpha", top_k=1) == ["ALPHA alpha"]
    assert search_pdf(pdf_path, "missing") == []
