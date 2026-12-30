from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.formatting.rule import FormulaRule
from openpyxl.utils import get_column_letter


def format_workbook(workbook):
    dark_blue = "172554"
    light_blue = "DBEAFE"
    green = "DCFCE7"
    red = "FEE2E2"

    # Format all component sheets
    for sheet in workbook.worksheets:

        if sheet.title == "Dashboard":
            continue

        sheet.sheet_view.showGridLines = False

        for cell in sheet[1]:
            if cell.value is not None:
                cell.font = Font(
                    bold=True,
                    color="FFFFFF"
                )

                cell.fill = PatternFill(
                    "solid", fgColor=dark_blue
                )

        sheet.row_dimensions[1].height = 25

        for column in sheet.columns:
            max_length = 0

            for cell in column:
                cell.alignment = Alignment(
                    horizontal="center",
                    vertical="center"
                )

                if cell.value is not None:
                    if cell.data_type != "f":
                        length = len(str(cell.value))
                        max_length = max(max_length, length)

            column_letter = get_column_letter(
                column[0].column
            )

            sheet.column_dimensions[column_letter].width = (
                max(12, min(max_length + 4, 30))
            )

    # Dashboard formatting
    dashboard = workbook["Dashboard"]

    dashboard.merge_cells("A7:J7")
    dashboard["A7"] = (
        "Edit yellow cells to change the program, "
        "RAM values or selected cycle."
    )

    dashboard["A7"].font = Font(
        italic=True, color="64748B"
    )

    dashboard["A7"].alignment = Alignment(
        horizontal="center"
    )

    # Highlight current instruction
    dashboard.conditional_formatting.add(
        "A11:E26",
        FormulaRule(
            formula=["$A11=$D$3"],
            fill=PatternFill(
                "solid", fgColor=light_blue
            )
        )
    )

    # Dynamic CPU status colors
    statuses = [
        ("HALTED", green),
        ("RUNNING", light_blue),
        ("INVALID", red)
    ]

    for status, color in statuses:
        dashboard.conditional_formatting.add(
            "J3",
            FormulaRule(
                formula=[f'J3="{status}"'],
                fill=PatternFill(
                    "solid", fgColor=color
                ),
                font=Font(bold=True)
            )
        )

    # Execution sheet
    execution = workbook["Execution"]

    execution.conditional_formatting.add(
        "L2:L65",
        FormulaRule(
            formula=['L2="HALTED"'],
            fill=PatternFill(
                "solid", fgColor=green
            )
        )
    )

    execution.conditional_formatting.add(
        "L2:L65",
        FormulaRule(
            formula=['L2="INVALID"'],
            fill=PatternFill(
                "solid", fgColor=red
            )
        )
    )

    # Group and hide ALU calculation columns
    execution.column_dimensions.group(
        "AC", "BP", hidden=True
    )

    workbook.active = 0