# Excel CPU

An 8-bit CPU simulator implemented using Microsoft Excel formulas and Python.

The purpose of this project is to demonstrate how a simple processor works,
starting from basic logic gates and building a complete CPU architecture
capable of executing instructions.

Python is used to generate the Excel workbook, while the actual CPU
calculations are performed using spreadsheet formulas.

## Dashboard

![Excel CPU Dashboard](dashboard.png)

*The default program after execution: the accumulator contains 8, the
result is stored at RAM address 7, and the CPU status is HALTED.*

## Features

- Basic logic gates: AND, OR, NOT, XOR and NAND
- Half Adder and Full Adder
- 8-bit addition and subtraction
- CPU registers
- Arithmetic Logic Unit (ALU)
- 16-byte RAM memory
- Program memory with 16 instruction slots
- Instruction Set and Instruction Decoder
- Control Unit
- Program Counter and Instruction Register
- Fetch–Decode–Execute cycle
- Automatic execution of up to 64 cycles
- Interactive Excel Dashboard
- Unit and integration tests

## CPU Architecture

The CPU uses an 8-bit architecture with separate program and data memory.

Each instruction contains 8 bits:

- 4 bits for the opcode
- 4 bits for the operand

The opcode specifies the operation, while the operand usually represents
a memory address.

The processor supports values between 0 and 255, using arithmetic modulo 256.

## Instruction Set

| Opcode | Binary | Instruction | Description |
|--------|--------|-------------|-------------|
| 0 | 0000 | NOP | No operation |
| 1 | 0001 | LOAD | Load a value from RAM |
| 2 | 0010 | STORE | Store ACC into RAM |
| 3 | 0011 | ADD | Addition |
| 4 | 0100 | SUB | Subtraction |
| 5 | 0101 | AND | Bitwise AND |
| 6 | 0110 | OR | Bitwise OR |
| 7 | 0111 | XOR | Bitwise XOR |
| 8 | 1000 | NOT | Bitwise NOT |
| 9 | 1001 | JMP | Unconditional jump |
| 10 | 1010 | JZ | Jump if ACC is zero |
| 15 | 1111 | HALT | Stop execution |

## Project Structure

```text
Excel_CPU/
├── components/
│   ├── logic_gates.py
│   ├── adders.py
│   ├── arithmetic.py
│   ├── registers.py
│   ├── alu.py
│   ├── memory.py
│   ├── instructions.py
│   ├── control_unit.py
│   ├── program_memory.py
│   ├── program_counter.py
│   ├── cpu.py
│   ├── execution.py
│   ├── dashboard.py
│   └── formatting.py
├── tests/
├── output/
│   └── computer.xlsx
├── main.py
├── requirements.txt
├── dashboard.png
└── README.md
```

## Installation

The project requires Python 3 and the openpyxl library.

Install the required dependency:

```bash
python3 -m pip install -r requirements.txt
```

## Running the Project

Run the following command from the project directory:

```bash
python3 main.py
```

The program generates the following Excel file:

```text
output/computer.xlsx
```

Open the file using Microsoft Excel or a compatible spreadsheet application.
The generated workbook can be opened directly without running Python again.

## Using the Dashboard

The Dashboard provides a simple interface for interacting with the processor.
The yellow cells represent editable inputs.

- B3: Select the execution cycle (0–63)
- B11:B26: Enter instruction opcodes
- C11:C26: Enter instruction operands
- H11:H26: Enter initial RAM values

The calculated cells display the current Program Counter, Accumulator,
instruction, RAM state and CPU status.

The processor automatically converts decimal inputs into binary values
and calculates the execution cycles.

## Example Program

The default program adds two numbers and stores the result in RAM.

```asm
LOAD 5
ADD 6
STORE 7
HALT
```

Initial RAM values:

| Address | Value |
|---------|-------|
| 5 | 5 |
| 6 | 3 |
| 7 | 0 |

Execution:

| Cycle | Instruction | ACC Before | ACC After |
|-------|-------------|------------|-----------|
| 0 | LOAD 5 | 0 | 5 |
| 1 | ADD 6 | 5 | 8 |
| 2 | STORE 7 | 8 | 8 |
| 3 | HALT | 8 | 8 |

Final result:

```text
RAM[7] = 8
CPU Status = HALTED
```

## Testing

The project includes unit tests for the logic gates, adders, registers,
ALU and workbook generation.

Run all tests:

```bash
python3 -m unittest discover -s tests -p "test_*.py" -v
```

Integration tests use LibreOffice Calc to recalculate the generated
spreadsheet and verify CPU execution.

LibreOffice is only required for automated integration testing,
not for opening the workbook in Microsoft Excel.

## Test Coverage

Install the coverage package:

```bash
python3 -m pip install coverage
```

Run the coverage analysis:

```bash
python3 -m coverage run --branch --source=components -m unittest discover -s tests -p "test_*.py"
```

Display the report:

```bash
python3 -m coverage report -m
```

Generate an HTML report:

```bash
python3 -m coverage html
```

Python code coverage measures the execution of the workbook generation code.
Integration tests are also needed to verify the calculated spreadsheet results.

## Limitations

- The processor uses 8-bit data.
- RAM contains 16 memory addresses.
- Program memory supports 16 instructions.
- Automatic execution is limited to 64 cycles.
- The CPU is a spreadsheet-based simulation, not a physical processor.
- The execution history is calculated using formulas rather than a real hardware clock.

## Portability

The project uses standard Python libraries and openpyxl for workbook generation.

The generated Excel file does not require Python, VBA macros or external
plugins to perform its calculations in a compatible spreadsheet application.

## Author

**Cristiana Onu**

Babeș-Bolyai University

Faculty of Mathematics and Computer Science

Artificial Intelligence

Problem Solving Methods — Assignment 2
