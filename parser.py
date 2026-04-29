from .vm_instruction import VmInstruction


class Parser:
    """Parses VM source lines into VmInstruction objects."""

    def parse(self, vm_lines: list[str]) -> list[VmInstruction]:
        """Parse VM source lines into a list of VmInstruction objects, skipping comments and blanks."""
        raise NotImplementedError()
