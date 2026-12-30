import unittest

from openpyxl import Workbook

from components.dashboard import create_dashboard_sheet
from components.memory import create_memory_sheet
from components.program_memory import create_program_memory_sheet


class TestDashboard(unittest.TestCase):

    def setUp(self):
        self.workbook = Workbook()

        create_memory_sheet(self.workbook)
        create_program_memory_sheet(self.workbook)
        create_dashboard_sheet(self.workbook)

        self.sheet = self.workbook["Dashboard"]

    def test_dashboard_creation(self):
        self.assertIn("Dashboard", self.workbook.sheetnames)
        self.assertEqual(self.workbook.active.title, "Dashboard")

    def test_initial_cycle(self):
        self.assertEqual(self.sheet["B3"].value, 3)

    def test_default_program(self):
        self.assertEqual(self.sheet["B11"].value, 1)
        self.assertEqual(self.sheet["C11"].value, 5)

        self.assertEqual(self.sheet["B12"].value, 3)
        self.assertEqual(self.sheet["C12"].value, 6)

        self.assertEqual(self.sheet["B13"].value, 2)
        self.assertEqual(self.sheet["C13"].value, 7)

        self.assertEqual(self.sheet["B14"].value, 15)

    def test_ram_values(self):
        self.assertEqual(self.sheet["H16"].value, 5)
        self.assertEqual(self.sheet["H17"].value, 3)
        self.assertEqual(self.sheet["H18"].value, 0)

    def test_program_memory_connection(self):
        memory = self.workbook["Program Memory"]

        self.assertEqual(
            memory["B2"].value,
            "=MOD(INT(Dashboard!E11/128),2)"
        )

    def test_ram_connection(self):
        ram = self.workbook["RAM"]

        self.assertEqual(
            ram["B7"].value,
            "=MOD(INT(Dashboard!H16/1),2)"
        )

    def test_cpu_information(self):
        for cell in ["D3", "F3", "H3", "J3", "B5", "D5", "F5"]:
            self.assertEqual(
                self.sheet[cell].data_type, "f"
            )

    def test_data_validation(self):
        validations = self.sheet.data_validations.dataValidation

        self.assertEqual(len(validations), 4)


if __name__ == "__main__":
    unittest.main()