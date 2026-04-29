import os
from .parser import Parser

class CodeWriter:
    """
    Translates VM code into Hack assembly code.
    """
    
    def __init__(self):
        """
        Initialize the code writer with an empty list for the resulting assembly code.
        """
        self.result_asm_code = []
        self.next_label_id = 0
    
    def write_instruction(self, instruction, module_name):
        """
        Translates a single VM instruction to assembly code.
        Helper method for implementing module translation methods.
        """
        success = (self.try_write_stack_code(instruction, module_name) or
                  self.try_write_logic_and_arithmetic_code(instruction))
        
        if not success:
            raise ValueError(f"Unknown instruction [{instruction}]")
    
    def write_module(self, module_name, vm_lines):
        """
        Translates all code lines inside the module_name.
        """
        parser = Parser()
        vm_instructions = parser.parse(vm_lines)
        
        for instruction in vm_instructions:
            self.write_instruction(instruction, module_name)
    
    def write_module_from_file(self, filename):
        """
        Translates VM code from the file.
        """
        try:
            module_name = os.path.splitext(os.path.basename(filename))[0]
            with open(filename, 'r') as file:
                self.write_module(module_name, file.readlines())
        except Exception as e:
            raise ValueError(f"Can't parse file [{filename}]") from e
    
    def write_asm(self, *instructions):
        """
        Helper method to add assembly instructions to the result.
        """
        self.result_asm_code.extend(instructions)
    
    # The following methods will be implemented in the stack and operations files
    def try_write_stack_code(self, instruction, module_name):
        """Placeholder to be implemented in code_writer_stack.py"""
        return False
        
    def try_write_logic_and_arithmetic_code(self, instruction):
        """Placeholder to be implemented in code_writer_operations.py"""
        return False 