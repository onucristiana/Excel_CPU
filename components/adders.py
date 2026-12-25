from components.logic_gates import and_gate, xor_gate, or_gate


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


def full_adder(a, b, carry_in):
    sum1, carry1 = half_adder(a, b)
    sum2, carry2 = half_adder(sum1, carry_in)

    carry_out = or_gate(carry1, carry2)

    return sum2, carry_out


def create_full_adder_sheet(workbook):
    sheet = workbook.create_sheet("Full Adder")

    sheet.append([
        "Input A",
        "Input B",
        "Carry In",
        "Sum",
        "Carry Out"
    ])

    inputs = [
        (0, 0, 0),
        (0, 0, 1),
        (0, 1, 0),
        (0, 1, 1),
        (1, 0, 0),
        (1, 0, 1),
        (1, 1, 0),
        (1, 1, 1)
    ]

    for row, (a, b, c) in enumerate(inputs, start=2):
        sheet[f"A{row}"] = a
        sheet[f"B{row}"] = b
        sheet[f"C{row}"] = c

        sum_bit, carry_out = full_adder(
            f"A{row}",
            f"B{row}",
            f"C{row}"
        )

        sheet[f"D{row}"] = "=" + sum_bit
        sheet[f"E{row}"] = "=" + carry_out

