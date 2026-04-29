from .code_writer_stack import CodeWriterStack
from .vm_instruction import VmInstruction


class CodeWriterOperations(CodeWriterStack):
    """Translates arithmetic and logical VM instructions to Hack assembly."""

    def try_write_logic_and_arithmetic_code(self, instruction: VmInstruction) -> bool:
        """Translate arithmetic/logic instruction to Hack assembly. Return True if handled."""
        raise NotImplementedError()
