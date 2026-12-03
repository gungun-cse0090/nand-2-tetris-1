NAND2Tetris Capstone - Part B and Part C
Personal number K = 39

K calculations:
- K mod 3 = 0: assembler writes labels and variables to symbols.txt.
- K mod 4 = 3: box width = 16 * (3 + 1) = 64 pixels.
- Box starts at row 39 and is 20 rows tall.

Files:
- assembler.py: two-pass Hack assembler.
- Box.asm: draws a 64 x 20 black box while a key is pressed; clears it when no key is pressed.

How to run (from this folder in terminal):
    python assembler.py Box.asm

This creates:
    Box.hack
    symbols.txt

Then open Box.hack in the NAND2Tetris CPU Emulator and run it.
For the capstone, also test your assembler on Add.asm, Max.asm, Rect.asm and Pong.asm
and compare each output with the official assembler as required by the assignment.
