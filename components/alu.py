from components.logic_gates import and_gate, or_gate, xor_gate, not_gate
from components.adders import full_adder


def multiplexer(opcode, values):
    terms = []

    for index, value in enumerate(values):
        terms.append(f"({opcode}={index})*({value})")

    return "(" + "+".join(terms) + ")"


def create_alu_sheet(workbook):
    sheet = workbook.create_sheet("ALU")

    sheet.append([
        "Bit",
        "Input A",
        "Input B",
        "ADD",
        "ADD Carry",
        "SUB",
        "SUB Carry",
        "AND",
        "OR",
        "XOR",
        "NOT A",
        "Result"
    ])

    sheet["N1"] = "Opcode"
    sheet["N2"] = "='Control Unit'!B13"

    for bit in range(8):
        row = bit + 2

        sheet[f"A{row}"] = bit
        sheet[f"B{row}"] = f"=CPU!B{bit + 10}"
        sheet[f"C{row}"] = f"=CPU!C{bit + 10}"

        a = f"B{row}"
        b = f"C{row}"

        # Addition
        if bit == 0:
            add_carry = "0"
        else:
            add_carry = f"E{row - 1}"

        sum_bit, carry = full_adder(a, b, add_carry)

        sheet[f"D{row}"] = "=" + sum_bit
        sheet[f"E{row}"] = "=" + carry

        # Subtraction
        if bit == 0:
            sub_carry = "1"
        else:
            sub_carry = f"G{row - 1}"

        difference, carry = full_adder(
            a, not_gate(b), sub_carry
        )

        sheet[f"F{row}"] = "=" + difference
        sheet[f"G{row}"] = "=" + carry

        # Logic operations
        sheet[f"H{row}"] = "=" + and_gate(a, b)
        sheet[f"I{row}"] = "=" + or_gate(a, b)
        sheet[f"J{row}"] = "=" + xor_gate(a, b)
        sheet[f"K{row}"] = "=" + not_gate(a)

        # Select the operation
        values = [
            f"D{row}",
            f"F{row}",
            f"H{row}",
            f"I{row}",
            f"J{row}",
            f"K{row}"
        ]

        sheet[f"L{row}"] = "=" + multiplexer(
            "$N$2", values
        )

    # Decimal values
    sheet["A11"] = "Decimal A"
    sheet["A12"] = "Decimal B"
    sheet["A13"] = "Decimal Result"

    for column, result_row in [
        ("B", 11),
        ("C", 12),
        ("L", 13)
    ]:
        terms = []

        for bit in range(8):
            terms.append(
                f"{column}{bit + 2}*{2 ** bit}"
            )

        sheet[f"B{result_row}"] = "=" + "+".join(terms)

    # Opcode table
    sheet["N4"] = "Code"
    sheet["O4"] = "Operation"

    operations = ["ADD", "SUB", "AND", "OR", "XOR", "NOT"]

    for index, operation in enumerate(operations):
        sheet[f"N{index + 5}"] = index
        sheet[f"O{index + 5}"] = operation