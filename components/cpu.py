from openpyxl.utils import get_column_letter


def create_cpu_sheet(workbook):
    sheet = workbook.create_sheet("CPU")

    # CPU information
    sheet["A1"] = "8-bit CPU"

    sheet["A3"] = "Current PC"
    sheet["B3"] = "='Program Counter'!B1"

    sheet["A4"] = "Instruction"
    sheet["B4"] = "=Instructions!F7"

    sheet["A5"] = "Operand"
    sheet["B5"] = "=Instructions!F6"

    sheet["A6"] = "Next PC"
    sheet["B6"] = "='Program Counter'!B8"

    # Accumulator
    sheet["A8"] = "Accumulator"

    sheet.append([
        "Bit",
        "Current ACC",
        "RAM Output",
        "ALU Output",
        "Next ACC"
    ])

    for bit in range(8):
        row = bit + 10
        ram_column = get_column_letter(bit + 13)

        sheet[f"A{row}"] = bit
        sheet[f"B{row}"] = 0

        sheet[f"C{row}"] = (
            f"=RAM!{ram_column}5"
        )

        sheet[f"D{row}"] = (
            f"=ALU!L{bit + 2}"
        )

        sheet[f"E{row}"] = (
            f"=IF('Control Unit'!B11=0,B{row},"
            f"IF(Instructions!F5=1,C{row},D{row}))"
        )

    # Decimal values
    sheet["A19"] = "Current ACC Decimal"
    sheet["A20"] = "Next ACC Decimal"

    current_terms = []
    next_terms = []

    for bit in range(8):
        row = bit + 10

        current_terms.append(
            f"B{row}*{2 ** bit}"
        )

        next_terms.append(
            f"E{row}*{2 ** bit}"
        )

    sheet["B19"] = "=" + "+".join(current_terms)
    sheet["B20"] = "=" + "+".join(next_terms)

    # CPU flags
    sheet["A22"] = "Zero Flag"
    sheet["B22"] = "=--(B19=0)"

    sheet["A23"] = "Negative Flag"
    sheet["B23"] = "=B17"

    # CPU status
    sheet["A25"] = "CPU Status"

    sheet["B25"] = (
        '=IF(\'Control Unit\'!B16=1,"INVALID",'
        'IF(\'Control Unit\'!B15=1,"HALTED","RUNNING"))'
    )

    # Formatting
    sheet.column_dimensions["A"].width = 25

    for column in ["B", "C", "D", "E"]:
        sheet.column_dimensions[column].width = 20