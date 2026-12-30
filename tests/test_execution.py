import unittest

from openpyxl import Workbook
from components.execution import create_execution_sheet


class TestExecution(unittest.TestCase):

    def setUp(self):
        self.workbook = Workbook()

        create_execution_sheet(self.workbook)

        self.sheet = self.workbook["Execution"]

    def test_sheet_creation(self):
        self.assertIn(
            "Execution", self.workbook.sheetnames
        )

    def test_number_of_cycles(self):
        self.assertEqual(self.sheet.max_row, 65)

    def test_initial_cycle(self):
        self.assertEqual(self.sheet["A2"].value, 0)

    def test_last_cycle(self):
        self.assertEqual(self.sheet["A65"].value, 63)

    def test_initial_program_counter(self):
        self.assertEqual(
            self.sheet["B2"].value,
            "='Program Counter'!B1"
        )

    def test_next_cycle_program_counter(self):
        self.assertEqual(
            self.sheet["B3"].value, "=K2"
        )

    def test_next_cycle_accumulator(self):
        self.assertEqual(
            self.sheet["C3"].value, "=J2"
        )

    def test_memory_initialization(self):
        self.assertEqual(
            self.sheet["M2"].value, "=RAM!J2"
        )


if __name__ == "__main__":
    unittest.main()