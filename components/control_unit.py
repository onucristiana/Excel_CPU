def create_control_unit_sheet(workbook):
    sheet = workbook.create_sheet("Control Unit")

    # Inputs
    sheet["A1"] = "Control Unit Inputs"

    sheet["A3"] = "Opcode"
    sheet["B3"] = "=Instructions!F5"

    sheet["A4"] = "Operand"
    sheet["B4"] = "=Instructions!F6"

    sheet["A5"] = "Instruction"
    sheet["B5"] = "=Instructions!F7"

    sheet["A6"] = "Zero Flag"
    sheet["B6"] = "=CPU!B22"

    # Control signals
    sheet["A8"] = "Control Signal"
    sheet["B8"] = "Value"

    # RAM Read
    sheet["A9"] = "RAM_READ"
    sheet["B9"] = (
        "=--OR(B3=1,AND(B3>=3,B3<=7))"
    )

    # RAM Write
    sheet["A10"] = "RAM_WRITE"
    sheet["B10"] = "=--(B3=2)"

    # Accumulator Write
    sheet["A11"] = "ACC_WRITE"
    sheet["B11"] = (
        "=--OR(B3=1,AND(B3>=3,B3<=8))"
    )

    # ALU Enable
    sheet["A12"] = "ALU_ENABLE"
    sheet["B12"] = "=--AND(B3>=3,B3<=8)"

    # ALU Opcode
    sheet["A13"] = "ALU_OPCODE"
    sheet["B13"] = "=IF(B12=1,B3-3,0)"

    # Program Counter Load
    sheet["A14"] = "PC_LOAD"
    sheet["B14"] = (
        "=--OR(B3=9,AND(B3=10,B6=1))"
    )

    # Halt
    sheet["A15"] = "HALT"
    sheet["B15"] = "=--(B3=15)"

    # Invalid instruction
    sheet["A16"] = "INVALID"
    sheet["B16"] = '=--(B5="INVALID")'

    # Program Counter Increment
    sheet["A17"] = "PC_INCREMENT"
    sheet["B17"] = (
        "=--AND(B14=0,B15=0,B16=0)"
    )

    # Memory address
    sheet["A18"] = "MEMORY_ADDRESS"
    sheet["B18"] = "=B4"

    # Jump address
    sheet["A19"] = "JUMP_ADDRESS"
    sheet["B19"] = "=B4"

    # Formatting
    sheet.column_dimensions["A"].width = 25
    sheet.column_dimensions["B"].width = 20