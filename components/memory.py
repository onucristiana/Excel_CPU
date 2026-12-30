from openpyxl.utils import get_column_letter


def create_memory_sheet(workbook):
    sheet = workbook.create_sheet("RAM")

    sheet.append([
        "Address",
        "Bit 0",
        "Bit 1",
        "Bit 2",
        "Bit 3",
        "Bit 4",
        "Bit 5",
        "Bit 6",
        "Bit 7",
        "Decimal Value"
    ])

    # Initialize memory
    for address in range(16):
        row = address + 2

        sheet[f"A{row}"] = address

        for bit in range(8):
            sheet.cell(row=row, column=bit + 2, value=0)

        terms = []

        for bit in range(8):
            column = get_column_letter(bit + 2)
            terms.append(f"{column}{row}*{2 ** bit}")

        sheet[f"J{row}"] = "=" + "+".join(terms)

    # Memory controls
    sheet["L1"] = "Address"
    sheet["L2"] = "='Control Unit'!B18"

    sheet["M1"] = "Write Enable"
    sheet["M2"] = "='Control Unit'!B10"

    sheet["L4"] = "Data In"
    sheet["L5"] = "Data Out"

    # Input and output
    for bit in range(8):
        column = get_column_letter(bit + 13)
        memory_column = get_column_letter(bit + 2)

        sheet[f"{column}3"] = f"Bit {bit}"
        sheet[f"{column}4"] = f"=CPU!B{bit + 10}"

        sheet[f"{column}5"] = (
            f"=INDEX({memory_column}2:"
            f"{memory_column}17,$L$2+1)"
        )

    # Decimal output
    sheet["L7"] = "Decimal Output"

    terms = []

    for bit in range(8):
        column = get_column_letter(bit + 13)
        terms.append(f"{column}5*{2 ** bit}")

    sheet["M7"] = "=" + "+".join(terms)

    # Next memory state
    sheet["L10"] = "Next Memory State"

    for bit in range(8):
        sheet.cell(
            row=11,
            column=bit + 13,
            value=f"Bit {bit}"
        )

    for address in range(16):
        row = address + 12
        memory_row = address + 2

        sheet[f"L{row}"] = address

        for bit in range(8):
            column = get_column_letter(bit + 13)
            memory_column = get_column_letter(bit + 2)

            sheet[f"{column}{row}"] = (
                f"=IF(AND($M$2=1,$L$2=$L{row}),"
                f"{column}$4,"
                f"{memory_column}{memory_row})"
            )