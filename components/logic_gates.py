def not_gate(a):
    return f"(1-{a})"


def and_gate(a, b):
    return f"({a}*{b})"


def or_gate(a, b):
    return not_gate(and_gate(not_gate(a), not_gate(b)))


def xor_gate(a, b):
    return or_gate(
        and_gate(a, not_gate(b)),
        and_gate(not_gate(a), b)
    )


def nand_gate(a, b):
    return not_gate(and_gate(a, b))

def create_logic_gates_sheet(workbook):
    sheet = workbook.active
    sheet.title = "Logic Gates"

    sheet.append([
        "Input A",
        "Input B",
        "NOT A",
        "AND",
        "OR",
        "XOR",
        "NAND"
    ])

    inputs = [
        (0, 0),
        (0, 1),
        (1, 0),
        (1, 1)
    ]

    for row, (a, b) in enumerate(inputs, start=2):
        sheet[f"A{row}"] = a
        sheet[f"B{row}"] = b

        input_a = f"A{row}"
        input_b = f"B{row}"

        sheet[f"C{row}"] = "=" + not_gate(input_a)
        sheet[f"D{row}"] = "=" + and_gate(input_a, input_b)
        sheet[f"E{row}"] = "=" + or_gate(input_a, input_b)
        sheet[f"F{row}"] = "=" + xor_gate(input_a, input_b)
        sheet[f"G{row}"] = "=" + nand_gate(input_a, input_b)