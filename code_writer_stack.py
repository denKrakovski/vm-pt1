from .code_writer import CodeWriter
from .vm_instruction import VmInstruction


class CodeWriterStack(CodeWriter):
    """Translates push/pop VM instructions to Hack assembly."""

    def try_write_stack_code(self, instruction: VmInstruction, module_name: str) -> bool:
        """Translate push/pop instruction to Hack assembly. Return True if handled."""
        raise NotImplementedError()
