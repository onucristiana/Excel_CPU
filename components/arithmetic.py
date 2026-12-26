
from components.logic_gates import not_gate
from components.adders import full_adder


def create_subtraction_sheet(workbook):
    sheet = workbook.create_sheet("Subtraction")

    sheet.append([
        "Bit",
        "Input A",
        "Input B",
        "NOT B",
        "Carry In",
        "Difference",
        "Carry Out"
    ])

    for bit in range(8):
        row = bit + 2

        sheet[f"A{row}"] = bit
        sheet[f"B{row}"] = 0
        sheet[f"C{row}"] = 0

        sheet[f"D{row}"] = "=" + not_gate(
            f"C{row}"
        )

        if bit == 0:
            sheet[f"E{row}"] = 1
        else:
            sheet[f"E{row}"] = f"=G{row - 1}"

        difference, carry_out = full_adder(
            f"B{row}",
            f"D{row}",
            f"E{row}"
        )

        sheet[f"F{row}"] = "=" + difference
        sheet[f"G{row}"] = "=" + carry_out

    sheet["A11"] = "Decimal A"
    sheet["A12"] = "Decimal B"
    sheet["A13"] = "Decimal Difference"
    sheet["A14"] = "Borrow"

    for column, result_row in [
        ("B", 11),
        ("C", 12),
        ("F", 13)
    ]:
        terms = []

        for bit in range(8):
            terms.append(
                f"{column}{bit + 2}*{2 ** bit}"
            )

        sheet[f"B{result_row}"] = "=" + "+".join(terms)

    sheet["B14"] = "=" + not_gate("G9")
