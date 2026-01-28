#!/usr/bin/env python3
"""
Convert a resume (Markdown or plain text) to a professional PDF.
Usage: python resume_to_pdf.py input.md -o output.pdf
"""

import argparse
import sys
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description="Convert resume to PDF")
    parser.add_argument("input", help="Path to resume (.md or .txt)")
    parser.add_argument("-o", "--output", help="Output PDF path", default=None)
    args = parser.parse_args()

    input_path = Path(args.input)
    if not input_path.exists():
        print(f"Error: File not found: {input_path}", file=sys.stderr)
        sys.exit(1)

    content = input_path.read_text(encoding="utf-8", errors="replace")
    output_path = args.output or input_path.with_suffix(".pdf").name

    try:
        from fpdf import FPDF
    except ImportError:
        print("Error: fpdf2 required. Run: pip install fpdf2", file=sys.stderr)
        sys.exit(1)

    # Convert Markdown to HTML
    try:
        import markdown
        html_content = markdown.markdown(content, extensions=["extra", "nl2br"])
    except ImportError:
        html_content = f"<pre>{_escape_html(content)}</pre>"

    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    pdf.write_html(html_content, font_family="Helvetica")
    pdf.output(output_path)

    print(f"Created: {output_path}")


def _escape_html(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


if __name__ == "__main__":
    main()
