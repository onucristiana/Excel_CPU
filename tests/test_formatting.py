import unittest

from openpyxl import Workbook
from components.formatting import format_workbook


class TestFormatting(unittest.TestCase):

    def setUp(self):
        self.workbook = Workbook()

        self.workbook.active.title = "Dashboard"

        execution = self.workbook.create_sheet("Execution")

        execution["A1"] = "Cycle"
        execution["A2"] = 0
        execution["B2"] = "=A2"

        format_workbook(self.workbook)

    def test_gridlines(self):
        self.assertFalse(
            self.workbook["Execution"].sheet_view.showGridLines
        )

    def test_header_formatting(self):
        self.assertTrue(
            self.workbook["Execution"]["A1"].font.bold
        )

    def test_hidden_columns(self):
        self.assertTrue(
            self.workbook["Execution"]
            .column_dimensions["AC"].hidden
        )

    def test_active_sheet(self):
        self.assertEqual(
            self.workbook.active.title, "Dashboard"
        )

    def test_conditional_formatting(self):
        self.assertGreater(
            len(self.workbook["Dashboard"].conditional_formatting),
            0
        )

    def test_preserve_formula(self):
        self.assertEqual(
            self.workbook["Execution"]["B2"].value,
            "=A2"
        )


if __name__ == "__main__":
    unittest.main()