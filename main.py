from openpyxl import Workbook
from components.logic_gates import create_logic_gates_sheet


def main():
    workbook = Workbook()

    create_logic_gates_sheet(workbook)

    workbook.save("output/computer.xlsx")

    print("Excel file created successfully!")


if __name__ == "__main__":
    main()