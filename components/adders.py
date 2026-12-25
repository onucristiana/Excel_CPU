
from components.logic_gates import and_gate, xor_gate


def half_adder(a, b):
    sum_bit = xor_gate(a, b)
    carry = and_gate(a, b)

    return sum_bit, carry


def create_half_adder_sheet(workbook):
    sheet = workbook.create_sheet("Half Adder")

    sheet.append([
        "Input A",
        "Input B",
        "Sum",
        "Carry"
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

        sum_bit, carry = half_adder(
            f"A{row}", f"B{row}"
        )

        sheet[f"C{row}"] = "=" + sum_bit
        sheet[f"D{row}"] = "=" + carry
