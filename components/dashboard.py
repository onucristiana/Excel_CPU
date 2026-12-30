from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation


def create_dashboard_sheet(workbook):
    sheet = workbook.create_sheet("Dashboard", 0)

    workbook.active = 0

    sheet.sheet_view.showGridLines = False

    dark_blue = "172554"
    blue = "2563EB"
    light_blue = "DBEAFE"
    yellow = "FEF3C7"

    # Dashboard title
    sheet.merge_cells("A1:J1")
    sheet["A1"] = "8-BIT EXCEL CPU"
    sheet["A1"].font = Font(
        size=24, bold=True, color="FFFFFF"
    )
    sheet["A1"].fill = PatternFill(
        "solid", fgColor=dark_blue
    )

    sheet.row_dimensions[1].height = 40

    # CPU information
    sheet["A3"] = "Cycle"
    sheet["B3"] = 3

    sheet["C3"] = "PC"
    sheet["D3"] = (
        "=INDEX(Execution!B2:B65,$B$3+1)"
    )

    sheet["E3"] = "ACC"
    sheet["F3"] = (
        "=INDEX(Execution!C2:C65,$B$3+1)"
    )

    sheet["G3"] = "Next ACC"
    sheet["H3"] = (
        "=INDEX(Execution!J2:J65,$B$3+1)"
    )

    sheet["I3"] = "Status"
    sheet["J3"] = (
        "=INDEX(Execution!L2:L65,$B$3+1)"
    )

    sheet["A5"] = "Instruction"
    sheet["B5"] = (
        "=INDEX(Execution!G2:G65,$B$3+1)"
    )

    sheet["C5"] = "Operand"
    sheet["D5"] = (
        "=INDEX(Execution!F2:F65,$B$3+1)"
    )

    sheet["E5"] = "Next PC"
    sheet["F5"] = (
        "=INDEX(Execution!K2:K65,$B$3+1)"
    )

    sheet["G5"] = "Final Status"
    sheet.merge_cells("H5:J5")

    sheet["H5"] = (
        '=IF(Execution!L65="RUNNING",'
        '"CYCLE LIMIT",Execution!L65)'
    )

    # Section titles
    sheet.merge_cells("A9:E9")
    sheet["A9"] = "PROGRAM MEMORY"

    sheet.merge_cells("G9:I9")
    sheet["G9"] = "RAM MEMORY"

    # Program memory table
    headers = [
        "Address",
        "Opcode",
        "Operand",
        "Instruction",
        "Decimal"
    ]

    for column, header in enumerate(headers, start=1):
        sheet.cell(10, column, header)

    # RAM table
    sheet["G10"] = "Address"
    sheet["H10"] = "Initial Value"
    sheet["I10"] = "Current Value"

    # Example program
    program = [
        (1, 5),    # LOAD 5
        (3, 6),    # ADD 6
        (2, 7),    # STORE 7
        (15, 0)    # HALT
    ]

    for address in range(16):
        row = address + 11

        sheet[f"A{row}"] = address

        if address < len(program):
            opcode, operand = program[address]
        else:
            opcode, operand = 0, 0

        sheet[f"B{row}"] = opcode
        sheet[f"C{row}"] = operand

        sheet[f"D{row}"] = (
            f'=IFERROR(VLOOKUP(B{row},'
            f'Instructions!$A$2:$C$13,3,FALSE),'
            f'"INVALID")'
        )

        sheet[f"E{row}"] = (
            f"=B{row}*16+C{row}"
        )

        # RAM values
        sheet[f"G{row}"] = address

        if address == 5:
            sheet[f"H{row}"] = 5
        elif address == 6:
            sheet[f"H{row}"] = 3
        else:
            sheet[f"H{row}"] = 0

        ram_column = get_column_letter(address + 13)

        sheet[f"I{row}"] = (
            f"=INDEX(Execution!{ram_column}2:"
            f"{ram_column}65,$B$3+1)"
        )

    # Connect Dashboard to Program Memory and RAM
    program_sheet = workbook["Program Memory"]
    ram_sheet = workbook["RAM"]

    for address in range(16):
        dashboard_row = address + 11
        memory_row = address + 2

        for bit in range(8):
            program_sheet.cell(
                memory_row,
                bit + 2,
                f"=MOD(INT(Dashboard!E{dashboard_row}"
                f"/{2 ** (7 - bit)}),2)"
            )

            ram_sheet.cell(
                memory_row,
                bit + 2,
                f"=MOD(INT(Dashboard!H{dashboard_row}"
                f"/{2 ** bit}),2)"
            )

    # Input validation
    cycle_validation = DataValidation(
        type="whole",
        operator="between",
        formula1=0,
        formula2=63
    )

    opcode_validation = DataValidation(
        type="list",
        formula1='"0,1,2,3,4,5,6,7,8,9,10,15"'
    )

    operand_validation = DataValidation(
        type="whole",
        operator="between",
        formula1=0,
        formula2=15
    )

    ram_validation = DataValidation(
        type="whole",
        operator="between",
        formula1=0,
        formula2=255
    )

    for validation in [
        cycle_validation,
        opcode_validation,
        operand_validation,
        ram_validation
    ]:
        validation.showErrorMessage = True
        validation.errorTitle = "Invalid input"
        validation.error = "Enter a valid value."
        sheet.add_data_validation(validation)

    cycle_validation.add("B3")
    opcode_validation.add("B11:B26")
    operand_validation.add("C11:C26")
    ram_validation.add("H11:H26")

    # Formatting
    for cell in ["A9", "G9"]:
        sheet[cell].font = Font(
            bold=True, color="FFFFFF"
        )
        sheet[cell].fill = PatternFill(
            "solid", fgColor=dark_blue
        )

    for row in [sheet["A10:E10"][0],
                sheet["G10:I10"][0]]:

        for cell in row:
            cell.font = Font(
                bold=True, color="FFFFFF"
            )
            cell.fill = PatternFill(
                "solid", fgColor=blue
            )

    # Highlight editable cells
    sheet["B3"].fill = PatternFill(
        "solid", fgColor=yellow
    )

    for row in range(11, 27):
        for column in ["B", "C", "H"]:
            sheet[f"{column}{row}"].fill = PatternFill(
                "solid", fgColor=yellow
            )

        for column in ["D", "E", "I"]:
            sheet[f"{column}{row}"].fill = PatternFill(
                "solid", fgColor=light_blue
            )

    for row in sheet.iter_rows(
        min_row=2, max_row=26,
        min_col=1, max_col=10
    ):
        for cell in row:
            cell.alignment = Alignment(
                horizontal="center",
                vertical="center"
            )

    for column in range(1, 11):
        sheet.column_dimensions[
            get_column_letter(column)
        ].width = 17

    sheet.freeze_panes = "A11" 