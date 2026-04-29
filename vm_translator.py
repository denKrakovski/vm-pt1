import sys
import os
from .code_writer_operations import CodeWriterOperations

def main():
    """
    Main entry point for the VM Translator.
    
    Usage:
    python vm_translator.py <input_file.vm>
    or
    python vm_translator.py <input_directory>
    """
    if len(sys.argv) != 2:
        print("Usage: python vm_translator.py <input_file.vm or input_directory>")
        sys.exit(1)
    
    input_path = sys.argv[1]

    code_writer = CodeWriterOperations()
    
    if os.path.isfile(input_path):
        if not input_path.endswith('.vm'):
            print(f"Error: Input file must have .vm extension. Got: {input_path}")
            sys.exit(1)
        
        code_writer.write_module_from_file(input_path)
        output_file = os.path.splitext(input_path)[0] + '.asm'
    
    elif os.path.isdir(input_path):
        vm_files = [f for f in os.listdir(input_path) if f.endswith('.vm')]
        
        if not vm_files:
            print(f"Error: No .vm files found in directory: {input_path}")
            sys.exit(1)
        
        for vm_file in vm_files:
            full_path = os.path.join(input_path, vm_file)
            code_writer.write_module_from_file(full_path)

        output_file = os.path.join(input_path, os.path.basename(os.path.normpath(input_path)) + '.asm')
    
    else:
        print(f"Error: Path not found: {input_path}")
        sys.exit(1)

    with open(output_file, 'w') as f:
        for line in code_writer.result_asm_code:
            f.write(line + '\n')
    
    print(f"Translation completed. Output written to: {output_file}")

if __name__ == "__main__":
    main() 