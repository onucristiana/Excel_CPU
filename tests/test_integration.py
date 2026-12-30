import unittest
import shutil
import subprocess
import sys

from pathlib import Path
from tempfile import TemporaryDirectory
from openpyxl import load_workbook


class TestIntegration(unittest.TestCase):

    def setUp(self):
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)

        self.directory = Path(self.temp.name)
        self.project = Path(__file__).resolve().parents[1]

        self.soffice = shutil.which("soffice")

        if self.soffice is None:
            mac_path = Path(
                "/Applications/LibreOffice.app/Contents/MacOS/soffice"
            )

            if mac_path.exists():
                self.soffice = str(mac_path)
            else:
                self.skipTest("LibreOffice is not installed.")

        (self.directory / "output").mkdir()

        subprocess.run(
            [sys.executable, str(self.project / "main.py")],
            cwd=self.directory,
            check=True
        )

        self.file = self.directory / "output/computer.xlsx"

        self.workbook = load_workbook(self.file)

    def set_instruction(self, address, opcode, operand):
        row = address + 11

        self.workbook["Dashboard"][f"B{row}"] = opcode
        self.workbook["Dashboard"][f"C{row}"] = operand


    def set_ram(self, address, number):
        row = address + 11

        self.workbook["Dashboard"][f"H{row}"] = number

    def execute(self):
        self.workbook.save(self.file)

        output = self.directory / "calculated"
        output.mkdir()

        profile = (self.directory / "lo_profile").as_uri()

        subprocess.run([
            self.soffice,
            f"-env:UserInstallation={profile}",
            "--headless",
            "--convert-to", "xlsx",
            "--outdir", str(output),
            str(self.file)
        ], check=True, timeout=120)

        result = load_workbook(
            output / "computer.xlsx",
            data_only=True
        )

        return result["Execution"]

    def test_addition_program(self):
        self.set_ram(5, 5)
        self.set_ram(6, 3)

        self.set_instruction(0, 1, 5)   # LOAD 5
        self.set_instruction(1, 3, 6)   # ADD 6
        self.set_instruction(2, 2, 7)   # STORE 7
        self.set_instruction(3, 15, 0)  # HALT

        sheet = self.execute()

        self.assertEqual(sheet["J2"].value, 5)
        self.assertEqual(sheet["J3"].value, 8)
        self.assertEqual(sheet["T5"].value, 8)
        self.assertEqual(sheet["L5"].value, "HALTED")

    def test_subtraction_program(self):
        self.set_ram(5, 20)
        self.set_ram(6, 7)

        self.set_instruction(0, 1, 5)
        self.set_instruction(1, 4, 6)
        self.set_instruction(2, 2, 7)
        self.set_instruction(3, 15, 0)

        sheet = self.execute()

        self.assertEqual(sheet["T5"].value, 13)
        self.assertEqual(sheet["L5"].value, "HALTED")

    def test_overflow(self):
        self.set_ram(5, 255)
        self.set_ram(6, 1)

        self.set_instruction(0, 1, 5)
        self.set_instruction(1, 3, 6)
        self.set_instruction(2, 15, 0)

        sheet = self.execute()

        self.assertEqual(sheet["J3"].value, 0)
        self.assertEqual(sheet["L4"].value, "HALTED")

    def test_conditional_jump(self):
        self.set_ram(5, 0)

        self.set_instruction(0, 1, 5)   # LOAD 5
        self.set_instruction(1, 10, 4)  # JZ 4
        self.set_instruction(2, 15, 0)
        self.set_instruction(4, 15, 0)

        sheet = self.execute()

        self.assertEqual(sheet["K3"].value, 4)
        self.assertEqual(sheet["B4"].value, 4)
        self.assertEqual(sheet["L4"].value, "HALTED")

    def test_invalid_instruction(self):
        self.set_instruction(0, 11, 0)

        sheet = self.execute()

        self.assertEqual(sheet["L2"].value, "INVALID")
        self.assertEqual(sheet["K2"].value, 0)

    def test_dashboard_execution(self):
        self.set_ram(5, 12)
        self.set_ram(6, 9)

        sheet = self.execute()

        dashboard = sheet.parent["Dashboard"]

        self.assertEqual(dashboard["I18"].value, 21)
        self.assertEqual(dashboard["F3"].value, 21)
        self.assertEqual(dashboard["J3"].value, "HALTED")


if __name__ == "__main__":
    unittest.main()