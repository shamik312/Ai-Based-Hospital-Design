from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors


def generate_pdf_report(
    file_path,
    patient_volume,
    space_table,
    compliance_report,
    adjacency_edges=None   # ✅ NEW (optional)
):
    doc = SimpleDocTemplate(
        file_path,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()
    story = []

    # ---------- TITLE ----------
    story.append(Paragraph(
        "<b>AI-Based Hospital Design – Phase 1</b>",
        styles["Title"]
    ))
    story.append(Spacer(1, 12))

    story.append(Paragraph(
        f"<b>Patient Volume:</b> {patient_volume}",
        styles["Normal"]
    ))
    story.append(Spacer(1, 20))

    # ---------- SPACE PROGRAM ----------
    story.append(Paragraph(
        "<b>Intelligent Space Program</b>",
        styles["Heading2"]
    ))
    story.append(Spacer(1, 10))

    table_data = [
        ["Room Type", "Count", "Unit Area (sqm)", "Total Area (sqm)", "Zone", "Required Adjacency"]
    ]

    for r in space_table:
        table_data.append([
            r["room_type"],
            r["count"],
            r["unit_area"],
            r["total_area"],
            r["zone"],
            r.get("required_adjacency", "—")
        ])

    space_table_pdf = Table(table_data, repeatRows=1)
    space_table_pdf.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("ALIGN", (1, 1), (-1, -1), "CENTER"),
        ("FONT", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 8),
    ]))

    story.append(space_table_pdf)
    story.append(Spacer(1, 25))

    # ---------- COMPLIANCE ----------
    story.append(Paragraph(
        "<b>Compliance Scorecard (Red Pen Report)</b>",
        styles["Heading2"]
    ))
    story.append(Spacer(1, 10))

    if compliance_report["FAIL"]:
        for v in compliance_report["FAIL"]:
            story.append(Paragraph(
                f"<font color='red'><b>[{v['authority']}] {v['rule']}</b></font>",
                styles["Normal"]
            ))
            story.append(Paragraph(
                v["message"],
                styles["Normal"]
            ))
            story.append(Paragraph(
                f"Affected Rooms ({v['count']}): {', '.join(v['rooms'])}",
                styles["Italic"]
            ))
            story.append(Spacer(1, 10))
    else:
        story.append(Paragraph(
            "<font color='green'>No violations found</font>",
            styles["Normal"]
        ))

    story.append(Spacer(1, 25))

    # ---------- ADJACENCY SUMMARY ----------
    if adjacency_edges:
        story.append(Paragraph(
            "<b>Adjacency Summary</b>",
            styles["Heading2"]
        ))
        story.append(Spacer(1, 10))

        adj_table = [["From", "To", "Status"]]

        for e in adjacency_edges:
            status = "Allowed" if e["color"] == "green" else "Prohibited"
            adj_table.append([e["from"], e["to"], status])

        adj_pdf_table = Table(adj_table, repeatRows=1)
        adj_pdf_table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.whitesmoke),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("FONT", (0, 0), (-1, 0), "Helvetica-Bold"),
        ]))

        story.append(adj_pdf_table)
        story.append(Spacer(1, 15))

        # ---------- LEGEND (CLEARLY BELOW) ----------
        story.append(Paragraph(
            "<b>Legend:</b> "
            "<font color='green'>Green</font> = Allowed adjacency | "
            "<font color='red'>Red dashed</font> = Prohibited adjacency",
            styles["Normal"]
        ))

    doc.build(story)
