from reportlab.platypus import Table, TableStyle
from reportlab.lib import colors

def generate_pdf(data_dict):
    buffer = BytesIO()
    c = canvas.Canvas(buffer, pagesize=landscape(A4))
    width, height = landscape(A4)

    # --- Draw Logo ---
    logo_path = "Logo.png"
    if os.path.exists(logo_path):
        c.drawImage(logo_path, 30, height - 100, width=100, preserveAspectRatio=True, mask='auto')

    # --- Header ---
    c.setFont("Helvetica-Bold", 20)
    c.drawString(150, height - 60, "Ray Books")
    c.setFont("Helvetica-Bold", 16)
    c.drawString(width / 2 - 50, height - 90, "INVOICE")

    # --- Table Content ---
    table_data = [["Field", "Value"]]
    for key, value in data_dict.items():
        style_key = key
        if key in ["Total", "Grand Total"]:
            table_data.append([
                f"{style_key} (₹)",
                f"{value}",
            ])
        else:
            table_data.append([style_key, str(value)])

    # Create table
    table = Table(table_data, colWidths=[150, 500])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
        ("GRID", (0, 0), (-1, -1), 1, colors.black),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTNAME", (0, -2), (-1, -1), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 10),
        ("ALIGN", (0, 0), (-1, -1), "LEFT"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))

    # Draw table
    table.wrapOn(c, width, height)
    table.drawOn(c, 50, height - 360)

    c.showPage()
    c.save()
    buffer.seek(0)
    return buffer
