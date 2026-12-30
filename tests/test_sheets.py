import unittest

from openpyxl import Workbook

from components.logic_gates import create_logic_gates_sheet
from components.adders import create_half_adder_sheet
from components.adders import create_full_adder_sheet
from components.adders import create_8bit_adder_sheet
from components.registers import create_registers_sheet
from components.arithmetic import create_subtraction_sheet
from components.alu import create_alu_sheet
from components.memory import create_memory_sheet
from components.instructions import create_instruction_sheet
from components.control_unit import create_control_unit_sheet
from components.program_memory import create_program_memory_sheet
from components.program_counter import create_program_counter_sheet
from components.cpu import create_cpu_sheet


class TestSheets(unittest.TestCase):

    def setUp(self):
        self.workbook = Workbook()

    def test_logic_gates_sheet(self):
        create_logic_gates_sheet(self.workbook)

        sheet = self.workbook["Logic Gates"]

        self.assertEqual(sheet.max_row, 5)
        self.assertEqual(sheet["A1"].value, "Input A")
        self.assertEqual(sheet["G1"].value, "NAND")
        self.assertEqual(sheet["C2"].data_type, "f")

    def test_half_adder_sheet(self):
        create_half_adder_sheet(self.workbook)

        sheet = self.workbook["Half Adder"]

        self.assertEqual(sheet.max_row, 5)
        self.assertEqual(sheet["C1"].value, "Sum")
        self.assertEqual(sheet["D1"].value, "Carry")
        self.assertEqual(sheet["C2"].data_type, "f")

    def test_full_adder_sheet(self):
        create_full_adder_sheet(self.workbook)

        sheet = self.workbook["Full Adder"]

        self.assertEqual(sheet.max_row, 9)
        self.assertEqual(sheet["C1"].value, "Carry In")
        self.assertEqual(sheet["D2"].data_type, "f")
        self.assertEqual(sheet["E2"].data_type, "f")

    def test_8bit_adder_sheet(self):
        create_8bit_adder_sheet(self.workbook)

        sheet = self.workbook["8-bit Adder"]

        self.assertEqual(sheet["A2"].value, 0)
        self.assertEqual(sheet["A9"].value, 7)
        self.assertEqual(sheet["D2"].value, 0)
        self.assertEqual(sheet["D3"].value, "=F2")
        self.assertEqual(sheet["B14"].value, "=F9")

    def test_registers_sheet(self):
        create_registers_sheet(self.workbook)

        sheet = self.workbook["Registers"]

        self.assertEqual(sheet["A2"].value, "A")
        self.assertEqual(sheet["A10"].value, "B")
        self.assertEqual(sheet["A18"].value, "ACC")
        self.assertEqual(sheet["A26"].value, "PC")

        self.assertEqual(sheet["F2"].data_type, "f")
        self.assertEqual(sheet["E3"].value, "=E2")

    def test_subtraction_sheet(self):
        create_subtraction_sheet(self.workbook)

        sheet = self.workbook["Subtraction"]

        self.assertEqual(sheet["E2"].value, 1)
        self.assertEqual(sheet["E3"].value, "=G2")
        self.assertEqual(sheet["F2"].data_type, "f")
        self.assertEqual(sheet["G2"].data_type, "f")
        self.assertEqual(sheet["A14"].value, "Borrow")

    def test_alu_sheet(self):
        create_alu_sheet(self.workbook)

        sheet = self.workbook["ALU"]

        self.assertEqual(
            sheet["N2"].value,
            "='Control Unit'!B13"
        )

        self.assertEqual(sheet["B2"].value, "=CPU!B10")
        self.assertEqual(sheet["C2"].value, "=CPU!C10")
        self.assertEqual(sheet["L2"].data_type, "f")
        self.assertEqual(sheet["L9"].data_type, "f")

    def test_memory_sheet(self):
        create_memory_sheet(self.workbook)

        sheet = self.workbook["RAM"]

        for address in range(16):
            row = address + 2

            self.assertEqual(
                sheet[f"A{row}"].value, address
            )

            for bit in range(8):
                self.assertEqual(
                    sheet.cell(row, bit + 2).value, 0
                )

        self.assertEqual(
            sheet["L2"].value,
            "='Control Unit'!B18"
        )

        self.assertEqual(sheet["M4"].value, "=CPU!B10")
        self.assertEqual(sheet["M5"].data_type, "f")
        self.assertEqual(sheet["M12"].data_type, "f")

    def test_instructions_sheet(self):
        create_instruction_sheet(self.workbook)

        sheet = self.workbook["Instructions"]

        self.assertEqual(sheet["C2"].value, "NOP")
        self.assertEqual(sheet["C3"].value, "LOAD")
        self.assertEqual(sheet["C13"].value, "HALT")

        self.assertEqual(
            sheet["E3"].value,
            "='Program Counter'!B12"
        )

        self.assertEqual(sheet["F5"].data_type, "f")
        self.assertEqual(sheet["F6"].data_type, "f")

    def test_control_unit_sheet(self):
        create_control_unit_sheet(self.workbook)

        sheet = self.workbook["Control Unit"]

        self.assertEqual(
            sheet["B3"].value, "=Instructions!F5"
        )

        self.assertEqual(sheet["B6"].value, "=CPU!B22")
        self.assertEqual(sheet["A10"].value, "RAM_WRITE")
        self.assertEqual(sheet["A11"].value, "ACC_WRITE")
        self.assertEqual(sheet["B15"].data_type, "f")

    def test_program_memory_sheet(self):
        create_program_memory_sheet(self.workbook)

        sheet = self.workbook["Program Memory"]

        self.assertEqual(sheet.max_row, 17)
        self.assertEqual(sheet["A2"].value, 0)
        self.assertEqual(sheet["A17"].value, 15)
        self.assertEqual(sheet["J2"].data_type, "f")

    def test_program_counter_sheet(self):
        create_program_counter_sheet(self.workbook)

        sheet = self.workbook["Program Counter"]

        self.assertEqual(sheet["B1"].value, 0)
        self.assertEqual(sheet["B8"].data_type, "f")
        self.assertEqual(sheet["B12"].data_type, "f")
        self.assertEqual(sheet["B14"].data_type, "f")

    def test_cpu_sheet(self):
        create_cpu_sheet(self.workbook)

        sheet = self.workbook["CPU"]

        self.assertEqual(
            sheet["B3"].value,
            "='Program Counter'!B1"
        )

        self.assertEqual(
            sheet["B4"].value, "=Instructions!F7"
        )

        self.assertEqual(sheet["B10"].value, 0)
        self.assertEqual(sheet["C10"].value, "=RAM!M5")
        self.assertEqual(sheet["D10"].value, "=ALU!L2")
        self.assertEqual(sheet["E10"].data_type, "f")
        self.assertEqual(sheet["B25"].data_type, "f")


if __name__ == "__main__":
    unittest.main()