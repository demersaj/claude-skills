#!/usr/bin/env python3
"""
Convert a resume (Markdown or plain text) to a one-page PDF titled
"Andrew Demers Resume <company>".
Usage: python resume_to_pdf.py input.md -o output.pdf -c "Company Name"
"""

import argparse
import re
import sys
from pathlib import Path


def _sanitize_filename(name: str) -> str:
    """Convert company name to safe filename (alphanumeric, spaces, hyphens)."""
    return re.sub(r'[^\w\s-]', '', name).strip().replace(' ', '_') or "Company"


def _tag_styles():
    """Professional resume styling: Times serif, refined hierarchy, section spacing."""
    from fpdf import FontFace, TextStyle
    return {
        "h1": TextStyle(
            font_family="Times",
            font_style="B",
            font_size_pt=20,
            color="#1a1a1a",
            t_margin=0,
            b_margin=4,
        ),
        "h2": TextStyle(
            font_family="Times",
            font_style="B",
            font_size_pt=11,
            color="#2d3748",
            t_margin=8,
            b_margin=3,
        ),
        "h3": TextStyle(
            font_family="Times",
            font_style="B",
            font_size_pt=10,
            color="#4a5568",
            t_margin=4,
            b_margin=1,
        ),
        "p": TextStyle(
            font_family="Times",
            font_size_pt=10,
            color="#333333",
            t_margin=0,
            b_margin=2,
        ),
        "li": TextStyle(
            font_family="Times",
            font_size_pt=10,
            color="#333333",
            l_margin=6,
            b_margin=1,
        ),
        "blockquote": FontFace(family="Times", size_pt=10),
        "pre": FontFace(family="Courier", size_pt=9),
        "code": FontFace(family="Courier", size_pt=9),
    }


def _format_resume_html(html: str) -> str:
    """Apply professional layout: center name, add header rule."""
    # Center the name (first h1)
    html = html.replace("<h1>", "<center><h1>", 1).replace("</h1>", "</h1></center>", 1)
    # Add a subtle horizontal rule under the header
    html = html.replace("</h1></center>", "</h1></center><hr>", 1)
    return html


def main():
    parser = argparse.ArgumentParser(
        description="Convert resume to one-page PDF titled 'Andrew Demers Resume <company>'"
    )
    parser.add_argument("input", help="Path to resume (.md or .txt)")
    parser.add_argument("-o", "--output", help="Output PDF path", default=None)
    parser.add_argument(
        "-c", "--company",
        required=True,
        help="Company name (used in PDF title and filename)",
    )
    args = parser.parse_args()

    input_path = Path(args.input)
    if not input_path.exists():
        print(f"Error: File not found: {input_path}", file=sys.stderr)
        sys.exit(1)

    content = input_path.read_text(encoding="utf-8", errors="replace")
    content = _normalize_for_pdf(content)
    company = args.company.strip() or "Company"
    title = f"Andrew Demers Resume {company}"

    # Default output: "Andrew Demers Resume CompanyName.pdf"
    if args.output:
        output_path = Path(args.output)
    else:
        safe_name = _sanitize_filename(company)
        output_path = Path(f"Andrew Demers Resume {safe_name}.pdf")

    try:
        from fpdf import FPDF, FontFace
    except ImportError:
        print("Error: fpdf2 required. Run: pip install fpdf2", file=sys.stderr)
        sys.exit(1)

    # Convert Markdown to HTML
    try:
        import markdown
        html_content = markdown.markdown(content, extensions=["extra", "nl2br"])
    except ImportError:
        html_content = f"<pre>{_escape_html(content)}</pre>"

    # Apply professional layout (centered name, header rule)
    html_content = _format_resume_html(html_content)

    # Fixed font size—do NOT scale font. Trim bullet points in the resume instead.
    # Margins: 0.5" (36pt) for professional white space
    pdf = FPDF()
    pdf.set_title(title)
    pdf.set_auto_page_break(auto=True, margin=36)
    pdf.set_margins(36, 36, 36)
    pdf.add_page()
    pdf.write_html(
        html_content,
        font_family="Times",
        tag_styles=_tag_styles(),
    )

    pdf.output(str(output_path))
    page_count = pdf.page
    print(f"Created: {output_path} ({page_count} page{'s' if page_count != 1 else ''})")
    if page_count > 1:
        sys.exit(1)


def _normalize_for_pdf(text: str) -> str:
    """Replace Unicode chars unsupported by core fonts (latin-1) with ASCII."""
    replacements = {
        "\u2013": "-",   # en-dash
        "\u2014": "-",   # em-dash
        "\u2018": "'",   # left single quote
        "\u2019": "'",   # right single quote
        "\u201c": '"',   # left double quote
        "\u201d": '"',   # right double quote
        "\u2026": "...", # ellipsis
    }
    for uni, ascii_char in replacements.items():
        text = text.replace(uni, ascii_char)
    return text


def _escape_html(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


if __name__ == "__main__":
    main()
