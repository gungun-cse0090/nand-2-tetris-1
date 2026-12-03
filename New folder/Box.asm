// NAND2Tetris Capstone - Make the Computer Draw a Box
// Personal number K = 39
// Box: starts at screen row 39, height 20 rows, width 64 pixels.
// 64 pixels = 4 screen words per row. Each screen row has 32 words.
// The box is black while a key is pressed and white when no key is pressed.

(START)
    @KBD
    D=M
    @SET_BLACK
    D;JNE

// No key is pressed: set the fill value to white (0).
    @VALUE
    M=0
    @FILL_BOX
    0;JMP

(SET_BLACK)
    @VALUE
    M=-1

(FILL_BOX)
// First word of screen row 39 = SCREEN + (32 * 39) = SCREEN + 1248.
    @SCREEN
    D=A
    @1248
    D=D+A
    @POINTER
    M=D

    @20
    D=A
    @ROWS
    M=D

(ROW_LOOP)
    @4
    D=A
    @WORDS
    M=D

(WORD_LOOP)
    @VALUE
    D=M
    @POINTER
    A=M
    M=D

    @POINTER
    M=M+1

    @WORDS
    M=M-1
    D=M
    @WORD_LOOP
    D;JGT

// Skip the remaining 28 words to reach the same position in the next row.
    @28
    D=A
    @POINTER
    M=D+M

    @ROWS
    M=M-1
    D=M
    @ROW_LOOP
    D;JGT

    @START
    0;JMP
