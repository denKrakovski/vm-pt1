class VmInstruction:
    """
    Represents a single VM instruction with a name and optional arguments.
    """
    def __init__(self, line_number, name, *args):
        self.line_number = line_number
        self.name = name
        self.args = args

    def __eq__(self, other):
        if not isinstance(other, VmInstruction):
            return False
        return self.name == other.name and self.args == other.args

    def __hash__(self):
        return hash((self.name, tuple(self.args)))

    def __str__(self):
        if not self.args:
            return self.name
        return f"{self.name} {' '.join(self.args)}" 