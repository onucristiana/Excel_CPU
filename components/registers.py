
from components.logic_gates import and_gate, or_gate, not_gate


def register_bit(data, current, write_enable):
    new_value = and_gate(data, write_enable)

    old_value = and_gate(
        current,
        not_gate(write_enable)
    )

    return or_gate(new_value, old_value)


def create_registers_sheet(workbook):
    sheet = workbook.create_sheet("Registers")

    sheet.append([
        "Register",
        "Bit",
        "Input",
        "Current Value",
        "Write Enable",
        "Next Value"
    ])

    registers = ["A", "B", "ACC", "PC"]

    row = 2

    for register in registers:
        start_row = row

        for bit in range(8):
            sheet[f"A{row}"] = register
            sheet[f"B{row}"] = bit
            sheet[f"C{row}"] = 0
            sheet[f"D{row}"] = 0

            if bit == 0:
                sheet[f"E{row}"] = 0
            else:
                sheet[f"E{row}"] = f"=E{start_row}"

            formula = register_bit(
                f"C{row}",
                f"D{row}",
                f"E{row}"
            )

            sheet[f"F{row}"] = "=" + formula

            row += 1

    sheet["H1"] = "Register"
    sheet["I1"] = "Current Decimal"
    sheet["J1"] = "Next Decimal"

    for index, register in enumerate(registers):
        start_row = 2 + index * 8

        sheet[f"H{index + 2}"] = register

        current_terms = []
        next_terms = []

        for bit in range(8):
            current_terms.append(
                f"D{start_row + bit}*{2 ** bit}"
            )

            next_terms.append(
                f"F{start_row + bit}*{2 ** bit}"
            )

        sheet[f"I{index + 2}"] = "=" + "+".join(
            current_terms
        )

        sheet[f"J{index + 2}"] = "=" + "+".join(
            next_terms
        )
