from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    PageBreak,
)
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT
import os


def generate_mock_cams():
    os.makedirs("uploads", exist_ok=True)

    doc = SimpleDocTemplate(
        "uploads/mock_cams.pdf",
        pagesize=A4,
        topMargin=0.5 * inch,
        bottomMargin=0.5 * inch,
    )
    elements = []
    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "CustomTitle",
        parent=styles["Heading1"],
        fontSize=14,
        textColor=colors.HexColor("#1a1a1a"),
        spaceAfter=6,
        alignment=TA_CENTER,
    )

    heading_style = ParagraphStyle(
        "CustomHeading",
        parent=styles["Heading2"],
        fontSize=11,
        textColor=colors.HexColor("#000000"),
        spaceAfter=4,
        spaceBefore=8,
    )

    normal_style = styles["Normal"]
    normal_style.fontSize = 9

    elements.append(
        Paragraph("Computer Age Management Services Pvt. Ltd.", title_style)
    )
    elements.append(Paragraph("Consolidated Account Statement", title_style))
    elements.append(Paragraph("Period: 01-Apr-2021 To 25-Mar-2026", title_style))
    elements.append(Spacer(1, 0.2 * inch))

    investor_info = [
        ["Name :", "Rahul Sharma"],
        ["Address:", "42, Green Park, New Delhi - 110016"],
        ["Email :", "rahul.sharma@email.com"],
        ["Mobile :", "9876543210"],
        ["PAN :", "ABCRS1234P"],
    ]

    info_table = Table(investor_info, colWidths=[1 * inch, 4 * inch])
    info_table.setStyle(
        TableStyle(
            [
                ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
                ("FONTNAME", (1, 0), (1, -1), "Helvetica"),
                ("FONTSIZE", (0, 0), (-1, -1), 10),
                ("TEXTCOLOR", (0, 0), (0, -1), colors.black),
                ("TEXTCOLOR", (1, 0), (1, -1), colors.HexColor("#333333")),
                ("TOPPADDING", (0, 0), (-1, -1), 4),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
            ]
        )
    )
    elements.append(info_table)
    elements.append(Spacer(1, 0.3 * inch))

    funds_data = [
        {
            "name": "Mirae Asset Large Cap Fund - Regular Plan - Growth",
            "folio": "1234567/89",
            "transactions": [
                ["10-Jun-2021", "SIP Purchase", "5000.00", "72.45", "69.014", "69.014"],
                [
                    "10-Jul-2021",
                    "SIP Purchase",
                    "5000.00",
                    "75.20",
                    "66.489",
                    "135.503",
                ],
                [
                    "10-Aug-2021",
                    "SIP Purchase",
                    "5000.00",
                    "78.90",
                    "63.371",
                    "198.874",
                ],
                [
                    "10-Sep-2021",
                    "SIP Purchase",
                    "5000.00",
                    "80.15",
                    "62.383",
                    "261.257",
                ],
                [
                    "10-Oct-2021",
                    "SIP Purchase",
                    "5000.00",
                    "82.30",
                    "60.754",
                    "322.011",
                ],
                [
                    "10-Nov-2021",
                    "SIP Purchase",
                    "5000.00",
                    "79.60",
                    "62.814",
                    "384.825",
                ],
                [
                    "10-Dec-2021",
                    "SIP Purchase",
                    "5000.00",
                    "83.45",
                    "59.916",
                    "444.741",
                ],
                [
                    "10-Jan-2022",
                    "SIP Purchase",
                    "5000.00",
                    "85.20",
                    "58.685",
                    "503.426",
                ],
                [
                    "10-Feb-2022",
                    "SIP Purchase",
                    "5000.00",
                    "81.75",
                    "61.162",
                    "564.588",
                ],
                [
                    "10-Mar-2022",
                    "SIP Purchase",
                    "5000.00",
                    "84.90",
                    "58.893",
                    "623.481",
                ],
                ["", "Closing Unit Balance", "", "", "", "623.481"],
            ],
        },
        {
            "name": "Axis Midcap Fund - Regular Plan - Growth",
            "folio": "2345678/90",
            "transactions": [
                ["05-Jan-2022", "Purchase", "25000.00", "62.30", "401.284", "401.284"],
                [
                    "05-Feb-2022",
                    "SIP Purchase",
                    "3000.00",
                    "59.80",
                    "50.167",
                    "451.451",
                ],
                [
                    "05-Mar-2022",
                    "SIP Purchase",
                    "3000.00",
                    "61.45",
                    "48.820",
                    "500.271",
                ],
                [
                    "05-Apr-2022",
                    "SIP Purchase",
                    "3000.00",
                    "58.90",
                    "50.932",
                    "551.203",
                ],
                [
                    "05-May-2022",
                    "SIP Purchase",
                    "3000.00",
                    "55.20",
                    "54.348",
                    "605.551",
                ],
                [
                    "05-Jun-2022",
                    "SIP Purchase",
                    "3000.00",
                    "53.75",
                    "55.814",
                    "661.365",
                ],
                [
                    "15-Aug-2022",
                    "Redemption",
                    "20000.00",
                    "57.40",
                    "-348.432",
                    "312.933",
                ],
                [
                    "05-Sep-2022",
                    "SIP Purchase",
                    "3000.00",
                    "58.90",
                    "50.932",
                    "363.865",
                ],
                [
                    "05-Oct-2022",
                    "SIP Purchase",
                    "3000.00",
                    "61.20",
                    "49.020",
                    "412.885",
                ],
                ["", "Closing Unit Balance", "", "", "", "412.885"],
            ],
        },
        {
            "name": "HDFC Flexi Cap Fund - Regular Plan - Growth",
            "folio": "3456789/01",
            "transactions": [
                [
                    "01-Mar-2020",
                    "Purchase",
                    "50000.00",
                    "38.25",
                    "1307.190",
                    "1307.190",
                ],
                ["20-Mar-2020", "Purchase", "25000.00", "28.90", "864.879", "2172.069"],
                [
                    "01-Jun-2020",
                    "SIP Purchase",
                    "5000.00",
                    "35.60",
                    "140.449",
                    "2312.518",
                ],
                [
                    "01-Jul-2020",
                    "SIP Purchase",
                    "5000.00",
                    "39.80",
                    "125.628",
                    "2438.146",
                ],
                [
                    "01-Aug-2020",
                    "SIP Purchase",
                    "5000.00",
                    "42.15",
                    "118.625",
                    "2556.771",
                ],
                [
                    "01-Jan-2021",
                    "Switch Out",
                    "30000.00",
                    "52.30",
                    "-573.613",
                    "1983.158",
                ],
                [
                    "01-Jun-2021",
                    "SIP Purchase",
                    "5000.00",
                    "58.40",
                    "85.616",
                    "2068.774",
                ],
                [
                    "01-Jul-2021",
                    "SIP Purchase",
                    "5000.00",
                    "61.25",
                    "81.633",
                    "2150.407",
                ],
                ["", "Closing Unit Balance", "", "", "", "2150.407"],
            ],
        },
        {
            "name": "SBI Small Cap Fund - Regular Plan - Growth",
            "folio": "4567890/12",
            "transactions": [
                ["15-Jan-2023", "Purchase", "10000.00", "112.45", "88.928", "88.928"],
                [
                    "15-Feb-2023",
                    "SIP Purchase",
                    "2000.00",
                    "108.30",
                    "18.468",
                    "107.396",
                ],
                [
                    "15-Mar-2023",
                    "SIP Purchase",
                    "2000.00",
                    "115.60",
                    "17.301",
                    "124.697",
                ],
                [
                    "15-Apr-2023",
                    "SIP Purchase",
                    "2000.00",
                    "119.80",
                    "16.694",
                    "141.391",
                ],
                [
                    "15-May-2023",
                    "SIP Purchase",
                    "2000.00",
                    "122.35",
                    "16.346",
                    "157.737",
                ],
                [
                    "15-Jun-2023",
                    "SIP Purchase",
                    "2000.00",
                    "125.90",
                    "15.885",
                    "173.622",
                ],
                [
                    "15-Jul-2023",
                    "SIP Purchase",
                    "2000.00",
                    "131.20",
                    "15.244",
                    "188.866",
                ],
                [
                    "15-Aug-2023",
                    "SIP Purchase",
                    "2000.00",
                    "128.75",
                    "15.534",
                    "204.400",
                ],
                ["", "Closing Unit Balance", "", "", "", "204.400"],
            ],
        },
    ]

    col_widths = [
        1.1 * inch,
        1.3 * inch,
        0.9 * inch,
        0.7 * inch,
        0.8 * inch,
        0.9 * inch,
    ]

    for fund in funds_data:
        elements.append(Paragraph(f"<b>{fund['name']}</b>", heading_style))

        folio_data = [["Folio No:", fund["folio"]]]
        folio_table = Table(folio_data, colWidths=[1 * inch, 2 * inch])
        folio_table.setStyle(
            TableStyle(
                [
                    ("FONTNAME", (0, 0), (0, 0), "Helvetica-Bold"),
                    ("FONTNAME", (1, 0), (1, 0), "Helvetica"),
                    ("FONTSIZE", (0, 0), (-1, -1), 10),
                    ("TOPPADDING", (0, 0), (-1, -1), 2),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
                ]
            )
        )
        elements.append(folio_table)
        elements.append(Spacer(1, 0.1 * inch))

        header_row = [
            ["Date", "Description", "Amount (₹)", "NAV (₹)", "Units", "Unit Balance"]
        ]
        header_table = Table(header_row, colWidths=col_widths)
        header_table.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#2c3e50")),
                    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                    ("FONTSIZE", (0, 0), (-1, 0), 8),
                    ("ALIGNMENT", (0, 0), (-1, -1), "CENTER"),
                    ("TOPPADDING", (0, 0), (-1, 0), 6),
                    ("BOTTOMPADDING", (0, 0), (-1, 0), 6),
                ]
            )
        )
        elements.append(header_table)

        for i, trans in enumerate(fund["transactions"]):
            bg_color = colors.HexColor("#f5f5f5") if i % 2 == 0 else colors.white

            row_style = TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, 0), bg_color),
                    ("FONTNAME", (0, 0), (-1, 0), "Helvetica"),
                    ("FONTSIZE", (0, 0), (-1, 0), 8),
                    ("ALIGNMENT", (0, 0), (1, 0), "LEFT"),
                    ("ALIGNMENT", (2, 0), (-1, 0), "RIGHT"),
                    ("TOPPADDING", (0, 0), (-1, 0), 4),
                    ("BOTTOMPADDING", (0, 0), (-1, 0), 4),
                    ("GRID", (0, 0), (-1, 0), 0.5, colors.HexColor("#dddddd")),
                ]
            )

            if i == len(fund["transactions"]) - 1:
                row_style.add("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e8f5e9"))
                row_style.add("FONTNAME", (1, 0), (1, 0), "Helvetica-Bold")

            trans_table = Table([trans], colWidths=col_widths)
            trans_table.setStyle(row_style)
            elements.append(trans_table)

        elements.append(Spacer(1, 0.2 * inch))

    footer_style = ParagraphStyle(
        "Footer",
        parent=styles["Normal"],
        fontSize=8,
        textColor=colors.gray,
        alignment=TA_CENTER,
    )
    elements.append(
        Paragraph(
            "This is a computer generated statement and does not require signature.",
            footer_style,
        )
    )
    elements.append(Paragraph("Generated on: 25-Mar-2026", footer_style))

    doc.build(elements)


if __name__ == "__main__":
    generate_mock_cams()
    print("Mock CAMS PDF generated at uploads/mock_cams.pdf")
