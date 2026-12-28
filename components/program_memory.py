from openpyxl.utils import get_column_letter


def create_program_memory_sheet(workbook):
    sheet = workbook.create_sheet("Program Memory")

    sheet.append([
        "Address",
        "Bit 7",
        "Bit 6",
        "Bit 5",
        "Bit 4",
        "Bit 3",
        "Bit 2",
        "Bit 1",
        "Bit 0",
        "Decimal"
    ])

    for address in range(16):
        row = address + 2

        sheet[f"A{row}"] = address

        for bit in range(8):
            sheet.cell(
                row=row,
                column=bit + 2,
                value=0
            )

        terms = []

        for bit in range(8):
            column = get_column_letter(bit + 2)

            terms.append(
                f"{column}{row}*{2 ** (7 - bit)}"
            )

        sheet[f"J{row}"] = "=" + "+".join(terms)

    sheet.column_dimensions["A"].width = 15
    sheet.column_dimensions["J"].width = 15