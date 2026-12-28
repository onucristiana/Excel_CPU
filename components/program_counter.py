from openpyxl.utils import get_column_letter


def create_program_counter_sheet(workbook):
    sheet = workbook.create_sheet("Program Counter")

    # Current program counter
    sheet["A1"] = "Current PC"
    sheet["B1"] = 0

    # Control signals
    sheet["A3"] = "PC Increment"
    sheet["B3"] = "='Control Unit'!B17"

    sheet["A4"] = "PC Load"
    sheet["B4"] = "='Control Unit'!B14"

    sheet["A5"] = "Jump Address"
    sheet["B5"] = "='Control Unit'!B19"

    sheet["A6"] = "Halt"
    sheet["B6"] = "='Control Unit'!B15"

    # Calculate next PC
    sheet["A8"] = "Next PC"

    sheet["B8"] = (
        "=IF(B6=1,B1,"
        "IF(B4=1,B5,"
        "IF(B3=1,MOD(B1+1,16),B1)))"
    )

    # Instruction Register
    sheet["A10"] = "Instruction Register"

    for bit in range(8):
        column = get_column_letter(bit + 2)

        sheet[f"{column}11"] = f"Bit {7 - bit}"

        sheet[f"{column}12"] = (
            f"=INDEX('Program Memory'!"
            f"{column}2:{column}17,$B$1+1)"
        )

    sheet["A14"] = "Instruction Decimal"

    sheet["B14"] = (
        "=INDEX('Program Memory'!J2:J17,B1+1)"
    )

    sheet.column_dimensions["A"].width = 25