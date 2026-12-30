from openpyxl.utils import get_column_letter
from components.logic_gates import and_gate, or_gate, xor_gate, not_gate
from components.adders import full_adder
from components.alu import multiplexer


def create_execution_sheet(workbook):
    sheet = workbook.create_sheet("Execution")

    headers = [
        "Cycle", "PC", "ACC", "Instruction Decimal",
        "Opcode", "Operand", "Instruction",
        "RAM Output", "ALU Output",
        "Next ACC", "Next PC", "Status"
    ]

    for address in range(16):
        headers.append(f"RAM[{address}]")

    sheet.append(headers)

    for cycle in range(64):
        row = cycle + 2
        previous = row - 1

        sheet[f"A{row}"] = cycle

        # Current CPU state
        if cycle == 0:
            sheet[f"B{row}"] = "='Program Counter'!B1"
            sheet[f"C{row}"] = "=CPU!B19"
        else:
            sheet[f"B{row}"] = f"=K{previous}"
            sheet[f"C{row}"] = f"=J{previous}"

        # RAM state
        for address in range(16):
            column = get_column_letter(address + 13)

            if cycle == 0:
                sheet[f"{column}{row}"] = (
                    f"=RAM!J{address + 2}"
                )
            else:
                sheet[f"{column}{row}"] = (
                    f"=IF(AND($E{previous}=2,"
                    f"$F{previous}={address}),"
                    f"$C{previous},{column}{previous})"
                )

        # FETCH
        sheet[f"D{row}"] = (
            f"=INDEX('Program Memory'!$J$2:$J$17,"
            f"B{row}+1)"
        )

        # DECODE
        sheet[f"E{row}"] = f"=INT(D{row}/16)"
        sheet[f"F{row}"] = f"=MOD(D{row},16)"

        sheet[f"G{row}"] = (
            f'=IFERROR(VLOOKUP(E{row},'
            f'Instructions!$A$2:$C$13,3,FALSE),'
            f'"INVALID")'
        )

        # Read from RAM
        sheet[f"H{row}"] = (
            f"=INDEX(M{row}:AB{row},1,F{row}+1)"
        )

        # EXECUTE - ALU
        terms = []
        carry_in = f"IF(E{row}=4,1,0)"

        for bit in range(8):
            start = 29 + bit * 5

            a = f"{get_column_letter(start)}{row}"
            b = f"{get_column_letter(start + 1)}{row}"
            arithmetic = f"{get_column_letter(start + 2)}{row}"
            carry = f"{get_column_letter(start + 3)}{row}"
            result = f"{get_column_letter(start + 4)}{row}"

            # Convert decimal inputs into bits
            sheet[a] = f"=MOD(INT(C{row}/{2 ** bit}),2)"
            sheet[b] = f"=MOD(INT(H{row}/{2 ** bit}),2)"

            # ADD or SUB
            arithmetic_b = f"IF(E{row}=4,1-{b},{b})"

            sum_bit, carry_out = full_adder(
                a, arithmetic_b, carry_in
            )

            sheet[arithmetic] = "=" + sum_bit
            sheet[carry] = "=" + carry_out

            carry_in = carry

            # Select ALU operation
            values = [
                arithmetic,
                arithmetic,
                and_gate(a, b),
                or_gate(a, b),
                xor_gate(a, b),
                not_gate(a)
            ]

            sheet[result] = "=" + multiplexer(
                f"E{row}-3", values
            )

            terms.append(f"{result}*{2 ** bit}")

            # ALU helper headers
            sheet.cell(1, start, f"A Bit {bit}")
            sheet.cell(1, start + 1, f"B Bit {bit}")
            sheet.cell(1, start + 2, f"Arithmetic {bit}")
            sheet.cell(1, start + 3, f"Carry {bit}")
            sheet.cell(1, start + 4, f"Result {bit}")

        sheet[f"I{row}"] = "=" + "+".join(terms)

        # Update accumulator
        sheet[f"J{row}"] = (
            f"=IF(E{row}=1,H{row},"
            f"IF(AND(E{row}>=3,E{row}<=8),"
            f"I{row},C{row}))"
        )

        # CPU status
        sheet[f"L{row}"] = (
            f'=IF(G{row}="INVALID","INVALID",'
            f'IF(E{row}=15,"HALTED","RUNNING"))'
        )

        # Update Program Counter
        sheet[f"K{row}"] = (
            f'=IF(L{row}<>"RUNNING",B{row},'
            f'IF(OR(E{row}=9,'
            f'AND(E{row}=10,C{row}=0)),'
            f'F{row},MOD(B{row}+1,16)))'
        )

    # Formatting
    for column in range(1, 13):
        sheet.column_dimensions[
            get_column_letter(column)
        ].width = 18

    sheet.freeze_panes = "D2"