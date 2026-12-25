
from openpyxl import Workbook
from components.logic_gates import create_logic_gates_sheet
from components.adders import create_half_adder_sheet
from components.adders import create_full_adder_sheet


def main():
    workbook = Workbook()

    create_logic_gates_sheet(workbook)
    create_half_adder_sheet(workbook)
    create_full_adder_sheet(workbook)

    workbook.save("output/computer.xlsx")

    print("Excel file created successfully!")


if __name__ == "__main__":
    main()
