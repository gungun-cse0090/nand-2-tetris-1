// Small Pong-style assembler test program (not the full game).
// Moves a marker value between two RAM locations repeatedly.
// This exercises labels, variables, A-instructions and C-instructions.
    @left
    M=1
    @right
    M=0
(LOOP)
    @left
    D=M
    @right
    M=D
    @left
    M=0
    @left
    M=1
    @LOOP
    0;JMP
