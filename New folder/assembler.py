"""
NAND2Tetris Hack Assembler
Student-specific feature for K = 39:
K % 3 == 0, so all labels and variables are written to symbols.txt.

Usage:
    python assembler.py Box.asm
    python assembler.py Add.asm
"""

from pathlib import Path
import sys

PREDEFINED = {
    "SP": 0, "LCL": 1, "ARG": 2, "THIS": 3, "THAT": 4,
    "R0": 0, "R1": 1, "R2": 2, "R3": 3, "R4": 4, "R5": 5,
    "R6": 6, "R7": 7, "R8": 8, "R9": 9, "R10": 10, "R11": 11,
    "R12": 12, "R13": 13, "R14": 14, "R15": 15,
    "SCREEN": 16384, "KBD": 24576,
}

DEST = {
    None: "000", "M": "001", "D": "010", "MD": "011",
    "A": "100", "AM": "101", "AD": "110", "AMD": "111",
}

JUMP = {
    None: "000", "JGT": "001", "JEQ": "010", "JGE": "011",
    "JLT": "100", "JNE": "101", "JLE": "110", "JMP": "111",
}

COMP = {
    "0": "0101010", "1": "0111111", "-1": "0111010",
    "D": "0001100", "A": "0110000", "M": "1110000",
    "!D": "0001101", "!A": "0110001", "!M": "1110001",
    "-D": "0001111", "-A": "0110011", "-M": "1110011",
    "D+1": "0011111", "A+1": "0110111", "M+1": "1110111",
    "D-1": "0001110", "A-1": "0110010", "M-1": "1110010",
    "D+A": "0000010", "D+M": "1000010",
    "D-A": "0010011", "D-M": "1010011",
    "A-D": "0000111", "M-D": "1000111",
    "D&A": "0000000", "D&M": "1000000",
    "D|A": "0010101", "D|M": "1010101",
}

def clean_lines(source_text):
    """Remove comments and blank lines while preserving original line numbers."""
    result = []
    for line_number, raw_line in enumerate(source_text.splitlines(), start=1):
        line = raw_line.split("//", 1)[0].strip()
        if line:
            result.append((line_number, line.replace(" ", "").replace("\t", "")))
    return result

def assemble(input_path):
    input_path = Path(input_path)
    source = input_path.read_text(encoding="utf-8")
    lines = clean_lines(source)

    symbols = PREDEFINED.copy()
    labels = {}
    instructions = []

    # Pass 1: record label addresses.
    rom_address = 0
    for line_number, line in lines:
        if line.startswith("(") and line.endswith(")"):
            label = line[1:-1]
            if not label:
                raise ValueError(f"Line {line_number}: empty label")
            if label in labels or label in PREDEFINED:
                raise ValueError(f"Line {line_number}: duplicate or reserved label '{label}'")
            labels[label] = rom_address
            symbols[label] = rom_address
        else:
            instructions.append((line_number, line))
            rom_address += 1

    # Pass 2: translate instructions and allocate variables from RAM[16].
    next_variable = 16
    machine_code = []
    variables = {}

    for line_number, line in instructions:
        if line.startswith("@"):
            symbol = line[1:]
            if not symbol:
                raise ValueError(f"Line {line_number}: missing A-instruction value")

            if symbol.isdigit():
                address = int(symbol)
            else:
                if symbol not in symbols:
                    symbols[symbol] = next_variable
                    variables[symbol] = next_variable
                    next_variable += 1
                address = symbols[symbol]

            if not 0 <= address <= 32767:
                raise ValueError(f"Line {line_number}: A-instruction value must be 0..32767")
            machine_code.append(format(address, "016b"))

        else:
            if ";" in line:
                instruction, jump = line.split(";", 1)
            else:
                instruction, jump = line, None

            if "=" in instruction:
                dest, comp = instruction.split("=", 1)
            else:
                dest, comp = None, instruction

            if dest not in DEST:
                raise ValueError(f"Line {line_number}: invalid destination '{dest}'")
            if comp not in COMP:
                raise ValueError(f"Line {line_number}: invalid computation '{comp}'")
            if jump not in JUMP:
                raise ValueError(f"Line {line_number}: invalid jump '{jump}'")

            machine_code.append("111" + COMP[comp] + DEST[dest] + JUMP[jump])

    output_path = input_path.with_suffix(".hack")
    output_path.write_text("\n".join(machine_code) + "\n", encoding="utf-8")

    # K = 39; K % 3 = 0: save labels and variables with their addresses.
    symbols_path = input_path.parent / "symbols.txt"
    with symbols_path.open("w", encoding="utf-8") as file:
        file.write("SYMBOL\tADDRESS\tTYPE\n")
        for name, address in sorted(labels.items(), key=lambda item: item[1]):
            file.write(f"{name}\t{address}\tLABEL\n")
        for name, address in sorted(variables.items(), key=lambda item: item[1]):
            file.write(f"{name}\t{address}\tVARIABLE\n")

    print(f"Assembly successful: {output_path}")
    print(f"Machine instructions: {len(machine_code)}")
    print(f"Symbol table saved: {symbols_path}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python assembler.py <filename.asm>")
        sys.exit(1)
    try:
        assemble(sys.argv[1])
    except (OSError, ValueError) as error:
        print(f"Assembler error: {error}")
        sys.exit(1)
