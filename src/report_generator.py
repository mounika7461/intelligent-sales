from reportlab.pdfgen import canvas
import os

def create_report():

    # Create reports folder automatically
    os.makedirs("reports", exist_ok=True)

    pdf = canvas.Canvas("reports/sales_report.pdf")

    pdf.setTitle("Sales Forecasting Report")

    pdf.drawString(
        100,
        800,
        "Intelligent Sales Forecasting & Inventory Optimization Report"
    )

    pdf.drawString(
        100,
        770,
        "Report Generated Successfully"
    )

    pdf.save()

    return "reports/sales_report.pdf"