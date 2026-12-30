"""Generic Excel workbook builder using openpyxl."""

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment


def build_workbook(output_path: str = "report.xlsx") -> None:
    wb = Workbook()
    ws = wb.active
    ws.title = "Data"

    headers = ["ID", "Item", "Category", "Quantity", "Unit Cost", "Total"]
    ws.append(headers)

    header_fill = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")
    header_font = Font(color="FFFFFF", bold=True)
    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center")

    rows = [
        [1, "Laptop", "Hardware", 5, 1200, "=D2*E2"],
        [2, "Monitor", "Hardware", 10, 300, "=D3*E3"],
        [3, "Desk Chair", "Furniture", 8, 250, "=D4*E4"],
        [4, "License Pack", "Software", 15, 100, "=D5*E5"],
    ]
    for row in rows:
        ws.append(row)

    summary = wb.create_sheet(title="Summary")
    summary.append(["Metric", "Value"])
    summary.append(["Total Items", "=COUNTA(Data!B2:B5)"])
    summary.append(["Total Quantity", "=SUM(Data!D2:D5)"])
    summary.append(["Grand Total", "=SUM(Data!F2:F5)"])

    wb.save(output_path)
    print(f"Saved workbook to {output_path}")


if __name__ == "__main__":
    build_workbook()
