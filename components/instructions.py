from openpyxl.utils import get_column_letter


INSTRUCTIONS = {
    0: "NOP",
    1: "LOAD",
    2: "STORE",
    3: "ADD",
    4: "SUB",
    5: "AND",
    6: "OR",
    7: "XOR",
    8: "NOT",
    9: "JMP",
    10: "JZ",
    15: "HALT"
}


def create_instruction_sheet(workbook):
    sheet = workbook.create_sheet("Instructions")

    # Instruction set table
    sheet.append([
        "Opcode",
        "Binary",
        "Instruction"
    ])

    for opcode, instruction in INSTRUCTIONS.items():
        sheet.append([
            opcode,
            format(opcode, "04b"),
            instruction
        ])

    # Instruction input
    sheet["E1"] = "Instruction Input"

    for bit in range(8):
        column = get_column_letter(bit + 5)

        sheet[f"{column}2"] = f"Bit {7 - bit}"
        source_column = get_column_letter(bit + 2)

        sheet[f"{column}3"] = (
            f"='Program Counter'!{source_column}12"
        )

    # Decode opcode
    sheet["E5"] = "Opcode"
    sheet["F5"] = "=E3*8+F3*4+G3*2+H3"

    # Decode operand
    sheet["E6"] = "Operand"
    sheet["F6"] = "=I3*8+J3*4+K3*2+L3"

    # Decode instruction name
    sheet["E7"] = "Instruction"
    sheet["F7"] = (
        '=IFERROR(VLOOKUP(F5,A2:C13,3,FALSE),'
        '"INVALID")'
    )

    # Instruction decimal value
    sheet["E8"] = "Decimal Value"
    sheet["F8"] = "=F5*16+F6"

    # Instruction decoder
    sheet["E10"] = "Instruction"
    sheet["F10"] = "Active"

    for row, (opcode, instruction) in enumerate(
        INSTRUCTIONS.items(), start=11
    ):
        sheet[f"E{row}"] = instruction
        sheet[f"F{row}"] = f"=--($F$5={opcode})"