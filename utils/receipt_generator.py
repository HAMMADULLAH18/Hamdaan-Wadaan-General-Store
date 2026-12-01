
from io import BytesIO
from datetime import datetime

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_RIGHT
from reportlab.lib.pagesizes import A5
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)


def generate_receipt_pdf(
    sale_id,
    items,
    total,
    shop_name="Hamdaan & Wadaan Brother's General Store",
    receipt_date=None
):
    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A5,
        rightMargin=12 * mm,
        leftMargin=12 * mm,
        topMargin=12 * mm,
        bottomMargin=12 * mm
    )

    styles = getSampleStyleSheet()

    shop_style = ParagraphStyle(
        "ShopTitle",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=15,
        leading=19,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#172B4D")
    )

    center_style = ParagraphStyle(
        "CenterText",
        parent=styles["Normal"],
        alignment=TA_CENTER,
        fontSize=9,
        leading=13
    )

    right_style = ParagraphStyle(
        "RightText",
        parent=styles["Normal"],
        alignment=TA_RIGHT,
        fontSize=10,
        leading=14
    )

    story = []

    story.append(Paragraph(shop_name, shop_style))
    story.append(Paragraph("CUSTOMER SALES RECEIPT", center_style))
    story.append(Spacer(1, 8 * mm))

    sale_date = (
        str(receipt_date)
        if receipt_date
        else datetime.now().strftime("%d-%m-%Y %I:%M %p")
    )

    info_data = [
        ["Receipt ID:", str(sale_id)],
        ["Date:", sale_date]
    ]

    info_table = Table(info_data, colWidths=[30 * mm, 90 * mm])

    info_table.setStyle(TableStyle([
        ("FONTNAME", (0, 0), (-1, -1), "Helvetica"),
        ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("TEXTCOLOR", (0, 0), (0, -1), colors.HexColor("#64748B")),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))

    story.append(info_table)
    story.append(Spacer(1, 5 * mm))

    table_data = [
        ["Product", "Quantity", "Unit Price", "Subtotal"]
    ]

    for item in items:
        table_data.append([
            str(item["Product"]),
            str(item["Quantity"]),
            str(item["Unit Price"]),
            str(item["Subtotal"])
        ])

    product_table = Table(
        table_data,
        colWidths=[42 * mm, 25 * mm, 27 * mm, 28 * mm],
        repeatRows=1
    )

    product_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#172B4D")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
        ("FONTSIZE", (0, 0), (-1, -1), 7),
        ("ALIGN", (1, 1), (-1, -1), "RIGHT"),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#DCE3EA")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [
            colors.white,
            colors.HexColor("#F5F7FA")
        ]),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))

    story.append(product_table)
    story.append(Spacer(1, 8 * mm))

    story.append(
        Paragraph(
            f"GRAND TOTAL: PKR {float(total):,.2f}",
            right_style
        )
    )

    story.append(Spacer(1, 12 * mm))
    story.append(Paragraph("Thank you for shopping with us!", center_style))
    story.append(Paragraph("Please visit us again.", center_style))

    document.build(story)

    pdf_bytes = buffer.getvalue()
    buffer.close()

    return pdf_bytes
