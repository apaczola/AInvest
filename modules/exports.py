import re
from io import BytesIO
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer


def _format_inline_markdown(text: str) -> str:
    escaped_text = escape(text)
    escaped_text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", escaped_text)
    return re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<i>\1</i>", escaped_text)


def markdown_to_pdf(markdown_text: str) -> bytes:
    """Render headings, paragraphs, and lists from a Markdown summary as a PDF."""
    buffer = BytesIO()
    document = SimpleDocTemplate(
        buffer,
        pagesize=letter,
        rightMargin=0.75 * inch,
        leftMargin=0.75 * inch,
        topMargin=0.75 * inch,
        bottomMargin=0.75 * inch,
        title="AInvest Personalized Summary and Educational Allocation Plan",
    )
    base_styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        "AInvestTitle",
        parent=base_styles["Title"],
        alignment=TA_LEFT,
        textColor=colors.HexColor("#183B56"),
        spaceAfter=14,
    )
    heading_styles = {
        1: base_styles["Heading1"],
        2: base_styles["Heading2"],
        3: base_styles["Heading3"],
    }

    content = []
    for line in markdown_text.splitlines():
        stripped_line = line.strip()
        if not stripped_line:
            content.append(Spacer(1, 6))
            continue

        heading = re.match(r"^(#{1,3})\s+(.+)$", stripped_line)
        if heading:
            level = len(heading.group(1))
            style = title_style if level == 1 else heading_styles[level]
            content.append(Paragraph(_format_inline_markdown(heading.group(2)), style))
            continue

        bullet = re.match(r"^[-*]\s+(.+)$", stripped_line)
        if bullet:
            content.append(
                Paragraph(
                    _format_inline_markdown(bullet.group(1)),
                    base_styles["BodyText"],
                    bulletText="-",
                )
            )
            continue

        content.append(Paragraph(_format_inline_markdown(stripped_line), base_styles["BodyText"]))

    document.build(content)
    return buffer.getvalue()
