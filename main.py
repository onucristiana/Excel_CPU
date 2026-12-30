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
from components.execution import create_execution_sheet
from components.dashboard import create_dashboard_sheet
from components.formatting import format_workbook

def main():
    workbook = Workbook()

    create_logic_gates_sheet(workbook)
    create_half_adder_sheet(workbook)
    create_full_adder_sheet(workbook)
    create_8bit_adder_sheet(workbook)
    create_registers_sheet(workbook)
    create_subtraction_sheet(workbook)
    create_alu_sheet(workbook)
    create_memory_sheet(workbook)
    create_instruction_sheet(workbook)
    create_control_unit_sheet(workbook)
    create_program_memory_sheet(workbook)
    create_program_counter_sheet(workbook)
    create_cpu_sheet(workbook)
    create_execution_sheet(workbook)
    create_dashboard_sheet(workbook)

    format_workbook(workbook)

    workbook.save("output/computer.xlsx")

    print("Excel file created successfully!")


if __name__ == "__main__":
    main()